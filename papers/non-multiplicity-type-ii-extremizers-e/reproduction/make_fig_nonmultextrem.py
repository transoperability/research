#!/usr/bin/env python3
"""Generate publication-grade 2-panel figure for Non-Multiplicity Type II & Multi-Layer Type I Extremizers."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from verify_nonmultextrem import (
    build_N,
    build_T,
    compute_invariants,
    box_holes_exact,
    positive_box_solutions,
    cauchy_lorentz_gram_rank,
)

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "mathtext.fontset": "stix",
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)

# --- Panel A: Quadratic vs Linear Frobenius Depth Divergence at t = 4 ---
ds = [1, 2, 3, 4, 5]
gF_N = [(2 * d + 1) * (3 * (d + 1) + 1) for d in ds]
gF_T = [(2 * d - 1) * 7 + 3 for d in ds]
gF_S = [(2 * d + 1) * 4 for d in ds]

ax1.plot(
    ds, gF_N, marker="o", linewidth=2.1, markersize=6, color="#1B4F72",
    label=r"$N_{4,d}$ (Non-mult. Type II, $g_F = \Theta(t d^2)$)",
)
ax1.plot(
    ds, gF_T, marker="s", linewidth=1.9, markersize=5.5, color="#B03A2E",
    label=r"$T_{4,d}$ (Multi-layer Type I, $g_F = \Theta(t d)$)",
)
ax1.plot(
    ds, gF_S, marker="^", linewidth=1.8, markersize=5.5, color="#1E8449",
    linestyle="--",
    label=r"$S_{4,d}$ (Mult.-pivot Type II, $g_F = \Theta(t d)$)",
)

for d, y in zip(ds, gF_N):
    ax1.annotate(
        str(y), (d, y), textcoords="offset points", xytext=(0, 7),
        ha="center", fontsize=8, color="#1B4F72", fontweight="bold",
    )
for d, y in zip(ds, gF_T):
    xyoff = (12, -5) if d == 1 else (0, 7)
    ax1.annotate(
        str(y), (d, y), textcoords="offset points", xytext=xyoff,
        ha="center", fontsize=7.8, color="#B03A2E",
    )
for d, y in zip(ds, gF_S):
    xyoff = (-12, 5) if d == 1 else (0, -12)
    ax1.annotate(
        str(y), (d, y), textcoords="offset points", xytext=xyoff,
        ha="center", fontsize=7.8, color="#1E8449",
    )

ax1.set_title("A. Frobenius Depth Divergence at Fixed Type $t = 4$", pad=10, fontweight="bold")
ax1.set_xlabel(r"Layer Depth Parameter $d \in \{s, \ell\}$")
ax1.set_ylabel(r"Frobenius Number $g_F$")
ax1.set_xticks(ds)
ax1.set_xlim(0.7, 5.35)
ax1.set_ylim(0, 238)
ax1.grid(axis="y", linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#CCCCCC")

# --- Panel B: Exact Ceiling-Window Q-Rank Extinction Profile (N_{4,1} vs T_{2,2}) ---
# Compute exact Q-rank across the ceiling window [h_min - 2, h_max + 2] for N_{4,1} and T_{2,2}
gens_N, p_N, q_N, m_N = build_N(4, 1)
_, _, in_N = compute_invariants(gens_N)
V_N = (1, 1, 1, 4, 1, 1, 1)
_, _, holes_N = box_holes_exact(gens_N, V_N, in_N)
hmin_N, hmax_N = min(holes_N), max(holes_N)
hset_N = set(holes_N)
xs_N = list(range(hmin_N - 2, hmax_N + 3))
rks_N = [cauchy_lorentz_gram_rank(positive_box_solutions(gens_N, V_N, w)) for w in xs_N]
rel_N = [w - hmin_N for w in xs_N]

gens_T, a0_T, m_T = build_T(2, 2)
_, _, in_T = compute_invariants(gens_T)
V_T = (1, 3, 2, 1)
_, _, holes_T = box_holes_exact(gens_T, V_T, in_T)
hmin_T, hmax_T = min(holes_T), max(holes_T)
hset_T = set(holes_T)
xs_T = list(range(hmin_T - 2, hmax_T + 3))
rks_T = [cauchy_lorentz_gram_rank(positive_box_solutions(gens_T, V_T, w)) for w in xs_T]
rel_T = [w - hmin_T for w in xs_T]

# Plot shifted y-tracks or side-by-side step/stem bars for clean comparison
ax2.plot(
    rel_N, rks_N, marker="o", linewidth=1.8, markersize=5.2, color="#1B4F72",
    label=r"$N_{4,1}$ ($m=14$, $12$ holes, $V+e_3$)",
)
ax2.plot(
    rel_T, rks_T, marker="s", linewidth=1.8, markersize=5.2, color="#B03A2E",
    linestyle="--",
    label=r"$T_{2,2}$ ($m=11$, $9$ holes, $V+e_1$)",
)

# Highlight rank-0 ceiling hole zones
hole_rel_N = [h - hmin_N for h in holes_N]
hole_rel_T = [h - hmin_T for h in holes_T]
ax2.scatter(hole_rel_N, [0] * len(hole_rel_N), color="#1B4F72", s=26, zorder=5)
ax2.scatter(hole_rel_T, [0] * len(hole_rel_T), color="#B03A2E", marker="s", s=20, zorder=6)

ax2.annotate(
    "Rank-0 extinction\n(all ceiling holes)",
    xy=(11.5, 0.04), xytext=(11.5, 0.56),
    arrowprops=dict(arrowstyle="->", color="#444444", lw=1.0),
    fontsize=8.2, ha="center", color="#222222",
    bbox=dict(boxstyle="round,pad=0.28", fc="#F8F9F9", ec="#CCCCCC", lw=0.7),
)
ax2.set_yticks([0, 1])

ax2.set_title("B. Ceiling-Window Cauchy\u2013Lorentz Gram " + r"$\mathbb{Q}$-Rank", pad=10, fontweight="bold")
ax2.set_xlabel(r"Offset $N - N_{\min}$ from First Ceiling Hole")
ax2.set_ylabel(r"Exact $\mathbb{Q}$-Rank $\mathrm{rank}_{\mathbb{Q}}(G_N)$")
ax2.set_ylim(-0.18, max(max(rks_N), max(rks_T)) + 0.65)
ax2.grid(axis="y", linestyle=":", alpha=0.45)
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#CCCCCC")

plt.tight_layout(w_pad=2.2)
plt.savefig("fig_nonmultextrem.pdf", bbox_inches="tight")
plt.savefig("fig_nonmultextrem.png", bbox_inches="tight", dpi=220)
print("FIGURE_GENERATED_OK")
print("N_{4,1} window:", list(zip(rel_N, rks_N)))
print("T_{2,2} window:", list(zip(rel_T, rks_T)))
