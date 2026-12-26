"""Generate publication-grade 2-panel vector figure fig_balancedquarter.pdf."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.0,
    "figure.dpi": 300,
    "savefig.bbox": "tight",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85), constrained_layout=True)

# --- Panel (a): Three-regime separation at (r1, r2) = (18, 12), P = 72 ---
P = 72
# Regime 1: Q = 4, q = (2, 2)
ax1.scatter([4], [18 / 72], color="#c0392b", s=70, marker="D", zorder=5,
            label=r"Regime 1: $q=(2,2)$, exact $1/4$")

# Regime 2: 5 <= Q <= 73 (upper bound max(ceil((P+2)/Q), u_max) / max(P, Q))
Q2 = np.arange(5, 74)
# For each Q, the upper bound from Theorem 2a:
# max_v = ceil(74 / Q), max_u <= 4 for Q <= 73 (exact worst case at P=72 is <= 5)
# Plot exact certified bound max(ceil(74/Q), 4) / max(72, Q)
y2 = np.array([max((P + 2 + q - 1) // q, 4) / max(P, q) for q in Q2])
ax1.plot(Q2, y2, color="#1f5a99", lw=1.8, label=r"Regime 2 ($5 \leq Q \leq P+1$): $\leq 5/24$")
ax1.fill_between(Q2, 0, y2, color="#1f5a99", alpha=0.10)

# Regime 3: 74 <= Q <= 150
Q3 = np.arange(74, 151)
y3 = np.array([(1.0 / (P - 4) + 2.0 / q) for q in Q3])
ax1.plot(Q3, y3, color="#138d75", lw=1.8, label=r"Regime 3 ($Q \geq P+2$): $\leq \frac{1}{P-4}+\frac{2}{Q}$")
ax1.fill_between(Q3, 0, y3, color="#138d75", alpha=0.10)

ax1.axhline(0.25, color="#c0392b", ls="--", lw=1.0, alpha=0.75)
ax1.axvline(73.5, color="#7f8c8d", ls=":", lw=1.0, alpha=0.8)
ax1.text(76, 0.215, r"$Q = P+2$", fontsize=8.0, color="#555555")
ax1.annotate(r"Unique peak $1/4$", xy=(4.5, 0.25), xytext=(22, 0.268),
             arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0),
             fontsize=8.2, color="#c0392b", fontweight="bold")

ax1.set_xlim(0, 152)
ax1.set_ylim(0, 0.305)
ax1.set_xlabel(r"Negative-side total mass $Q = \sum_{j=1}^{s} q_j$")
ax1.set_ylabel(r"Normalized height $H^*/\max(P, Q)$")
ax1.set_title(r"(a) Three-regime separation at $p=(2^{18}, 3^{12})$ ($P=72$)")
ax1.grid(True, ls=":", alpha=0.35)
ax1.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#dddddd")

# --- Panel (b): Grand Dichotomy (Balanced 1/4 vs Unbalanced >= 1/2) ---
# Balanced family: (2^k, 3^k) for k = 11..40 (P = 5k in [55..200])
ks = np.arange(11, 41)
Ps_bal = 5 * ks
c_bal = np.array([((2 * k + 3 * (k if k % 2 == 0 else k + 1) + 3) // 4) / (5 * k) for k in ks])
env_hi = 0.25 + 1.5 / Ps_bal

# Unbalanced outlier family: (2, M) for odd M = 51..199 (P = M + 2 in [53..201])
Ms = np.arange(51, 200, 4)  # M = 3 mod 4 gives jump (M+3)/2 / (M+2) > 1/2
Ps_unb = Ms + 2
c_unb = ((Ms + 3) // 2) / Ps_unb

ax2.plot(Ps_unb, c_unb, color="#8e44ad", lw=1.8, marker="o", ms=3.2, markevery=3,
         label=r"Unbalanced $c^*(2, M)$ ($M \equiv 3\;\mathrm{mod}\;4$)")
ax2.axhline(0.5, color="#8e44ad", ls="--", lw=1.0, alpha=0.7)

ax2.plot(Ps_bal, c_bal, color="#1f5a99", lw=1.8, marker="s", ms=3.0, markevery=2,
         label=r"Balanced $c^*(2^k, 3^k)$ (exact, $P \geq 52$)")
ax2.plot(Ps_bal, env_hi, color="#1f5a99", ls=":", lw=1.1, alpha=0.8,
         label=r"Upper envelope $1/4 + 3/(2P)$")
ax2.axhline(0.25, color="#c0392b", ls="--", lw=1.0, alpha=0.75)

ax2.text(142, 0.522, r"Unbalanced limit $\geq 1/2$", fontsize=8.2, color="#6c3483", fontweight="bold")
ax2.text(142, 0.212, r"Balanced limit $= 1/4$", fontsize=8.2, color="#1f5a99", fontweight="bold")

ax2.set_xlim(50, 204)
ax2.set_ylim(0.18, 0.58)
ax2.set_xlabel(r"Positive-side total mass $P$")
ax2.set_ylabel(r"Worst-case ratio $c^*(p)$")
ax2.set_title(r"(b) Grand Dichotomy: balanced ($1/4$) vs. unbalanced ($\geq 1/2$)")
ax2.grid(True, ls=":", alpha=0.35)
ax2.legend(loc="center right", frameon=True, framealpha=0.92, edgecolor="#dddddd")

plt.savefig("fig_balancedquarter.pdf")
print("Saved fig_balancedquarter.pdf")
