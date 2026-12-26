import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Witness IB1: mu = 2/5, t = 3/2, D = 1/10 -> L = 2/5, R = 3/5
# a = R(t-1)/2 = 3/20 = 0.15, b = t*a = 9/40 = 0.225, r_m = R*t^2 = 27/20 = 1.35
L = 0.4
R = 0.6
t = 1.5
a = R * (t - 1.0) / 2.0
b = t * a
r_m = R * t**2

c0 = R * b**2
c3 = R + 2.0 * b
c1_p = -(b**2 + 2.0 * R * b)
c1_m = 2.0 * a * r_m - a**2
c1 = 0.5 * (c1_p + c1_m)
c2 = 0.5 * (c1_p - c1_m)

y = np.linspace(-L, R, 600)
g = y**3
phi = c0 + c1 * y + c2 * np.abs(y) + c3 * y**2

fig, ax = plt.subplots(figsize=(6.4, 2.2), dpi=150)
ax.fill_between(y, g, phi, color="#dce8f5", alpha=0.6, label=r"Nonnegative slack $S(y) = \phi_{\mathrm{ir}}(y) - y^3 \geq 0$")
ax.plot(y, g, color="#111111", lw=1.6, label=r"Target cubic $y^3$")
ax.plot(y, phi, color="#1f4e79", lw=1.6, ls="--", label=r"Dual multiplier $\phi_{\mathrm{ir}}(y)$ (kink at $y=0$)")

pts = np.array([-a, b, R])
ax.scatter(pts, pts**3, color="#1f4e79", s=34, zorder=5)
ax.axvline(0.0, color="#666666", lw=0.7, ls=":")

ax.annotate(r"$-a = -\frac{3}{20}$", xy=(-a, (-a)**3), xytext=(-0.36, -0.075),
            fontsize=7.2, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.8))
ax.annotate(r"$b = \frac{9}{40}$", xy=(b, b**3), xytext=(0.14, 0.095),
            fontsize=7.2, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.8))
ax.annotate(r"$R = \frac{3}{5}$", xy=(R, R**3), xytext=(0.45, 0.14),
            fontsize=7.2, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.8))

ax.set_title(r"Exact dual certificate for interior-right witness IB1 ($\mu=2/5$, $t=3/2$, $D=1/9$)", fontsize=8.6, pad=5)
ax.set_xlabel(r"Centered coordinate $y = x - \mu \in [-2/5, 3/5]$", fontsize=7.8)
ax.set_ylabel(r"Value", fontsize=7.8)
ax.tick_params(labelsize=7.3)
ax.set_xlim(-0.42, 0.63)
ax.set_ylim(-0.11, 0.24)
ax.grid(True, alpha=0.25, lw=0.5)
ax.legend(fontsize=6.8, loc="upper left", frameon=True, facecolor="white", framealpha=0.92)

fig.tight_layout(pad=0.55)
fig.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h51_rc1/interior_right_dual.pdf")
print("SAVED interior_right_dual.pdf")
