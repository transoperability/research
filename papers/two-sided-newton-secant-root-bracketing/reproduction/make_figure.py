import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.2,
    "axes.labelsize": 8.5,
    "axes.titlesize": 8.8,
    "legend.fontsize": 6.8,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "axes.linewidth": 0.7,
    "text.usetex": False,
})

R = 0.6
d = 0.2
B = d * (d * d + 4 * R * d - R * R)
C = R * R * d * d * d

def P(v):
    return -4 * R * v * v + B * v + C

def Pp(v):
    return -8 * R * v + B

def D_ir(v):
    return R * (R**3 + 4 * R**2 * d - 4 * (2 * R - d) * v)

def S_lin(v):
    return (D_ir(v) + R**4) / (2 * R**2)

v0 = d * d
v2pt = R * R * d / (2 * R - d)
p0 = P(v0)
p2pt = P(v2pt)
vs = v0 + p0 * (v2pt - v0) / (p0 - p2pt)
ps = P(vs)
pps = Pp(vs)
vn = vs - ps / pps
pn = P(vn)
vrf = vs + ps * (vn - vs) / (ps - pn)
ve = (B + np.sqrt(B * B + 16 * R * C)) / (8 * R)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
fig.subplots_adjust(left=0.085, right=0.975, top=0.86, bottom=0.19, wspace=0.29)

# Panel (a): Zoomed concavity-reversal & Newton-Secant bracket around v_edge
vv = np.linspace(0.04120, 0.04210, 400)
pv_scaled = P(vv) * 1e4
ax1.axhline(0.0, color="#666666", lw=0.7, ls="--")
ax1.plot(vv, pv_scaled, color="#1f4e79", lw=1.6, label=r"$P_{\mathrm{edge}}(v)$ (concave)")

# Newton tangent at v_sec
vt = np.linspace(vs - 0.00008, vn + 0.00009, 100)
pt = (ps + pps * (vt - vs)) * 1e4
ax1.plot(vt, pt, color="#c0392b", lw=1.1, ls="-.", label=r"Tangent at $v_{\mathrm{sec}}$")

# Chord between (v_sec, P(v_sec)) and (v_newt, P(v_newt))
ax1.plot([vs, vn], [ps * 1e4, pn * 1e4], color="#27ae60", lw=1.2, ls=":", label=r"Chord $(v_{\mathrm{sec}}, v_{\mathrm{newt}})$")

# Mark roots
ax1.scatter([vs, vrf, ve, vn], [ps * 1e4, P(vrf) * 1e4, 0.0, pn * 1e4],
            color=["#7f8c8d", "#27ae60", "#111111", "#c0392b"], s=22, zorder=5)

ax1.annotate(r"$v_{\mathrm{sec}}$", xy=(vs, ps * 1e4), xytext=(0.04123, 0.42),
             fontsize=6.9, color="#555555",
             arrowprops=dict(arrowstyle="->", lw=0.6, color="#7f8c8d"))
ax1.annotate(r"$v_{\mathrm{rf}}\!<\!v_{\mathrm{edge}}\!<\!v_{\mathrm{newt}}$",
             xy=(ve, 0.0), xytext=(0.04145, -0.58),
             fontsize=6.7, color="#111111",
             arrowprops=dict(arrowstyle="->", lw=0.6, color="#333333"))

ax1.set_xlim(0.04120, 0.04210)
ax1.set_ylim(-0.78, 1.25)
ax1.set_xlabel(r"Variance $v$ (for $\mu=2/5,\, d=1/5$)")
ax1.set_ylabel(r"$10^4\, P_{\mathrm{edge}}(R,d,v)$")
ax1.set_title(r"(a) Newton--Secant Bracket on $P_{\mathrm{edge}}$")
ax1.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, alpha=0.22, lw=0.5)

# Panel (b): Efficiency g_edge / (s_edge - sqrt(D_ir)) across (v_edge, v_2pt^R)
v_grid = np.linspace(ve + 0.0005, v2pt - 0.0008, 400)
U = min(1.0 + 2.0 * (d / R), 4.0 / 3.0)
Pe_g = P(v_grid)
Sl_v = S_lin(v_grid)
Sl_s = S_lin(vs)
Sl_rf = S_lin(vrf)
slope_tan = 8 * R * v_grid - B
slope_chord = 4 * R * (v_grid + vn) - B
slope_ub = np.minimum(slope_tan, slope_chord)

g57 = (2 * R - d) * (-Pe_g) / (R * slope_tan)
g58 = 2 * (2 * R - d) * (-Pe_g) / (U * R * slope_tan)
g59 = 4 * R * (2 * R - d) * (-Pe_g) / ((Sl_s + Sl_v) * slope_tan)
g60 = 4 * R * (2 * R - d) * (-Pe_g) / ((Sl_rf + Sl_v) * slope_ub)
gex = np.sqrt(D_ir(ve)) - np.sqrt(D_ir(v_grid))

ax2.plot(v_grid, g60 / gex, color="#1f4e79", lw=1.7, label=r"Newton--Secant $g_{\mathrm{edge}}^{\mathrm{ns}}$")
ax2.plot(v_grid, g59 / gex, color="#27ae60", lw=1.25, ls="--", label=r"Tangent--Secant $g_{\mathrm{edge}}^{\mathrm{lin}}$")
ax2.plot(v_grid, g58 / gex, color="#d35400", lw=1.1, ls="-.", label=r"Adaptive $U(u)R^2$")
ax2.plot(v_grid, g57 / gex, color="#7f8c8d", lw=1.0, ls=":", label=r"Uniform $2R^2$")
ax2.axhline(1.0, color="#333333", lw=0.6, ls="--")

# Mark WIR_EDGE_DROP_60
v_drop = 229.0 / 5000.0
Pe_d = P(v_drop)
Sl_d = S_lin(v_drop)
g60_d = 4 * R * (2 * R - d) * (-Pe_d) / ((Sl_rf + Sl_d) * (4 * R * (v_drop + vn) - B))
gex_d = np.sqrt(D_ir(ve)) - np.sqrt(D_ir(v_drop))
ax2.scatter([v_drop], [g60_d / gex_d], color="#c0392b", s=24, zorder=5)
ax2.annotate(r"$k:3\!\to\!2$", xy=(v_drop, g60_d / gex_d), xytext=(0.0535, 0.725),
             fontsize=6.7, color="#c0392b",
             arrowprops=dict(arrowstyle="->", lw=0.6, color="#c0392b"))

ax2.set_xlim(ve, v2pt)
ax2.set_ylim(0.45, 1.04)
ax2.set_xlabel(r"Variance $v \in (v_{\mathrm{edge}},\, v_{\mathrm{2pt}}^R)$")
ax2.set_ylabel(r"Ratio $g_{\mathrm{edge}} / (s_{\mathrm{edge}} - \sqrt{D_{\mathrm{ir}}})$")
ax2.set_title(r"(b) Edge-Gap Efficiency ($\mu=2/5,\, d=1/5$)")
ax2.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, alpha=0.22, lw=0.5)

fig.savefig("newton_secant.pdf", format="pdf")
print(f"Saved newton_secant.pdf (v_sec={vs:.7f}, v_rf={vrf:.7f}, v_edge={ve:.7f}, v_newt={vn:.7f})")
