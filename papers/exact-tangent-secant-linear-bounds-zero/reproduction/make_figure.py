import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.titlesize": 8.5,
    "axes.labelsize": 8.0,
    "legend.fontsize": 6.8,
    "xtick.labelsize": 7.2,
    "ytick.labelsize": 7.2,
    "text.usetex": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.05, 2.55), dpi=300)
fig.subplots_adjust(left=0.075, right=0.985, top=0.84, bottom=0.20, wspace=0.27)

# Panel (a): Normalized discriminant upper bounds vs u = d/R on (0, 2/3)
u = np.linspace(0.001, 2.0 / 3.0, 400)
q_u = 1.0 + 4.0 * u - 8.0 * u**2 + 4.0 * u**3
sqrt_q = np.sqrt(q_u)
U_u = np.minimum(1.0 + 2.0 * u, 4.0 / 3.0)
S_d2 = 0.5 * (q_u + 1.0)  # S_lin(R, d, d^2) / R^2

ax1.axhline(2.0, color="#8c96a0", ls="--", lw=1.0, label="Uniform $2R^2$ (baseline)")
ax1.plot(u, U_u, color="#2b6cb0", lw=1.4, label=r"$U(u)R^2 = \min(1+2u,4/3)R^2$")
ax1.plot(u, S_d2, color="#d97706", lw=1.6, label=r"$S_{\mathrm{lin}}(R,d,d^2)/R^2$ (peak $35/27$)")
ax1.plot(u, sqrt_q, color="#0f766e", lw=1.6, label=r"$\sqrt{q(u)} = \sqrt{D_{\mathrm{ir}}(d^2)}/R^2$")
ax1.fill_between(u, sqrt_q, S_d2, color="#d97706", alpha=0.14)
ax1.plot([1.0 / 3.0], [35.0 / 27.0], "o", color="#d97706", ms=4.0, zorder=5)
ax1.annotate(r"peak $(1/3,\,35/27)$", xy=(1.0 / 3.0, 35.0 / 27.0),
             xytext=(0.04, 1.44), fontsize=6.4, color="#92400e",
             arrowprops=dict(arrowstyle="->", lw=0.7, color="#92400e"))

ax1.set_xlim(0.0, 2.0 / 3.0)
ax1.set_ylim(0.95, 2.08)
ax1.set_xlabel(r"Ratio $u = d/R$")
ax1.set_ylabel(r"Normalized bound $/ R^2$")
ax1.set_title(r"(a) Upper envelopes on $\sqrt{D_{\mathrm{ir}}}/R^2$")
ax1.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#d1d5db",
           bbox_to_anchor=(0.99, 0.90))
ax1.grid(alpha=0.22, lw=0.5)

# Panel (b): Slice R=3/5, d=1/5 (u=1/3) showing exact S_lin(v) and v_sec < v_edge
R = 0.6
d = 0.2
v0 = d**2          # 0.040
v1 = R**2 * d / (2 * R - d)  # 0.072
B = d * (d**2 + 4 * R * d - R**2)
C = R**2 * d**3
v_edge = (B + np.sqrt(B**2 + 16 * R * C)) / (8 * R)
p0 = d**5
p1 = -4 * R * v1**2 + B * v1 + C
v_sec = v0 + p0 * (v1 - v0) / (p0 - p1)

vv = np.linspace(v0, v1, 300)
D_vv = R * (R**3 + 4 * R**2 * d - 4 * (2 * R - d) * vv)
sqrt_D = np.sqrt(np.maximum(D_vv, 0.0)) / R**2
Sl_vv = 0.5 * (D_vv + R**4) / R**4

ax2.axhline(4.0 / 3.0, color="#2b6cb0", ls="--", lw=1.1, label=r"$U(1/3) = 4/3$")
ax2.plot(vv, Sl_vv, color="#d97706", lw=1.6, label=r"$S_{\mathrm{lin}}(v)/R^2$ (tangent at $v_{2\mathrm{pt}}^R$)")
ax2.plot(vv, sqrt_D, color="#0f766e", lw=1.6, label=r"$\sqrt{D_{\mathrm{ir}}(v)}/R^2$")
ax2.axvline(v_sec, color="#7c3aed", ls=":", lw=1.2, label=rf"$v_{{\mathrm{{sec}}}} \approx {v_sec:.4f}$")
ax2.axvline(v_edge, color="#dc2626", ls="-.", lw=1.1, label=rf"$v_{{\mathrm{{edge}}}} \approx {v_edge:.4f}$")
ax2.plot([0.0460, 0.0685], [
    0.5 * (R * (R**3 + 4 * R**2 * d - 4 * (2 * R - d) * 0.0460) + R**4) / R**4,
    0.5 * (R * (R**3 + 4 * R**2 * d - 4 * (2 * R - d) * 0.0685) + R**4) / R**4,
], "s", color="#111827", ms=3.5, zorder=6)
ax2.annotate("EDGE_DROP\n$k:3\\to 2$", xy=(0.0460, 1.240), xytext=(0.0472, 1.278),
             fontsize=5.9, color="#111827",
             arrowprops=dict(arrowstyle="->", lw=0.65, color="#111827"))
ax2.annotate("KC_DROP\n$k:3\\to 2$", xy=(0.0685, 1.032), xytext=(0.0588, 1.006),
             fontsize=5.9, color="#111827",
             arrowprops=dict(arrowstyle="->", lw=0.65, color="#111827"))

ax2.set_xlim(v0, v1)
ax2.set_ylim(0.985, 1.365)
ax2.set_xlabel(r"Variance $v$ (at $R=3/5,\,d=1/5$)")
ax2.set_ylabel(r"Normalized bound $/ R^2$")
ax2.set_title(r"(b) Tangent line $S_{\mathrm{lin}}(v)$ & secant $v_{\mathrm{sec}} < v_{\mathrm{edge}}$")
ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#d1d5db")
ax2.grid(alpha=0.22, lw=0.5)

fig.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h59_rc1/tangent_secant.pdf")
plt.close(fig)
print(f"Saved tangent_secant.pdf (v_sec={v_sec:.6f}, v_edge={v_edge:.6f}, v_2pt={v1:.6f})")
