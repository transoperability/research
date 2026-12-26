from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)
plt.rcParams.update({"font.size": 7.5, "axes.linewidth": 0.7})

# Panel (a): Inscribed unit circle, m=4, m=8 preserving cardinal axes, and m=6 counterexample
theta = np.linspace(0, 2 * np.pi, 400)
ax1.plot(np.cos(theta), np.sin(theta), color="#555555", lw=1.0, label="unit friction disc")

def poly(angles, **kwargs):
    ang = np.append(angles, angles[0])
    ax1.plot(np.cos(ang), np.sin(ang), **kwargs)

poly(np.linspace(0, 2 * np.pi, 5)[:-1], color="#1f4e79", lw=1.3, label=r"$m=4$ ($R_4=0.707$)")
poly(np.linspace(0, 2 * np.pi, 9)[:-1], color="#2e7d32", lw=1.4, label=r"$m=8$ ($R_8=0.924$)")
poly(np.linspace(0, 2 * np.pi, 7)[:-1], color="#999999", lw=1.0, ls="--", label=r"regular $m=6$ (misses $90^\circ$)")

# Cardinal axes points
ax1.scatter([1, 0, -1, 0], [0, 1, 0, -1], color="#c0392b", s=26, zorder=6, label="exact cardinal dirs.")
ax1.set_aspect("equal")
ax1.set_xlim(-1.12, 1.12)
ax1.set_ylim(-1.12, 1.12)
ax1.set_xlabel(r"$u_x$", fontsize=7.5)
ax1.set_ylabel(r"$u_y$", fontsize=7.5)
ax1.set_title("(a) Exact cardinal preservation vs. regular hexagon", fontsize=7.8, pad=4)
ax1.legend(frameon=False, fontsize=5.8, loc="lower left", bbox_to_anchor=(-0.03, -0.02))
ax1.grid(alpha=0.2, lw=0.4)

# Panel (b): Worst-case radial reach R_m vs edge budget m
ms = np.arange(4, 17)
R_card = np.cos(np.pi / (4.0 * (ms // 4)))
R_reg = np.cos(np.pi / ms)

ax2.step(ms, R_card, where="post", color="#c0392b", lw=1.5, label=r"4 cardinal axes exact: $\cos(\pi/(4\lfloor m/4\rfloor))$")
ax2.scatter(ms, R_card, color="#c0392b", s=16, zorder=5)
ax2.plot(ms, R_reg, color="#1f4e79", lw=1.2, ls="--", marker="o", ms=3, label=r"unpinned regular $m$-gon: $\cos(\pi/m)$")
ax2.annotate("plateau:\n$m=5,6,7$", xy=(6, R_card[2]), xytext=(5.5, 0.78),
             arrowprops=dict(arrowstyle="->", color="#666666", lw=0.6), fontsize=6.4, ha="center")
ax2.set_xticks(ms)
ax2.set_xlim(3.7, 16.3)
ax2.set_ylim(0.68, 1.005)
ax2.set_xlabel(r"edge budget $m$", fontsize=7.5)
ax2.set_ylabel(r"worst-case radial reach $R_m$", fontsize=7.5)
ax2.set_title("(b) Cardinal plateau vs. unpinned polygon bound", fontsize=7.8, pad=4)
ax2.legend(frameon=False, fontsize=6.2, loc="lower right")
ax2.grid(alpha=0.22, lw=0.4)

fig.tight_layout(pad=0.8)
out = Path(__file__).resolve().parent.parent / "fig1_friction_polygons.pdf"
fig.savefig(out, format="pdf")
print("WROTE:", out, out.stat().st_size)
