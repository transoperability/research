"""Generate Figure 1 for the heptacosic expansion modulo 3^84."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

q27_27 = {
    54: 1, 57: 18, 63: 15, 66: 18, 69: 18, 72: 18, 75: 9, 78: 18,
    81: 14, 84: 9, 87: 9, 90: 9, 93: 18, 96: 9, 99: 15, 105: 18, 108: 26,
}
q81_26_v1 = {55, 59, 63, 67, 71, 75, 97, 101, 105}
q81_26_v2 = {89, 93, 106}
q81_26_v3 = {81, 85, 107}


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.2), gridspec_kw={"width_ratios": [1.05, 1.0]})

# Panel A: Q_27(sigma)^27 mod 27 (17/55 on the 3Z sublattice)
ax = axes[0]
ks_a = np.arange(54, 109)
vals_a = []
colors_a = []
for k in ks_a:
    if k not in q27_27:
        vals_a.append(0.0)
        colors_a.append("#d9dde3")
    else:
        vv = v3(q27_27[k])
        if vv == 0:
            vals_a.append(1.0); colors_a.append("#1f4e79")
        elif vv == 1:
            vals_a.append(0.72); colors_a.append("#c55a11")
        else:
            vals_a.append(0.45); colors_a.append("#7030a0")
ax.bar(ks_a, vals_a, width=0.82, color=colors_a, edgecolor="none")
for k in (54, 63, 81, 99, 108):
    y_pos = 1.03 if v3(q27_27[k]) == 0 else 0.75
    ax.text(k, y_pos, f"{k}", ha="center", va="bottom", fontsize=7.0, color="#222222")
ax.set_ylim(0, 1.24)
ax.set_xlim(52.5, 109.5)
ax.set_yticks([0.45, 0.72, 1.0])
ax.set_yticklabels(["$v_3=2$", "$v_3=1$", "$v_3=0$"], fontsize=7.5)
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(a) $Q_{27}(\sigma)^{27}\ \mathrm{mod}\ 27$: 17/55 on $3\mathbb{Z}$ sublattice", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel B: Q_81(sigma)^26 mod 81 (complete 56/56 full support)
ax = axes[1]
ks_b = np.arange(52, 108)
vals_b = []
colors_b = []
for k in ks_b:
    if k in q81_26_v3:
        vals_b.append(0.42); colors_b.append("#c00000")
    elif k in q81_26_v2:
        vals_b.append(0.62); colors_b.append("#7030a0")
    elif k in q81_26_v1:
        vals_b.append(0.82); colors_b.append("#ed7d31")
    else:
        vals_b.append(1.0); colors_b.append("#2e75b6")
ax.bar(ks_b, vals_b, width=0.82, color=colors_b, edgecolor="none")
for k in (81, 85, 107):
    ax.text(k, 0.45, f"{k}", ha="center", va="bottom", fontsize=6.6, color="#c00000", fontweight="bold")
ax.set_ylim(0, 1.24)
ax.set_xlim(50.5, 108.5)
ax.set_yticks([0.42, 0.62, 0.82, 1.0])
ax.set_yticklabels(["$v_3=3$", "$v_3=2$", "$v_3=1$", "$v_3=0$"], fontsize=7.5)
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(b) $Q_{81}(\sigma)^{26}\ \mathrm{mod}\ 81$: full 56/56 support", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.2)
fig.savefig("paper/fig1_heptacosic_3p84.pdf", bbox_inches="tight")
print("Saved paper/fig1_heptacosic_3p84.pdf")
