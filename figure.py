"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"

fig, ax = plt.subplots(figsize=(9, 3.7))
values = [results[k] for k in ("collisions", "unique_casualties", "naive_sum")]
bars = ax.barh(["Collisions", "Casualties", "Repeated sum"], values, height=.55,
               color=[blue, teal, grey])
ax.bar_label(bars, labels=[f"{v:,}" for v in values], padding=6)
ax.set_xlim(0, max(values)*1.23)
ax.invert_yaxis()
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)

fig.suptitle("How a join inflates the casualty count", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})
