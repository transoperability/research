#!/usr/bin/env python3
"""Generate Figure 1 for MOD4710128697246244834921603689-OCTADECIC (3^58)."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.6), dpi=300)

# Panel (a): Valuation gate for c_m mod 3^55
ms = list(range(15, 21))
v3s = [44, 47, 50, 52, 55, 58]
colors = ["#2b5c8f" if m <= 17 else ("#c0392b" if m == 18 else "#95a5a6") for m in ms]
bars = ax1.bar(ms, v3s, color=colors, width=0.62, edgecolor="#1f2d3d", linewidth=0.5)
ax1.axhline(55, color="#c0392b", linestyle="--", linewidth=0.9, label=r"threshold $h-3 = 55$")
ax1.set_xticks(ms)
ax1.set_ylim(40, 62)
ax1.set_xlabel(r"Expansion order $m$")
ax1.set_ylabel(r"$v_3(c_m)$")
ax1.set_title(r"(a) Closing gate for $c_m \;\mathrm{mod}\; 3^{55}$", fontsize=9)
for b, v in zip(bars, v3s):
    ax1.text(b.get_x() + b.get_width()/2, v + 0.45, str(v), ha="center", va="bottom", fontsize=7.5)
ax1.legend(loc="upper left", fontsize=7, frameon=False)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_27(sigma)^18 mod 27 stratified support (31 terms: 5 + 6 + 20)
terms27 = [
    (36, 1), (37, 9), (39, 3), (40, 9), (41, 9), (42, 18), (43, 18), (44, 9),
    (45, 1), (46, 9), (47, 18), (48, 6), (50, 9), (51, 21), (52, 9), (54, 23),
    (56, 9), (57, 6), (58, 9), (60, 6), (61, 9), (62, 9), (63, 26), (64, 9),
    (65, 9), (66, 18), (67, 18), (68, 9), (69, 24), (71, 18), (72, 1),
]
t0 = [(k, v) for k, v in terms27 if v % 3 != 0]
t1 = [(k, v) for k, v in terms27 if v % 3 == 0 and v % 9 != 0]
t2 = [(k, v) for k, v in terms27 if v % 9 == 0]

for pts, col, mk, sz, lbl in [
    (t2, "#7f8c8d", "^", 18, r"$v_3=2$ (20 terms)"),
    (t1, "#2b5c8f", "s", 22, r"$v_3=1$ (6 terms)"),
    (t0, "#c0392b", "o", 26, r"$v_3=0$ (5 terms)"),
]:
    ks, vs = zip(*pts)
    ax2.vlines(ks, 0, vs, color=col, linewidth=0.9 if col == "#7f8c8d" else 1.2, alpha=0.85)
    ax2.scatter(ks, vs, color=col, s=sz, marker=mk, zorder=4, label=lbl)

ax2.set_xticks(range(36, 75, 6))
ax2.set_yticks([0, 9, 18, 27])
ax2.set_ylim(0, 32.5)
ax2.set_xlabel(r"Shift index $k$")
ax2.set_ylabel(r"Residue $\;\mathrm{mod}\; 27$")
ax2.set_title(r"(b) $Q_{27}(\sigma)^{18} \;\mathrm{mod}\; 27$ ($31$ terms)", fontsize=9)
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.01), ncol=3, fontsize=5.8, frameon=False, handletextpad=0.3, columnspacing=0.7)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

out_path = Path(__file__).resolve().parent / "fig1_octadecic_3p58.pdf"
plt.tight_layout(w_pad=1.8)
plt.savefig(out_path, bbox_inches="tight")
print(f"Saved {out_path.name}")
