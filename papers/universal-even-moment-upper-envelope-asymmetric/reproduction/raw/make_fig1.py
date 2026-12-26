from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_path = Path(__file__).resolve().parent / "fig1.png"

L, M, d = 2.0, 5.0, 1.0
v_R = M**2 * d / (2.0 * M - d)  # 25/9
v_hi = d * (L + M) / 2.0        # 3.5

def k_upper(v, k):
    n = 2 * k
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

vs_int = np.linspace(d**2, v_R, 200)
vs_pin = np.linspace(v_R, v_hi, 120)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.45), dpi=300)

# Panel (a): Normalized K_6^{max} / (M^6) and K_4^{max} / (M^4) vs v showing k-invariant v_R
ax1.plot(vs_int, [k_upper(v, 3) / M**6 for v in vs_int], color="#1f4e79", lw=1.8, label=r"$K_6^{\max}/M^6$ (int.)")
ax1.plot(vs_pin, [k_upper(v, 3) / M**6 for v in vs_pin], color="#b83a2d", lw=1.8, label=r"$K_6^{\max}/M^6$ (pinned)")
ax1.plot(vs_int, [k_upper(v, 2) / M**4 for v in vs_int], color="#2e7d5b", lw=1.3, ls="--", label=r"$K_4^{\max}/M^4$ (int.)")
ax1.plot(vs_pin, [k_upper(v, 2) / M**4 for v in vs_pin], color="#d9822b", lw=1.3, ls="--", label=r"$K_4^{\max}/M^4$ (pinned)")
ax1.axvline(v_R, color="#555555", lw=0.9, ls=":")
ax1.annotate(r"$v_R = 25/9$", xy=(v_R, 0.08), xytext=(1.95, 0.02),
             fontsize=6.5, color="#333333",
             arrowprops=dict(arrowstyle="->", color="#555555", lw=0.7))
ax1.set_title(r"(a) Universal upper threshold ($L=2, M=5, d=1$)", fontsize=7.5)
ax1.set_xlabel(r"Variance $v = \mathbb{E}[X^2]$", fontsize=7)
ax1.set_ylabel(r"Normalized $K_{2k}^{\max} / M^{2k}$", fontsize=7)
ax1.set_xlim(d**2, v_hi)
ax1.set_ylim(-0.005, 0.115)
ax1.tick_params(labelsize=6.5)
ax1.legend(fontsize=5.7, loc="upper left", frameon=True, framealpha=0.9)
ax1.grid(alpha=0.22, lw=0.5)

# Panel (b): Sixth-moment pinned dual slack h_-(u) (u=-x) and h_+(u) (u=x) for U6 (v=3, a=5/13)
v0 = 3.0
p_M = d / (2.0 * M)
q = 1.0 - p_M
a0 = (v_hi - v0) / (L * q - d / 2.0)
k = 3
n = 2 * k
c2 = (L**n - a0**n - n * a0**(n - 1) * (L - a0)) / ((L - a0)**2)
c1m = n * a0**(n - 1) - 2.0 * c2 * a0
c0 = a0**n - c1m * a0 - c2 * a0**2
h_minus_M = M**n - c0 - c1m * M - c2 * M**2
c1p = c1m + h_minus_M / M

xs_neg = np.linspace(-L, 0.0, 200)
xs_pos = np.linspace(0.0, M, 350)
s_neg = (-xs_neg)**n - c0 - c1m * (-xs_neg) - c2 * xs_neg**2
s_pos = xs_pos**n - c0 - c1p * xs_pos - c2 * xs_pos**2

ax2.plot(xs_neg, s_neg / 100.0, color="#1f4e79", lw=1.7, label=r"$h_-(-x)/10^2$ ($x \leq 0$)")
ax2.plot(xs_pos, s_pos / 100.0, color="#b83a2d", lw=1.7, label=r"$h_+(x)/10^2$ ($x \geq 0$)")
ax2.axhline(0.0, color="#444444", lw=0.7)
ax2.scatter([-L, -a0, M], [0.0, 0.0, 0.0], color="#111111", s=20, zorder=5,
            label=r"Contact $\{-2, -5/13, 5\}$")
ax2.set_title(r"(b) Sixth-moment dual slack ($v=3 > v_R, a=5/13$)", fontsize=7.5)
ax2.set_xlabel(r"$x \in [-L, M]$", fontsize=7)
ax2.set_ylabel(r"Dual slack / $10^2$", fontsize=7)
ax2.set_xlim(-L - 0.15, M + 0.15)
ax2.set_ylim(-55, 8)
ax2.tick_params(labelsize=6.5)
ax2.legend(fontsize=5.6, loc="lower left", frameon=True, framealpha=0.9)
ax2.grid(alpha=0.22, lw=0.5)

plt.tight_layout(pad=0.9, w_pad=1.6)
fig.savefig(out_path, dpi=300)
print(f"Saved {out_path} ({out_path.stat().st_size} bytes)")
