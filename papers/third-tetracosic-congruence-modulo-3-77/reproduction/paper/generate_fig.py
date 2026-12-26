import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def poly_mul_dict(a, b, mod):
    res = {}
    for i, ai in a.items():
        for j, bj in b.items():
            k = i + j
            val = (res.get(k, 0) + ai * bj) % mod
            if val:
                res[k] = val
            elif k in res:
                del res[k]
    return res

def poly_pow_dict(a, e, mod):
    res = {0: 1}
    base = dict(a)
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod)
        base = poly_mul_dict(base, base, mod)
        e >>= 1
    return res

def v3(n):
    c = 0
    while n > 0 and n % 3 == 0:
        n //= 3
        c += 1
    return c

Q27 = {2: 10, 3: 20, 4: 20, 5: 24}
Q27_24 = poly_pow_dict(Q27, 24, 27)
ks_v0 = sorted(k for k, v in Q27_24.items() if v3(v) == 0)
ks_v1 = sorted(k for k, v in Q27_24.items() if v3(v) == 1)
ks_v2 = sorted(k for k, v in Q27_24.items() if v3(v) == 2)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65), gridspec_kw={"width_ratios": [1.35, 1.0]})

ax1.bar(ks_v0, [Q27_24[k] for k in ks_v0], color="#1f4e79", width=0.72, label=r"$v_3=0$ (13)")
ax1.bar(ks_v1, [Q27_24[k] for k in ks_v1], color="#c45c1b", width=0.72, label=r"$v_3=1$ (34)")
ax1.bar(ks_v2, [Q27_24[k] for k in ks_v2], color="#7a3e9d", width=0.72, label=r"$v_3=2$ (2)")
ax1.set_xlim(46.5, 98.5)
ax1.set_ylim(0, 31.5)
ax1.set_yticks([0, 9, 18, 27])
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;27$")
ax1.set_title(r"(a) $Q_{27}(\sigma)^{24}\;\mathrm{mod}\;27$ (49/50; gap $\{94\}$)", fontsize=8.4, fontweight="bold")
ax1.legend(frameon=False, fontsize=6.5, ncol=3, loc="upper center")

x = np.arange(3)
c71 = np.array([16, 16, 16])
c72 = np.array([4, 5, 8])
c73 = np.array([3, 2, 0])
ax2.bar(x, c71, color="#1f4e79", width=0.55, label=r"$v_3=71$")
ax2.bar(x, c72, bottom=c71, color="#2d7d46", width=0.55, label=r"$v_3=72$")
ax2.bar(x, c73, bottom=c71 + c72, color="#7a3e9d", width=0.55, label=r"$v_3=73$")
totals = c71 + c72 + c73
for i, t in enumerate(totals):
    ax2.text(i, t + 0.6, str(int(t)), ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels([r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"])
ax2.set_ylim(0, 33)
ax2.set_yticks([0, 10, 20, 30])
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_title(r"(b) Tricosic truncation defects (70/120)", fontsize=8.4, fontweight="bold")
ax2.legend(frameon=False, fontsize=6.4, ncol=3, loc="upper center", columnspacing=0.9, handletextpad=0.35, bbox_to_anchor=(0.5, 0.99))

fig.tight_layout(pad=0.9)
fig.savefig("paper/fig1_tetracosic_3p77.pdf", bbox_inches="tight")
print("Saved paper/fig1_tetracosic_3p77.pdf")
