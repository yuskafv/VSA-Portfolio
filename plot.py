import csv
from pathlib import Path
import matplotlib.pyplot as plt

folder = Path(__file__).parent / "results"
with (folder / "times.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

fig, axes = plt.subplots(1, 3, figsize=(12, 4.6), sharey=True)
orders = [("random", "Təsadüfi"), ("ascending", "Artan"), ("descending", "Azalan")]
for ax, (order, title) in zip(axes, orders):
    for method, color, marker in [("insertion_sort", "#b74720", "o"),
                                   ("merge_sort", "#076c66", "s"),
                                   ("quick_sort", "#4b50a5", "^")]:
        subset = [r for r in rows if r["order"] == order and r["method"] == method]
        ax.plot([r["n"] for r in subset], [float(r["mean_ms"]) for r in subset],
                marker=marker, color=color, label=method.replace("_", " ").title())
    ax.set_yscale("log")
    ax.set_title(title, weight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlabel("Məhsul sayı")
axes[0].set_ylabel("Orta vaxt (ms, loqarifmik miqyas)")
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False)
fig.tight_layout(rect=[0, .09, 1, 1])
fig.savefig(folder / "times.png", dpi=150)
