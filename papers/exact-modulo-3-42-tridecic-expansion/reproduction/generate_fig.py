import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.labelsize": 9,
    "axes.titlesize": 9.5,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 7.4,
    "figure.dpi": 300,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.7), gridspec_kw={"width_ratios": [1.05, 1.35]})

# Panel (a): Dodecic-only mismatch counts by residue class k mod 3 across 3^40, 3^41, 3^42
labels = [r"$3^{40}$ (mod 3)", r"$3^{41}$ (mod 9)", r"$3^{42}$ (mod 27)"]
r0 = np.array([22, 31, 31])
r1 = np.array([0, 14, 25])
r2 = np.array([13, 21, 29])
x = np.arange(len(labels))
w = 0.25

b0 = ax1.bar(x - w, r0, width=w, color="#1f5a8a", label=r"$k \equiv 0\ (\mathrm{mod}\ 3)$")
b1 = ax1.bar(x, r1, width=w, color="#b03a2e", label=r"$k \equiv 1\ (\mathrm{mod}\ 3)$")
b2 = ax1.bar(x + w, r2, width=w, color="#2e8b57", label=r"$k \equiv 2\ (\mathrm{mod}\ 3)$")

for bars in (b0, b1, b2):
    for bar in bars:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.6, f"{int(h)}", ha="center", va="bottom", fontsize=6.8)

ax1.set_xticks(x)
ax1.set_xticklabels(labels)
ax1.set_ylabel(r"Mismatches ($k < 120$)")
ax1.set_ylim(0, 47)
ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax1.legend(loc="upper left", ncol=2, fontsize=6.4, frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.set_title(r"(a) Pure-tridecic mismatch refill")

# Panel (b): Q_27^13 coefficients mod 27 across [26..53]
ks = np.arange(26, 54)
vals = np.array([10, 17, 5, 2, 4, 19, 26, 25, 13, 20, 1, 4, 16, 5, 8, 13, 8, 20, 8, 7, 1, 7, 23, 26, 4, 26, 20, 15])
colors = ["#b03a2e" if v % 3 == 0 else "#1f5a8a" for v in vals]
ax2.bar(ks, vals, width=0.68, color=colors, edgecolor="none", alpha=0.9)
ax2.axhline(9, color="#7f8c8d", linestyle=":", linewidth=0.7)
ax2.axhline(18, color="#7f8c8d", linestyle=":", linewidth=0.7)
ax2.annotate(r"$15\sigma^{53}$ ($3 \mid 15$)", xy=(53, 15), xytext=(45.5, 23.0),
             arrowprops=dict(arrowstyle="->", color="#b03a2e", lw=0.9),
             fontsize=7.2, color="#b03a2e", ha="center")
ax2.set_xlabel(r"Exponent $k$ in $Q_{27}(\sigma)^{13}\ (\mathrm{mod}\ 27)$")
ax2.set_ylabel(r"Residue $(\mathrm{mod}\ 27)$")
ax2.set_xlim(25.2, 54.0)
ax2.set_ylim(0, 29.5)
ax2.set_xticks([26, 30, 34, 38, 42, 46, 50, 53])
ax2.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.5)
ax2.set_title(r"(b) $Q_{27}^{13}$ support (28 terms, unique $3 \mid c$ at $k=53$)")

plt.tight_layout(w_pad=1.4)
from pathlib import Path
out_pdf = Path(__file__).resolve().parent / "paper" / "fig_tridecic_3p42.pdf"
plt.savefig(out_pdf, bbox_inches="tight")
print("Saved fig_tridecic_3p42.pdf")
