#!/usr/bin/env python3
"""Generate Figure 1 for MOD14130386091738734504764811067-NONADECIC (3^59)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)

# Panel (a): Valuation gate for c_m mod 3^56
ms = list(range(16, 22))
v3s = [47, 50, 52, 55, 58, 61]
colors = ["#2b5c8f" if m <= 18 else ("#c0392b" if m == 19 else "#95a5a6") for m in ms]
bars = ax1.bar(ms, v3s, color=colors, width=0.62, edgecolor="#1f2d3d", linewidth=0.5)
ax1.axhline(56, color="#c0392b", linestyle="--", linewidth=0.9, label=r"threshold $h-3 = 56$")
ax1.set_xticks(ms)
ax1.set_ylim(43, 64)
ax1.set_xlabel(r"Expansion order $m$")
ax1.set_ylabel(r"$v_3(c_m)$")
ax1.set_title(r"(a) Nonadecic gate for $c_m \;\mathrm{mod}\; 3^{56}$", fontsize=9)
for b, v in zip(bars, v3s):
    ax1.text(b.get_x() + b.get_width()/2, v + 0.45, str(v), ha="center", va="bottom", fontsize=7.5)
ax1.legend(loc="upper left", fontsize=7, frameon=False)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_3(sigma)^19 mod 3 Frobenius block factorization (15 terms = 5 x 3)
terms = [
    (38, 1), (39, 2), (40, 2),
    (47, 1), (48, 2), (49, 2),
    (56, 2), (57, 1), (58, 1),
    (65, 2), (66, 1), (67, 1),
    (74, 1), (75, 2), (76, 2),
]
t1 = [(k, v) for k, v in terms if v == 1]
t2 = [(k, v) for k, v in terms if v == 2]

for b0 in (36, 45, 54, 63, 72):
    ax2.axvspan(b0 + 1.55, b0 + 4.45, color="#ecf0f1", alpha=0.85, zorder=0)

k1, v1 = zip(*t1)
k2, v2 = zip(*t2)
ax2.vlines(k1, 0, v1, color="#2b5c8f", linewidth=1.2, zorder=3)
ax2.scatter(k1, v1, color="#2b5c8f", s=24, marker="o", zorder=4, label=r"residue $1$ (7 terms)")
ax2.vlines(k2, 0, v2, color="#c0392b", linewidth=1.2, zorder=3)
ax2.scatter(k2, v2, color="#c0392b", s=24, marker="s", zorder=4, label=r"residue $2$ (8 terms)")

ax2.set_xticks([39, 48, 57, 66, 75])
ax2.set_yticks([0, 1, 2])
ax2.set_ylim(0, 2.75)
ax2.set_xlabel(r"Shift index $k$ (five blocks $9j + \{2,3,4\}$)")
ax2.set_ylabel(r"Residue $\;\mathrm{mod}\; 3$")
ax2.set_title(r"(b) $Q_3(\sigma)^{19} \;\mathrm{mod}\; 3$ ($15 = 5 \times 3$ terms)", fontsize=9)
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.01), ncol=2, fontsize=6.4, frameon=False)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

plt.tight_layout(w_pad=1.8)
plt.savefig("fig1_nonadecic_3p59.pdf", bbox_inches="tight")
print("Saved fig1_nonadecic_3p59.pdf")
