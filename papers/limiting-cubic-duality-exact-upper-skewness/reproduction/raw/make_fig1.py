from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 7.5,
    "axes.labelsize": 8,
    "axes.titlesize": 8.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75))
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, bottom=0.19, top=0.87)

# Panel (a): Cubic slack C(u) at G1 (a=1, b=3/2, M=4, c_root=9)
u_neg = np.linspace(-4.0, 0.0, 250)
u_pos = np.linspace(0.0, 4.0, 250)
c_neg = (u_neg + 1.0)**2 * (9.0 - u_neg)
c_pos = (4.0 - u_pos) * (u_pos - 1.5)**2

ax1.axhline(0.0, color="#333333", lw=0.7)
ax1.axvline(0.0, color="#888888", lw=0.6, ls=":")
ax1.plot(u_neg, c_neg, color="#1f5aa6", lw=1.55, label="$C_-(u)=(u+a)^2(Mb^2/a^2-u)$")
ax1.plot(u_pos, c_pos, color="#145a32", lw=1.55, label="$C_+(u)=(M-u)(u-b)^2$")
ax1.scatter([-1.0, 1.5, 4.0], [0.0, 0.0, 0.0], s=24, color="#b02a37", zorder=5,
            edgecolors="white", linewidths=0.4, label="Atoms $\\{-a, b_{\\min}, M\\}$")
ax1.annotate("$-a$", (-1.0, 0.0), xytext=(-12, 8), textcoords="offset points", fontsize=6.5, color="#b02a37", fontweight="bold")
ax1.annotate("$b_{\\min}$", (1.5, 0.0), xytext=(-8, 8), textcoords="offset points", fontsize=6.5, color="#b02a37", fontweight="bold")
ax1.annotate("$M$", (4.0, 0.0), xytext=(-8, 8), textcoords="offset points", fontsize=6.5, color="#b02a37", fontweight="bold")

ax1.set_xlim(-4.2, 4.25)
ax1.set_ylim(-6.0, 128.0)
ax1.set_xlabel("$u$")
ax1.set_ylabel("Cubic slack $C(u)$")
ax1.set_title("(a) Upper-skewness cubic slack at G1 ($b=b_{\\min}=3/2$)")
ax1.legend(loc="upper right", fontsize=5.8, frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, lw=0.35, alpha=0.45)

# Panel (b): Convergence of scaled quartic slack S(u)/r -> C(u) as eps = b - b_min -> 0 (a=1, M=4)
u_all = np.linspace(-4.0, 4.0, 500)
c_all = np.where(u_all < 0, (u_all + 1.0)**2 * (9.0 - u_all), (4.0 - u_all) * (u_all - 1.5)**2)
ax2.plot(u_all, c_all, color="#111111", lw=1.6, label="$C(u)$ ($r=\\infty$, $\\varepsilon=0$)")

for eps, col, ls in [(0.15, "#b02a37", "--"), (0.05, "#d97706", "-.")]:
    a, M = 1.0, 4.0
    b = 1.5 + eps
    denom = M * (b - a) - 2.0 * a * a
    r = a * a * (2.0 * M + b + 3.0 * a) / denom
    alpha = -(2.0 * a + 2.0 * b + M + r)
    beta = b * b * M * r / (a * a)
    s_scaled = np.where(
        u_all < 0,
        (u_all + a)**2 * (u_all**2 + alpha * u_all + beta) / r,
        (u_all - b)**2 * (u_all - M) * (u_all - r) / r,
    )
    ax2.plot(u_all, s_scaled, color=col, lw=1.2, ls=ls,
             label=f"$S(u)/r$ ($\\varepsilon={eps:.2f}$, $r={r:.1f}$)")

ax2.axhline(0.0, color="#333333", lw=0.7)
ax2.axvline(0.0, color="#888888", lw=0.6, ls=":")
ax2.set_xlim(-4.2, 4.25)
ax2.set_ylim(-6.0, 148.0)
ax2.set_xlabel("$u$")
ax2.set_ylabel("Scaled slack")
ax2.set_title("(b) Convergence $S(u)/r \\to C(u)$ as $b \\downarrow b_{\\min}$")
ax2.legend(loc="upper right", fontsize=5.8, frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, lw=0.35, alpha=0.45)

out_path = Path(__file__).resolve().parent.parent / "fig1_kurt_gmax_cubic.pdf"
fig.savefig(out_path, bbox_inches="tight")
print(f"WROTE {out_path.name} ({out_path.stat().st_size} bytes)")
