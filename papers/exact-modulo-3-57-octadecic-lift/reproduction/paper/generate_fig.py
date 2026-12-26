#!/usr/bin/env python3
"""Generate Figure 1 for MOD1570042899082081611640534563-OCTADECIC (3^57)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)

# Panel (a): 3-adic valuation v_3(c_m) vs octadecic threshold 54 (mod 3^54)
ms = list(range(15, 21))
v3s = [44, 47, 50, 52, 55, 58]
colors = ["#2b5c8f" if m <= 17 else ("#c0392b" if m == 18 else "#95a5a6") for m in ms]
bars = ax1.bar(ms, v3s, color=colors, width=0.62, edgecolor="#1f2d3d", linewidth=0.5)
ax1.axhline(54, color="#c0392b", linestyle="--", linewidth=0.9, label=r"threshold $h-3 = 54$")
ax1.set_xticks(ms)
ax1.set_ylim(40, 61)
ax1.set_xlabel(r"Expansion order $m$")
ax1.set_ylabel(r"$v_3(c_m)$")
ax1.set_title(r"(a) Valuation gate for $c_m \;\mathrm{mod}\; 3^{54}$", fontsize=9)
for b, v in zip(bars, v3s):
    ax1.text(b.get_x() + b.get_width()/2, v + 0.45, str(v), ha="center", va="bottom", fontsize=7.5)
ax1.legend(loc="upper left", fontsize=7, frameon=False)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_9(sigma)^18 mod 9 nonzero support (11 terms, all k == 0 mod 3)
terms9 = [(36, 1), (39, 3), (45, 1), (48, 6), (51, 3), (54, 5), (57, 6), (60, 6), (63, 8), (69, 6), (72, 1)]
units = [(k, v) for k, v in terms9 if v % 3 != 0]
sec = [(k, v) for k, v in terms9 if v % 3 == 0]

ku, vu = zip(*units)
ks, vs = zip(*sec)
ax2.vlines(ku, 0, vu, color="#c0392b", linewidth=1.4)
ax2.scatter(ku, vu, color="#c0392b", s=26, zorder=4, label=r"unit $\;\mathrm{mod}\; 9$ ($k \equiv 0 \;\mathrm{mod}\; 9$)")
ax2.vlines(ks, 0, vs, color="#2b5c8f", linewidth=1.2, linestyle="--")
ax2.scatter(ks, vs, color="#2b5c8f", s=22, marker="s", zorder=4, label=r"$3 \cdot \{1,2\} \;\mathrm{mod}\; 9$ (new)")
ax2.set_xticks(range(36, 75, 6))
ax2.set_yticks([0, 1, 3, 5, 6, 8])
ax2.set_ylim(0, 10.6)
ax2.set_xlabel(r"Shift index $k$ (all $k \equiv 0 (\mathrm{mod}\;3)$)")
ax2.set_ylabel(r"Residue mod $9$")
ax2.set_title(r"(b) $Q_9(\sigma)^{18} \;\mathrm{mod}\; 9$ support ($11$ terms)", fontsize=9)
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.01), ncol=2, fontsize=6.2, frameon=False)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

plt.tight_layout(w_pad=2.0)
plt.savefig("fig1_octadecic_3p57.pdf", bbox_inches="tight")
print("Saved fig1_octadecic_3p57.pdf")
