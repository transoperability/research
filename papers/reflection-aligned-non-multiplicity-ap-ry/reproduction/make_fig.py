#!/usr/bin/env python3
"""Generate publication-quality two-panel figure for REFALIGNNM."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "mathtext.fontset": "stix",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

NAVY = "#1B365D"
TEAL = "#0D7377"
ORANGE = "#C05621"
SLATE = "#64748B"

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)
fig.patch.set_facecolor("white")

# --- Panel (a): Non-multiplicity excess leap across d = 6..18 ---
ds = np.arange(6, 19)
mult_ceil = (ds**2 - 4 * ds + 1) // 3
refaligned_nm = np.array([1 if d == 6 else (d**2 - 6 * d + 6) // 3 for d in ds])

# Exact prior best non-multiplicity excess: max of [10] (floor((d^2-6d+5)/4) for d>=7)
# and [11] (2hs + s^2 - 1 at d = 5 + h + 2s, h >= 1, s >= 1) across d = 6..18.
prior_nm = []
for d in ds:
    val = 0
    if d >= 7:
        val = max(val, (d * d - 6 * d + 5) // 4)
    for s in range(1, d):
        h = d - 5 - 2 * s
        if h >= 1:
            val = max(val, 2 * h * s + s * s - 1)
    prior_nm.append(val)
prior_nm = np.array(prior_nm)
if not np.array_equal(prior_nm, np.array([0, 3, 5, 8, 11, 15, 19, 24, 29, 35, 41, 48, 55])):
    raise RuntimeError(f"Unexpected prior_nm values: {prior_nm.tolist()}")

ax1.plot(ds, mult_ceil, color=SLATE, lw=1.4, ls="--", zorder=2,
         label=r"Universal mult. height-2 ceiling $\lfloor(d^2-4d+1)/3\rfloor$")
ax1.plot(ds, refaligned_nm, color=NAVY, lw=2.0, marker="o", ms=4.5, zorder=4,
         label=r"New $\mathcal{R}_{h,k}$: $\lfloor(d^2-6d+6)/3\rfloor$ ($d \geq 7$)")
ax1.plot(ds, prior_nm, color=TEAL, lw=1.5, ls="-.", marker="s", ms=3.8, zorder=3,
         label=r"Prior best non-mult. (2026)")

ax1.fill_between(ds, prior_nm, refaligned_nm, color=ORANGE, alpha=0.10, zorder=1)
ax1.annotate("Linear-term gain:\ncloses $2/3$ of gap\nto mult. ceiling",
             xy=(14, 34), xytext=(7.2, 48),
             fontsize=8.0, color=ORANGE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ORANGE, alpha=0.92, lw=0.7),
             arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0, connectionstyle="arc3,rad=-0.15"))

ax1.set_title("(a) Non-Multiplicity Excess Leap ($6 \\leq d \\leq 18$)")
ax1.set_xlabel("Ap\u00e9ry drop $d$")
ax1.set_ylabel("Non-multiplicity excess $t(S) - e(S)$")
ax1.set_xticks(range(6, 19, 2))
ax1.set_ylim(-2, 92)
ax1.grid(True, alpha=0.25, ls=":")
ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#E2E8F0")

# --- Panel (b): Zoom on Low-Drop Threshold Improvements (d = 6..11) ---
ds_z = np.arange(6, 12)
ref_z = np.array([1, 4, 7, 11, 15, 20])
prior_z = np.array([0, 3, 5, 8, 11, 15])
super_z = ds_z - 2

ax2.axhline(0, color="#94A3B8", lw=1.0, ls=":", zorder=1)
ax2.plot(ds_z, super_z, color=SLATE, lw=1.5, ls="--", zorder=2,
         label=r"Super-linear threshold $t - e = d - 2$")
ax2.plot(ds_z, prior_z, color=TEAL, lw=1.5, ls="-.", marker="s", ms=4.5, zorder=3,
         label=r"Prior best non-mult. excess")
ax2.plot(ds_z, ref_z, color=NAVY, lw=2.0, marker="o", ms=5.5, zorder=4,
         label=r"New $\mathcal{R}_{h,k}$ (exact $O(m^2)$ verified)")

ax2.scatter([6], [1], color=ORANGE, marker="*", s=175, zorder=6, edgecolors=NAVY, linewidths=0.6)
ax2.scatter([8], [7], color=ORANGE, marker="D", s=65, zorder=6, edgecolors=NAVY, linewidths=0.6)

ax2.annotate("$d=6$: $t-e=1 > 0$\n($m=16, \\mu=15$)",
             xy=(6.03, 1.25), xytext=(6.15, 9.2),
             fontsize=8.0, color=ORANGE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=ORANGE, alpha=0.92, lw=0.7),
             arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0, connectionstyle="arc3,rad=0.12"))

ax2.annotate("$d=8$: $t-e=7 > d-2=6$\n($m=40, \\mu=39$, super-linear)",
             xy=(8.02, 7.2), xytext=(8.15, 1.0),
             fontsize=7.9, color=ORANGE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=ORANGE, alpha=0.92, lw=0.7),
             arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0, connectionstyle="arc3,rad=-0.15"))

ax2.set_title("(b) Low-Drop Witnesses: Positive ($d = 6$) and Super-Linear ($d = 8$)")
ax2.set_xlabel("Ap\u00e9ry drop $d$")
ax2.set_ylabel("Non-multiplicity excess $t(S) - e(S)$")
ax2.set_xticks(range(6, 12))
ax2.set_ylim(-1.2, 23)
ax2.grid(True, alpha=0.25, ls=":")
ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#E2E8F0")

plt.tight_layout(w_pad=2.2)
fig.savefig("fig_refalignnm.pdf", bbox_inches="tight")
fig.savefig("fig_refalignnm.png", bbox_inches="tight", dpi=300)
print("SAVED fig_refalignnm.pdf and fig_refalignnm.png")
