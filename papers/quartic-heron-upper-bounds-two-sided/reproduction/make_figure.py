import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.2,
    "axes.labelsize": 8.5,
    "axes.titlesize": 8.8,
    "legend.fontsize": 6.6,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "axes.linewidth": 0.7,
    "text.usetex": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
fig.subplots_adjust(left=0.09, right=0.975, top=0.86, bottom=0.19, wspace=0.29)

# Panel (a): Relative overestimate at v = d^2 across u in (0, 2/3)
u = np.linspace(0.01, 2.0 / 3.0 - 0.01, 400)
q = 1.0 + 4.0 * u - 8.0 * u**2 + 4.0 * u**3
sq = np.sqrt(q)
U = np.minimum(1.0 + 2.0 * u, 4.0 / 3.0)
Sl = 0.5 * (q + 1.0)
Sh = (q**2 + 6.0 * q + 1.0) / (4.0 * (q + 1.0))

ax1.plot(u, 100.0 * (2.0 / sq - 1.0), color="#7f8c8d", lw=1.0, ls=":", label=r"Uniform $2R^2$")
ax1.plot(u, 100.0 * (U / sq - 1.0), color="#d35400", lw=1.15, ls="-.", label=r"Adaptive $U(u)R^2$")
ax1.plot(u, 100.0 * (Sl / sq - 1.0), color="#27ae60", lw=1.3, ls="--", label=r"AM--GM $S_{\mathrm{lin}}$ (2.72% peak)")
ax1.plot(u, 100.0 * (Sh / sq - 1.0), color="#1f4e79", lw=1.7, label=r"Heron $S_{\mathrm{her}}$ (0.036% peak)")

ax1.set_yscale("log")
ax1.set_xlim(0.0, 2.0 / 3.0)
ax1.set_ylim(1e-4, 150.0)
ax1.set_xlabel(r"Shape ratio $u = d / R \in (0, 2/3)$")
ax1.set_ylabel(r"Relative error vs. $\sqrt{D_{\mathrm{ir}}}$ (%)")
ax1.set_title(r"(a) Upper-Bound Error at $v = d^2$ (log scale)")
ax1.legend(loc="lower center", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, alpha=0.22, lw=0.5, which="major")

# Panel (b): 5-stage Edge-Gap Efficiency across (v_edge, v_2pt^R)
R, d = 0.6, 0.2
B = d * (d * d + 4 * R * d - R * R)
C = R * R * d * d * d

def P(v): return -4 * R * v * v + B * v + C
def Pp(v): return -8 * R * v + B
def D_ir(v): return R * (R**3 + 4 * R**2 * d - 4 * (2 * R - d) * v)
def S_lin_f(v): return (D_ir(v) + R**4) / (2 * R**2)
def S_her_f(v):
    Dv = D_ir(v)
    sl = (Dv + R**4) / (2 * R**2)
    return (sl * sl + Dv) / (2 * sl)

v0 = d * d
v2pt = R * R * d / (2 * R - d)
vs = v0 + P(v0) * (v2pt - v0) / (P(v0) - P(v2pt))
vn = vs - P(vs) / Pp(vs)
vrf = vs + P(vs) * (vn - vs) / (P(vs) - P(vn))
ve = (B + np.sqrt(B * B + 16 * R * C)) / (8 * R)

vg = np.linspace(ve + 0.0005, v2pt - 0.0008, 400)
Uf = min(1.0 + 2.0 * (d / R), 4.0 / 3.0)
Pe_g = P(vg)
slope_tan = 8 * R * vg - B
slope_ub = np.minimum(slope_tan, 4 * R * (vg + vn) - B)
gex = np.sqrt(D_ir(ve)) - np.sqrt(D_ir(vg))

g57 = (2 * R - d) * (-Pe_g) / (R * slope_tan)
g58 = 2 * (2 * R - d) * (-Pe_g) / (Uf * R * slope_tan)
g59 = 4 * R * (2 * R - d) * (-Pe_g) / ((S_lin_f(vs) + S_lin_f(vg)) * slope_tan)
g60 = 4 * R * (2 * R - d) * (-Pe_g) / ((S_lin_f(vrf) + S_lin_f(vg)) * slope_ub)
g61 = 4 * R * (2 * R - d) * (-Pe_g) / ((S_her_f(vrf) + S_her_f(vg)) * slope_ub)

ax2.plot(vg, g61 / gex, color="#1f4e79", lw=1.7, label=r"Heron + NS $g_{\mathrm{edge}}^{\mathrm{her}}$")
ax2.plot(vg, g60 / gex, color="#8e44ad", lw=1.2, ls="-.", label=r"AM--GM + NS $g_{\mathrm{edge}}^{\mathrm{ns}}$")
ax2.plot(vg, g59 / gex, color="#27ae60", lw=1.15, ls="--", label=r"Tangent--Secant $g_{\mathrm{edge}}^{\mathrm{lin}}$")
ax2.plot(vg, g58 / gex, color="#d35400", lw=1.0, ls=":", label=r"Adaptive $U(u)R^2$")
ax2.plot(vg, g57 / gex, color="#7f8c8d", lw=0.9, ls=":", label=r"Uniform $2R^2$")
ax2.axhline(1.0, color="#333333", lw=0.55, ls="--")

ax2.set_xlim(ve, v2pt)
ax2.set_ylim(0.45, 1.035)
ax2.set_xlabel(r"Variance $v \in (v_{\mathrm{edge}},\, v_{\mathrm{2pt}}^R)$")
ax2.set_ylabel(r"Ratio $g_{\mathrm{edge}} / (s_{\mathrm{edge}} - \sqrt{D_{\mathrm{ir}}})$")
ax2.set_title(r"(b) 5-Stage Edge-Gap Efficiency ($\mu=2/5,\, d=1/5$)")
ax2.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, alpha=0.22, lw=0.5)

fig.savefig("heron_ns.pdf", format="pdf")
print("Saved heron_ns.pdf")
