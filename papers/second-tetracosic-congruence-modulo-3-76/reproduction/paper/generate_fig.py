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

Q9 = {2: 1, 3: 2, 4: 2, 5: 6}
Q9_24 = poly_pow_dict(Q9, 24, 9)
ks_v0 = sorted(k for k, v in Q9_24.items() if v % 3 != 0)
ks_v1 = sorted(k for k, v in Q9_24.items() if v % 3 == 0)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65), gridspec_kw={"width_ratios": [1.35, 1.0]})

ax1.bar(ks_v0, [Q9_24[k] for k in ks_v0], color="#1f4e79", width=0.72, label=r"$v_3=0$ (13)")
ax1.bar(ks_v1, [Q9_24[k] for k in ks_v1], color="#c45c1b", width=0.72, label=r"$v_3=1$ (34)")
ax1.set_xlim(46.5, 97.5)
ax1.set_ylim(0, 10.6)
ax1.set_yticks([0, 3, 6, 9])
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;9$")
ax1.set_title(r"(a) $Q_9(\sigma)^{24}\;\mathrm{mod}\;9$ (47/49; gaps $\{50,94\}$)", fontsize=8.4, fontweight="bold")
ax1.legend(frameon=False, fontsize=6.7, ncol=2, loc="upper center")

x = np.arange(3)
c71 = np.array([16, 16, 16])
c72 = np.array([4, 5, 8])
ax2.bar(x, c71, color="#1f4e79", width=0.55, label=r"$v_3=71$ (48)")
ax2.bar(x, c72, bottom=c71, color="#2d7d46", width=0.55, label=r"$v_3=72$ (17)")
totals = c71 + c72
for i, t in enumerate(totals):
    ax2.text(i, t + 0.6, str(int(t)), ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels([r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"])
ax2.set_ylim(0, 33)
ax2.set_yticks([0, 10, 20, 30])
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_title(r"(b) Tricosic truncation defects (65/120)", fontsize=8.4, fontweight="bold")
ax2.legend(frameon=False, fontsize=6.6, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 0.99))

fig.tight_layout(pad=0.9)
fig.savefig("paper/fig1_tetracosic_3p76.pdf", bbox_inches="tight")
print("Saved paper/fig1_tetracosic_3p76.pdf")
