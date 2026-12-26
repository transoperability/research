"""Generate publication-quality regime phase diagram at mu = 2/5."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

mu = 0.40
R = 1.0 - mu  # 0.60
d_max = 2.0 * mu * R  # 0.48
d_crit = (2.0 / 3.0) * R  # 0.40

d_grid = np.linspace(0.01, d_max, 500)
v_cs = d_grid**2
v_max = d_grid / 2.0
v_kc = (R**2 * d_grid) / (2.0 * R - d_grid)

# Closed-form unique positive root of P_edge(R, d, v) = 0
disc = d_grid**2 * (R + d_grid)**2 * (R**2 + 6.0 * R * d_grid + d_grid**2)
v_edge = (d_grid * (d_grid**2 + 4.0 * R * d_grid - R**2) + np.sqrt(disc)) / (8.0 * R)
v_edge_clipped = np.minimum(v_edge, v_kc)

fig, ax = plt.subplots(figsize=(6.4, 3.35), dpi=300)

# Fill regimes
ax.fill_between(d_grid, v_cs, v_edge_clipped, color="#2563EB", alpha=0.22, label=r"INT\_2PT ($\phi_{2\mathrm{pt}},\; P_{\mathrm{edge}} \geq 0$)")
mask_ir = d_grid <= d_crit
ax.fill_between(d_grid[mask_ir], v_edge_clipped[mask_ir], v_kc[mask_ir], color="#F59E0B", alpha=0.28, label=r"INT\_RIGHT ($\phi_{\mathrm{ir}},\; P_{\mathrm{edge}} < 0$)")
ax.fill_between(d_grid, v_kc, v_max, color="#059669", alpha=0.20, label=r"KC\_RIGHT ($\phi_R,\; v \geq v_{2\mathrm{pt}}^R$)")

# Boundary curves
ax.plot(d_grid, v_cs, color="#111827", lw=1.4, label=r"CS floor $v = d^2$")
ax.plot(d_grid[mask_ir], v_edge[mask_ir], color="#1D4ED8", lw=1.5, ls="--", label=r"$P_{\mathrm{edge}} = 0$ ($v = v_{\mathrm{edge}}$)")
ax.plot(d_grid, v_kc, color="#047857", lw=1.5, label=r"$v = v_{2\mathrm{pt}}^R$")
ax.plot(d_grid, v_max, color="#6B7280", lw=1.0, ls=":")

# Critical join point
v_crit = (R**2 * d_crit) / (2.0 * R - d_crit)
ax.scatter([d_crit], [v_crit], color="#DC2626", s=36, zorder=6)
ax.annotate(
    r"$d = \frac{2}{3}R = 0.40$" + "\n(direct join)",
    xy=(d_crit, v_crit),
    xytext=(0.285, 0.215),
    fontsize=7.5,
    color="#991B1B",
    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=0.9),
)

# Verified witness markers
ax.scatter([0.24], [0.06], color="#1D4ED8", s=26, marker="o", zorder=7)
ax.text(0.246, 0.051, "W2PT_1", fontsize=6.5, color="#1E3A8A")
ax.scatter([0.20], [0.08], color="#047857", s=26, marker="s", zorder=7)
ax.text(0.142, 0.086, "WKC_2", fontsize=6.5, color="#065F46")

ax.set_xlim(0.01, d_max)
ax.set_ylim(0.0, 0.255)
ax.set_xlabel(r"Mean absolute deviation $d = \mathbb{E}|X - \mu|$", fontsize=8.5)
ax.set_ylabel(r"Variance $v = \mathrm{Var}(X)$", fontsize=8.5)
ax.set_title(r"Upper-envelope dual regime partition at $\mu = 2/5$ ($R = 3/5$, $d < R$)", fontsize=9.2, pad=7)
ax.legend(loc="upper left", fontsize=6.8, frameon=True, framealpha=0.92, ncol=2)
ax.grid(True, alpha=0.22, lw=0.5)
ax.tick_params(labelsize=7.5)

plt.tight_layout()
plt.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h54_rc1/regime_phase_map.pdf", bbox_inches="tight")
print("FIGURE_SAVED")
