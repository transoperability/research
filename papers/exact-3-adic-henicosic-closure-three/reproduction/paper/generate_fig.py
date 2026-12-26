from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Verified Q_27(sigma)^21 mod 27 terms from verification/verify_mod92709463147897837085761925410587_henicosic.py
terms = [
    (42, 1), (43, 15), (44, 18), (45, 26), (46, 18), (47, 15), (48, 23),
    (49, 18), (50, 18), (51, 7), (52, 15), (53, 18), (54, 11), (55, 9),
    (56, 15), (57, 14), (58, 9), (59, 9), (60, 14), (61, 21), (63, 1),
    (64, 9), (65, 21), (66, 22), (67, 18), (68, 9), (69, 23), (70, 12),
    (71, 18), (72, 16), (74, 12), (75, 16), (76, 18), (78, 22), (79, 15),
    (81, 26), (83, 15), (84, 17), (85, 18),
]
td = dict(terms)
ks = list(range(42, 86))
vals = [td.get(k, 0) for k in ks]

def color_for(v):
    if v == 0:
        return "#efefef"
    if v % 3 != 0:
        return "#1f77b4"
    if v % 9 != 0:
        return "#ff7f0e"
    return "#2ca02c"

colors = [color_for(v) for v in vals]

fig, ax = plt.subplots(figsize=(6.8, 2.7))
ax.bar(ks, [v if v > 0 else 0.35 for v in vals], color=colors, width=0.74, edgecolor="white", linewidth=0.35)

ax.set_xlim(41.1, 85.9)
ax.set_ylim(0, 34.5)
ax.set_xticks(range(42, 86, 3))
ax.set_yticks([0, 9, 18, 27])
ax.set_xlabel(r"Degree $k$ in $Q_{27}(\sigma)^{21} \;\mathrm{mod}\; 27$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 27$", fontsize=9)
ax.set_title(r"Three-tier bipartite support of $Q_{27}(\sigma)^{21} \;\mathrm{mod}\; 27$ on $42 \leq k \leq 85$ ($15$ units on $3\mathbb{Z}$, $24$ non-units off $3\mathbb{Z}$)", fontsize=8.8, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$v_3 = 0$ (15 terms, split $(15,0,0)$)"),
    mpatches.Patch(color="#ff7f0e", label=r"$v_3 = 1$ (10 terms, split $(0,5,5)$)"),
    mpatches.Patch(color="#2ca02c", label=r"$v_3 = 2$ (14 terms, split $(0,8,6)$)"),
    mpatches.Patch(color="#efefef", label=r"$0 \;\mathrm{mod}\; 27$"),
]
ax.legend(handles=handles, loc="upper right", fontsize=6.9, frameon=True, framealpha=0.92, ncol=2)

fig.tight_layout()
HERE = Path(__file__).resolve().parent
out_path = HERE / "fig1_henicosic_3p67.pdf"
fig.savefig(out_path, bbox_inches="tight")
print(f"Saved {out_path.name}")
