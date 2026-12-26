from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

terms = [
    (44, 1), (45, 8), (46, 5), (47, 8), (48, 7), (49, 4), (50, 2), (51, 4),
    (52, 1), (53, 1), (54, 2), (55, 8), (56, 2), (57, 4), (58, 1), (59, 2),
    (60, 4), (61, 1), (62, 8), (63, 4), (64, 7), (65, 1), (66, 2), (67, 5),
    (68, 7), (69, 5), (70, 8), (71, 2), (72, 4), (73, 7), (74, 7), (75, 5),
    (76, 8), (77, 1), (78, 2), (79, 5), (80, 1), (81, 5), (82, 2), (83, 8),
    (84, 7), (85, 4), (86, 5), (87, 1), (88, 7), (89, 3),
]
ks = [k for k, _ in terms]
vals = [v for _, v in terms]
colors = ["#1f77b4" if v % 3 != 0 else "#ff7f0e" for v in vals]

fig, ax = plt.subplots(figsize=(6.8, 2.6))
ax.bar(ks, vals, color=colors, width=0.74, edgecolor="white", linewidth=0.35)

ax.set_xlim(43.1, 89.9)
ax.set_ylim(0, 10.6)
ax.set_xticks(range(44, 90, 3))
ax.set_yticks([0, 3, 6, 9])
ax.set_xlabel(r"Degree $k$ in $Q_9(\sigma)^{22} \;\mathrm{mod}\; 9$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 9$", fontsize=9)
ax.set_title(r"Near-unit support of $Q_9(\sigma)^{22} \;\mathrm{mod}\; 9$ on $44 \leq k \leq 89$ ($45$ units, sole multiple of $3$ at $k=89$)", fontsize=8.8, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$v_3 = 0$ (45 terms, split $(15,15,15)$)"),
    mpatches.Patch(color="#ff7f0e", label=r"$v_3 = 1$ (sole term $3\sigma^{89}$, split $(0,0,1)$)"),
]
ax.legend(handles=handles, loc="upper right", fontsize=7.1, frameon=True, framealpha=0.92, ncol=2)

fig.tight_layout()
HERE = Path(__file__).resolve().parent
out_path = HERE / "fig1_docosic_3p69.pdf"
fig.savefig(out_path, bbox_inches="tight")
print(f"Saved {out_path.name}")
