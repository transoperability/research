"""Generate Figure 1 (2-panel vector PDF) for symmetric skewness phase diagram
and exact dual gap functions. Kept under raw/ to isolate matplotlib/numpy."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "fig1_phase_dual.pdf"

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.linewidth": 0.7,
    "axes.labelsize": 8.0,
    "axes.titlesize": 8.4,
    "xtick.labelsize": 7.2,
    "ytick.labelsize": 7.2,
    "legend.fontsize": 6.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.19)

# Panel A: Phase diagram for M=3, d=144/143 over v in (d^2, M*d)
M = 3.0
d = 144.0 / 143.0
v_grid = np.linspace(d**2 + 1e-4, M * d - 1e-4, 400)
gamma_0 = (2.0 * v_grid / d) * np.sqrt(v_grid * (v_grid - d**2))
c_sym = (M * d - v_grid) / (M - d)
q1 = (d - c_sym) / (M - c_sym)
q2 = (M - d) / (M - c_sym)
g_crit = np.minimum(M * (M**2 - c_sym**2) * q1, c_sym * (M**2 - c_sym**2) * q2)

ax1.fill_between(v_grid, 0, np.minimum(gamma_0, g_crit), color="#d9e7f5", alpha=0.85, label=r"Two-sided universal ($\gamma \leq \min(\gamma_0,\gamma_{\mathrm{crit}})$)")
ax1.fill_between(v_grid, np.minimum(gamma_0, g_crit), g_crit, where=(g_crit > gamma_0), color="#fde8cc", alpha=0.9, label=r"One-sided window ($\gamma_0 < \gamma \leq \gamma_{\mathrm{crit}}$)")
ax1.plot(v_grid, gamma_0, color="#1f4e79", lw=1.4, label=r"$\gamma_0(d,v)$ (MIN threshold)")
ax1.plot(v_grid, g_crit, color="#b85d00", lw=1.4, ls="--", label=r"$\gamma_{\mathrm{crit}}(M,d,v)$ (MAX threshold)")

# Witness point (v=3/2, gamma=11/4)
ax1.scatter([1.5], [2.75], color="#b00020", s=26, zorder=5, edgecolor="white", linewidth=0.6)
ax1.annotate(r"$(v,\gamma)=(\frac{3}{2},\frac{11}{4})$", xy=(1.5, 2.75), xytext=(1.66, 2.02),
             fontsize=6.6, color="#8a0018",
             arrowprops=dict(arrowstyle="->", color="#8a0018", lw=0.7))

ax1.set_xlim(d**2, M * d)
ax1.set_ylim(0, 6.2)
ax1.set_xlabel(r"Variance $v$")
ax1.set_ylabel(r"Skewness $|\gamma|$")
ax1.set_title(r"(a) Universality phase diagram ($M=3,\,d=\frac{144}{143}$)", pad=6)
ax1.grid(True, lw=0.35, alpha=0.45, color="#888888")
ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc")

# Panel B: Exact rational dual gaps h_+(t) and h_-(u) for psi_3 at witness tuple
t = np.linspace(0, 3.0, 400)
hp = (128.0 / 377.0) * (t - 1.5)**2 * (3.0 - t)
hm = (18.0 / 377.0) * (t - 2.0 / 3.0)**2 * (49.0 * t + 108.0)

ax2.plot(t, hp, color="#1f4e79", lw=1.4, label=r"$h_+(t)=t^3-\psi_3(t)$ ($t\geq 0$)")
ax2.plot(t, np.minimum(hm, 4.0), color="#b85d00", lw=1.35, ls="--", label=r"$h_-(u)=u^3-\psi_3(-u)$ ($u=-t\geq 0$, clipped)")
ax2.scatter([1.5, 3.0], [0.0, 0.0], color="#1f4e79", s=22, zorder=5)
ax2.scatter([2.0 / 3.0], [0.0], color="#b85d00", s=22, zorder=5, marker="D")
ax2.axhline(0, color="#333333", lw=0.6)

ax2.annotate(r"$a=\frac{2}{3}$", xy=(2/3, 0.02), xytext=(0.45, 0.72), fontsize=6.6, color="#8f4600",
             arrowprops=dict(arrowstyle="->", color="#8f4600", lw=0.65))
ax2.annotate(r"$x=\frac{3}{2}$", xy=(1.5, 0.02), xytext=(1.32, 0.72), fontsize=6.6, color="#1f4e79",
             arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.65))
ax2.annotate(r"$M=3$", xy=(3.0, 0.02), xytext=(2.58, 0.72), fontsize=6.6, color="#1f4e79",
             arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.65))

ax2.set_xlim(0, 3.08)
ax2.set_ylim(-0.12, 4.15)
ax2.set_xlabel(r"Magnitude $t$ or $u = -t$")
ax2.set_ylabel(r"Dual gap $|t|^3 - \psi_3(t)$")
ax2.set_title(r"(b) Exact dual certificate gaps for $Y_A$ (Thm. 3)", pad=6)
ax2.grid(True, lw=0.35, alpha=0.45, color="#888888")
ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc")

fig.savefig(OUT, format="pdf")
print("WROTE", OUT, Path(OUT).stat().st_size)
