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

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.35), gridspec_kw={"width_ratios": [1.2, 1.05]})

# Panel (a): Normalized J_{2k+1}(R, d) / R^{2k+1} across x = d/(2R)
x = np.linspace(0.01, 0.68, 400)
styles = [
    (1, r"$2k+1=3$ ($\mu_3$)", "#4C72B0", "-"),
    (2, r"$2k+1=5$ ($\mu_5$)", "#55A868", "--"),
    (3, r"$2k+1=7$ ($\mu_7$)", "#DD8452", "-."),
    (4, r"$2k+1=9$ ($\mu_9$)", "#C44E52", ":"),
]
for k, label, color, ls in styles:
    y = x * (1.0 - (x / (1.0 - x)) ** (2 * k))
    ax1.plot(x, y, label=label, color=color, ls=ls, lw=1.35)

ax1.axhline(0.0, color="#222222", lw=0.7)
ax1.axvline(0.5, color="#222222", lw=0.7, ls="--", alpha=0.7)
ax1.scatter([0.5], [0.0], color="#111111", s=26, zorder=5, label=r"Universal lock $d=R$")
ax1.set_title(r"(a) Sharp odd-moment bound $J_{2k+1}/R^{2k+1}$")
ax1.set_xlabel(r"Normalized MAD $x = d / (2R)$")
ax1.set_ylabel(r"$J_{2k+1}(R, d) / R^{2k+1}$")
ax1.set_xlim(0.0, 0.68)
ax1.set_ylim(-0.75, 0.55)
ax1.grid(alpha=0.25, lw=0.5)
ax1.legend(loc="lower left", frameon=True, framealpha=0.92, ncol=1)

# Panel (b): k=1 comparison at (L, R)=(4/5, 1/5), d=4/15 (> R) across feasible v
L, R, d = 0.8, 0.2, 4.0 / 15.0
v2ptR = R * R * d / (2.0 * R - d)
v2ptL = L * L * d / (2.0 * L - d)
v = np.linspace(v2ptR, v2ptL, 400)
ukc = np.where(v >= L * d / 4.0, v * (2.0 * R - 2.0 * v / d), R * (v + d * R / 8.0))
j3 = (R ** 3) * (d / (2.0 * R)) * (1.0 - ((d / (2.0 * R)) / (1.0 - d / (2.0 * R))) ** 2)

ax2.plot(v, np.zeros_like(v), color="#8C8C8C", lw=1.1, ls=":", label=r"Zero ceiling $U_{\mathrm{fl}}^{\mathrm{sl}}=0$")
ax2.plot(v, np.full_like(v, j3), color="#55A868", lw=1.25, ls="--", label=r"$J_3(R,d) = -2/125$")
ax2.plot(v, ukc, color="#4C72B0", lw=1.55, label=r"$U_{\mathrm{kc}}(L,d,v)$")
ax2.scatter([v2ptR], [j3], color="#C44E52", s=26, zorder=5, label=r"Exact eq. at $v_{\min}=2/25$")

ax2.set_title(r"(b) $k=1$ slice $(L,d)=(4/5,\,4/15)$, $d>R$")
ax2.set_xlabel(r"Variance $v = \mathbb{E}[Y^2]$")
ax2.set_ylabel(r"Upper bound on $\mu_3(Y)$")
ax2.set_xlim(v2ptR - 0.004, v2ptL + 0.004)
ax2.set_ylim(-0.070, 0.008)
ax2.grid(alpha=0.25, lw=0.5)
ax2.legend(loc="lower left", frameon=True, framealpha=0.92)

plt.tight_layout(pad=0.8)
out_path = Path(__file__).resolve().parent.parent / "fig1_odd_sign_lock.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
