from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_path = Path(__file__).resolve().parent / "fig1.png"

L, M, d = 2.0, 6.0, 2.5
v_sat = L**2 * d / (2.0 * L - d)   # 20/3
v_L = d * (L + M) - L * M          # 8.0
v_R = M**2 * d / (2.0 * M - d)     # 180/19
v_hi = d * (L + M) / 2.0           # 10.0

def k_upper(v, k):
    n = 2 * k
    if v <= v_L:
        p_L = d / (2.0 * L)
        qp = 1.0 - p_L
        b = (v_hi - v) / (M * qp - d / 2.0)
        p_M = (d / 2.0 - b * qp) / (M - b)
        p_b = (M * qp - d / 2.0) / (M - b)
        return p_L * L**n + p_b * b**n + p_M * M**n
    if v <= v_R:
        a = (d * M - v) / (M - d)
        p_neg = d / (2.0 * a)
        p_M = (v - d * a) / (M * (M - a))
        p_a = 1.0 - p_neg - p_M
        return p_neg * a**n + p_a * a**n + p_M * M**n
    p_M = d / (2.0 * M)
    q = 1.0 - p_M
    a = (v_hi - v) / (L * q - d / 2.0)
    p_L = (d / 2.0 - a * q) / (L - a)
    p_a = (L * q - d / 2.0) / (L - a)
    return p_L * L**n + p_a * a**n + p_M * M**n

vs1 = np.linspace(v_sat, v_L, 120)
vs2 = np.linspace(v_L, v_R, 120)
vs3 = np.linspace(v_R, v_hi, 80)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.45), dpi=300)

ax1.plot(vs1, [k_upper(v, 3) / M**6 for v in vs1], color="#1f4e79", lw=1.9, label=r"Phase I: $\{-L, b, M\}$")
ax1.plot(vs2, [k_upper(v, 3) / M**6 for v in vs2], color="#2e7d5b", lw=1.9, label=r"Phase II: $\{-a, a, M\}$")
ax1.plot(vs3, [k_upper(v, 3) / M**6 for v in vs3], color="#b83a2d", lw=1.9, label=r"Phase III: $\{-L, -a, M\}$")
ax1.axvline(v_L, color="#555555", lw=0.85, ls=":")
ax1.axvline(v_R, color="#555555", lw=0.85, ls=":")
ax1.text(v_L - 0.08, 0.015, r"$v_L=8$", fontsize=5.8, rotation=90, ha="right", color="#333333")
ax1.text(v_R - 0.08, 0.015, r"$v_R=\frac{180}{19}$", fontsize=5.8, rotation=90, ha="right", color="#333333")
ax1.set_title(r"(a) Three-phase upper envelope $K_6^{\max}/M^6$ ($L=2, M=6, d=5/2$)", fontsize=7.0)
ax1.set_xlabel(r"Variance $v = \mathbb{E}[X^2]$", fontsize=7)
ax1.set_ylabel(r"$K_6^{\max} / M^6$", fontsize=7)
ax1.set_xlim(v_sat - 0.05, v_hi + 0.05)
ax1.set_ylim(-0.005, 0.23)
ax1.tick_params(labelsize=6.5)
ax1.legend(fontsize=5.6, loc="upper left", frameon=True, framealpha=0.9)
ax1.grid(alpha=0.22, lw=0.5)

# Panel (b): Phase I sixth-moment dual slack h_-(-x) (x<=0) and h_+(x) (x>=0) for H2 (v=7, b=3)
v0 = 7.0
p_L = d / (2.0 * L)
qp = 1.0 - p_L
b0 = (v_hi - v0) / (M * qp - d / 2.0)  # 3.0
k = 3
n = 2 * k
c2 = (M**n - b0**n - n * b0**(n - 1) * (M - b0)) / ((M - b0)**2)
c1p = n * b0**(n - 1) - 2.0 * c2 * b0
c0 = b0**n - c1p * b0 - c2 * b0**2
hp_L = L**n - c0 - c1p * L - c2 * L**2
c1m = c1p + hp_L / L

xs_neg = np.linspace(-L, 0.0, 180)
xs_pos = np.linspace(0.0, M, 350)
s_neg = (-xs_neg)**n - c0 - c1m * (-xs_neg) - c2 * xs_neg**2
s_pos = xs_pos**n - c0 - c1p * xs_pos - c2 * xs_pos**2

ax2.plot(xs_neg, s_neg / 1000.0, color="#1f4e79", lw=1.7, label=r"$h_-(-x)/10^3$ ($x \leq 0$)")
ax2.plot(xs_pos, s_pos / 1000.0, color="#b83a2d", lw=1.7, label=r"$h_+(x)/10^3$ ($x \geq 0$)")
ax2.axhline(0.0, color="#444444", lw=0.7)
ax2.scatter([-L, b0, M], [0.0, 0.0, 0.0], color="#111111", s=20, zorder=5,
            label=r"Contact $\{-2, 3, 6\}$")
ax2.set_title(r"(b) Phase I dual slack ($v=7, b=3, k=3$)", fontsize=7.2)
ax2.set_xlabel(r"$x \in [-L, M]$", fontsize=7)
ax2.set_ylabel(r"Dual slack / $10^3$", fontsize=7)
ax2.set_xlim(-L - 0.15, M + 0.15)
ax2.set_ylim(-42, 4)
ax2.tick_params(labelsize=6.5)
ax2.legend(fontsize=5.6, loc="lower right", frameon=True, framealpha=0.9)
ax2.grid(alpha=0.22, lw=0.5)

plt.tight_layout(pad=0.9, w_pad=1.6)
fig.savefig(out_path, dpi=300)
print(f"Saved {out_path} ({out_path.stat().st_size} bytes)")
