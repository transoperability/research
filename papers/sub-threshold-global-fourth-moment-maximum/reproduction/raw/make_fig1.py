"""Generate 300 DPI PNG Figure 1 for SELF-24961794-H108."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "fig1_complete_envelope.png"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.0,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.6,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.55), dpi=300)

# Panel (a): Even dual polynomial S_int(x) <= 0 on [-M, M], zero set {-M, -a, a, M}
L, M, d, v = 1.0, 2.0, 0.5, 0.40
a = (d * M - v) / (M - d)  # 0.4
xs = np.linspace(-2.22, 2.22, 600)
s_vals = (np.abs(xs) - a)**2 * (np.abs(xs) - M) * (np.abs(xs) + 2 * a + M)

m_in = (xs >= -L) & (xs <= M)
m_out_l = xs < -L
m_out_r = xs > M

ax1.axhline(0.0, color="#333333", linewidth=0.75)
ax1.axvline(-L, color="#888888", linewidth=0.8, linestyle=":")
ax1.axvline(M, color="#888888", linewidth=0.8, linestyle=":")
ax1.plot(xs[m_in], s_vals[m_in], color="#B91C1C", linewidth=1.8, label=r"$S_{\mathrm{int}}(x)\leq 0$ on $[-L,M]$")
ax1.plot(xs[m_out_l], s_vals[m_out_l], color="#6B7280", linewidth=1.2, linestyle=":", label=r"$x\in[-M,-L)$ (outside)")
ax1.plot(xs[m_out_r], s_vals[m_out_r], color="#1D4ED8", linewidth=1.4, linestyle="--", label=r"$S_{\mathrm{int}}(x)>0$ for $|x|>M$")
ax1.fill_between(xs[m_in], 0, s_vals[m_in], color="#EF4444", alpha=0.14)
ax1.fill_between(xs[m_out_r], 0, s_vals[m_out_r], color="#3B82F6", alpha=0.14)
ax1.scatter([-a, a, M], [0.0, 0.0, 0.0], color="#B91C1C", s=26, zorder=5)
ax1.scatter([-M], [0.0], facecolors="white", edgecolors="#6B7280", s=26, linewidth=1.1, zorder=5)
ax1.set_title(r"(a) Even dual $S_{\mathrm{int}}(x)$ ($d=\frac{1}{2}, v=\frac{2}{5}, a=\frac{2}{5}$)", fontweight="bold")
ax1.set_xlabel(r"Support coordinate $x$")
ax1.set_ylabel(r"Dual polynomial value")
ax1.set_xlim(-2.25, 2.25)
ax1.set_ylim(-5.2, 4.5)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="lower center", framealpha=0.92, ncol=1)

# Panel (b): COMPLETE global unpinned envelope over ALL v in [d^2, v_hi]
v_lo = d * d          # 0.25
v_ld = L * d          # 0.50
v_r = M**2 * d / (2 * M - d)  # 4/7 = 0.5714
v_hi = (L + M) * d / 2.0      # 0.75

vs1 = np.linspace(v_lo, v_r, 250)
vs2 = np.linspace(v_r, v_hi, 150)
k4_int = ((vs1 - d**2) * M**4 + 2 * M**2 * d**2 * vs1 - (M**2 + 2 * M * d) * vs1**2 + vs1**3) / (M - d)**2
D = 2 * L * M - d * (L + M)
am = 2 * M * (v_hi - vs2) / D
pM = d / (2 * M)
pL = (d / 2 - (1 - pM) * am) / (L - am)
pa = 1 - pM - pL
k4_m = pL * L**4 + pa * am**4 + pM * M**4

vs_all = np.concatenate([vs1, vs2])
k4_up = np.concatenate([k4_int, k4_m])
k4_lo = np.where(vs_all <= v_ld, vs_all**3 / d**2, vs_all**3 / d**2 + 3 * vs_all * (vs_all - v_ld)**2 / d**2)

ax2.fill_between(vs_all, k4_lo, k4_up, color="#10B981", alpha=0.14, label=r"Complete exact band")
ax2.plot(vs1, k4_int, color="#B91C1C", linewidth=1.9, label=r"$\mu_{\mathrm{int}}$ ($v\leq v_R$)")
ax2.plot(vs2, k4_m, color="#991B1B", linewidth=1.9, linestyle="-.", label=r"$\mu_-$ ($v\geq v_R$)")
ax2.plot(vs_all, k4_lo, color="#1D4ED8", linewidth=1.8, label=r"$\mu_3^{\mathrm{sym}}/\mu_3^L$ (lower)")
ax2.axvline(v_ld, color="#1D4ED8", linewidth=0.75, linestyle=":", alpha=0.7)
ax2.axvline(v_r, color="#B91C1C", linewidth=0.75, linestyle=":", alpha=0.7)
ax2.scatter([v_r], [float(((v_r - d**2) * M**4 + 2 * M**2 * d**2 * v_r - (M**2 + 2 * M * d) * v_r**2 + v_r**3) / (M - d)**2)], color="#B91C1C", s=24, zorder=5)
ax2.scatter([v_ld], [v_ld**3 / d**2], color="#1D4ED8", s=24, zorder=5)
ax2.set_title(r"(b) Complete envelope on $[d^2, v_{\mathrm{hi}}]$ ($d=\frac{1}{2}, L=1, M=2$)", fontweight="bold")
ax2.set_xlabel(r"Second moment $v$ ($Ld=\frac{1}{2}$, $v_R=\frac{4}{7}$)")
ax2.set_ylabel(r"Fourth moment $\mathbb{E}[X^4]$")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", framealpha=0.92)

fig.tight_layout(w_pad=1.6)
fig.savefig(OUT, dpi=300, bbox_inches="tight")
print(f"WROTE {OUT} ({OUT.stat().st_size} bytes)")
