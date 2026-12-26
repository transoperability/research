from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_path = Path(__file__).resolve().parent / "fig1.png"

L, M, d = 2.0, 5.0, 1.0
v_hi = d * (L + M) / 2.0
v_sym = np.linspace(d**2, L * d, 250)
v_pin = np.linspace(L * d, v_hi, 300)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)

# Panel (a): Normalized K_6^{min} / v^3 vs v on [-2, 5], d=1
k6_sym = (v_sym**5 / d**4) / (v_sym**3)
k6_pin = (0.5 * d * (L**5 + (2.0 * v_pin / d - L)**5)) / (v_pin**3)
k4_sym = (v_sym**3 / d**2) / (v_sym**2)
k4_pin = (0.5 * d * (L**3 + (2.0 * v_pin / d - L)**3)) / (v_pin**2)

ax1.plot(v_sym, k6_sym, color="#1f4e79", lw=1.8, label=r"$K_6^{\min}/v^3$ (sym.)")
ax1.plot(v_pin, k6_pin, color="#b83a2d", lw=1.8, label=r"$K_6^{\min}/v^3$ (pinned)")
ax1.plot(v_sym, k4_sym, color="#2e7d5b", lw=1.3, ls="--", label=r"$K_4^{\min}/v^2$ (sym.)")
ax1.plot(v_pin, k4_pin, color="#d9822b", lw=1.3, ls="--", label=r"$K_4^{\min}/v^2$ (pinned)")
ax1.axvline(L * d, color="#555555", lw=0.9, ls=":")
ax1.annotate(r"$v = Ld = 2$", xy=(L * d, 4.0), xytext=(1.22, 11.2),
             fontsize=6.5, color="#333333",
             arrowprops=dict(arrowstyle="->", color="#555555", lw=0.7))
ax1.set_title(r"(a) Normalized lower envelopes ($L=2, M=5, d=1$)", fontsize=7.5)
ax1.set_xlabel(r"Variance $v = \mathbb{E}[X^2]$", fontsize=7)
ax1.set_ylabel(r"Normalized moment", fontsize=7)
ax1.set_xlim(d**2, v_hi)
ax1.set_ylim(0, 39)
ax1.tick_params(labelsize=6.5)
ax1.legend(fontsize=5.8, loc="upper left", frameon=True, framealpha=0.9)
ax1.grid(alpha=0.22, lw=0.5)

# Panel (b): Sixth-moment dual slack S_6(x) = x^6 - c_2 x^2 - c_- x_- - c_+ x_+ for (2,5,1,5/2)
v0 = 2.5
r0 = 2.0 * v0 / d - L  # 3.0
k = 3
c2 = (2 * k - 1) * (r0 ** (2 * k - 2))
c1p = -(2 * k - 2) * (r0 ** (2 * k - 1))
c1m = (L ** (2 * k - 1)) - c2 * L
xs_neg = np.linspace(-L, 0.0, 200)
xs_pos = np.linspace(0.0, M, 350)
s_neg = xs_neg**6 - c2 * xs_neg**2 - c1m * (-xs_neg)
s_pos = xs_pos**6 - c2 * xs_pos**2 - c1p * xs_pos

ax2.plot(xs_neg, s_neg / 1000.0, color="#1f4e79", lw=1.7, label=r"$x \leq 0$")
ax2.plot(xs_pos, s_pos / 1000.0, color="#b83a2d", lw=1.7, label=r"$x \geq 0$")
ax2.axhline(0.0, color="#444444", lw=0.7)
ax2.scatter([-L, 0.0, r0], [0.0, 0.0, 0.0], color="#111111", s=20, zorder=5,
            label=r"Contact $\{-2, 0, 3\}$")
ax2.set_title(r"(b) Sixth-moment dual slack $S_6(x)/10^3$ ($v=5/2, r=3$)", fontsize=7.5)
ax2.set_xlabel(r"$x \in [-L, M]$", fontsize=7)
ax2.set_ylabel(r"$S_6(x) / 10^3$", fontsize=7)
ax2.set_xlim(-L - 0.15, M + 0.15)
ax2.set_ylim(-0.3, 6.2)
ax2.tick_params(labelsize=6.5)
ax2.legend(fontsize=5.8, loc="upper left", frameon=True, framealpha=0.9)
ax2.grid(alpha=0.22, lw=0.5)

plt.tight_layout(pad=0.9, w_pad=1.6)
fig.savefig(out_path, dpi=300)
print(f"Saved {out_path} ({out_path.stat().st_size} bytes)")
