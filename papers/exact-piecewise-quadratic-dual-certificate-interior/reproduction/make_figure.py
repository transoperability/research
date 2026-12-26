import numpy as np
import matplotlib.pyplot as plt

# Witness T1: mu = 2/5, L = 2/5, R = 3/5, a = 1/5, b = 3/10 (t = 3/2)
L, R = 0.4, 0.6
a, b = 0.2, 0.3
r_plus = 2 * a * a / (b - a)   # 0.8 >= R = 0.6
r_minus = 2 * b * b / (b - a)  # 1.8

y = np.linspace(-L, R, 500)
y3 = y ** 3
S = np.where(y >= 0, (y - b) ** 2 * (r_plus - y), (y + a) ** 2 * (r_minus - y))
phi = y3 + S

fig, ax = plt.subplots(figsize=(5.4, 2.5))
ax.fill_between(y, y3, phi, color="#dce8f7", alpha=0.85, label=r"Nonnegative slack $S_{\mathrm{2pt}}(y) = \phi_{\mathrm{2pt}}(y) - y^3 \geq 0$")
ax.plot(y, y3, color="#1f4e79", linewidth=1.6, label=r"Target cubic $y^3$")
ax.plot(y, phi, color="#c0392b", linewidth=1.4, linestyle="--", label=r"Dual $\phi_{\mathrm{2pt}}(y)$ ($r_+ = 4/5 > R = 3/5$)")

pts_y = np.array([-a, b])
pts_v = pts_y ** 3
ax.scatter(pts_y, pts_v, color="#1f4e79", zorder=5, s=26)
ax.scatter([R], [R ** 3 + (R - b) ** 2 * (r_plus - R)], color="#c0392b", zorder=5, s=26, marker="s")

ax.annotate(r"$-a = -\frac{1}{5}$", xy=(-a, -a**3), xytext=(-0.36, -0.055),
            fontsize=7.2, arrowprops=dict(arrowstyle="->", lw=0.7, color="#333333"))
ax.annotate(r"$b = \frac{3}{10}$", xy=(b, b**3), xytext=(0.14, 0.085),
            fontsize=7.2, arrowprops=dict(arrowstyle="->", lw=0.7, color="#333333"))
ax.annotate(r"$S(R) = \frac{9}{500} > 0$", xy=(R, R**3 + (R-b)**2*(r_plus-R)), xytext=(0.35, 0.225),
            fontsize=7.0, color="#922b21", arrowprops=dict(arrowstyle="->", lw=0.7, color="#922b21"))

ax.axvline(0, color="#888888", lw=0.6, ls=":")
ax.set_xlabel(r"Centered coordinate $y = X - \mu \in [-2/5,\, 3/5]$", fontsize=7.8)
ax.set_ylabel("Value", fontsize=7.8)
ax.set_title(r"Exact two-atom dual certificate T1 ($\mu = 2/5,\; a = 1/5,\; b = 3/10,\; r_+ = 4/5$)", fontsize=8.0, pad=5)
ax.tick_params(labelsize=7.0)
ax.set_ylim(-0.09, 0.28)
ax.legend(loc="upper left", fontsize=6.4, frameon=True, framealpha=0.92)
ax.grid(alpha=0.22, lw=0.5)
fig.tight_layout(pad=0.6)
fig.savefig("interior_2pt_dual.pdf")
print("SAVED interior_2pt_dual.pdf")
