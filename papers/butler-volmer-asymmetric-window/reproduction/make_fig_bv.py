#!/usr/bin/env python3
"""Generate publication-quality vector figure for Butler-Volmer conductance fold and asymmetric window."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "legend.fontsize": 7.5,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8), dpi=300)

# Panel A: Dimensionless bridge G(c;L) = B(2c; 1/L)/(2L)
xi = np.linspace(-6.0, 6.0, 800)
c = np.cosh(xi / 2.0)

curves = [
    (1.0 / 12.0, r"$L = 1/12$ ($\kappa=12$, bimodal)", "#7570b3", "-."),
    (0.25, r"$L = 1/4$ ($\kappa=4$, quartic flat-top)", "#d95f02", "-"),
    (0.5, r"$L = 1/2$ ($\kappa=2$, unimodal)", "#1b7837", "--"),
]

for L, label, color, ls in curves:
    G = (c + 2.0 * L) / (1.0 + 2.0 * L * c) ** 2
    g = L * G
    ax1.plot(xi, g, label=label, color=color, linestyle=ls, linewidth=1.7)

ax1.axhline(0.125, color="#555555", linestyle=":", linewidth=1.0, label=r"Irreversible limit $1/8$")
ax1.set_xlabel(r"Dimensionless Overpotential $\xi = f\eta = 2\ln u$")
ax1.set_ylabel(r"Normalized Conductance $g(\xi;L) = L G = \frac{1}{2}B(2c; 1/L)$")
ax1.set_title(r"(a) Symmetric Bridge $B(2c; 1/L) = 2L\,G(c; L)$")
ax1.set_xlim(-6.0, 6.0)
ax1.set_ylim(0.0, 0.28)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

# Panel B: Asymmetric (1/3, 2/3) window: La*(alpha), Lc*(alpha), and J1*(alpha)
a = np.linspace(0.25, 0.75, 500)
La = (3.0 * a - 1.0) * (1.0 - a)
Lc = a * (2.0 - 3.0 * a)
a_win = np.linspace(1.0 / 3.0, 2.0 / 3.0, 300)
J1 = 1.0 / (6.0 * a_win * (1.0 - a_win))

ax2.axvspan(1.0 / 3.0, 2.0 / 3.0, color="#e6f5c9", alpha=0.5, label=r"Positive window $\alpha \in (1/3, 2/3)$")
ax2.plot(a, La, color="#2166ac", linewidth=1.8, label=r"$L_a^*(\alpha) = (3\alpha - 1)(1 - \alpha)$")
ax2.plot(a, Lc, color="#d95f02", linewidth=1.8, label=r"$L_c^*(\alpha) = \alpha(2 - 3\alpha)$")
ax2.plot(a_win, J1, color="#1b7837", linestyle="--", linewidth=1.7, label=r"$J_1^*(\alpha) = \frac{1}{6\alpha(1-\alpha)}$")
ax2.axhline(0.0, color="#333333", linewidth=0.8)
ax2.axvline(1.0 / 3.0, color="#555555", linestyle=":", linewidth=1.0)
ax2.axvline(2.0 / 3.0, color="#555555", linestyle=":", linewidth=1.0)
ax2.scatter([0.5], [0.25], color="#000000", zorder=5, s=28)
ax2.annotate(
    r"Symmetric quartic" + "\n" + r"$(\frac{1}{2}, \frac{1}{4}, \frac{1}{4})$",
    xy=(0.5, 0.25),
    xytext=(0.53, 0.42),
    arrowprops=dict(arrowstyle="->", color="#333333", lw=0.9),
    fontsize=7.5,
    bbox=dict(boxstyle="round,pad=0.25", fc="#ffffff", ec="#333333", lw=0.7),
)
ax2.set_xlabel(r"Transfer Coefficient $\alpha$")
ax2.set_ylabel(r"Resistance Ratios $L_a^*, L_c^*$ & Conductance $J_1^*$")
ax2.set_title(r"(b) Asymmetric Double-Cancellation Window $J''(0)=J'''(0)=0$")
ax2.set_xlim(0.25, 0.75)
ax2.set_ylim(-0.12, 0.85)
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper center", frameon=True, framealpha=0.92, ncol=2)

plt.tight_layout()
plt.savefig("fig_butler_volmer_window.pdf", bbox_inches="tight")
print("Generated fig_butler_volmer_window.pdf")
