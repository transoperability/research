"""Generate 300 DPI comparison figure for sampled zero-order-hold damping vs.
the causal implicit midpoint torque rule (I=0.1, k=50, d=2, q0=1, v0=0).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def simulate(mode, h, n_steps, I=0.1, k=50.0, d=2.0, q0=1.0, v0=0.0):
    q, v = q0, v0
    ts = [0.0]
    Es = [0.5 * I * v * v + 0.5 * k * q * q]
    for step in range(1, n_steps + 1):
        if mode == "zoh_pd":
            u = -k * q - d * v
        elif mode == "midpoint_d":
            denom = 1.0 + k * h * h / (4.0 * I) + d * h / (2.0 * I)
            u = -(k * (q + 0.5 * h * v) + d * v) / denom
        elif mode == "midpoint_0":
            denom = 1.0 + k * h * h / (4.0 * I)
            u = -(k * (q + 0.5 * h * v)) / denom
        else:
            raise ValueError(mode)
        q = q + h * v + 0.5 * h * h * u / I
        v = v + h * u / I
        ts.append(step * h)
        Es.append(0.5 * I * v * v + 0.5 * k * q * q)
    return np.array(ts), np.array(Es)


plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.7,
    "grid.color": "#CBD5E1",
    "grid.linewidth": 0.5,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.75), dpi=300)

# Panel (a): one-step energy gain from rest vs step size h (exact analytic formula)
hs = np.logspace(-3, -1, 200)
I, k, q0 = 0.1, 50.0, 1.0
de_rest = (k ** 3) * (hs ** 4) * (q0 ** 2) / (8.0 * I * I)
ax1.loglog(hs * 1000.0, de_rest, color="#DC2626", linewidth=1.4, label=r"$\Delta E = \frac{k^3 h^4 q^2}{8 I^2}$")
ax1.scatter([2.5], [1.0 / 16384.0], color="#991B1B", s=36, zorder=5)
ax1.annotate(
    r"400 Hz: $\frac{1}{16384}\,$J",
    xy=(2.5, 1.0 / 16384.0),
    xytext=(5.0, 2.5e-5),
    arrowprops=dict(arrowstyle="->", color="#7F1D1D", lw=0.8),
    fontsize=7.6,
    color="#7F1D1D",
)
ax1.set_title(r"(a) Start-from-rest ZOH energy gain", fontsize=9.4, pad=6)
ax1.set_xlabel(r"Step size $h$ (ms)", fontsize=9)
ax1.set_ylabel(r"One-step $\Delta E$ (J)", fontsize=9)
ax1.grid(True, which="major")
ax1.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white", edgecolor="none")

# Panel (b): multi-step energy trajectory at coarse step h = 1/20 s (50 ms)
t_zoh, E_zoh = simulate("zoh_pd", h=1.0 / 20.0, n_steps=20)
t_mid, E_mid = simulate("midpoint_d", h=1.0 / 20.0, n_steps=20)
t_con, E_con = simulate("midpoint_0", h=1.0 / 20.0, n_steps=20)
ax2.plot(t_zoh, E_zoh, color="#DC2626", marker="o", markersize=2.8, linewidth=1.1, label=r"Start-state ZOH ($d=2$)")
ax2.plot(t_con, E_con, color="#475569", linestyle="--", linewidth=1.1, label=r"Implicit midpoint ($d=0$)")
ax2.plot(t_mid, E_mid, color="#1D4ED8", marker="s", markersize=2.6, linewidth=1.2, label=r"Implicit midpoint ($d=2$)")
ax2.set_title(r"(b) Energy trajectory ($h = 50\,$ms)", fontsize=9.4, pad=6)
ax2.set_xlabel(r"Time $t$ (s)", fontsize=9)
ax2.set_ylabel(r"Mechanical energy $E$ (J)", fontsize=9)
ax2.set_yscale("log")
ax2.grid(True, which="major", axis="y")
ax2.legend(loc="lower left", fontsize=7.2, frameon=True, facecolor="white", edgecolor="none", framealpha=0.9)

plt.tight_layout(w_pad=1.6)
fig.savefig("paper/figures/fig_energy_comparison.png", dpi=300, bbox_inches="tight")
print("FIG_SAVED")
