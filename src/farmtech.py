"""Contrato dos dados, referência por cultura e inferência defensiva."""

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, RegressorMixin
from sklearn.utils.validation import check_is_fitted

CROP = "Crop"
TARGET = "Yield"
NUMERIC = [
    "Precipitation (mm day-1)",
    "Specific Humidity at 2 Meters (g/kg)",
    "Relative Humidity at 2 Meters (%)",
    "Temperature at 2 Meters (C)",
]
FEATURES = [CROP, *NUMERIC]


def load_data(path):
    """Leia o original sem converter unidades ou eliminar observações."""
    frame = pd.read_csv(path)
    expected = FEATURES + [TARGET]
    if frame.columns.tolist() != expected:
        raise ValueError(f"Colunas esperadas, na ordem: {expected}")
    if frame.empty or frame[CROP].isna().any():
        raise ValueError("Base vazia ou cultura ausente.")
    frame[CROP] = frame[CROP].astype(str).str.strip()
    if frame[CROP].eq("").any():
        raise ValueError("Cultura vazia.")
    for column in NUMERIC + [TARGET]:
        frame[column] = pd.to_numeric(frame[column], errors="raise")
    if not np.isfinite(frame[NUMERIC + [TARGET]].to_numpy()).all():
        raise ValueError("A base deve conter números finitos, sem ausências.")
    if (frame[[NUMERIC[0], NUMERIC[1], TARGET]] < 0).any().any():
        raise ValueError("Chuva, umidade específica e rendimento não podem ser negativos.")
    if not frame[NUMERIC[2]].between(0, 100).all():
        raise ValueError("Umidade relativa deve estar entre 0 e 100.")
    return frame


def environment_groups(frame):
    """Mesmo conjunto climático => mesmo grupo, mesmo entre culturas distintas."""
    return pd.factorize(pd.MultiIndex.from_frame(frame[NUMERIC]), sort=True)[0]


class CropMeanRegressor(RegressorMixin, BaseEstimator):
    """Referência simples: aprende a média de Yield apenas por cultura no treino."""

    def fit(self, X, y):
        data = pd.DataFrame({CROP: X[CROP].to_numpy(), TARGET: np.asarray(y)})
        self.means_ = data.groupby(CROP)[TARGET].mean().to_dict()
        self.global_mean_ = float(data[TARGET].mean())
        self.n_features_in_ = X.shape[1]
        return self

    def predict(self, X):
        check_is_fitted(self, "means_")
        return X[CROP].map(self.means_).fillna(self.global_mean_).to_numpy(float)


def predict_records(bundle, records):
    """Preveja somente culturas conhecidas; sinalize extrapolação, sem ocultá-la.

    Os nomes de campos e as unidades são os do CSV. Não há conversão automática
    de medições instantâneas de sensores para os agregados desconhecidos da base.
    """
    frame = pd.DataFrame(records)
    if frame.empty or set(frame.columns) != set(FEATURES):
        raise ValueError(f"Informe registros não vazios com exatamente: {FEATURES}")
    frame = frame[FEATURES].copy()
    if frame[CROP].isna().any() or not frame[CROP].isin(bundle["crops"]).all():
        raise ValueError("Cultura desconhecida; novo treinamento é necessário.")
    for column in NUMERIC:
        if frame[column].map(lambda value: isinstance(value, (bool, np.bool_))).any():
            raise ValueError(f"Booleano não é uma medição válida: {column}")
        frame[column] = pd.to_numeric(frame[column], errors="raise")
    if not np.isfinite(frame[NUMERIC].to_numpy()).all():
        raise ValueError("As medições devem ser números finitos.")
    if (frame[NUMERIC[:2]] < 0).any().any() or not frame[NUMERIC[2]].between(0, 100).all():
        raise ValueError("Chuva/umidade específica negativas ou umidade relativa inválida.")
    warnings = []
    for _, row in frame.iterrows():
        warnings.append([
            column for column in NUMERIC
            if not bundle["ranges"][column][0] <= row[column] <= bundle["ranges"][column][1]
        ])
    prediction = np.asarray(bundle["model"].predict(frame), dtype=float)
    if not np.isfinite(prediction).all():
        raise ValueError("Modelo produziu previsão não finita.")
    return pd.DataFrame({
        "cultura": frame[CROP].to_numpy(),
        "rendimento_previsto_unidade_original": prediction,
        "fora_da_faixa_de_treino": [bool(item) for item in warnings],
        "campos_fora_da_faixa": warnings,
        "previsao_negativa": prediction < 0,
    })
