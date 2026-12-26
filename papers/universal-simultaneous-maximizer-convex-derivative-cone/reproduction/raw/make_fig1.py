"""Generate vector PDF for Figure 1 (universal dual-majorant geometry and
normalized supremum profiles across the strictly convex-derivative cone G_inc).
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
    "legend.fontsize": 7.0,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), constrained_layout=True)

# Panel (a): Dual gap phi_-(u) - g(u) (normalized) in Regime (B) at (s,M,x_B)=(1/5,4/5,1/4)
s, M, xB = 0.2, 0.8, 0.25
us = np.linspace(0.0, s, 250)

funcs = [
    (r"$u^3$",          lambda u: u**3,                                       lambda u: 3*u**2,                       "#1e3a8a", "-"),
    (r"$u^4$",          lambda u: u**4,                                       lambda u: 4*u**3,                       "#0f766e", "--"),
    (r"$u^5$",          lambda u: u**5,                                       lambda u: 5*u**4,                       "#b45309", "-."),
    (r"$u^3 - u^2$",    lambda u: u**3 - u**2,                                lambda u: 3*u**2 - 2*u,                 "#7c3aed", ":"),
    (r"$e^u_5$",        lambda u: 0.5*u**2 + u**3/6 + u**4/24 + u**5/120,     lambda u: u + 0.5*u**2 + u**3/6 + u**4/24, "#b91c1c", (0, (3, 1, 1, 1))),
]

for lbl, g, gp, col, ls in funcs:
    a2 = (g(M) - g(xB) - gp(xB) * (M - xB)) / (M - xB)**2
    a1 = gp(xB) - 2 * a2 * xB
    a0 = g(xB) - a1 * xB - a2 * xB**2
    b1 = (g(s) - a0 - a2 * s**2) / s
    gap = (a0 + b1 * us + a2 * us**2) - g(us)
    ax1.plot(us, gap / gap[0], color=col, ls=ls, lw=1.55, label=lbl)

ax1.axhline(0.0, color="black", lw=0.7, ls="-")
ax1.set_title(r"(a) Regime (B): $(\phi_--g)/(\phi_-(0)-g(0))$", fontweight="bold")
ax1.set_xlabel(r"Opposite-side coordinate $u \in [0, s]$")
ax1.set_ylabel(r"Normalized dual gap")
ax1.set_xlim(0.0, s)
ax1.set_ylim(-0.04, 1.05)
ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=6.9)
ax1.grid(True, alpha=0.22)

# Panel (b): Normalized sharp suprema E[g(|Y*|)] / E[g(|Y*_Z|)] across v in [1/15, 1/8]
d0 = 0.25
v_low0 = d0 - s * M
v_high0 = (M**2 * d0) / (2 * M - d0)
vs = np.linspace(1.0 / 15.0, 1.0 / 8.0, 350)

def U_g(v, g):
    if v < v_low0:
        x = s * (d0 - 2 * v) / (2 * s * M - d0)
        pms = d0 / (2 * s)
        px = (M * (1 - pms) - d0 / 2) / (M - x)
        pM = (d0 / 2 - x * (1 - pms)) / (M - x)
        return pms * g(s) + px * g(x) + pM * g(M)
    elif v <= v_high0:
        x = (d0 * M - v) / (M - d0)
        pmx = d0 / (2 * x)
        pM = (d0 - x) / (M - x)
        px = 1 - pmx - pM
        return (pmx + px) * g(x) + pM * g(M)
    else:
        y = M * (d0 - 2 * v) / (2 * s * M - d0)
        pM = d0 / (2 * M)
        pms = (d0 / 2 - y * (1 - pM)) / (s - y)
        pmy = (s * (1 - pM) - d0 / 2) / (s - y)
        return pms * g(s) + pmy * g(y) + pM * g(M)

for lbl, g, _, col, ls in funcs[:3] + [funcs[4]]:
    uz = U_g(d0 / 2.0, g)
    vals = np.array([U_g(vv, g) / uz for vv in vs])
    ax2.plot(vs, vals, color=col, ls=ls, lw=1.55, label=lbl)

ax2.axvline(v_low0, color="#1d4ed8", lw=0.9, ls="-.")
ax2.axvline(v_high0, color="#b45309", lw=0.9, ls="--")
ax2.text(0.076, 0.90, "(B)", fontsize=7.6, color="#1e3a8a", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#1e3a8a", alpha=0.92, lw=0.6))
ax2.text(0.104, 0.90, "(S)", fontsize=7.6, color="#92400e", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#b45309", alpha=0.92, lw=0.6))
ax2.text(0.1225, 0.90, "(C)", fontsize=6.8, color="#991b1b", fontweight="bold", ha="center",
         bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="#991b1b", alpha=0.92, lw=0.6))

ax2.set_title(r"(b) Normalized $\sup\,\mathbb{E}[g(|Y|)]$ at $d=1/4$", fontweight="bold")
ax2.set_xlabel(r"Variance $v \in [v_{\min}, d/2]$")
ax2.set_ylabel(r"Normalized supremum $U_g(v)/U_g(d/2)$")
ax2.set_xlim(0.065, 0.127)
ax2.set_ylim(0.0, 1.05)
ax2.legend(loc="lower right", frameon=True, framealpha=0.94, bbox_to_anchor=(0.985, 0.04))
ax2.grid(True, alpha=0.22)

out = "artifacts/file_generation/ttl=63d/h83_rc1/fig1_convex_deriv_cone.pdf"
fig.savefig(out, format="pdf")
print("SAVED:", out)
