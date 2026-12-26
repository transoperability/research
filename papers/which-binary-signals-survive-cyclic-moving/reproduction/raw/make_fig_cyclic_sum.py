"""Generate the two-panel vector figure fig_cyclic_sum.pdf."""
from collections import Counter
from math import comb
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.5,
    "legend.fontsize": 7.3,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.85), dpi=300)

# Panel (a): Worst-case vs Global Bayes error across regimes (even N = 4..20)
d_vals = np.arange(2, 11)
N_even = 2 * d_vals

# Half-window regime: W = N/2 (d = N/2, m = 2)
emax_half = [1.0 - 1.0 / comb(int(d), int(d) // 2) for d in d_vals]
eglob_half = [1.0 - ((3 ** (int(d) - 1)) * (int(d) + 3)) / (4 ** int(d)) for d in d_vals]

# Fixed window W = 2 regime: d = 2, m = N/2
emax_d2 = [0.5 for _ in d_vals]
eglob_d2 = [2.0 ** (-int(n)) for n in N_even]

# Coprime regime: gcd(N, W) = 1
e_coprime = [0.0 for _ in d_vals]

ax1.plot(N_even, emax_half, color="#b2182b", marker="o", markersize=4.5, linewidth=1.8,
         label=r"Half-window $W=N/2$: worst-case $e_{\max}$")
ax1.plot(N_even, eglob_half, color="#d95f02", marker="s", markersize=4.2, linewidth=1.8, linestyle="--",
         label=r"Half-window $W=N/2$: global $E_{\mathrm{global}}$")
ax1.plot(N_even, emax_d2, color="#2166ac", marker="^", markersize=4.5, linewidth=1.8,
         label=r"Fixed $W=2$ ($d=2$): worst-case $e_{\max} \equiv 1/2$")
ax1.plot(N_even, eglob_d2, color="#1b7837", marker="D", markersize=4.0, linewidth=1.8, linestyle="-.",
         label=r"Fixed $W=2$ ($d=2$): global $E_{\mathrm{global}} = 2^{-N}$")
ax1.plot(N_even, e_coprime, color="#555555", linestyle=":", linewidth=1.4,
         label=r"Coprime $\gcd(N,W)=1$: $e_{\max} = E_{\mathrm{global}} = 0$")

ax1.annotate(r"$(4,2)$: $1/2$", (4, 0.5), xytext=(3, -13), textcoords="offset points", fontsize=7.0, color="#2166ac")
ax1.annotate(r"$(6,3)$: $2/3$", (6, 2/3), xytext=(9, -5), textcoords="offset points", fontsize=7.0, color="#b2182b")
ax1.annotate(r"$(12,6)$: $19/20$", (12, 19/20), xytext=(-14, -14), textcoords="offset points", fontsize=7.0, color="#b2182b")

ax1.set_xlim(3.4, 20.6)
ax1.set_ylim(-0.05, 1.07)
ax1.set_xticks(N_even)
ax1.set_xlabel(r"Signal length $N$ (even)")
ax1.set_ylabel(r"Optimal Bayes decoding error")
ax1.set_title(r"(a) Worst-Case vs. Global Error Regimes", fontweight="bold")
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="center right", frameon=True, framealpha=0.93, fontsize=6.6)

# Panel (b): Exact fiber-size histogram for (N, W) = (12, 6) (d = 6, m = 2)
d, m = 6, 2
q = (1 << m) - 2
hist = Counter()
for s in range(d + 1):
    ways_s = comb(d, s) * (q ** (d - s))
    for a in range(s + 1):
        hist[comb(s, a)] += ways_s

sizes = sorted(hist.keys())
counts = [hist[k] for k in sizes]
x_pos = np.arange(len(sizes))
colors = ["#1b7837" if k == 1 else ("#b2182b" if k == 20 else "#4393c3") for k in sizes]

bars = ax2.bar(x_pos, counts, color=colors, edgecolor="#222222", linewidth=0.7, width=0.68)
ax2.set_yscale("log")
ax2.set_ylim(0.7, 3200)
ax2.set_xticks(x_pos)
ax2.set_xticklabels([str(k) for k in sizes])
ax2.set_xlabel(r"Fiber (collision class) size $k = \binom{s}{a}$")
ax2.set_ylabel(r"Number of distinct output fibers (log scale)")
ax2.set_title(r"(b) Exact Fiber Histogram for $(N, W) = (12, 6)$ ($d=6, m=2$)", fontweight="bold")
ax2.grid(True, axis="y", linestyle=":", alpha=0.45)

for xi, cnt in zip(x_pos, counts):
    ax2.text(xi, cnt * 1.18, str(cnt), ha="center", va="bottom", fontsize=7.2, color="#222222")

summary_box = (
    "Total inputs: $2^{12} = 4096$\n"
    "Distinct outputs: $2187$\n"
    "Uniquely recoverable: $1394$\n"
    "Max fiber: $\\binom{6}{3} = 20$ ($e_{\\max} = 19/20$)"
)
ax2.text(
    0.97, 0.95, summary_box,
    transform=ax2.transAxes, ha="right", va="top", fontsize=7.0,
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#bbbbbb", alpha=0.95),
)

plt.tight_layout(w_pad=2.2)
plt.savefig("../fig_cyclic_sum.pdf", format="pdf", bbox_inches="tight")
print("Saved fig_cyclic_sum.pdf successfully.")
