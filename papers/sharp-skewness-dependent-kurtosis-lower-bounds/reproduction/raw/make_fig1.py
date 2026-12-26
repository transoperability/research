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

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.19)

# Panel (a): Our bound v/d^2 + (3/4) S^2 vs Pearson 1 + S^2 at v/d^2 = 9/4 (S^2 in [0, 5])
ratio = 9.0 / 4.0  # v/d^2 = 2.25 -> boundary S^2 = 4*(ratio - 1) = 5.0
s2 = np.linspace(0.0, 5.0, 300)
our = ratio + 0.75 * s2
pearson = 1.0 + s2

ax1.fill_between(s2, pearson, our, color="#d6e8f5", alpha=0.85,
                 label=r"Improvement over Pearson ($\frac{v}{d^2}-1-\frac{1}{4}S^2$)")
ax1.plot(s2, our, color="#1f4e79", lw=1.45, label=r"New bound: $\frac{v}{d^2}+\frac{3}{4}S^2$")
ax1.plot(s2, pearson, color="#9e1b32", lw=1.35, ls="--", label=r"Pearson: $1+S^2$")
ax1.scatter([1.0, 5.0], [3.0, 6.0], color="#0d47a1", s=24, zorder=5, edgecolor="white", linewidth=0.5)
ax1.annotate(r"$(1,3)$ vs. $2$", (1.0, 3.0), xytext=(0.25, 3.65), fontsize=6.5, color="#0d47a1",
             arrowprops=dict(arrowstyle="->", color="#0d47a1", lw=0.6))
ax1.annotate(r"2-pt merge $(5,6)$", (5.0, 6.0), xytext=(2.8, 6.05), fontsize=6.5, color="#0d47a1",
             arrowprops=dict(arrowstyle="->", color="#0d47a1", lw=0.6))

ax1.set_xlim(0.0, 5.15)
ax1.set_ylim(0.8, 6.7)
ax1.set_xlabel(r"Squared skewness $S^2 = \gamma^2/v^3$")
ax1.set_ylabel(r"Kurtosis lower bound")
ax1.set_title(r"(a) Exact improvement over Pearson ($v/d^2=9/4$)")
ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

# Panel (b): Global quartic slack t^4 - Phi_4(t) at (a, x) = (1/2, 1)
a, x = 0.5, 1.0
s = (3.0 * a + x) / 2.0
st = (a + 3.0 * x) / 2.0
u = np.linspace(0.0, 1.35, 300)
sp = u * (u - x)**2 * (u + s)
sn = u * (u - a)**2 * (u + st)

ax2.plot(-u, sn, color="#1f4e79", lw=1.4, label=r"$t^4-\Phi_4(t)$ (exact on $\mathbb{R}$)")
ax2.plot(u, sp, color="#1f4e79", lw=1.4)
ax2.axhline(0.0, color="#555555", lw=0.5)
ax2.scatter([-a, 0.0, x], [0.0, 0.0, 0.0], color="#9e1b32", s=24, zorder=5, edgecolor="white", linewidth=0.5)
ax2.text(-a, 0.055, r"$-a$", ha="center", fontsize=6.8, color="#9e1b32")
ax2.text(0.0, 0.055, r"$0$", ha="center", fontsize=6.8, color="#9e1b32")
ax2.text(x, 0.055, r"$x$", ha="center", fontsize=6.8, color="#9e1b32")

ax2.set_xlim(-1.35, 1.35)
ax2.set_ylim(-0.04, 0.95)
ax2.set_xlabel(r"Support coordinate $t \in \mathbb{R}$")
ax2.set_ylabel(r"Dual slack $t^4 - \Phi_4(t)$")
ax2.set_title(r"(b) Global slack at $(a,x)=(\frac{1}{2},1)$")
ax2.legend(loc="upper center", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

out_path = Path(__file__).resolve().parent.parent / "fig1_kurt_lower.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
