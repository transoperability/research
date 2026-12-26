#!/usr/bin/env python3
"""Generate publication-grade 2-panel figure for SELF-25357858-DROPTYPECEIL."""

import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

# --- Panel (a): (e, t) Rigidity Landscape at d = 1, 2, 3 ---
e_vals = np.linspace(2, 11, 200)

# Shaded odd-m Drop-2 band: e - 2 <= t <= e - 1
ax1.fill_between(e_vals, np.maximum(1, e_vals - 2), e_vals - 1,
                 color="#3b82f6", alpha=0.14,
                 label="Drop-2 odd-$m$ band ($t+1 \\leq e \\leq t+2$)")

# Exact lines
ax1.plot(e_vals, e_vals - 1, color="#1d4ed8", lw=1.8, ls="-",
         label="Drop-1 exact ($t = e - 1$) & odd Drop-2 cap")
ax1.plot(e_vals, e_vals, color="#d97706", lw=1.8, ls="--",
         label="Drop-2 universal cap ($t = e$, even midline)")
ax1.plot(e_vals, e_vals + 1, color="#dc2626", lw=1.8, ls=":",
         label="Drop-3 universal cap ($t = e + 1$)")

# Explicit extremizer families F_{k,1} (d=2, t=e) and H_{k,1} (d=3, t=e+1)
ks = np.arange(4, 11)
ax1.scatter(ks, ks, color="#d97706", edgecolor="#78350f", s=38, zorder=5,
            marker="o", label="$F_{k,\\ell}$ ($d=2, t=e$, $k \\geq 4$)")
ax1.scatter(ks, ks + 1, color="#dc2626", edgecolor="#7f1d1d", s=42, zorder=5,
            marker="s", label="$H_{k,\\ell}$ ($d=3, t=e+1$, $k \\geq 4$)")

# Herzog threshold at e = 3 (t <= 2)
ax1.axvline(3, color="#6b7280", lw=0.9, ls="-.")
ax1.annotate("Herzog $e=3 \\Rightarrow t \\leq 2$\n($k \\geq 4$ sharp)",
             xy=(3, 2.0), xytext=(2.15, 6.2),
             fontsize=7.8, color="#374151",
             arrowprops=dict(arrowstyle="->", color="#6b7280", lw=0.8))

ax1.set_xlim(1.8, 10.7)
ax1.set_ylim(0.5, 11.7)
ax1.set_xlabel("Embedding dimension $e(S)$")
ax1.set_ylabel("Type $t(S)$")
ax1.set_title("(a) Exact Type Ceilings & Extremizers ($d = 1, 2, 3$)")
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#d1d5db")

# --- Panel (b): Universal Drop-d Type Excess Ceiling vs. Drop d ---
ds = np.arange(1, 9)
excess_bound = np.array([-1 + max(d - 1, (d - 1) * (d - 2) // 2) for d in ds])
linear_ref = ds - 2  # -1 + (d - 1)

ax2.plot(ds, excess_bound, color="#0f766e", lw=2.0, marker="o", markersize=5.5,
         label="Universal ceiling: $t - e \\leq -1 + \\max(d-1, (d-1)(d-2)/2)$")
ax2.plot(ds, linear_ref, color="#64748b", lw=1.2, ls="--",
         label="Linear regime ($d \\leq 4$): $t - e \\leq d - 2$")

# Exact gF <= 18 census maxima for d = 1, 2, 3, 4
census_d = np.array([1, 2, 3, 4])
census_max = np.array([-1, 0, 1, 1])
ax2.scatter(census_d, census_max, color="#dc2626", edgecolor="#7f1d1d",
            s=65, marker="D", zorder=6,
            label="Exhaustive $g_F \\leq 18$ census max ($11{,}373$ pairs)")

# Annotate transition d=4 -> d=5 and d=3 asymmetry
ax2.annotate("Drop-3: $e(S)$ collapses to $\\infty$,\nbut $t(S) \\leq e(S) + 1$ holds!",
             xy=(3, 1), xytext=(1.1, 8.8),
             fontsize=7.9, color="#991b1b",
             bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec="#fca5a5", lw=0.8),
             arrowprops=dict(arrowstyle="->", color="#dc2626", lw=0.9))

ax2.annotate("Quadratic onset ($d \\geq 5$):\n$(d-1)(d-2)/2$ dominates $d - 1$",
             xy=(5, 5), xytext=(2.6, 14.2),
             fontsize=7.9, color="#115e59",
             bbox=dict(boxstyle="round,pad=0.3", fc="#f0fdfa", ec="#5eead4", lw=0.8),
             arrowprops=dict(arrowstyle="->", color="#0f766e", lw=0.9))

ax2.set_xlim(0.6, 8.4)
ax2.set_ylim(-2.5, 23.8)
ax2.set_xticks(ds)
ax2.set_xlabel("Exact positive syzygy-box Ap\u00e9ry drop $d = d_m(S)$")
ax2.set_ylabel("Maximum type excess $t(S) - e(S)$")
ax2.set_title("(b) Universal Quadratic-in-$d$ Type Rigidity ($d \\geq 1$)")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#d1d5db")

plt.tight_layout(pad=1.2)
fig.savefig("fig_droptypeceil.pdf", bbox_inches="tight")
fig.savefig("fig_droptypeceil.png", dpi=220, bbox_inches="tight")
print("Saved fig_droptypeceil.pdf and fig_droptypeceil.png")
