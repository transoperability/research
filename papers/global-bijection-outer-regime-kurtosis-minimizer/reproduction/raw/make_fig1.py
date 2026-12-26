from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_outer_bijection.pdf"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
    plt.rcParams.update({"font.size": 7.5, "axes.linewidth": 0.7})

    # Panel (a): Outer cone slice at d = 1 in (u = v/d^2, S^2) showing exact bijection boundary
    u = np.linspace(1.001, 2.6, 300)
    s2_bdry = 4.0 * (u - 1.0)
    ax1.fill_between(u, s2_bdry, 8.0, color="#dce8f5", alpha=0.65, label=r"Outer cone $\mathcal{C}_{\mathrm{out}} = \Psi(\mathcal{D})$")
    ax1.fill_between(u, 0.0, s2_bdry, color="#f5e6dc", alpha=0.55, label=r"Inner origin-atom regime")
    ax1.plot(u, s2_bdry, color="#1f4e79", linewidth=1.6, label=r"$S^2 = 4(v-d^2)/d^2$")
    ax1.scatter([4.0 / 3.0], [4.0 / 3.0], color="#c0392b", zorder=5, s=26, label=r"Merger $(4/3, 4/3)$")
    # Plot W1, W2, W3 in (u, S^2)
    pts = [
        ("W1", 21.0 / 9.0, 9.1438),
        ("W2", 14.0 / 9.0, 2.8222),
        ("W3", 37.0 / 27.0, 1.5607),
    ]
    for name, uu, ss in pts:
        if ss <= 7.8:
            ax1.scatter([uu], [ss], color="#2c3e50", zorder=6, s=16)
            dx, dy = (-0.11, 0.48) if name == "W3" else (0.04, 0.25)
            ax1.annotate(name, xy=(uu, ss), xytext=(uu + dx, ss + dy), fontsize=6.2, color="#2c3e50")
    ax1.set_title(r"(a) Exact Bijection onto Outer Cone $\mathcal{C}_{\mathrm{out}}$", fontsize=7.8, pad=4)
    ax1.set_xlabel(r"$u = v / d^2$", fontsize=7.5)
    ax1.set_ylabel(r"$S^2 = \gamma^2 / v^3$", fontsize=7.5)
    ax1.set_xlim(1.0, 2.55)
    ax1.set_ylim(0.0, 7.5)
    ax1.legend(loc="upper left", fontsize=5.8, frameon=True)
    ax1.grid(alpha=0.25, linewidth=0.5)

    # Panel (b): Sign-change bracket P(t; gamma) for S3 (merger point d=3/2, v=3, g_b=6, delta=1 -> g=7)
    d, v, gb, g = 1.5, 3.0, 6.0, 7.0
    t = np.linspace(0.75, 1.55, 300)
    P_gb = d * t**3 - 3 * v * t**2 + (3 * d * v - gb) * t + (d * gb - v**2)
    P_g = d * t**3 - 3 * v * t**2 + (3 * d * v - g) * t + (d * g - v**2)

    ax2.axhline(0, color="#555555", linewidth=0.7, linestyle="--")
    ax2.plot(t, P_gb, color="#7f8c8d", linewidth=1.2, linestyle="--", label=r"$P(t;\,\gamma_{\mathrm{bdry}}=6)$")
    ax2.plot(t, P_g, color="#1f4e79", linewidth=1.6, label=r"$P(t;\,\gamma=7)$")
    ax2.scatter([1.0], [0.0], color="#7f8c8d", zorder=5, s=18)
    ax2.scatter([1.0], [0.5], color="#27ae60", zorder=5, s=22, label=r"$P(a_{\mathrm{bdry}};\gamma) = (d-a_{\mathrm{bdry}})\delta$")
    ax2.scatter([1.5], [-3.9375], color="#c0392b", zorder=5, s=22, label=r"$P(d;\gamma) < 0$")
    ax2.set_title(r"(b) Bracket Lifting $P(a_{\mathrm{bdry}};\,\gamma) > 0$ at $\mathrm{S3}$", fontsize=7.8, pad=4)
    ax2.set_xlabel("$t$", fontsize=7.5)
    ax2.set_ylabel(r"$P(t;\,\gamma)$", fontsize=7.5)
    ax2.set_ylim(-4.5, 1.6)
    ax2.legend(loc="lower left", fontsize=5.8, frameon=True)
    ax2.grid(alpha=0.25, linewidth=0.5)

    plt.tight_layout(pad=0.9)
    fig.savefig(out_pdf, format="pdf", bbox_inches="tight")
    print(f"WROTE {out_pdf.name} {out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
