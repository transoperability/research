import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.titlesize": 8.6,
    "axes.labelsize": 8.0,
    "legend.fontsize": 6.8,
    "xtick.labelsize": 7.2,
    "ytick.labelsize": 7.2,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 2.45))

# Fixed mu = 2/5, R = 3/5, d = 1/5
R = 3.0 / 5.0
d = 1.0 / 5.0
B = d * (d ** 2 + 4 * R * d - R ** 2)
C = R ** 2 * d ** 3
v_edge = d * (d ** 2 + 4 * R * d - R ** 2 + (R + d) * np.sqrt(R ** 2 + 6 * R * d + d ** 2)) / (8 * R)
v_kc = (R ** 2 * d) / (2 * R - d)
D_edge = R * (R ** 3 + 4 * R ** 2 * d - 4 * (2 * R - d) * v_edge)

v_vals = np.linspace(v_edge + 1e-4, v_kc - 1e-4, 400)
D_vals = R * (R ** 3 + 4 * R ** 2 * d - 4 * (2 * R - d) * v_vals)
pe_vals = -4 * R * v_vals ** 2 + B * v_vals + C

true_kc = np.sqrt(D_vals) - R ** 2
true_edge = np.sqrt(D_edge) - np.sqrt(D_vals)
g_kc = 4 * (R ** 2 * d - (2 * R - d) * v_vals) / (3 * R)
g_edge = (2 * R - d) * (-pe_vals) / (R * (8 * R * v_vals - B))

# Panel A: True gaps vs zero-radical lower bounds
ax1.plot(v_vals, true_kc, color="#1565C0", linewidth=1.35, label="True sqrt(D_ir) - R^2")
ax1.plot(v_vals, g_kc, color="#1565C0", linewidth=1.2, linestyle="--", label="Rational bound g_kc")
ax1.plot(v_vals, true_edge, color="#2E7D32", linewidth=1.35, label="True s_edge - sqrt(D_ir)")
ax1.plot(v_vals, g_edge, color="#2E7D32", linewidth=1.2, linestyle="--", label="Rational bound g_edge")
ax1.set_xlim(v_edge, v_kc)
ax1.set_ylim(0.0, 0.115)
ax1.set_xlabel("Variance v")
ax1.set_ylabel("Radical gap")
ax1.set_title("(a) True vs. zero-radical gaps (mu=2/5, d=1/5)")
ax1.legend(loc="upper center", frameon=True, framealpha=0.92, edgecolor="#cccccc", ncol=1)
ax1.grid(True, alpha=0.22)

# Panel B: Certified minimal integer precision k_cert(v)
g_min = np.minimum(g_kc, g_edge)
k_cert = np.ceil(-np.log10(g_min) + 1e-12)
ax2.step(v_vals, k_cert, where="post", color="#C62828", linewidth=1.6, label="Certified k_cert(v)")
# Mark WIR_IRR (v=0.05), NEAR_EDGE_2 (0.0428), NEAR_KC_1 (0.0514)
pts = [
    (0.0428, "NEAR_EDGE_2", (0.0455, 3.75)),
    (0.0500, "WIR_IRR", (0.0485, 2.75)),
]
for vx, lbl, xy in pts:
    pe_p = -4 * R * vx ** 2 + B * vx + C
    gkc_p = 4 * (R ** 2 * d - (2 * R - d) * vx) / (3 * R)
    ged_p = (2 * R - d) * (-pe_p) / (R * (8 * R * vx - B))
    kp = int(np.ceil(-np.log10(min(gkc_p, ged_p)) + 1e-12))
    ax2.scatter([vx], [kp], color="#1565C0", s=28, zorder=5)
    ax2.annotate(
        lbl, xy=(vx, kp), xytext=xy, fontsize=6.2, color="#1565C0",
        arrowprops=dict(arrowstyle="->", color="#1565C0", lw=0.6, shrinkA=1, shrinkB=3),
    )

ax2.set_xlim(v_edge, v_kc)
ax2.set_ylim(1.5, 5.5)
ax2.set_yticks([2, 3, 4, 5])
ax2.set_xlabel("Variance v")
ax2.set_ylabel("Minimal integer precision k")
ax2.set_title("(b) Zero-radical precision certificate k_cert(v)")
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, alpha=0.22)

plt.tight_layout(pad=0.9, w_pad=1.6)
plt.savefig("artifacts/file_generation/ttl=63d/h57_rc1/precision_bound.pdf", format="pdf", bbox_inches="tight")
print("Saved precision_bound.pdf")
