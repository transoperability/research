import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

terms = [
    (40, 19), (41, 4), (42, 26), (43, 5), (44, 22), (45, 12), (46, 6), (47, 21),
    (49, 1), (50, 22), (51, 26), (52, 8), (53, 7), (54, 9), (55, 15), (56, 9),
    (57, 15), (58, 20), (59, 5), (60, 22), (61, 25), (62, 11), (63, 15), (64, 9),
    (65, 3), (66, 3), (67, 20), (68, 2), (69, 10), (70, 16), (71, 8), (72, 21),
    (73, 24), (74, 6), (75, 3), (76, 13), (77, 1), (78, 8), (79, 2), (80, 10),
    (81, 15), (82, 9),
]
term_dict = dict(terms)
ks = list(range(40, 83))
vals = [term_dict.get(k, 0) for k in ks]

colors = []
for k, v in zip(ks, vals):
    if v == 0:
        colors.append("#d62728")
    elif v % 9 == 0:
        colors.append("#2ca02c")
    elif v % 3 == 0:
        colors.append("#ff7f0e")
    else:
        colors.append("#1f77b4")

fig, ax = plt.subplots(figsize=(6.8, 2.7))
bars = ax.bar(ks, vals, color=colors, width=0.72, edgecolor="white", linewidth=0.4)
ax.scatter([48], [0.8], marker="x", s=55, color="#d62728", linewidths=1.8, zorder=5)
ax.annotate("48 (zero)", xy=(48, 0.8), xytext=(48, 12.0),
            ha="center", fontsize=7.5, color="#d62728",
            arrowprops=dict(arrowstyle="->", color="#d62728", lw=0.8))

ax.set_xlim(39.1, 82.9)
ax.set_ylim(0, 29.5)
ax.set_xticks(range(40, 84, 4))
ax.set_yticks([0, 9, 18, 27])
ax.set_xlabel(r"Degree $k$ in $Q_{27}(\sigma)^{20} \;\mathrm{mod}\; 27$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 27$", fontsize=9)
ax.set_title(r"Nonzero support of $Q_{27}(\sigma)^{20} \;\mathrm{mod}\; 27$ on $40 \leq k \leq 82$ ($42$ terms, $1$ interior zero)", fontsize=9.5, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$v_3 = 0$ (25 units)"),
    mpatches.Patch(color="#ff7f0e", label=r"$v_3 = 1$ (13 mults of 3)"),
    mpatches.Patch(color="#2ca02c", label=r"$v_3 = 2$ (4 mults of 9)"),
    mpatches.Patch(color="#d62728", label=r"Zero ($k=48$)"),
]
ax.legend(handles=handles, loc="upper right", fontsize=7.2, frameon=True, framealpha=0.9, ncol=2)

fig.tight_layout()
fig.savefig("fig1_icosic_3p64.pdf", bbox_inches="tight")
print("Saved fig1_icosic_3p64.pdf")
