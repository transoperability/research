"""Generate 300 DPI PNG Figure 1 for SELF-24961794-H107."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "fig1_global_asym_max.png"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.0,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.55), dpi=300)

# Panel (a): Piecewise-quartic dual S_max(x) <= 0 on [-L, M]
# Case: (d, v, L, M) = (1, 7/5, 1, 2) -> a = 2/5
L, M, d, v = 1.0, 2.0, 1.0, 1.4
a = 0.4
c0 = L * a**2 * (L + 2 * a)
c1m = 2 * a * (L + a)**2
c2 = L**2 + 2 * L * a + 3 * a**2
c1p = (c0 + c2 * M**2 - M**4) / M

xs_neg = np.linspace(-L, 0.0, 250)
xs_pos = np.linspace(0.0, M, 350)
xs_out = np.linspace(M, 2.24, 120)
s_neg = xs_neg**4 - c2 * xs_neg**2 - c1m * xs_neg - c0
s_pos = xs_pos**4 - c2 * xs_pos**2 + c1p * xs_pos - c0
s_out = xs_out**4 - c2 * xs_out**2 + c1p * xs_out - c0

ax1.axhline(0.0, color="#333333", linewidth=0.75)
ax1.axvline(M, color="#888888", linewidth=0.75, linestyle=":")
ax1.plot(xs_neg, s_neg, color="#B91C1C", linewidth=1.8, label=r"$S_{\max}(x)\leq 0$ on $[-L,M]$")
ax1.plot(xs_pos, s_pos, color="#B91C1C", linewidth=1.8)
ax1.plot(xs_out, s_out, color="#1D4ED8", linewidth=1.5, linestyle="--", label=r"$S_{\max}(x)>0$ for $x>M$")
ax1.fill_between(xs_neg, 0, s_neg, color="#EF4444", alpha=0.14)
ax1.fill_between(xs_pos, 0, s_pos, color="#EF4444", alpha=0.14)
ax1.fill_between(xs_out, 0, s_out, color="#3B82F6", alpha=0.15)
ax1.scatter([-L, -a, M], [0.0, 0.0, 0.0], color="#B91C1C", s=26, zorder=5)
ax1.set_title(r"(a) Upper dual slack $S_{\max}(x)$ ($d=1, v=\frac{7}{5}$)", fontweight="bold")
ax1.set_xlabel(r"Support coordinate $x$")
ax1.set_ylabel(r"Dual polynomial value")
ax1.set_xlim(-1.08, 2.28)
ax1.set_ylim(-6.3, 4.5)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="lower left", framealpha=0.92)

# Panel (b): Complete unpinned global sandwich on [v_R, v_hi] for (d, L, M) = (1, 1, 2)
# v_R = 4/3, v_hi = 3/2
vs = np.linspace(4.0 / 3.0, 1.5, 300)
D = 2.0 * L * M - d * (L + M)
vh = 1.5
as_ = 2.0 * M * (vh - vs) / D
bs_ = 2.0 * L * (vh - vs) / D
pM = d / (2.0 * M)
pL = (d / 2.0 - (1.0 - pM) * as_) / (L - as_)
pa = 1.0 - pM - pL
k4_m = pL * L**4 + pa * as_**4 + pM * M**4

pL_p = d / (2.0 * L)
pM_p = (d / 2.0 - (1.0 - pL_p) * bs_) / (M - bs_)
pb_p = 1.0 - pL_p - pM_p
k4_p = pL_p * L**4 + pb_p * bs_**4 + pM_p * M**4

b3_ = 2.0 * vs / d - L
k4_3 = 0.5 * d * (L**3 + b3_**3)

ax2.fill_between(vs, k4_3, k4_m, color="#10B981", alpha=0.14, label=r"Global unpinned band")
ax2.plot(vs, k4_m, color="#B91C1C", linewidth=1.9, label=r"Global max $\mathbb{E}_{\mu_-}[X^4]$")
ax2.plot(vs, k4_p, color="#D97706", linewidth=1.3, linestyle=":", label=r"Pinned $\mathbb{E}_{\mu_+}[X^4]$")
ax2.plot(vs, k4_3, color="#1D4ED8", linewidth=1.8, label=r"Global min $\mathbb{E}_{\mu_3^L}[X^4]$")
ax2.scatter([1.4, 1.4, 1.4], [427/125, 507/125, 543/125], color=["#1D4ED8", "#D97706", "#B91C1C"], s=24, zorder=5)
ax2.set_title(r"(b) Global ordering $\mu_3^L < \mu_+ < \mu_-$", fontweight="bold")
ax2.set_xlabel(r"$v \in [v_R, v_{\mathrm{hi}}] = [4/3, 3/2]$ ($d=1, L=1, M=2$)")
ax2.set_ylabel(r"Fourth moment $\mathbb{E}[X^4]$")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="lower right", framealpha=0.92)

fig.tight_layout(w_pad=1.6)
fig.savefig(OUT, dpi=300, bbox_inches="tight")
print(f"WROTE {OUT} ({OUT.stat().st_size} bytes)")
