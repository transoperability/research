"""Generate vector PDF for Figure 1 (universal k-independent phase diagram
and simultaneous exact upper bounds U_{2k}).
Stored in raw/ for provenance; not required for exact-rational verification.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.labelsize": 8.5,
    "axes.titlesize": 9.0,
    "legend.fontsize": 7.4,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), constrained_layout=True)

# Panel (a): Universal (d, v) phase diagram at s = 1/5, M = 4/5 (2sM = 8/25 = 0.32)
s, M = 0.2, 0.8
d_all = np.linspace(0.01, 2 * s * M, 300)
d_gt = np.linspace(s, 2 * s * M, 200)
d_le = np.linspace(0.01, s, 150)

v_max = d_all / 2.0
v_high = (M**2 * d_all) / (2 * M - d_all)
v_low_gt = d_gt - s * M
v_min_gt = (s**2 * d_gt) / (2 * s - d_gt)
v_min_le = d_le**2

# Shade regimes
ax1.fill_between(d_gt, v_min_gt, v_low_gt, color="#dbeafe", alpha=0.85, label=r"(B): $\{-s, x_B, M\}$")
ax1.fill_between(d_le, v_min_le, (M**2 * d_le) / (2 * M - d_le), color="#fef3c7", alpha=0.85)
ax1.fill_between(d_gt, v_low_gt, (M**2 * d_gt) / (2 * M - d_gt), color="#fef3c7", alpha=0.85, label=r"(S): $\{-x_S, x_S, M\}$")
ax1.fill_between(d_all, v_high, v_max, color="#fee2e2", alpha=0.85, label=r"(C): $\{-s, -y_C, M\}$")

# Boundary curves
ax1.plot(d_all, v_max, color="#991b1b", lw=1.4, label=r"$v_{\max}=d/2$ (Z)")
ax1.plot(d_all, v_high, color="#b45309", lw=1.3, ls="--", label=r"$v_{\mathrm{high}}=M^2d/(2M-d)$")
ax1.plot(d_gt, v_low_gt, color="#1d4ed8", lw=1.3, ls="-.", label=r"$v_{\mathrm{low}}=d-sM$")
ax1.plot(d_gt, v_min_gt, color="#1e3a8a", lw=1.1)
ax1.plot(d_le, v_min_le, color="#1e3a8a", lw=1.1)
ax1.axvline(s, color="#475569", lw=0.8, ls=":")

# Vertical slice at d = 1/4 = 0.25 with the 4 witnesses
d0 = 0.25
ax1.plot([d0, d0], [s**2 * d0 / (2 * s - d0), d0 / 2], color="black", lw=0.9, ls=":")
for v_pt, mkr in [(0.08, "o"), (0.10, "s"), (0.12, "^"), (0.125, "D")]:
    ax1.scatter([d0], [v_pt], s=18, color="black", marker=mkr, zorder=5)

ax1.set_title(r"(a) Universal $(d,v)$ phase diagram ($\forall k \geq 2$)", fontweight="bold")
ax1.set_xlabel(r"Mean absolute deviation $d \in (0, 2sM)$")
ax1.set_ylabel(r"Variance $v$")
ax1.set_xlim(0, 0.33)
ax1.set_ylim(0, 0.175)
ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.4)
ax1.grid(True, alpha=0.22)

# Panel (b): Exact normalized upper bounds U_{2k}(s,M,d,v)/U_{2k}(s,M,d,d/2) along d=1/4
vs = np.linspace(1.0 / 15.0, 1.0 / 8.0, 400)
v_low0 = d0 - s * M
v_high0 = (M**2 * d0) / (2 * M - d0)

def U_even(v, k):
    if v < v_low0:
        x = s * (d0 - 2 * v) / (2 * s * M - d0)
        pms = d0 / (2 * s)
        px = (M * (1 - pms) - d0 / 2) / (M - x)
        pM = (d0 / 2 - x * (1 - pms)) / (M - x)
        return pms * s**(2*k) + px * x**(2*k) + pM * M**(2*k)
    elif v <= v_high0:
        x = (d0 * M - v) / (M - d0)
        pmx = d0 / (2 * x)
        pM = (d0 - x) / (M - x)
        px = 1 - pmx - pM
        return (pmx + px) * x**(2*k) + pM * M**(2*k)
    else:
        y = M * (d0 - 2 * v) / (2 * s * M - d0)
        pM = d0 / (2 * M)
        pms = (d0 / 2 - y * (1 - pM)) / (s - y)
        pmy = (s * (1 - pM) - d0 / 2) / (s - y)
        return pms * s**(2*k) + pmy * y**(2*k) + pM * M**(2*k)

styles = [
    (2, "#1e3a8a", "-",  r"$k=2\ (2k=4)$"),
    (3, "#0f766e", "--", r"$k=3\ (2k=6)$"),
    (4, "#b45309", "-.", r"$k=4\ (2k=8)$"),
    (5, "#b91c1c", ":",  r"$k=5\ (2k=10)$"),
]
for k, col, ls, lbl in styles:
    uz = U_even(d0 / 2.0, k)
    vals = np.array([U_even(vv, k) / uz for vv in vs])
    ax2.plot(vs, vals, color=col, ls=ls, lw=1.6, label=lbl)

ax2.axvline(v_low0, color="#1d4ed8", lw=0.9, ls="-.")
ax2.axvline(v_high0, color="#b45309", lw=0.9, ls="--")
ax2.text(0.075, 0.90, "(B)", fontsize=7.6, color="#1e3a8a", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#1e3a8a", alpha=0.92, lw=0.6))
ax2.text(0.104, 0.90, "(S)", fontsize=7.6, color="#92400e", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#b45309", alpha=0.92, lw=0.6))
ax2.text(0.1225, 0.90, "(C)", fontsize=6.8, color="#991b1b", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="#991b1b", alpha=0.92, lw=0.6))

ax2.set_title(r"(b) Normalized $U_{2k}(v)/U_{2k}(d/2)$ at $d=1/4$", fontweight="bold")
ax2.set_xlabel(r"Variance $v \in [v_{\min}, d/2]$")
ax2.set_ylabel(r"Normalized upper bound $U_{2k}/U_{2k}^{\max}$")
ax2.set_xlim(0.065, 0.127)
ax2.set_ylim(0.0, 1.05)
ax2.legend(loc="lower right", frameon=True, framealpha=0.94, bbox_to_anchor=(0.985, 0.04))
ax2.grid(True, alpha=0.22)

out = "artifacts/file_generation/ttl=63d/h82_rc1/fig1_universal_phase.pdf"
fig.savefig(out, format="pdf")
print("SAVED:", out)
