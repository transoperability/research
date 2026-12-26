import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.65), dpi=200)
fig.subplots_adjust(wspace=0.26, left=0.07, right=0.98, top=0.88, bottom=0.16)

# Panel (a): Gap densities rho_p vs rho_{p boxplus_3 q}
s38 = math.sqrt(38.0)
x_p = [-5.0, -5.0, 2.0, 2.0, 3.0, 3.0]
y_p = [0.0, 1.0 / 14.0, 1.0 / 14.0, 0.5, 0.5, 0.0]

x_r = [-s38, -s38, s38, s38]
y_r = [0.0, 1.0 / (2.0 * s38), 1.0 / (2.0 * s38), 0.0]

ax1.fill_between(x_p, y_p, color="#3b82f6", alpha=0.20)
ax1.plot(x_p, y_p, color="#1d4ed8", lw=2.0, label=r"$\rho_p$ ($p=x^3-19x+30$)")

ax1.fill_between(x_r, y_r, color="#dc2626", alpha=0.20)
ax1.plot(x_r, y_r, color="#b91c1c", lw=2.0, ls="--", label=r"$\rho_{p\boxplus_3 q}$ ($x^3-38x$)")

ax1.scatter([-5, 2, 3], [0, 0, 0], color="#1d4ed8", s=26, zorder=5)
ax1.scatter([-s38, 0, s38], [0, 0, 0], color="#b91c1c", marker="D", s=24, zorder=5)

ax1.annotate(r"spike $\rho_p = \frac{1}{2}$" + "\n" + r"($g_2 = 1$)",
             xy=(3.0, 0.48), xytext=(3.75, 0.40),
             fontsize=8.2, color="#1d4ed8",
             arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.9))

ax1.annotate(r"largest gap shrinks:" + "\n" + r"$g_{(2)}: 7 \to \sqrt{38} \approx 6.16$",
             xy=(-1.5, 1.0 / 14.0), xytext=(-6.4, 0.23),
             fontsize=8.2, color="#991b1b",
             arrowprops=dict(arrowstyle="->", color="#991b1b", lw=0.9))

ax1.set_xlim(-7.0, 7.2)
ax1.set_ylim(-0.02, 0.58)
ax1.set_xlabel(r"$x$")
ax1.set_ylabel(r"Gap density $\rho(x)$")
ax1.set_title(r"(a) Cubic convolution collapses spike, shrinks $g_{(2)}$", fontweight="bold")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
ax1.grid(True, alpha=0.25, ls=":")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): Heat flow p_t = x^3 - (19 + 3t)x + 30
ts = np.linspace(0.0, 3.0, 301)
g1_list, g2_list, sum_list = [], [], []
for t in ts:
    roots = np.sort(np.roots([1.0, 0.0, -(19.0 + 3.0 * t), 30.0]).real)
    g1 = roots[1] - roots[0]
    g2 = roots[2] - roots[1]
    g1_list.append(g1)
    g2_list.append(g2)
    sum_list.append(g1 + g2)

g1_arr = np.array(g1_list)
g2_arr = np.array(g2_list)
sum_arr = np.array(sum_list)
idx_min = int(np.argmin(g1_arr))

ax2.plot(ts, sum_arr, color="#059669", lw=2.0, label=r"Total span $g_1(t)+g_2(t)$")
ax2.plot(ts, g1_arr, color="#b91c1c", lw=2.0, label=r"Largest gap $g_1(t)$ ($\dot{g}_1(0)=-\frac{33}{56}$)")
ax2.plot(ts, g2_arr, color="#1d4ed8", lw=2.0, ls="--", label=r"Smallest gap $g_2(t)$ ($\dot{g}_2(0)=+\frac{111}{56}$)")

ax2.scatter([0.0, ts[idx_min]], [g1_arr[0], g1_arr[idx_min]], color="#b91c1c", s=26, zorder=5)
ax2.annotate(f"local dip:\n$g_1({ts[idx_min]:.2f})\\approx {g1_arr[idx_min]:.2f} < 7$",
             xy=(ts[idx_min], g1_arr[idx_min]), xytext=(0.45, 4.85),
             fontsize=8.2, color="#991b1b",
             arrowprops=dict(arrowstyle="->", color="#991b1b", lw=0.9))

ax2.set_xlim(0.0, 3.0)
ax2.set_ylim(-0.2, 11.2)
ax2.set_xlabel(r"Heat-flow time $t$")
ax2.set_ylabel(r"Root gaps and span")
ax2.set_title(r"(b) Heat flow $p_t = p \boxplus_3 H_3^{(t)}$: weak supermajorization", fontweight="bold")
ax2.legend(loc="lower right", frameon=True, framealpha=0.94)
ax2.grid(True, alpha=0.25, ls=":")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.savefig("work_lm20/build/fig1_gap_supermajorization.pdf", bbox_inches="tight")
fig.savefig("work_lm20/build/fig1_gap_supermajorization.png", dpi=160, bbox_inches="tight")
