#!/usr/bin/env python3
"""Generate Figure 1 for van-de-vusse-reactors: Van de Vusse CSTR yield, SOS deficit, and global CSTR-vs-PFR crossover."""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10.5,
    "axes.titlesize": 11,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 300,
})


def y_cstr(x, alpha, beta):
    u = 1.0 - x
    d = alpha * x + u + beta * u * u
    return u * x / d


def integrate_pfr(x_grid, alpha, beta):
    # RK4 integration of dP/dX = (u - alpha*P) / (u*(1 + beta*u)), u = 1 - X, P(0)=0
    p_vals = np.zeros_like(x_grid)
    for i in range(1, len(x_grid)):
        x0 = x_grid[i - 1]
        h = x_grid[i] - x0
        p0 = p_vals[i - 1]

        def rhs(x_val, p_val):
            u = max(1.0 - x_val, 1e-12)
            return (u - alpha * p_val) / (u * (1.0 + beta * u))

        k1 = rhs(x0, p0)
        k2 = rhs(x0 + 0.5 * h, p0 + 0.5 * h * k1)
        k3 = rhs(x0 + 0.5 * h, p0 + 0.5 * h * k2)
        k4 = rhs(x0 + h, p0 + h * k3)
        p_vals[i] = p0 + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return p_vals


def main():
    x_grid = np.linspace(0.0, 0.995, 600)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), constrained_layout=True)

    # Panel (a): CSTR yield & SOS peak + iso-yield pairing for alpha=1, beta=3 (p=1, q=2)
    alpha_a, beta_a = 1.0, 3.0
    yc_a = y_cstr(x_grid, alpha_a, beta_a)
    u_star = 1.0 / 3.0
    x_star = 1.0 - u_star
    y_max = 1.0 / 6.0
    # Iso-yield pair: w1 = 1/4 -> u1 = 1/5 (X1 = 4/5), w2 = 1/(4*1/4)=1 -> u2 = 1/2 (X2 = 1/2)
    x1_iso, x2_iso = 0.8, 0.5
    y_iso = y_cstr(x1_iso, alpha_a, beta_a)

    ax1.plot(x_grid, yc_a, color="#1f4e79", lw=2.2, label=r"$Y_{\mathrm{CSTR}}(X)$ ($\alpha=1, \beta=3$)")
    ax1.axhline(y_max, color="#7f7f7f", ls="--", lw=1.0, label=r"$Y_{\mathrm{CSTR,max}} = 1/6$")
    ax1.scatter([x_star], [y_max], color="#c0392b", zorder=5, s=42)
    ax1.annotate(r"$(X^*, Y_{\max}) = (2/3, 1/6)$", xy=(x_star, y_max), xytext=(0.35, 0.175),
                 fontsize=8.5, color="#c0392b")
    ax1.plot([x2_iso, x1_iso], [y_iso, y_iso], color="#d35400", ls=":", lw=1.5)
    ax1.scatter([x2_iso, x1_iso], [y_iso, y_iso], color="#d35400", zorder=5, s=36,
                label=r"Iso-yield pair ($w_1 w_2 = 1/4$)")
    ax1.set_title(r"(a) CSTR Peak Yield, SOS Deficit, & Iso-Yield Pairing")
    ax1.set_xlabel(r"Conversion $X = 1 - u$")
    ax1.set_ylabel(r"Intermediate Yield $Y$")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 0.21)
    ax1.grid(True, alpha=0.25, lw=0.6)
    ax1.legend(loc="lower center", frameon=True, framealpha=0.92)

    # Panel (b): Global CSTR vs PFR yield comparison (beta > alpha vs beta <= alpha)
    # Regime 1: alpha=1/4, beta=9/16 (beta > alpha)
    a1, b1 = 0.25, 9.0 / 16.0
    yc1 = y_cstr(x_grid, a1, b1)
    yp1 = integrate_pfr(x_grid, a1, b1)
    diff1 = yc1 - yp1
    idx_cross = np.where((x_grid[:-1] > 0.2) & (diff1[:-1] >= 0) & (diff1[1:] < 0))[0][0]
    x_cross = x_grid[idx_cross]
    y_cross = yc1[idx_cross]

    # Regime 2: alpha=1, beta=1 (beta = alpha)
    a2, b2 = 1.0, 1.0
    yc2 = y_cstr(x_grid, a2, b2)
    yp2 = integrate_pfr(x_grid, a2, b2)

    ax2.plot(x_grid, yc1, color="#1f4e79", lw=2.1, label=r"CSTR ($\alpha=1/4, \beta=9/16$)")
    ax2.plot(x_grid, yp1, color="#1f4e79", lw=2.0, ls="--", label=r"PFR ($\alpha=1/4, \beta=9/16$)")
    ax2.scatter([x_cross], [y_cross], color="#c0392b", zorder=5, s=42)
    ax2.annotate(rf"Unique crossing $X_\times \approx {x_cross:.2f}$",
                 xy=(x_cross, y_cross), xytext=(x_cross - 0.30, y_cross - 0.08),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0),
                 fontsize=8.5, color="#c0392b")

    ax2.plot(x_grid, yc2, color="#27ae60", lw=1.9, label=r"CSTR ($\alpha=\beta=1$)")
    ax2.plot(x_grid, yp2, color="#27ae60", lw=1.9, ls="--", label=r"PFR ($\alpha=\beta=1$)")

    ax2.set_title(r"(b) Global CSTR-vs.-PFR Yield & Unique Crossing")
    ax2.set_xlabel(r"Conversion $X = 1 - u$")
    ax2.set_ylabel(r"Intermediate Yield $Y$")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 0.56)
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, ncol=1)

    fig.savefig("fig1_van_de_vusse.pdf")
    fig.savefig("fig1_van_de_vusse.png")
    print("Figure 1 saved successfully; x_cross ~", round(float(x_cross), 4))


if __name__ == "__main__":
    main()
