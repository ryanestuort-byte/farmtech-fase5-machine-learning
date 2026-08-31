"""Gere o gráfico a partir da transcrição auditável dos preços da calculadora."""
from pathlib import Path
import json
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
costs = json.loads((ROOT / "docs" / "aws" / "precos_verificados.json").read_text(encoding="utf-8"))
fig, axes = plt.subplots(1, 2, figsize=(10, 4.7), layout="constrained")
for axis, volume, title in zip(axes, ["magnetic", "gp3"], ["50 GB magnético · enunciado", "50 GB SSD gp3 · alternativa"]):
    for index, region in enumerate(costs["regions"]):
        axis.bar(index, region["compute_monthly"], color="#386CB0", label="EC2 Linux" if index == 0 else "_nolegend_")
        axis.bar(index, region[volume + "_monthly"], bottom=region["compute_monthly"], color="#38A890",
                 label="EBS 50 GB" if index == 0 else "_nolegend_")
        axis.text(index, region[volume + "_total"] + .35, f"US$ {region[volume + '_total']:.2f}".replace(".", ","), ha="center", weight="bold")
    axis.set_xticks([0, 1], ["N. Virgínia", "São Paulo"])
    axis.set_ylim(0, 21)
    axis.set_title(title, fontsize=12, weight="bold")
    axis.set_ylabel("Subtotal mensal (US$)")
    axis.spines[["top", "right"]].set_visible(False)
    axis.yaxis.grid(True, alpha=.2)
    axis.set_axisbelow(True)
    axis.legend(loc="upper left", frameon=False, fontsize=9)
fig.suptitle("AWS · t4g.micro · On-Demand 100% · 730 h/mês", fontsize=14, weight="bold")
fig.supxlabel("Cotação em 31/08/2026 · EC2 + capacidade EBS · sem impostos e adicionais", fontsize=9)
fig.savefig(ROOT / "docs" / "aws" / "comparacao_custos.png", dpi=170, bbox_inches="tight")
plt.close(fig)
print("Gráfico AWS gerado a partir dos preços registrados.")
