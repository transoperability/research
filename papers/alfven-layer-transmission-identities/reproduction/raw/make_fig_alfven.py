#!/usr/bin/env python3
"""Generate publication figure fig_alfven_transmission.pdf for the Alfvén layer note."""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.07, right=0.98, top=0.89, bottom=0.15)

# Panel (a): Single constant-gradient layer transmission T_1(w) = 1/(1 + S^2)
r_vals = np.linspace(0.01, 3.5, 1000)

def T_single(r_arr, dtau):
    out = np.empty_like(r_arr)
    for i, r in enumerate(r_arr):
        if abs(r - 1.0) < 1e-6:
            S = dtau
        elif r > 1.0:
            sig = math.sqrt(r * r - 1.0)
            S = math.sin(sig * dtau) / sig
        else:
            kap = math.sqrt(1.0 - r * r)
            S = math.sinh(kap * dtau) / kap
        out[i] = 1.0 / (1.0 + S * S)
    return out

for dtau, col, lbl in [
    (1.0, "#1f77b4", r"$\Delta\tau = 1.0$"),
    (1.7, "#c0392b", r"$\Delta\tau = 1.7$"),
]:
    y = T_single(r_vals, dtau)
    ax1.plot(r_vals, y, color=col, lw=1.8, label=lbl)
    t_cut = 1.0 / (1.0 + dtau * dtau)
    ax1.plot(1.0, t_cut, "o", color=col, ms=5.0, zorder=5)

ax1.axvline(1.0, color="#666666", ls="--", lw=0.9)
ax1.annotate(
    r"$\mathcal{T}_1(|\omega_c|)=1/2$",
    xy=(1.0, 0.5), xytext=(0.12, 0.62),
    fontsize=8.3, color="#1f77b4",
    arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=0.8),
)
ax1.annotate(
    r"$\mathcal{T}_1(|\omega_c|)=100/389$",
    xy=(1.0, 100.0 / 389.0), xytext=(1.26, 0.24),
    fontsize=8.3, color="#c0392b",
    arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.8),
)
ax1.text(0.45, 0.90, "Evanescent\n($\\omega < |\\omega_c|$)", ha="center", va="top", fontsize=7.8, color="#555555")
ax1.text(2.25, 0.52, "Propagating ($\\omega > |\\omega_c|$)", ha="center", va="bottom", fontsize=7.8, color="#555555")
ax1.set_xlim(0.0, 3.5)
ax1.set_ylim(0.0, 1.04)
ax1.set_xlabel(r"Normalized frequency $\omega / |\omega_c|$")
ax1.set_ylabel(r"Transmission $\mathcal{T}_1(\omega)$")
ax1.set_title(r"(a) Smooth single-layer transmission through $\omega = |\omega_c|$")
ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, ls=":", lw=0.5, alpha=0.6)

# Panel (b): Symmetric tent at shared cutoff vs. single layer & monotone 2-layer
tau_vals = np.linspace(0.0, 2.0, 600)
t_tent = 1.0 / (1.0 + 4.0 * tau_vals ** 4)
t_single_cut = 1.0 / (1.0 + tau_vals ** 2)
t_mono2_cut = 1.0 / (1.0 + 4.0 * tau_vals ** 2)

ax2.plot(tau_vals, t_tent, color="#2c3e50", lw=2.0, label=r"Symmetric tent: $1/(1+4\tau^4)$")
ax2.plot(tau_vals, t_single_cut, color="#1f77b4", lw=1.5, ls="--", label=r"Single layer: $1/(1+\tau^2)$")
ax2.plot(tau_vals, t_mono2_cut, color="#d35400", lw=1.5, ls=":", label=r"Monotone 2-layer: $1/(1+4\tau^2)$")

ax2.plot(0.5, 0.8, "s", color="#1f77b4", ms=4.8, zorder=5)
ax2.plot(1.0, 0.2, "^", color="#d35400", ms=5.2, zorder=5)

ax2.annotate(
    r"Crossing $\tau = 1/2$, $\mathcal{T}=4/5$",
    xy=(0.5, 0.8), xytext=(0.06, 0.50),
    fontsize=8.1, color="#1f77b4",
    arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=0.8),
)
ax2.annotate(
    r"Crossing $\tau = 1$, $\mathcal{T}=1/5$",
    xy=(1.0, 0.2), xytext=(1.12, 0.48),
    fontsize=8.1, color="#d35400",
    arrowprops=dict(arrowstyle="->", color="#d35400", lw=0.8),
)
ax2.set_xlim(0.0, 2.0)
ax2.set_ylim(0.0, 1.04)
ax2.set_xlabel(r"Per-layer dimensionless thickness $\tau$")
ax2.set_ylabel(r"Cutoff transmission $\mathcal{T}(|\omega_c|)$")
ax2.set_title(r"(b) Symmetric tent vs. single and monotone layers at $|\omega_c|$")
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, ls=":", lw=0.5, alpha=0.6)

fig.savefig("work_om33_rc1/rc1/fig_alfven_transmission.pdf")
print("Saved work_om33_rc1/rc1/fig_alfven_transmission.pdf")
