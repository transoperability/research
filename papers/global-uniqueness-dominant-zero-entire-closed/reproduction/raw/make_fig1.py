from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def P4(z):
    return 1.0 - z - (1.0 / 3.0) * z**2 - 0.5 * z**3 - (4.0 / 15.0) * z**4


def H_approx(z, N=250):
    s = 1.0 - z - (1.0 / 3.0) * z**2
    zk = z**3
    for n in range(3, N + 1):
        s -= (4.0 / (n * n - 1.0)) * zk
        zk = zk * z
    return s


def Q_poly(x):
    return (26.0 / 45.0) + (2.0 / 3.0) * x + (238.0 / 45.0) * x**2 - (28.0 / 15.0) * x**3 - (64.0 / 15.0) * x**4


def main():
    theta = np.linspace(0.0, 2.0 * np.pi, 600)
    z = np.exp(1j * theta)
    p4_abs = np.abs(P4(z))
    h_abs = np.abs(H_approx(z, 250))

    x_grid = np.linspace(-1.0, 1.0, 400)
    q_vals = Q_poly(x_grid)

    # Exact Bernstein control points on [-1, 0] and [0, 1]
    bl_y = [14/5, 287/90, 152/135, 37/90, 26/45]
    bl_x = np.linspace(-1.0, 0.0, 5)
    br_y = [26/45, 67/90, 242/135, 293/90, 2/5]
    br_x = np.linspace(0.0, 1.0, 5)

    plt.rcParams.update({
        "font.size": 8.0,
        "axes.labelsize": 8.2,
        "axes.titlesize": 8.6,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 7.0,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
    accent = "#1F4E79"
    warm = "#C0392B"
    green = "#1E8449"
    gold = "#B7791F"

    ax1.plot(theta / np.pi, p4_abs, color=accent, lw=1.7, label=r"$|P_4(e^{i\theta})|$")
    ax1.plot(theta / np.pi, h_abs, color=green, lw=1.2, ls="-.", label=r"$|H(e^{i\theta})|$")
    ax1.axhline(0.9, color=warm, lw=1.35, ls="--", label=r"Tail bound $9/10 = 0.90$")
    ax1.fill_between(theta / np.pi, 0.9, p4_abs, color=accent, alpha=0.10, label=r"Rouché margin")
    ax1.set_title(r"(a) Unit-circle Rouché margin ($|z|=1$)", color=accent, fontweight="bold")
    ax1.set_xlabel(r"$\theta / \pi$")
    ax1.set_ylabel("Modulus")
    ax1.set_xlim(0.0, 2.0)
    ax1.set_ylim(0.5, 3.0)
    ax1.grid(True, alpha=0.22, lw=0.5)
    ax1.legend(frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc", loc="upper right")

    ax2.axhline(0.0, color="#444444", lw=0.8)
    ax2.plot(x_grid, q_vals, color=accent, lw=1.7, label=r"$Q(x) = |P_4|^2 - (9/10)^2$")
    ax2.plot(bl_x, bl_y, "o--", color=green, ms=4.5, lw=1.0, label=r"Bernstein on $[-1,0]$ (min $37/90$)")
    ax2.plot(br_x, br_y, "s--", color=gold, ms=4.5, lw=1.0, label=r"Bernstein on $[0,1]$ (min $2/5$)")
    ax2.set_title(r"(b) Certified Bernstein positivity of $Q(\cos\theta)$", color=accent, fontweight="bold")
    ax2.set_xlabel(r"$x = \cos\theta$")
    ax2.set_ylabel(r"$Q(x)$")
    ax2.set_xlim(-1.05, 1.05)
    ax2.set_ylim(-0.25, 3.75)
    ax2.grid(True, alpha=0.22, lw=0.5)
    ax2.legend(frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc", loc="upper center")

    fig.tight_layout(pad=0.85, w_pad=1.35)
    out = Path(__file__).resolve().parent / "fig1_closed_disk_rouche.png"
    fig.savefig(out, dpi=300)
    print(f"SAVED={out} BYTES={out.stat().st_size}")


if __name__ == "__main__":
    main()
