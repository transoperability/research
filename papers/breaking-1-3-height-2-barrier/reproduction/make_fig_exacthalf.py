#!/usr/bin/env python3
"""Generate publication-grade 2-panel vector figure for exacthalf_1.0.0."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 9.5,
    "axes.labelsize": 9,
    "legend.fontsize": 7.4,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.85), dpi=200)

# Panel (a): Excess t(S) - e(S) for d = 7..16
ds = list(range(7, 17))
univ_ub = [(d - 1) * (d - 2) // 2 - 1 for d in ds]
h4_mult = [(d * d - 6 * d + 6) // 2 for d in ds]
h2_ceil = [(d * d - 4 * d + 1) // 3 for d in ds]

ax1.fill_between(ds, h2_ceil, h4_mult, where=[a >= b for a, b in zip(h4_mult, h2_ceil)],
                 color="#d5f5e3", alpha=0.65, label="Height-4 gain over height-2 ($d \\geq 9$)")
ax1.plot(ds, univ_ub, "-o", color="#1b4f72", lw=1.8, ms=4.2,
         label="Universal ceiling $\\binom{d-1}{2}-1$")
ax1.plot(ds, h4_mult, "-s", color="#1e8449", lw=2.0, ms=4.5,
         label="Height-4 $\\mathcal{H}_4$: $\\lfloor(d^2-6d+6)/2\\rfloor$")
ax1.plot(ds, h2_ceil, "--^", color="#7d3c98", lw=1.6, ms=4.2,
         label="Height-2 ceiling $\\lfloor(d^2-4d+1)/3\\rfloor$")

ax1.annotate("First strict break at $d=9$:\n$16 > 15$ ($\\mathcal{H}_4^{\\mathrm{odd}}$)",
             xy=(9, 16), xytext=(7.2, 56),
             arrowprops=dict(arrowstyle="->", color="#1e8449", lw=1.0),
             fontsize=7.3, color="#145a32",
             bbox=dict(boxstyle="round,pad=0.25", fc="#eafaf1", ec="#1e8449", lw=0.7))

ax1.annotate("Even break at $d=10$:\n$23 > 20$ ($\\mathcal{H}_4^{\\mathrm{even}}$)",
             xy=(10, 23), xytext=(11.1, 10),
             arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=1.0),
             fontsize=7.3, color="#1b4f72",
             bbox=dict(boxstyle="round,pad=0.25", fc="#ebf5fb", ec="#1b4f72", lw=0.7))

ax1.set_title("(a) Breaking the Height-2 Ceiling ($7 \\leq d \\leq 16$)")
ax1.set_xlabel("Apéry drop $d = d_m(S)$")
ax1.set_ylabel("Type-dimension excess $t(S) - e(S)$")
ax1.set_xticks(ds)
ax1.set_ylim(0, 112)
ax1.grid(True, ls=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.94)

# Panel (b): Normalized ratio (t - e)/d^2 for d = 10..160
d_asym = list(range(10, 162, 2))
r_univ = [((d - 1) * (d - 2) / 2.0 - 1.0) / (d * d) for d in d_asym]
r_h4_mult = [((d * d - 6 * d + 6) // 2) / (d * d) for d in d_asym]
r_h4_nm = [((d * d - 12 * d + 34) // 2) / (d * d) for d in d_asym]
r_h2 = [((d * d - 4 * d + 1) // 3) / (d * d) for d in d_asym]

ax2.axhline(0.5, color="#1b4f72", ls="--", lw=1.1)
ax2.axhline(1.0 / 3.0, color="#7d3c98", ls=":", lw=1.1)
ax2.plot(d_asym, r_univ, "-", color="#1b4f72", lw=1.8,
         label="Universal upper $\\binom{d-1}{2}/d^2 \\to 1/2$")
ax2.plot(d_asym, r_h4_mult, "-", color="#1e8449", lw=1.9,
         label="Height-4 mult. $\\mathcal{H}_4(d)/d^2 \\to 1/2$")
ax2.plot(d_asym, r_h4_nm, "-.", color="#c0392b", lw=1.6,
         label="Height-4 non-mult. $\\mathcal{H}_4^{\\mathrm{nm}}(d)/d^2 \\to 1/2$")
ax2.plot(d_asym, r_h2, "--", color="#7d3c98", lw=1.4,
         label="Height-2 ceiling $\\to 1/3$")

ax2.text(118, 0.506, "Exact limit $1/2$", fontsize=7.6, color="#1b4f72", fontweight="bold")
ax2.text(118, 0.340, "Height-2 barrier $1/3$", fontsize=7.4, color="#7d3c98")

ax2.set_title("(b) Exact All-Height Asymptotic Convergence to $1/2$")
ax2.set_xlabel("Apéry drop $d$")
ax2.set_ylabel("Normalized excess $(t(S)-e(S))/d^2$")
ax2.set_xlim(10, 160)
ax2.set_ylim(0.14, 0.54)
ax2.grid(True, ls=":", alpha=0.45)
ax2.legend(loc="lower right", frameon=True, framealpha=0.94)

plt.tight_layout()
plt.savefig("fig_exacthalf.pdf", bbox_inches="tight")
plt.savefig("fig_exacthalf.png", bbox_inches="tight", dpi=200)
print("FIG_GENERATED_OK")
