from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def comb_potential(x, m):
    """Exact mean-zero solution of -v'' = w - 1 for m equal point masses at x = (k + 1/2)/m."""
    ell = 1.0 / (2.0 * m)
    # Distance to nearest valley (x = k/m)
    u = np.mod(x, 1.0 / m)
    d = np.minimum(u, 1.0 / m - u)
    return 0.5 * d * d - (ell * ell) / 6.0

x = np.linspace(0.0, 1.0, 1000)
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.7), dpi=180, sharey=False)

for ax, m, title in zip(axes, [1, 2], [r"Single mass ($m=1$, $\ell=1/2$)", r"Two equal masses ($m=2$, $\ell=1/4$)"]):
    v = comb_potential(x, m)
    ell = 1.0 / (2.0 * m)
    ax.axhline(0.0, color="#999999", lw=0.7, ls="--")
    ax.plot(x, v, color="#1f4e79", lw=2.0, label=r"$v(x)$")
    peaks = [(k + 0.5) / m for k in range(m)]
    valleys = [k / m for k in range(m + 1)]
    ax.scatter(peaks, [ell * ell / 3.0] * len(peaks), color="#b22222", s=26, zorder=4, label=r"Peak ($\ell^2/3$, jump $-1/m$)")
    ax.scatter(valleys, [-ell * ell / 6.0] * len(valleys), color="#2e7d32", s=22, zorder=4, label=r"Valley ($-\ell^2/6$, $v'=0$)")
    ax.set_title(title, fontsize=9.5, pad=6)
    ax.set_xlabel(r"$x \in \mathbb{R}/\mathbb{Z}$", fontsize=8.5)
    ax.set_xlim(0.0, 1.0)
    ax.tick_params(labelsize=7.5)
    ax.grid(True, alpha=0.22, lw=0.5)
    if m == 1:
        ax.set_ylabel(r"$v(x)$", fontsize=8.5)
        ax.legend(fontsize=6.5, loc="lower center", frameon=True, framealpha=0.92)

fig.tight_layout(w_pad=1.6)
out = Path(__file__).resolve().parent.parent / "paper" / "fig_extremal_comb.png"
fig.savefig(out, dpi=180)
print(f"Saved {out} ({out.stat().st_size} bytes)")
