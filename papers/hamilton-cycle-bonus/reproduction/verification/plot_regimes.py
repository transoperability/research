"""Draw the regions in the p, epsilon plane from the two theorem bounds."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    out = Path(__file__).resolve().parent.parent / "paper" / "half-set-regimes.pdf"
    matplotlib.rcParams.update({
        "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif",
        "pdf.fonttype": 42, "axes.labelsize": 10, "font.size": 9,
        "axes.spines.top": False, "axes.spines.right": False,
    })
    p = np.linspace(0, 0.5, 501)
    lower = p * p / (1 - p)
    top = 0.58
    fig, ax = plt.subplots(figsize=(5.55, 2.94))
    ax.fill_between(p, 0, lower, color="#d7e8ee", zorder=1)
    ax.fill_between(p, lower, p, color="#f9f7f1", hatch="///",
                    edgecolor="#d2c6b6", linewidth=0, zorder=1)
    ax.fill_between(p, p, top, color="#e7decb", zorder=1)
    ax.axvspan(0.5, 1, facecolor="#d7e8ee", zorder=1)
    ax.plot(p, lower, color="#245366", lw=1, ls="--")
    ax.plot(p, p, color="#715323", lw=1.15)
    ax.vlines(.5, 0, .5, color="#245366", lw=1.1)
    ax.vlines(.5, .5, top, color="#715323", lw=1.1)
    ax.scatter([.5], [.5], color="#715323", s=18, zorder=3)
    ax.text(.19, .45, "At least " + r"$c_p\sqrt{n}$", ha="center", color="#513b17")
    ax.text(.74, .28, "Bounded for every tolerance", ha="center", color="#183e4c")
    ax.text(.392, .071, "Bounded", ha="center", color="#183e4c")
    ax.annotate("Open range", xy=(.285, .221), xytext=(.091, .268),
                arrowprops={"arrowstyle": "-", "color": "#6e5940", "lw": .75},
                color="#54452f", ha="center", va="bottom")
    ax.set(xlim=(0, 1), ylim=(0, top), xlabel=r"Exact density $p$",
           ylabel=r"Half-set tolerance $\epsilon$")
    ax.set_xticks([0, .25, .5, .75, 1], ["0", r"$1/4$", r"$1/2$", r"$3/4$", "1"])
    ax.set_yticks([0, .25, .5], ["0", r"$1/4$", r"$1/2$"])
    ax.tick_params(length=3)
    fig.subplots_adjust(left=.125, bottom=.2, right=.973, top=.97)
    fig.savefig(out, metadata={
        "Title": "The half-set regions", "Author": "Henry Chan Jung",
        "CreationDate": None, "ModDate": None,
    })


if __name__ == "__main__":
    main()
