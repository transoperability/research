"""Generate Figure 1 for the second pentacosic paper (3^79)."""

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


Q9 = {2: 1, 3: 2, 4: 2, 5: 6}
Q9_25 = poly_pow_mod(Q9, 25, 9)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), gridspec_kw={"width_ratios": [1.55, 1.0]})

ks = list(range(50, 102))
vals = [Q9_25.get(k, 0) for k in ks]
colors = ["#7b8794" if v == 0 else ("#1f4e79" if v3(v) == 0 else "#c55a11") for v in vals]
heights = [0.45 if v == 0 else v for v in vals]
ax1.bar(ks, heights, color=colors, width=0.80, edgecolor="none")
ax1.set_title(r"(a) $Q_9(\sigma)^{25}\ \mathrm{mod}\ 9$ (47/52; 5 gaps)", fontsize=9, fontweight="bold", pad=6)
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\ 9$")
ax1.set_xlim(48.8, 102.2)
ax1.set_ylim(0, 9.6)
ax1.set_yticks([0, 3, 6, 9])
handles1 = [
    plt.Rectangle((0, 0), 1, 1, color="#1f4e79", label=r"$v_3=0$ (39)"),
    plt.Rectangle((0, 0), 1, 1, color="#c55a11", label=r"$v_3=1$ (8)"),
    plt.Rectangle((0, 0), 1, 1, color="#7b8794", label="gap (5)"),
]
ax1.legend(handles=handles1, frameon=False, ncol=3, fontsize=6.8, loc="upper center", bbox_to_anchor=(0.5, 1.02))

# Panel (b): Balanced 32+32 tetracosic truncation defects (64/120)
x = np.arange(3)
v74 = np.array([16, 0, 16])
v75 = np.array([5, 19, 8])
ax2.bar(x, v74, color="#1f4e79", width=0.58, label=r"$v_3=74$ (32)")
ax2.bar(x, v75, bottom=v74, color="#2e7d32", width=0.58, label=r"$v_3=75$ (32)")
for i, tot in enumerate(v74 + v75):
    ax2.text(i, tot + 0.7, str(tot), ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax2.set_title(r"(b) Tetracosic truncation defects (64/120)", fontsize=9, fontweight="bold", pad=6)
ax2.set_xticks(x)
ax2.set_xticklabels([r"$k\equiv 0$", r"$k\equiv 1$", r"$k\equiv 2$"])
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\ 3$)")
ax2.set_ylabel("Term count")
ax2.set_ylim(0, 34)
ax2.legend(frameon=False, fontsize=6.8, loc="upper center", ncol=2)

fig.tight_layout(w_pad=1.6)
fig.savefig("paper/fig1_pentacosic_3p79.pdf", bbox_inches="tight")
print("Saved paper/fig1_pentacosic_3p79.pdf")
