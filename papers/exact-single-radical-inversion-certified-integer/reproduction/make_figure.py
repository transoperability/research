import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.2,
    "axes.titlesize": 8.8,
    "axes.labelsize": 8.2,
    "legend.fontsize": 7.0,
    "xtick.labelsize": 7.4,
    "ytick.labelsize": 7.4,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 2.55))

# Panel A: INT_RIGHT quadratic Q(t) at WIR_1 (mu=2/5, R=3/5, d=39/200, v=153/3200)
R = 3.0 / 5.0
d = 39.0 / 200.0
v = 153.0 / 3200.0
t_vals = np.linspace(0.25, 1.85, 400)
Q_vals = R * (2.0 * R - d) * t_vals ** 2 - 2.0 * R * (R + d) * t_vals + (4.0 * v - R * d)
t_vert = (R + d) / (2.0 * R - d)
t_plus = 1.5
t_minus = (R * (R + d) - np.sqrt(R * (R ** 3 + 4.0 * R ** 2 * d - 4.0 * (2.0 * R - d) * v))) / (R * (2.0 * R - d))

ax1.axhline(0.0, color="#666666", linewidth=0.7, linestyle=":")
ax1.axvline(1.0, color="#888888", linewidth=0.8, linestyle="--", label="Admissible floor t = 1")
ax1.axvline(t_vert, color="#2E7D32", linewidth=0.9, linestyle="-.", label="Vertex t_vert")
ax1.plot(t_vals, Q_vals, color="#1565C0", linewidth=1.6, label="Q(t) at WIR_1")
ax1.scatter([t_minus], [0.0], color="#C62828", s=28, zorder=5, label="t- (rejected, < 1)")
ax1.scatter([t_plus], [0.0], color="#1565C0", s=34, zorder=6, label="t+ = 3/2 (unique)")

ax1.set_xlim(0.25, 1.85)
ax1.set_ylim(-0.12, 0.25)
ax1.set_xlabel("Ratio parameter t = b / a")
ax1.set_ylabel("Quadratic residual Q(t)")
ax1.set_title("(a) Unique + branch of Q(t) at WIR_1")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, alpha=0.22)

# Panel B: Discriminant D_ir(R, d, v) vs v at mu = 2/5, d = 1/5
d_b = 1.0 / 5.0
v_edge = d_b * (d_b ** 2 + 4 * R * d_b - R ** 2 + (R + d_b) * np.sqrt(R ** 2 + 6 * R * d_b + d_b ** 2)) / (8 * R)
v_kc = (R ** 2 * d_b) / (2 * R - d_b)
v_vals = np.linspace(v_edge, v_kc, 200)
D_vals = R * (R ** 3 + 4 * R ** 2 * d_b - 4 * (2 * R - d_b) * v_vals)
D_floor = R ** 4

ax2.plot(v_vals, D_vals, color="#1565C0", linewidth=1.7, label="D_ir(R, d, v)")
ax2.axhline(D_floor, color="#C62828", linewidth=0.95, linestyle="--", label="Floor R^4 = 81/625")
ax2.scatter([0.05], [R * (R ** 3 + 4 * R ** 2 * d_b - 4 * (2 * R - d_b) * 0.05)],
            color="#2E7D32", s=34, zorder=6, label="WIR_IRR_12 (v = 1/20)")

ax2.set_xlim(v_edge - 0.002, v_kc + 0.002)
ax2.set_ylim(0.11, 0.25)
ax2.set_xlabel("Variance v")
ax2.set_ylabel("Discriminant D_ir")
ax2.set_title("(b) Linear discriminant floor on INT_RIGHT")
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, alpha=0.22)

plt.tight_layout(pad=0.9, w_pad=1.6)
plt.savefig("artifacts/file_generation/ttl=63d/h56_rc1/exact_inversion.pdf", format="pdf", bbox_inches="tight")
print("Saved exact_inversion.pdf")
