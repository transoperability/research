#!/usr/bin/env python3
"""Generate publication-quality vector figure for diprotic Van Slyke buffer capacity."""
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

# Panel A: B(u; kappa) vs log10(u) = (pK1 + pK2)/2 - pH
x = np.linspace(-2.5, 2.5, 800)  # log10(u)
u = 10.0 ** x
s = u + 1.0 / u

curves = [
    (0.5, r"$\kappa = 1/2$ (concerted-like)", "#1b7837", "-"),
    (2.0, r"$\kappa = 2$ (independent sites, $B_{\max}=1/2$)", "#2166ac", "--"),
    (4.0, r"$\kappa = 4$ ($K_1/K_2 = 16$, flat-top $1/3$)", "#d95f02", "-"),
    (8.0, r"$\kappa = 8$ (bimodal, $B_{\max}=4/15$)", "#7570b3", "-."),
    (16.0, r"$\kappa = 16$ (bimodal, $B_{\max}=16/63$)", "#e7298a", ":"),
]

for kappa, label, color, ls in curves:
    B = (kappa * s + 4.0) / (s + kappa) ** 2
    ax1.plot(x, B, label=label, color=color, linestyle=ls, linewidth=1.6)

ax1.axhline(0.25, color="#555555", linestyle="--", linewidth=0.9, alpha=0.7, label=r"Monoprotic limit $1/4$")
ax1.set_xlabel(r"$\log_{10}(h/h_0) = \frac{1}{2}(\mathrm{p}K_1 + \mathrm{p}K_2) - \mathrm{pH}$")
ax1.set_ylabel(r"Intrinsic Buffer Capacity $B(s;\kappa)$")
ax1.set_title(r"(a) Unimodal-to-Bimodal Bifurcation at $\kappa = 4$")
ax1.set_xlim(-2.5, 2.5)
ax1.set_ylim(0.0, 0.88)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

# Panel B: Global peak B_max(kappa), midpoint B_mid(kappa), and B_pK(kappa)
k_uni = np.linspace(0.05, 4.0, 300)
k_bi = np.linspace(4.0, 16.0, 400)

B_mid_all = 2.0 / (np.concatenate([k_uni, k_bi]) + 2.0)
B_max_bi = k_bi ** 2 / (4.0 * (k_bi ** 2 - 4.0))
B_pk_bi = (k_bi ** 2 * (k_bi ** 2 + 5.0)) / (2.0 * k_bi ** 2 + 1.0) ** 2

ax2.plot(k_uni, 2.0 / (k_uni + 2.0), color="#1b7837", linewidth=1.9, label=r"$B_{\max}(\kappa) = B_{\mathrm{mid}}(\kappa)$ ($\kappa \leq 4$)")
ax2.plot(k_bi, B_max_bi, color="#d95f02", linewidth=1.9, label=r"$B_{\max}(\kappa) = \frac{\kappa^2}{4(\kappa^2-4)}$ ($\kappa > 4$)")
ax2.plot(k_bi, 2.0 / (k_bi + 2.0), color="#1b7837", linestyle="--", linewidth=1.3, alpha=0.85, label=r"Midpoint valley $B_{\mathrm{mid}}(\kappa)$ ($\kappa > 4$)")
ax2.plot(k_bi, B_pk_bi, color="#7570b3", linestyle=":", linewidth=1.4, label=r"$B_{\mathrm{p}K}(\kappa)$ at $\mathrm{pH}=\mathrm{p}K_{1,2}$")
ax2.axvline(4.0, color="#333333", linestyle="-.", linewidth=1.0, alpha=0.7)
ax2.scatter([4.0], [1.0 / 3.0], color="#d95f02", zorder=5, s=36)
ax2.annotate(
    r"$C^1$ transition ($\kappa=4, B=1/3$)" + "\n" + r"$\Delta B''(4)=1/24$",
    xy=(4.0, 1.0 / 3.0),
    xytext=(5.4, 0.52),
    arrowprops=dict(arrowstyle="->", color="#333333", lw=0.9),
    fontsize=7.5,
    bbox=dict(boxstyle="round,pad=0.25", fc="#fff8f0", ec="#d95f02", lw=0.7),
)
ax2.axhline(0.25, color="#555555", linestyle="--", linewidth=0.9, alpha=0.7)
ax2.set_xlabel(r"Dissociation Ratio $\kappa = \sqrt{K_1/K_2}$")
ax2.set_ylabel(r"Peak / Midpoint Buffer Capacity")
ax2.set_title(r"(b) $C^1$ Second-Order Transition & $(1/4, 1)$ Envelope")
ax2.set_xlim(0.0, 16.0)
ax2.set_ylim(0.10, 1.02)
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

plt.tight_layout()
plt.savefig("fig_diprotic_bifurcation.pdf", bbox_inches="tight")
print("Generated fig_diprotic_bifurcation.pdf")
