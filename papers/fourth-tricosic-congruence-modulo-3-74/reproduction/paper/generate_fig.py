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

Q81 = {2: 10, 3: 47, 4: 47, 5: 51, 6: 54}
Q81_23 = poly_pow_dict(Q81, 23, 81)

ks_v0 = sorted(k for k, v in Q81_23.items() if v3(v) == 0)
ks_v1 = sorted(k for k, v in Q81_23.items() if v3(v) == 1)
ks_v2 = sorted(k for k, v in Q81_23.items() if v3(v) == 2)
ks_v3 = sorted(k for k, v in Q81_23.items() if v3(v) == 3)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65), gridspec_kw={"width_ratios": [1.35, 1.0]})

# Panel (a): Q_81(sigma)^23 mod 81 full 50/50 support on [46, 95]
ax1.bar(ks_v0, [Q81_23[k] for k in ks_v0], color="#1f4e79", width=0.75, label=r"$v_3=0$ (33)")
ax1.bar(ks_v1, [Q81_23[k] for k in ks_v1], color="#c45c1b", width=0.75, label=r"$v_3=1$ (10)")
ax1.bar(ks_v2, [Q81_23[k] for k in ks_v2], color="#2d7d46", width=0.75, label=r"$v_3=2$ (4)")
ax1.bar(ks_v3, [Q81_23[k] for k in ks_v3], color="#7a3e9d", width=0.75, label=r"$v_3=3$ (3)")
ax1.set_xlim(45, 96)
ax1.set_ylim(0, 95)
ax1.set_yticks([0, 27, 54, 81])
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;81$")
ax1.set_title(r"(a) $Q_{81}(\sigma)^{23}\;\mathrm{mod}\;81$ (50/50 full support)", fontsize=8.5, fontweight="bold")
ax1.legend(frameon=False, fontsize=6.4, ncol=4, loc="upper center")

# Panel (b): Docosic truncation defects (71/120) stacked by v3 = 67..70
x = np.arange(3)
c67 = np.array([18, 11, 13])
c68 = np.array([3, 7, 5])
c69 = np.array([1, 3, 7])
c70 = np.array([2, 1, 0])
ax2.bar(x, c67, color="#1f4e79", width=0.58, label=r"$v_3=67$")
ax2.bar(x, c68, bottom=c67, color="#c45c1b", width=0.58, label=r"$v_3=68$")
ax2.bar(x, c69, bottom=c67 + c68, color="#2d7d46", width=0.58, label=r"$v_3=69$")
ax2.bar(x, c70, bottom=c67 + c68 + c69, color="#7a3e9d", width=0.58, label=r"$v_3=70$")
totals = c67 + c68 + c69 + c70
for i, t in enumerate(totals):
    ax2.text(i, t + 0.7, str(int(t)), ha="center", va="bottom", fontsize=8.0, fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels([r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"])
ax2.set_ylim(0, 38)
ax2.set_yticks([0, 10, 20, 30])
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_title(r"(b) Docosic truncation defects (71/120)", fontsize=8.5, fontweight="bold")
ax2.legend(frameon=False, fontsize=6.2, ncol=4, loc="upper center", columnspacing=0.9, handletextpad=0.35, handlelength=1.1, bbox_to_anchor=(0.52, 0.99))

fig.tight_layout(pad=0.9)
fig.savefig("paper/fig1_tricosic_3p74.pdf", bbox_inches="tight")
print("Saved paper/fig1_tricosic_3p74.pdf")
