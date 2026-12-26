#!/usr/bin/env python3
"""Generate publication-quality figure for MOD8862938119652501095929-TETRADECIC (3^46)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.65), dpi=300, gridspec_kw={"width_ratios": [1.55, 1.0]})
fig.patch.set_facecolor("white")

# Left panel: Q_81^{14} valuation map across contiguous support [28, 59]
terms81 = [
    (28, 46), (29, 46), (30, 50), (31, 79), (32, 21), (33, 79), (34, 39),
    (35, 58), (36, 13), (37, 18), (38, 1), (39, 16), (40, 65), (41, 42),
    (42, 56), (43, 18), (44, 80), (45, 2), (46, 34), (47, 39), (48, 34),
    (49, 44), (50, 45), (51, 20), (52, 54), (53, 35), (54, 20), (55, 5),
    (56, 55), (57, 24), (58, 36), (59, 27),
]

xs = [k for k, _ in terms81]
vs = [v for _, v in terms81]
colors = []
for _, v in terms81:
    if v % 27 == 0:
        colors.append("#9B2226")
    elif v % 9 == 0:
        colors.append("#CA6702")
    elif v % 3 == 0:
        colors.append("#0A9396")
    else:
        colors.append("#1D3557")

ax1.bar(xs, vs, color=colors, width=0.72, edgecolor="white", linewidth=0.45)
ax1.set_title(r"$Q_{81}(\sigma)^{14}$ coefficients ($\mathrm{mod}\ 81$, 32/32 contiguous)", fontsize=10, fontweight="bold", pad=8)
ax1.set_xlabel("Shift $s$", fontsize=9)
ax1.set_ylabel("Residue mod 81", fontsize=9)
ax1.set_xlim(27.2, 59.8)
ax1.set_ylim(0, 90)
ax1.set_xticks([28, 32, 36, 40, 44, 48, 52, 56, 59])
ax1.grid(axis="y", linestyle="--", alpha=0.35, color="#888888")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.annotate("52 filled\n(54)", xy=(52, 54), xytext=(49.6, 73),
             fontsize=7.3, fontweight="bold", color="#9B2226",
             arrowprops=dict(arrowstyle="->", color="#9B2226", lw=0.9), ha="center")
ax1.annotate("59 new\n(27)", xy=(59, 27), xytext=(57.1, 63),
             fontsize=7.3, fontweight="bold", color="#9B2226",
             arrowprops=dict(arrowstyle="->", color="#9B2226", lw=0.9), ha="center")

legend_patches = [
    mpatches.Patch(color="#1D3557", label=r"$v_3=0$ (21)"),
    mpatches.Patch(color="#0A9396", label=r"$v_3=1$ (5)"),
    mpatches.Patch(color="#CA6702", label=r"$v_3=2$ (4)"),
    mpatches.Patch(color="#9B2226", label=r"$v_3=3$ (2)"),
]
ax1.legend(handles=legend_patches, fontsize=7.2, frameon=True, facecolor="#F8F9FA", edgecolor="#DDDDDD", loc="upper left", ncol=2)

# Right panel: Tridecic-only mismatches stratified by v_3(term_14[k]) and k mod 3
cats = [r"$v_3=39$" + "\n(47)", r"$v_3=40$" + "\n(29)", r"$v_3=41$" + "\n(11)", r"$v_3=42$" + "\n(3)"]
r0 = [21, 9, 0, 0]
r1 = [13, 10, 5, 2]
r2 = [13, 10, 6, 1]
xc = range(len(cats))
w = 0.25

ax2.bar([i - w for i in xc], r0, width=w, color="#264653", label=r"$k \equiv 0\ (\mathrm{mod}\ 3)$ (30)")
ax2.bar(xc, r1, width=w, color="#2A9D8F", label=r"$k \equiv 1\ (\mathrm{mod}\ 3)$ (30)")
ax2.bar([i + w for i in xc], r2, width=w, color="#E76F51", label=r"$k \equiv 2\ (\mathrm{mod}\ 3)$ (30)")

ax2.set_title("Tridecic-only mismatches (90/120)", fontsize=10, fontweight="bold", pad=8)
ax2.set_ylabel("Count in $0 \leq k < 120$", fontsize=9)
ax2.set_xticks(list(xc))
ax2.set_xticklabels(cats, fontsize=8.3)
ax2.set_ylim(0, 25)
ax2.grid(axis="y", linestyle="--", alpha=0.35, color="#888888")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.legend(fontsize=7.0, frameon=True, facecolor="#F8F9FA", edgecolor="#DDDDDD", loc="upper right")

plt.tight_layout(w_pad=2.0)
plt.savefig("self_w2_e01_mod8862938119652501095929_tetradecic_pkg/paper/fig_tetradecic_mod81.png", dpi=300, bbox_inches="tight")
print("Saved fig_tetradecic_mod81.png")
