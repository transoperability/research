"""Generate Figure 1 for the heptacosic expansion modulo 3^83."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Exact 3-adic valuation profiles for the three leading heptacosic layers
q9_27 = {54: 1, 63: 6, 81: 5, 99: 6, 108: 8}
q27_26_v1 = {55, 59, 63, 67, 71, 75, 97, 101, 105}
q27_26_v2 = {89, 93, 106}
q27_26_gaps = {81, 85}


def v3(n):
    if n == 0:
        return -1
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.2), gridspec_kw={"width_ratios": [1.05, 1.0]})

# Panel A: Q_9(sigma)^27 mod 9 (5 nonzero terms on the 9Z sublattice)
ax = axes[0]
ks_a = np.arange(54, 109)
vals_a = [0 if k not in q9_27 else (1 if v3(q9_27[k]) == 0 else 0.55) for k in ks_a]
colors_a = ["#d9dde3" if k not in q9_27 else ("#1f4e79" if v3(q9_27[k]) == 0 else "#c55a11") for k in ks_a]
ax.bar(ks_a, vals_a, width=0.82, color=colors_a, edgecolor="none")
for k, v in q9_27.items():
    y_pos = 1.03 if v3(v) == 0 else 0.59
    ax.text(k, y_pos, f"{k}\n({v})", ha="center", va="bottom", fontsize=7.2, color="#222222")
ax.set_ylim(0, 1.32)
ax.set_xlim(52.5, 109.5)
ax.set_yticks([])
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(a) $Q_9(\sigma)^{27}\ \mathrm{mod}\ 9$: 5/55 on $9\mathbb{Z}$ sublattice", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)

# Panel B: Q_27(sigma)^26 mod 27 (53/55, gaps reduced from 4 to 2)
ax = axes[1]
ks_b = np.arange(52, 107)
vals_b = []
colors_b = []
for k in ks_b:
    if k in q27_26_gaps:
        vals_b.append(0.18)
        colors_b.append("#c00000")
    elif k in q27_26_v2:
        vals_b.append(0.55)
        colors_b.append("#7030a0")
    elif k in q27_26_v1:
        vals_b.append(0.78)
        colors_b.append("#ed7d31")
    else:
        vals_b.append(1.0)
        colors_b.append("#2e75b6")
ax.bar(ks_b, vals_b, width=0.82, color=colors_b, edgecolor="none")
for k in (81, 85):
    ax.text(k, 0.22, f"{k}", ha="center", va="bottom", fontsize=7, color="#c00000", fontweight="bold")
for k in (89, 93, 106):
    ax.text(k, 0.59, f"{k}", ha="center", va="bottom", fontsize=6.6, color="#7030a0")
ax.set_ylim(0, 1.25)
ax.set_xlim(50.5, 107.5)
ax.set_yticks([0.18, 0.55, 0.78, 1.0])
ax.set_yticklabels(["gap", "$v_3=2$", "$v_3=1$", "$v_3=0$"], fontsize=7.5)
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(b) $Q_{27}(\sigma)^{26}\ \mathrm{mod}\ 27$: 53/55 (gaps: 81, 85)", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.2)
fig.savefig("paper/fig1_heptacosic_3p83.pdf", bbox_inches="tight")
print("Saved paper/fig1_heptacosic_3p83.pdf")
