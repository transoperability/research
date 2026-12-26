from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.titlesize": 8.3,
    "axes.labelsize": 7.8,
    "legend.fontsize": 6.6,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.35), gridspec_kw={"width_ratios": [1.15, 1.05]})

# Panel (a): Normalized lower bound M_{2k}^{min}(L, d) / d^{2k} for L = 4/5, R = 1/5 across d in (0, 2LR]
L, R = 0.8, 0.2
S = min(L, R)
d_max = 2.0 * L * R
d = np.linspace(0.05, d_max - 0.002, 400)

styles = [
    (1, r"$2k=2$ ($\mu_2=v$)", "#4C72B0", "-"),
    (2, r"$2k=4$ ($\mu_4$)", "#55A868", "--"),
    (3, r"$2k=6$ ($\mu_6$)", "#DD8452", "-."),
    (4, r"$2k=8$ ($\mu_8$)", "#C44E52", ":"),
]
for k, label, color, ls in styles:
    m_min = np.where(
        d <= S,
        d ** (2 * k),
        0.5 * d * (S ** (2 * k - 1) + (d * S / (2.0 * S - d)) ** (2 * k - 1)),
    )
    ax1.plot(d / S, m_min / (d ** (2 * k)), label=label, color=color, ls=ls, lw=1.35)

ax1.axvline(1.0, color="#222222", lw=0.75, ls="--", alpha=0.7)
ax1.axhline(1.0, color="#666666", lw=0.65, ls=":")
ax1.set_yscale("log")
ax1.set_title(r"(a) Lower-bound amplification $M_{2k}^{\min}/d^{2k}$ ($L=4/5$)")
ax1.set_xlabel(r"Normalized MAD $d / S$ ($S = \min(L, R) = 1/5$)")
ax1.set_ylabel(r"Ratio $M_{2k}^{\min}(L,d) / d^{2k}$ (log)")
ax1.set_xlim(0.25, d_max / S)
ax1.set_ylim(0.8, 12.0)
ax1.grid(alpha=0.25, lw=0.5, which="both")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

# Panel (b): Exact range [M_{2k}^{min}, M_{2k}^{max}] vs naive d^{2k} at (L, R, d) = (4/5, 1/5, 4/15)
ks = np.array([1, 2, 3, 4])
d_w = 4.0 / 15.0
d2k = d_w ** (2 * ks)
m_lo = 0.5 * d_w * (R ** (2 * ks - 1) + (d_w * R / (2.0 * R - d_w)) ** (2 * ks - 1))
m_hi = 0.5 * d_w * (L ** (2 * ks - 1) + R ** (2 * ks - 1))

ax2.vlines(ks, m_lo, m_hi, color="#4C72B0", lw=3.0, alpha=0.65, label=r"Sharp range $[M_{2k}^{\min}, M_{2k}^{\max}]$")
ax2.scatter(ks, m_hi, color="#4C72B0", s=26, zorder=5, label=r"3-pt max $M_{2k}^{\max}$")
ax2.scatter(ks, m_lo, color="#55A868", s=26, zorder=5, label=r"2-pt min $M_{2k}^{\min}$")
ax2.scatter(ks, d2k, color="#C44E52", marker="x", s=34, zorder=6, label=r"Naive Jensen $d^{2k}$")
ax2.set_yscale("log")
ax2.set_xticks(ks)
ax2.set_xticklabels([r"$\mu_2$", r"$\mu_4$", r"$\mu_6$", r"$\mu_8$"])
ax2.set_title(r"(b) Exact ranges at $(L, d) = (4/5,\, 4/15)$")
ax2.set_xlabel("Even central moment")
ax2.set_ylabel("Moment value (log scale)")
ax2.set_ylim(1e-4, 4e-1)
ax2.grid(alpha=0.25, lw=0.5, which="both")
ax2.legend(loc="lower left", frameon=True, framealpha=0.92)

plt.tight_layout(pad=0.8)
out_path = Path(__file__).resolve().parent.parent / "fig1_even_range.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
