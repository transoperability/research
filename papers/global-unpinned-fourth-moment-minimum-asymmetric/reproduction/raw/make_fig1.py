"""Generate 300 DPI PNG Figure 1 for SELF-24961794-H106."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "fig1_global_asym_min.png"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.0,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.9,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.55), dpi=300)

# Panel (a): Piecewise quartic dual P_asym(x) >= 0 on [-L, M]
# Case: d = 1/2, v = 5/8, L = 1, M = 2 -> b3 = 2v/d - L = 3/2
L, M, d, v = 1.0, 2.0, 0.5, 0.625
b3 = 2.0 * v / d - L  # 1.5
xs_neg = np.linspace(-1.22, 0.0, 300)
xs_pos = np.linspace(0.0, M, 350)
y_neg = (-xs_neg) * (L + xs_neg) * (3 * b3**2 - L**2 + L * xs_neg - xs_neg**2)
y_pos = xs_pos * (xs_pos - b3)**2 * (xs_pos + 2 * b3)

# Split [-L, 0] and [-1.22, -L) to highlight sign violation outside [-L, M]
mask_in = xs_neg >= -L
mask_out = xs_neg < -L
ax1.axhline(0.0, color="#333333", linewidth=0.75)
ax1.axvline(-L, color="#888888", linewidth=0.75, linestyle=":")
ax1.plot(xs_neg[mask_in], y_neg[mask_in], color="#1D4ED8", linewidth=1.8, label=r"$P_{\mathrm{asym}}(x)\geq 0$ on $[-L,M]$")
ax1.plot(xs_pos, y_pos, color="#1D4ED8", linewidth=1.8)
ax1.plot(xs_neg[mask_out], y_neg[mask_out], color="#B91C1C", linewidth=1.5, linestyle="--", label=r"$P_{\mathrm{asym}}(x)<0$ just left of $-L$")
ax1.fill_between(xs_neg[mask_in], 0, y_neg[mask_in], color="#3B82F6", alpha=0.14)
ax1.fill_between(xs_pos, 0, y_pos, color="#3B82F6", alpha=0.14)
ax1.fill_between(xs_neg[mask_out], 0, y_neg[mask_out], color="#EF4444", alpha=0.16)
ax1.scatter([-L, 0.0, b3], [0.0, 0.0, 0.0], color="#1D4ED8", s=26, zorder=5)
ax1.set_title(r"(a) Dual slack $P_{\mathrm{asym}}(x)$ ($d=\frac{1}{2}, v=\frac{5}{8}, L=1$)", fontweight="bold")
ax1.set_xlabel(r"Support coordinate $x$")
ax1.set_ylabel(r"Dual polynomial value")
ax1.set_xlim(-1.24, 2.06)
ax1.set_ylim(-1.9, 2.8)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper right", framealpha=0.92)

# Panel (b): Global lower bound curve vs symmetric baseline v^3/d^2 showing C^1 phase transition at v = L*d
vs = np.linspace(0.25, 0.75, 400)  # d^2=0.25 to v_hi=(1+2)*0.5/2=0.75
k4_sym = vs**3 / d**2
k4_global = np.where(vs <= L * d, k4_sym, k4_sym + 3.0 * vs * (vs - L * d)**2 / d**2)

ax2.plot(vs, k4_sym, color="#6B7280", linewidth=1.4, linestyle="--", label=r"Unconstrained $v^3/d^2$")
ax2.plot(vs, k4_global, color="#1D4ED8", linewidth=1.9, label=r"Global min on $[-L,M]$")
ax2.fill_between(vs, k4_sym, k4_global, where=(vs >= L * d), color="#10B981", alpha=0.16, label=r"Penalty $3v(v-Ld)^2/d^2$")
ax2.axvline(L * d, color="#374151", linewidth=0.75, linestyle=":")
ax2.scatter([L * d, 0.625, 0.75], [0.5, 0.625**3/0.25 + 3*0.625*0.125**2/0.25, 0.75**3/0.25 + 3*0.75*0.25**2/0.25], color="#1D4ED8", s=24, zorder=5)
ax2.set_title(r"(b) $C^1$ phase transition at $v = Ld = \frac{1}{2}$", fontweight="bold")
ax2.set_xlabel(r"Second moment $v \in [d^2, v_{\mathrm{hi}}]$ ($d=\frac{1}{2}, L=1, M=2$)")
ax2.set_ylabel(r"Minimum fourth moment $\mathbb{E}[X^4]$")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", framealpha=0.92)

fig.tight_layout(w_pad=1.6)
fig.savefig(OUT, dpi=300, bbox_inches="tight")
print(f"WROTE {OUT} ({OUT.stat().st_size} bytes)")
