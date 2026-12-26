from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.8,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.19)

# Panel (a): Exact kurtosis envelope along d/M = 2/3 across v/M^2 in (4/9, 2/3)
M, d = 1.0, 2.0 / 3.0
v_vals = np.linspace(d**2 + 0.002, M * d - 0.002, 300)
c_vals = (M * d - v_vals) / (M - d)
kurt_min = v_vals / (d**2)
kurt_max = 1.0 + ((M + c_vals)**2 * (v_vals - d**2)) / (v_vals**2)

ax1.fill_between(v_vals, kurt_min, kurt_max, color="#d6e8f5", alpha=0.85,
                 label=r"Feasible $\mathrm{Kurt}(X)$ band")
ax1.plot(v_vals, kurt_max, color="#1f4e79", lw=1.4, label=r"$\mathrm{Kurt}_{\max}$ ($\{-M,-c,c,M\}$)")
ax1.plot(v_vals, kurt_min, color="#9e1b32", lw=1.4, ls="--", label=r"$\mathrm{Kurt}_{\min}=v/d^2$ (unique)")

# Mark triple junction v = 1/2
v_tj = 0.5
ax1.scatter([v_tj, v_tj], [9.0/8.0, 3.0/2.0], color="#0d47a1", s=26, zorder=5, edgecolor="white", linewidth=0.5)
ax1.plot([v_tj, v_tj], [9.0/8.0, 3.0/2.0], color="#0d47a1", lw=0.9, ls=":")
ax1.annotate(r"$(1/2, 3/2)$", (v_tj, 1.5), xytext=(0.515, 1.53), fontsize=6.5, color="#0d47a1")
ax1.annotate(r"$(1/2, 9/8)$", (v_tj, 1.125), xytext=(0.515, 1.06), fontsize=6.5, color="#9e1b32")

ax1.set_xlim(d**2, M * d)
ax1.set_ylim(0.95, 1.72)
ax1.set_xlabel(r"Normalized variance $v/M^2$ (at $d/M=2/3$)")
ax1.set_ylabel(r"Kurtosis $\mathbb{E}[X^4]/v^2$")
ax1.set_title(r"(a) Exact kurtosis band at $d/M=2/3$")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

# Panel (b): Exact quartic dual slacks at the triple junction (M, d, v) = (1, 2/3, 1/2)
u = np.linspace(0.0, 1.0, 300)
b = 0.75
c = 0.5
s_min = u * (u - b)**2 * (u + 2.0 * b)
s_max = (M - u) * (u - c)**2 * (u + M + 2.0 * c)

ax2.plot(u, s_max, color="#1f4e79", lw=1.4, label=r"$S_{\max}(u)=(M-u)(u-c)^2(u+M+2c)$")
ax2.plot(u, s_min, color="#9e1b32", lw=1.4, ls="--", label=r"$S_{\min}(u)=u(u-b)^2(u+2b)$")
ax2.axhline(0.0, color="#555555", lw=0.5)
ax2.scatter([0.0, b], [0.0, 0.0], color="#9e1b32", s=22, zorder=5, edgecolor="white", linewidth=0.5)
ax2.scatter([c, M], [0.0, 0.0], color="#1f4e79", s=22, zorder=5, edgecolor="white", linewidth=0.5)
ax2.text(0.03, 0.025, r"$0$", fontsize=6.5, color="#9e1b32")
ax2.text(c, 0.025, r"$c$", ha="center", fontsize=6.5, color="#1f4e79")
ax2.text(b, 0.025, r"$b$", ha="center", fontsize=6.5, color="#9e1b32")
ax2.text(M - 0.03, 0.025, r"$M$", ha="right", fontsize=6.5, color="#1f4e79")

ax2.set_xlim(-0.02, 1.02)
ax2.set_ylim(-0.02, 0.36)
ax2.set_xlabel(r"Magnitude coordinate $u = |X| \in [0, M]$")
ax2.set_ylabel(r"Dual slack polynomial")
ax2.set_title(r"(b) Exact slacks at $(M,d,v)=(1,\frac{2}{3},\frac{1}{2})$")
ax2.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

out_path = Path(__file__).resolve().parent.parent / "fig1_kurt_bounds.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
