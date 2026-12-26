import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Witness D1: mu = 1/2, d = 1/4, v = 1/10 -> L = 1/2, R = 1/2, a* = b* = 3/10
mu = 0.5
d = 0.25
v = 0.10
L = mu
R = 1.0 - mu
a = 2.0 * v / d - R   # 0.3
b = 2.0 * v / d - L   # 0.3

# Upper dual: phi_R(y) = c1*y + c2*|y| + c3*y^2
c1u = 0.5 * (R**2 + 2*a*R - a**2)
c2u = 0.5 * (R + a)**2
c3u = -2.0 * a

# Lower dual: psi_L(y) = c1*y - c2*|y| + c3*y^2
c1l = 0.5 * (L**2 + 2*b*L - b**2)
c2l = -0.5 * (L + b)**2
c3l = 2.0 * b

y = np.linspace(-L, R, 600)
g = y**3
phi_u = c1u * y + c2u * np.abs(y) + c3u * y**2
psi_l = c1l * y + c2l * np.abs(y) + c3l * y**2

fig, ax = plt.subplots(figsize=(6.4, 2.15), dpi=150)
ax.fill_between(y, psi_l, phi_u, color="#d9e6f2", alpha=0.55, label=r"Global certificate band $[\psi_L(y), \phi_R(y)]$")
ax.plot(y, g, color="#111111", lw=1.7, label=r"Target cubic $y^3$")
ax.plot(y, phi_u, color="#1f4e79", lw=1.6, ls="--", label=r"Upper dual $\phi_R(y)$ (kink at $y=0$)")
ax.plot(y, psi_l, color="#a83232", lw=1.6, ls="-.", label=r"Lower dual $\psi_L(y)$ (kink at $y=0$)")

# Contact points
u_pts = np.array([-a, 0.0, R])
l_pts = np.array([-L, 0.0, b])
ax.scatter(u_pts, u_pts**3, color="#1f4e79", s=34, zorder=5)
ax.scatter(l_pts, l_pts**3, color="#a83232", s=34, zorder=5, marker="s")

ax.axvline(0.0, color="#666666", lw=0.7, ls=":")
ax.annotate(r"tangency $-a^*=-\frac{3}{10}$", xy=(-a, (-a)**3), xytext=(-0.33, -0.112),
            fontsize=7.2, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.8))
ax.annotate(r"tangency $b^*=\frac{3}{10}$", xy=(b, b**3), xytext=(0.10, -0.105),
            fontsize=7.2, color="#a83232",
            arrowprops=dict(arrowstyle="->", color="#a83232", lw=0.8))

ax.set_title(r"Exact dual kink-contact multipliers at witness D1 ($\mu=1/2$, $d=1/4$, $v=1/10$)", fontsize=8.8, pad=6)
ax.set_xlabel(r"Centered coordinate $y = x - \mu \in [-1/2, 1/2]$", fontsize=8.0)
ax.set_ylabel(r"Value", fontsize=8.0)
ax.tick_params(labelsize=7.5)
ax.set_xlim(-0.52, 0.52)
ax.set_ylim(-0.14, 0.14)
ax.grid(True, alpha=0.25, lw=0.5)
ax.legend(fontsize=6.9, loc="upper left", frameon=True, facecolor="white", framealpha=0.92)

fig.tight_layout(pad=0.6)
fig.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h50_rc1/kink_dual_certificate.pdf")
print("SAVED kink_dual_certificate.pdf")
