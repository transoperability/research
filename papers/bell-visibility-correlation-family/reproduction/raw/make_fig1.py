"""Generate a clean two-panel vector figure for the CHSH visibility paper."""

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.9), dpi=300)
fig.subplots_adjust(wspace=0.32, bottom=0.19, top=0.86, left=0.09, right=0.97)

# Panel (a): Phase-damped Bell state vs isotropic (Werner) visibility rule
v = np.linspace(0.0, 1.0, 400)
m_pd = 1.0 + v**2
m_iso = 2.0 * v**2

ax1.axhline(1.0, color="#444444", linestyle="--", linewidth=0.9, label=r"CHSH bound $M = 1$")
ax1.plot(v, m_pd, color="#1f4e79", linewidth=1.8, label=r"Phase-damped: $1+v^2$")
ax1.plot(v, m_iso, color="#b04a2b", linewidth=1.8, linestyle="-.", label=r"Isotropic: $2v^2$")

ax1.scatter([0.5, 0.5], [1.25, 0.5], color=["#1f4e79", "#b04a2b"], s=28, zorder=5)
ax1.plot([0.5, 0.5], [0.5, 1.25], color="#666666", linestyle=":", linewidth=0.9)
ax1.annotate(r"$M = 5/4 > 1$", xy=(0.5, 1.25), xytext=(0.14, 1.48),
             fontsize=7.8, color="#1f4e79",
             arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.7))
ax1.annotate(r"$M = 1/2 < 1$", xy=(0.5, 0.5), xytext=(0.56, 0.30),
             fontsize=7.8, color="#b04a2b",
             arrowprops=dict(arrowstyle="->", color="#b04a2b", lw=0.7))

ax1.set_xlim(0.0, 1.0)
ax1.set_ylim(0.0, 2.15)
ax1.set_xlabel(r"Visibility parameter ($v$ or $V$)")
ax1.set_ylabel(r"Horodecki parameter $M(\rho) = S_{\max}^2 / 4$")
ax1.set_title("(a) Phase damping vs. isotropic rule")
ax1.grid(True, linestyle=":", linewidth=0.5, color="#cccccc")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#dddddd")

# Panel (b): Correlation-family threshold t*(q)
q = np.linspace(0.001, 1.0, 400)
t_star = (q - 1.0 + np.sqrt(3.0 - q)) / (1.0 + q)

ax2.fill_between(q, t_star, 1.0, color="#d9e8f5", alpha=0.85, label=r"Violation ($M(t) > 1$)")
ax2.fill_between(q, 0.0, t_star, color="#f5e3dc", alpha=0.70, label=r"No violation ($M(t) \leq 1$)")
ax2.plot(q, t_star, color="#1f4e79", linewidth=1.8, label=r"$t^*(q) = \frac{q-1+\sqrt{3-q}}{1+q}$")
ax2.axhline(0.5, color="#444444", linestyle="--", linewidth=0.9, label=r"$t = 1/2$ (no violation)")

ax2.scatter([1.0], [1.0 / np.sqrt(2.0)], color="#1f4e79", s=26, zorder=5)
ax2.annotate(r"$1/\sqrt{2}$", xy=(1.0, 1.0 / np.sqrt(2.0)), xytext=(0.76, 0.60),
             fontsize=7.8, color="#1f4e79",
             arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.7))

ax2.set_xlim(0.0, 1.0)
ax2.set_ylim(0.35, 1.02)
ax2.set_xlabel(r"Concurrence squared $q = 4p(1-p)$")
ax2.set_ylabel(r"Mixture parameter $t$")
ax2.set_title("(b) Exact violation threshold $t^*(q)$")
ax2.grid(True, linestyle=":", linewidth=0.5, color="#cccccc")
ax2.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#dddddd")

out_path = "work_harv2330/src/fig1_bell_visibility.pdf"
fig.savefig(out_path)
print("Saved", out_path)
