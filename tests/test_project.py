"""Testes de contrato, separação, artefato e consistência das métricas."""

from pathlib import Path
import hashlib
import json

import joblib
import nbformat
import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
from sklearn.model_selection import GroupShuffleSplit, GroupKFold

from src.farmtech import CROP, TARGET, NUMERIC, FEATURES, load_data, environment_groups, CropMeanRegressor, predict_records

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def data():
    return load_data(ROOT / "data" / "crop_yield.csv")


@pytest.fixture(scope="module")
def bundle():
    return joblib.load(ROOT / "models" / "modelo_rendimento.joblib")


def test_original_data_unchanged(data):
    assert data.shape == (156, 6)
    assert data.groupby(CROP).size().to_dict() == {
        "Cocoa, beans": 39, "Oil palm fruit": 39, "Rice, paddy": 39, "Rubber, natural": 39}
    expected = "07b3335f497e08e705b5835ee334426ac16cb24732c1bfaa994254d39f771b1b"
    assert hashlib.sha256((ROOT / "data" / "crop_yield.csv").read_bytes()).hexdigest() == expected


def test_groups_never_cross_partitions(data):
    groups = environment_groups(data)
    train, test = next(GroupShuffleSplit(n_splits=1, test_size=.2, random_state=42).split(data, groups=groups))
    assert len(np.unique(groups)) == 39
    assert set(groups[train]).isdisjoint(groups[test])
    assert (len(train), len(test)) == (124, 32)
    for fold_train, fold_validation in GroupKFold(n_splits=5, shuffle=True, random_state=42).split(data.iloc[train], groups=groups[train]):
        assert set(groups[train][fold_train]).isdisjoint(groups[train][fold_validation])
    manifest = pd.read_csv(ROOT / "reports" / "particoes.csv")
    assert (manifest.groupby("grupo").particao.nunique() == 1).all()
    assert set(manifest.loc[manifest.particao.eq("teste"), "linha_csv"]) == set(test + 2)


def test_target_is_not_an_input(bundle):
    assert bundle["features"] == FEATURES
    assert TARGET not in bundle["model"].feature_names_in_
    assert "cluster" not in bundle["model"].feature_names_in_


def test_culture_baseline_uses_training_only():
    X = pd.DataFrame({CROP: ["a", "a", "b"]})
    model = CropMeanRegressor().fit(X, [1, 3, 9])
    np.testing.assert_allclose(model.predict(pd.DataFrame({CROP: ["a", "b", "unknown"]})), [2, 9, 13 / 3])


def test_predictions_match_saved_holdout(bundle):
    report = pd.read_csv(ROOT / "reports" / "previsoes_teste.csv")
    actual = predict_records(bundle, report[FEATURES].to_dict(orient="records"))
    np.testing.assert_allclose(actual.rendimento_previsto_unidade_original, report.previsto)
    summary = json.loads((ROOT / "reports" / "resumo_resultados.json").read_text())
    assert mean_absolute_error(report[TARGET], report.previsto) == pytest.approx(summary["test"]["MAE"])
    assert root_mean_squared_error(report[TARGET], report.previsto) == pytest.approx(summary["test"]["RMSE"])
    assert r2_score(report[TARGET], report.previsto) == pytest.approx(summary["test"]["R2"])


@pytest.mark.parametrize("change", [
    {CROP: "Milho desconhecido"}, {NUMERIC[0]: -1}, {NUMERIC[0]: True},
    {NUMERIC[1]: float("inf")}, {NUMERIC[2]: 101}, {NUMERIC[3]: float("nan")},
])
def test_invalid_inference_is_rejected(data, bundle, change):
    record = data[FEATURES].iloc[0].to_dict()
    record.update(change)
    with pytest.raises(ValueError):
        predict_records(bundle, [record])


def test_missing_and_extra_columns_rejected(data, bundle):
    record = data[FEATURES].iloc[0].to_dict()
    with pytest.raises(ValueError):
        predict_records(bundle, [{**record, TARGET: 100}])
    record.pop(NUMERIC[0])
    with pytest.raises(ValueError):
        predict_records(bundle, [record])


def test_extrapolation_is_visible(data, bundle):
    record = data[FEATURES].iloc[0].to_dict()
    record[NUMERIC[3]] = bundle["ranges"][NUMERIC[3]][1] + 2
    result = predict_records(bundle, [record])
    assert bool(result.fora_da_faixa_de_treino.iloc[0])
    assert NUMERIC[3] in result.campos_fora_da_faixa.iloc[0]


def test_notebook_is_executed_and_has_five_algorithms():
    notebook = nbformat.read(ROOT / "RyanPabloCorreaDePaula_rm570587_pbl_fase4.ipynb", as_version=4)
    nbformat.validate(notebook)
    code = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert [cell.execution_count for cell in code] == list(range(1, len(code) + 1))
    assert not any(output.output_type == "error" for cell in code for output in cell.outputs)
    assert all("RESULTADOS_FINAIS_A_INSERIR" not in cell.source for cell in notebook.cells)
    assert sum(cell.cell_type == "markdown" for cell in notebook.cells) >= 10
    comparison = pd.read_csv(ROOT / "reports" / "comparacao_validacao.csv")
    assert set(comparison.loc[comparison.tipo.eq("algoritmo"), "modelo"]) == {
        "Regressão linear", "KNN", "SVR RBF", "Árvore de decisão", "Random Forest"}
    best = comparison.loc[comparison.tipo.eq("algoritmo")].sort_values("MAE_CV").iloc[0].modelo
    summary = json.loads((ROOT / "reports" / "resumo_resultados.json").read_text())
    assert best == summary["selected_algorithm"]


def test_cloud_cost_arithmetic():
    costs = json.loads((ROOT / "docs" / "aws" / "precos_verificados.json").read_text())
    for region in costs["regions"]:
        assert region["compute_monthly"] == pytest.approx(region["t4g_micro_hourly"] * costs["hours"])
        for volume in ["magnetic", "gp3"]:
            assert region[volume + "_monthly"] == pytest.approx(region[volume + "_gb_month"] * costs["storage_gb"])
            assert region[volume + "_total"] == pytest.approx(region["compute_monthly"] + region[volume + "_monthly"])
