"""Generate clean vector plot of the Farkas multiplier eta_R(y) at mu=4/5, d=6/25."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

mu = 0.80
L = mu        # 0.80
R = 1.0 - mu  # 0.20
d = 0.24      # 6/25 in (R, 2LR) = (0.20, 0.32)
a_star = R * d / (2.0 * R - d)  # 0.30
r0 = a_star**2 / R              # 0.45

y_neg = np.linspace(-L, 0.0, 300)
y_pos = np.linspace(0.0, R, 200)
eta_neg = (y_neg + a_star)**2
eta_pos = (R - y_pos) * (r0 - y_pos)

# Also show non-physical negative control d = 1/5 < R = 3/5 on [0, R] for inset feel
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.55), dpi=300)

ax1.plot(y_neg, eta_neg, color="#1D4ED8", lw=1.7, label=r"$(y + a^*)^2$ on $[-L, 0]$")
ax1.plot(y_pos, eta_pos, color="#047857", lw=1.7, label=r"$(R - y)(r_0 - y)$ on $[0, R]$")
ax1.axhline(0.0, color="#374151", lw=0.7, ls="--")
ax1.axvline(0.0, color="#9CA3AF", lw=0.6, ls=":")
ax1.scatter([-a_star, R], [0.0, 0.0], color="#DC2626", s=32, zorder=5)
ax1.annotate(r"$-a^* = -3/10$", xy=(-a_star, 0.0), xytext=(-0.48, 0.095),
             fontsize=6.8, color="#991B1B", arrowprops=dict(arrowstyle="->", color="#DC2626", lw=0.8))
ax1.annotate(r"$R = 1/5$", xy=(R, 0.0), xytext=(-0.18, 0.032),
             fontsize=6.8, color="#991B1B", arrowprops=dict(arrowstyle="->", color="#DC2626", lw=0.8))
ax1.set_xlim(-L - 0.03, R + 0.03)
ax1.set_ylim(-0.015, 0.27)
ax1.set_xlabel(r"Centered coordinate $y = X - \mu$", fontsize=7.8)
ax1.set_ylabel(r"Farkas multiplier $\eta_R(y)$", fontsize=7.8)
ax1.set_title(r"$\eta_R(y) \geq 0$ at $\mu=4/5,\; d=6/25 > R$", fontsize=8.3, pad=5)
ax1.legend(loc="upper center", fontsize=6.4, frameon=True, framealpha=0.92)
ax1.grid(True, alpha=0.22, lw=0.5)
ax1.tick_params(labelsize=7.0)

# Right panel: sharp variance floor v_min(mu, d) vs CS floor d^2 at mu = 4/5
d_low = np.linspace(0.01, R, 150)
d_high = np.linspace(R, 2.0 * L * R, 150)
d_all = np.linspace(0.01, 2.0 * L * R, 300)
v_cs = d_all**2
v_kc_high = (R**2 * d_high) / (2.0 * R - d_high)
v_max = d_all / 2.0

ax2.fill_between(d_high, d_high**2, v_kc_high,
                 color="#EF4444", alpha=0.22, label=r"Infeasible ($\mathbb{E}[\eta_R] < 0$)")
ax2.fill_between(d_low, d_low**2, d_low / 2.0, color="#2563EB", alpha=0.14, label=r"Feasible ($d \leq R$)")
ax2.fill_between(d_high, v_kc_high, d_high / 2.0, color="#059669", alpha=0.20, label=r"Feasible ($d > R$, KC only)")
ax2.plot(d_all, v_cs, color="#111827", lw=1.2, ls="--", label=r"CS floor $v = d^2$")
ax2.plot(d_high, v_kc_high, color="#B91C1C", lw=1.6, label=r"$v_{\min} = v_{2\mathrm{pt}}^R$")
ax2.plot(d_all, v_max, color="#6B7280", lw=0.9, ls=":")
ax2.axvline(R, color="#6B7280", lw=0.7, ls="-.")
ax2.scatter([0.24], [0.06], color="#991B1B", s=24, zorder=6)
ax2.set_xlim(0.01, 2.0 * L * R)
ax2.set_ylim(0.0, 0.168)
ax2.set_xlabel(r"Mean absolute deviation $d$", fontsize=7.8)
ax2.set_ylabel(r"Variance $v$", fontsize=7.8)
ax2.set_title(r"Sharp variance floor at $\mu = 4/5$ ($R = 1/5$)", fontsize=8.3, pad=5)
ax2.legend(loc="upper left", fontsize=5.9, frameon=True, framealpha=0.92)
ax2.grid(True, alpha=0.22, lw=0.5)
ax2.tick_params(labelsize=7.0)

plt.tight_layout()
plt.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h55_rc1/high_d_farkas.pdf", bbox_inches="tight")
print("FIGURE_SAVED")
