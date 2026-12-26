"""Generate vector PDF showing certified log-space polygons for T4, T5, and T6."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verify_reversible_limit_cycles import CERTIFICATES


def main():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.15))
    colors = ["#2b5c8f", "#c95b2a", "#2f7d57", "#7c4d9b", "#b58918", "#a8384a", "#3b8299"]

    for ax, cert in zip(axes, CERTIFICATES):
        name = cert["name"]
        deg = cert["deg"]
        polys = cert["polys"]
        centers = cert["centers"]
        reps = cert["reps"]

        D = cert["denom_scale"]
        for k, (poly, ctr, rmon) in enumerate(zip(polys, centers, reps)):
            c = colors[k % len(colors)]
            spoly = [(p[0] / D, p[1] / D) for p in poly]
            sx, sy = ctr[0] / D, ctr[1] / D
            patch = MplPolygon(spoly, closed=True, facecolor=c, alpha=0.18, edgecolor=c, linewidth=1.35)
            ax.add_patch(patch)
            ax.plot(sx, sy, marker="o", color=c, markersize=4.0, zorder=5)
            ax.annotate(
                f"$x^{rmon[0]}y^{rmon[1]}$",
                xy=(sx, sy),
                xytext=(3, 3),
                textcoords="offset points",
                fontsize=6.8,
                color="#1f2933",
            )

        all_x = [p[0] / D for poly in polys for p in poly]
        all_y = [p[1] / D for poly in polys for p in poly]
        pad_x = 0.14 * (max(all_x) - min(all_x))
        pad_y = 0.14 * (max(all_y) - min(all_y))
        ax.set_xlim(min(all_x) - pad_x, max(all_x) + pad_x)
        ax.set_ylim(min(all_y) - pad_y, max(all_y) + pad_y)
        ax.set_title(
            f"${name}$ ($d={deg}$, {len(reps)} ovals $\\Rightarrow H_{{a,r}}^c({deg+1})\\geq {len(reps)}$)",
            fontsize=9.0,
            pad=6,
        )
        ax.set_xlabel("$U = \\log_2 x$", fontsize=8.0)
        ax.set_ylabel("$V = \\log_2 y$", fontsize=8.0)
        ax.tick_params(labelsize=7.0)
        ax.grid(True, linestyle=":", linewidth=0.5, alpha=0.55)

    plt.tight_layout(w_pad=1.6)
    out_path = Path(__file__).resolve().parent.parent / "fig1_tropical_polygons.pdf"
    fig.savefig(out_path, format="pdf", bbox_inches="tight")
    print(f"WROTE {out_path}")


if __name__ == "__main__":
    main()
