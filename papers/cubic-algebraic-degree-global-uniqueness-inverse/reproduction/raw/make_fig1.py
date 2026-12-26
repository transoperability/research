from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_outer_inverse.pdf"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
    plt.rcParams.update({"font.size": 7.5, "axes.linewidth": 0.7})

    # Panel (a): Cubic P(t) for W2 (a=1, b=2, x=5, theta=1/2) on [d/2, d]
    d = 1.5
    v = 3.5
    g = 11.0
    t = np.linspace(0.55, 1.55, 300)
    P = d * t**3 - 3 * v * t**2 + (3 * d * v - g) * t + (d * g - v**2)

    ax1.axhline(0, color="#555555", linewidth=0.7, linestyle="--")
    ax1.axvspan(d / 2, d, color="#dce8f5", alpha=0.55, label=r"Feasible $(d/2, d)$")
    ax1.plot(t, P, color="#1f4e79", linewidth=1.6, label=r"$P(t)$ at $\mathrm{W2}$")
    ax1.scatter([1.0], [0.0], color="#c0392b", zorder=5, s=26, label=r"Unique root $a = 1$")
    ax1.scatter([d], [-(v - d**2) * (v + d**2)], color="#2c3e50", zorder=5, s=18)
    ax1.annotate(r"$P'(1) = -\frac{47}{4} < 0$", xy=(1.0, 0.0), xytext=(0.66, -4.4),
                 fontsize=6.5, color="#c0392b",
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.7))
    ax1.set_title("(a) Strictly Concave Cubic $P(t)$ on $[d/2, d]$", fontsize=7.8, pad=4)
    ax1.set_xlabel("$t$", fontsize=7.5)
    ax1.set_ylabel("$P(t)$", fontsize=7.5)
    ax1.set_ylim(-8.5, 4.5)
    ax1.legend(loc="upper right", fontsize=6.0, frameon=True)
    ax1.grid(alpha=0.25, linewidth=0.5)

    # Panel (b): Concave quadratic f(d) = -P'(a) across d in [d1, d0] for (a,b,x) = (1,2,5)
    a, b, x = 1.0, 2.0, 5.0
    s1 = b + x
    d1 = 2 * a * b / (a + b)
    d0 = 2 * a * x / (a + x)
    ds = np.linspace(d1, d0, 200)
    vs = s1 * (ds - a) + 2 * a * ds - 3 * a**2
    gs = s1 * (vs - a * ds) - 2 * a**2 * ds
    fs = -(3 * ds * a**2 - 6 * vs * a + 3 * ds * vs - gs)

    ax2.plot(ds, fs, color="#1f4e79", linewidth=1.6, label=r"$f(d) = -P'(a)$")
    ax2.scatter([d1, d0], [a * b * (b - a), a * x * (x - a)], color="#27ae60", zorder=5, s=22,
                label=r"Endpoints $ab(b{-}a),\, ax(x{-}a)$")
    ax2.scatter([1.5], [11.75], color="#c0392b", zorder=5, s=24, label=r"$\mathrm{W2}$ ($47/4$)")
    ax2.axhline(0, color="#555555", linewidth=0.7, linestyle="--")
    ax2.set_title("(b) Concave Endpoint Certificate on $[d_1, d_0]$", fontsize=7.8, pad=4)
    ax2.set_xlabel("$d = 2ap_1$", fontsize=7.5)
    ax2.set_ylabel("$-P'(a)$", fontsize=7.5)
    ax2.legend(loc="upper left", fontsize=6.0, frameon=True)
    ax2.grid(alpha=0.25, linewidth=0.5)

    plt.tight_layout(pad=0.9)
    fig.savefig(out_pdf, format="pdf", bbox_inches="tight")
    print(f"WROTE {out_pdf.name} {out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
