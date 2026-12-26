"""Generate Figure 1 for the Universal Unmatched-Factor Theorem paper.
Saves both fig_univquadbound.pdf and fig_univquadbound.png.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=200)

# --- Panel (a): Exact integer bounds for small d = 1..12 (minimal-generator m) ---
ds = np.arange(1, 13)
ub_mingen = np.array([d - 2 if d <= 4 else (d - 1) * (d - 2) // 2 - 1 for d in ds])
ub_case1 = ds - 2
best_known = np.array([0, 0, 1, 1, 3, 5, 7, 11, 15, 20, 26, 32])
h2_ceil = np.array([(d * d - 4 * d + 1) // 3 if d >= 4 else 0 for d in ds])

ax1.fill_between(ds, best_known, ub_mingen, color="#dce8f5", alpha=0.55, label="Unresolved window")
ax1.plot(ds, ub_mingen, "o-", color="#1b4f72", lw=2.0, ms=4.6,
         label=r"Universal all-height ceiling ($\delta_m=1$)")
ax1.plot(ds[3:], h2_ceil[3:], "--", color="#7d3c98", lw=1.4,
         label=r"Height-2 ceiling $\lfloor(d^2-4d+1)/3\rfloor$")
ax1.plot(ds, best_known, "s-", color="#b03a2e", lw=1.8, ms=4.3,
         label="Best known achieved excess")
ax1.plot(ds, ub_case1, ":", color="#117a65", lw=1.6,
         label=r"Apéry-center ($0 \in M$) bound $d-2$")

ax1.annotate(
    "Exact lock at $d=3$:\n$T_{\\max}^{\\mathrm{mingen}}(3)=1$",
    xy=(3, 1), xytext=(1.3, 17),
    fontsize=7.6, color="#1b4f72",
    bbox=dict(boxstyle="round,pad=0.25", fc="#fef9e7", ec="#b7950b", lw=0.8),
    arrowprops=dict(arrowstyle="->", color="#b7950b", lw=1.0),
)
ax1.annotate(
    "Super-linear excluded\nat $d=4$ ($t-e \\leq 2$)",
    xy=(4, 2), xytext=(4.6, 28),
    fontsize=7.6, color="#117a65",
    bbox=dict(boxstyle="round,pad=0.25", fc="#e8f8f5", ec="#117a65", lw=0.8),
    arrowprops=dict(arrowstyle="->", color="#117a65", lw=1.0),
)

ax1.set_title(r"(a) Universal All-Height Ceiling vs. Known Excess ($d \leq 12$)")
ax1.set_xlabel(r"Apéry drop $d = d_m(S)$")
ax1.set_ylabel(r"Type-dimension excess $t(S) - e(S)$")
ax1.set_xlim(0.7, 12.4)
ax1.set_ylim(-2, 57)
ax1.set_xticks(range(1, 13))
ax1.grid(True, ls=":", alpha=0.4)
ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

# --- Panel (b): Asymptotic quadratic ratio T_max(d) / d^2 bracket [1/3, 1/2] ---
d_asym = np.arange(6, 121)
ratio_ub_all = ((d_asym - 1) * (d_asym - 2) / 2.0) / (d_asym ** 2)
ratio_h2 = np.floor((d_asym ** 2 - 4 * d_asym + 1) / 3.0) / (d_asym ** 2)
ratio_nm = np.floor((d_asym ** 2 - 6 * d_asym + 6) / 3.0) / (d_asym ** 2)

ax2.axhspan(1.0 / 3.0, 0.5, color="#f4ecf7", alpha=0.55,
            label=r"Two-sided asymptotic bracket $[1/3,\, 1/2]$")
ax2.axhline(0.5, color="#1b4f72", ls="--", lw=1.2)
ax2.axhline(1.0 / 3.0, color="#b03a2e", ls="--", lw=1.2)

ax2.plot(d_asym, ratio_ub_all, color="#1b4f72", lw=2.0,
         label=r"Universal upper $(d-1)(d-2)/(2d^2) \to 1/2$")
ax2.plot(d_asym, ratio_h2, color="#7d3c98", lw=1.7,
         label=r"Multiplicity lower $\lfloor(d^2-4d+1)/3\rfloor/d^2 \to 1/3$")
ax2.plot(d_asym, ratio_nm, color="#b03a2e", lw=1.7, ls="-.",
         label=r"Non-multiplicity lower $\lfloor(d^2-6d+6)/3\rfloor/d^2 \to 1/3$")

ax2.text(92, 0.508, r"$1/2$", color="#1b4f72", fontsize=9, fontweight="bold")
ax2.text(92, 0.341, r"$1/3$", color="#b03a2e", fontsize=9, fontweight="bold")

ax2.set_title(r"(b) Two-Sided Asymptotic Bracket for $T_{\max}(d)/d^2$")
ax2.set_xlabel(r"Apéry drop $d$")
ax2.set_ylabel(r"Normalized excess $(t(S) - e(S))/d^2$")
ax2.set_xlim(6, 120)
ax2.set_ylim(0.08, 0.56)
ax2.grid(True, ls=":", alpha=0.4)
ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

plt.tight_layout(w_pad=2.2)
plt.savefig("fig_univquadbound.pdf", bbox_inches="tight")
plt.savefig("fig_univquadbound.png", bbox_inches="tight", dpi=200)
print("Figure 1 saved successfully.")
