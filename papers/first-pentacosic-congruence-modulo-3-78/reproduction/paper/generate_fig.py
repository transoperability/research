"""Generate Figure 1 for the first pentacosic paper (3^78)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def poly_mul_mod(a, b, mod):
    out = {}
    for ia, va in a.items():
        for ib, vb in b.items():
            idx = ia + ib
            out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_mod(p, e, mod):
    res = {0: 1}
    base = dict(p)
    while e > 0:
        if e & 1:
            res = poly_mul_mod(res, base, mod)
        base = poly_mul_mod(base, base, mod)
        e >>= 1
    return res


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


Q81 = {2: 10, 3: 47, 4: 47, 5: 51, 6: 54}
Q81_24 = poly_pow_mod(Q81, 24, 81)

Q3 = {2: 1, 3: 2, 4: 2}
Q3_25 = poly_pow_mod(Q3, 25, 3)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), gridspec_kw={"width_ratios": [1.55, 1.0]})

# Panel (a): Q_81(sigma)^24 mod 81 full contiguous support 52/52
ks = list(range(48, 100))
vals = [Q81_24.get(k, 0) for k in ks]
colors = []
for v in vals:
    vv = v3(v)
    if vv == 0:
        colors.append("#1f4e79")
    elif vv == 1:
        colors.append("#c55a11")
    elif vv == 2:
        colors.append("#7030a0")
    else:
        colors.append("#2e7d32")

ax1.bar(ks, vals, color=colors, width=0.78, edgecolor="none")
ax1.set_title(r"(a) $Q_{81}(\sigma)^{24}\ \mathrm{mod}\  81$ (52/52; gap $\emptyset$)", fontsize=9, fontweight="bold", pad=6)
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\ \mathrm{mod}\ 81$")
ax1.set_xlim(46.8, 100.2)
ax1.set_ylim(0, 86)
ax1.set_yticks([0, 27, 54, 81])

handles1 = [
    plt.Rectangle((0, 0), 1, 1, color="#1f4e79", label=r"$v_3=0$ (13)"),
    plt.Rectangle((0, 0), 1, 1, color="#c55a11", label=r"$v_3=1$ (34)"),
    plt.Rectangle((0, 0), 1, 1, color="#7030a0", label=r"$v_3=2$ (2)"),
    plt.Rectangle((0, 0), 1, 1, color="#2e7d32", label=r"$v_3=3$ (3)"),
]
ax1.legend(handles=handles1, frameon=False, ncol=4, fontsize=6.4, loc="upper center", bbox_to_anchor=(0.5, 1.02))

# Panel (b): Q_3(sigma)^25 mod 3 first pentacosic support (39/51; 12 gaps)
ks3 = list(range(50, 101))
vals3 = [Q3_25.get(k, 0) for k in ks3]
cols3 = ["#7b8794" if v == 0 else ("#1f4e79" if v == 1 else "#c55a11") for v in vals3]
heights3 = [0.18 if v == 0 else v for v in vals3]
ax2.bar(ks3, heights3, color=cols3, width=0.82, edgecolor="none")
ax2.set_title(r"(b) $Q_3(\sigma)^{25}\ \mathrm{mod}\  3$ (39/51; 12 gaps)", fontsize=9, fontweight="bold", pad=6)
ax2.set_xlabel(r"Degree $k$")
ax2.set_ylabel(r"Residue $\ \mathrm{mod}\ 3$")
ax2.set_xlim(48.8, 101.2)
ax2.set_ylim(0, 2.55)
ax2.set_yticks([0, 1, 2])
handles2 = [
    plt.Rectangle((0, 0), 1, 1, color="#1f4e79", label="1"),
    plt.Rectangle((0, 0), 1, 1, color="#c55a11", label="2"),
    plt.Rectangle((0, 0), 1, 1, color="#7b8794", label="gap (12)"),
]
ax2.legend(handles=handles2, frameon=False, ncol=3, fontsize=6.6, loc="upper center", bbox_to_anchor=(0.5, 1.02))

fig.tight_layout(w_pad=1.6)
fig.savefig("paper/fig1_pentacosic_3p78.pdf", bbox_inches="tight")
print("Saved paper/fig1_pentacosic_3p78.pdf")
