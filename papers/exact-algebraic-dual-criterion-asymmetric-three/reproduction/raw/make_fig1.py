from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.8,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.65), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.87, bottom=0.19)

# Panel (a): Open nonsingular Hermite region (D > 0) vs closed primal universality (D >= 0)
a_vals = np.linspace(0.0, 1.0, 400)
x_low = a_vals
x_high = np.minimum(1.0, a_vals + 2.0 * a_vals**2)

ax1.fill_between(a_vals, x_low, x_high, color="#d6e8f5", alpha=0.9,
                 label=r"Open Hermite cert. ($D>0$)")
a_fail = np.linspace(0.0, 0.5, 200)
ax1.fill_between(a_fail, a_fail + 2.0 * a_fail**2, 1.0, color="#f6d6d6", alpha=0.75,
                 label=r"4-atom improves ($D<0$)")
ax1.plot(a_vals, x_low, color="#1f4e79", lw=1.2, ls="--",
         label=r"$x=a$ ($\gamma=\gamma_{\mathrm{crit}}$)")
ax1.plot(a_fail, a_fail + 2.0 * a_fail**2, color="#9e1b32", lw=1.55,
         label=r"$D=0$: singleton fiber (closed $D\geq 0$)")

ax1.scatter([1/3], [1/2], color="#0d47a1", s=28, zorder=5, edgecolor="white", linewidth=0.5)
ax1.annotate(r"$(1/3,1/2)$", (1/3, 1/2), xytext=(0.03, 0.40), fontsize=6.8, color="#0d47a1",
             arrowprops=dict(arrowstyle="->", color="#0d47a1", lw=0.6))
ax1.scatter([0.4], [0.6], color="#1565c0", s=26, zorder=5, edgecolor="white", linewidth=0.5)
ax1.annotate(r"$(2/5,3/5)$", (0.4, 0.6), xytext=(0.49, 0.69), fontsize=6.8, color="#1565c0",
             arrowprops=dict(arrowstyle="->", color="#1565c0", lw=0.6))
ax1.scatter([0.3], [0.49], color="#9e1b32", marker="x", s=34, linewidths=1.3, zorder=5)
ax1.annotate(r"$(0.3,0.49)$", (0.3, 0.49), xytext=(0.03, 0.64), fontsize=6.8, color="#9e1b32",
             arrowprops=dict(arrowstyle="->", color="#9e1b32", lw=0.6))

ax1.set_xlim(0.0, 1.0)
ax1.set_ylim(0.0, 1.0)
ax1.set_xlabel(r"Normalized lower node $a/M$")
ax1.set_ylabel(r"Normalized interior node $x/M$")
ax1.set_title(r"(a) Exact primal boundary ($D\geq 0$) vs. $D>0$")
ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

# Panel (b): Exact dual gap H_s(t) at (M,a,x,s)=(1, 2/5, 3/5, 3/4)
M, a, x = 1.0, 0.4, 0.6
D = 2*a**2 - M*(x - a)
t_neg = np.linspace(-1.0, 0.0, 200)
t_pos = np.linspace(0.0, 1.0, 200)
u_neg = -t_neg
phi_neg = ((u_neg - a)**2 * (2*x**2 + (x - a)*u_neg)) / ((M - x)**2 * D)
phi_pos = ((t_pos - x)**2 * (2*a**2 - (x - a)*t_pos)) / ((M - x)**2 * D)

s = 0.75
g_neg = np.maximum(0.0, u_neg - s)**2
g_pos = np.maximum(0.0, t_pos - s)**2
H_neg = (M - s)**2 * phi_neg - g_neg
H_pos = (M - s)**2 * phi_pos - g_pos

ax2.plot(t_neg, H_neg, color="#1f4e79", lw=1.35, label=r"$H_s(t)=\Psi_s(t)-(|t|-s)_+^2$")
ax2.plot(t_pos, H_pos, color="#1f4e79", lw=1.35)
ax2.plot(t_neg, g_neg, color="#9e1b32", lw=0.95, ls="--", label=r"$(|t|-s)_+^2$ ($s=3/4$)")
ax2.plot(t_pos, g_pos, color="#9e1b32", lw=0.95, ls="--")
ax2.axhline(0.0, color="#555555", lw=0.5)
ax2.scatter([-a, x, M], [0.0, 0.0, 0.0], color="#1f4e79", s=24, zorder=5, edgecolor="white", linewidth=0.5)
ax2.text(-a, 0.075, r"$-a$", ha="center", fontsize=6.8, color="#1f4e79")
ax2.text(x, 0.075, r"$x$", ha="center", fontsize=6.8, color="#1f4e79")
ax2.text(M - 0.05, 0.075, r"$M$", ha="center", fontsize=6.8, color="#1f4e79")

ax2.set_xlim(-1.02, 1.04)
ax2.set_ylim(-0.04, 1.15)
ax2.set_xlabel(r"Support coordinate $t \in [-M, M]$")
ax2.set_ylabel(r"Dual gap / hinge value")
ax2.set_title(r"(b) Exact dual gap at $(M,a,x,s)=(1,\frac{2}{5},\frac{3}{5},\frac{3}{4})$")
ax2.legend(loc="upper center", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

out_path = Path(__file__).resolve().parent.parent / "fig1_univ_region.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
