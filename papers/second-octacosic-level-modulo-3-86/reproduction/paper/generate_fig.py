"""Generate Figure 1 for the second octacosic expansion modulo 3^86."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

q9_28 = {
    56: 1, 57: 2, 58: 2, 59: 6, 65: 6, 66: 3, 67: 3,
    83: 5, 84: 1, 85: 1, 86: 3, 101: 6, 102: 3, 103: 3,
    110: 8, 111: 7, 112: 7, 113: 3,
}
q243_27_v0 = {54, 81, 108}
q243_27_v1 = {63, 99}
q243_27_v2 = {57, 66, 69, 72, 75, 78, 84, 87, 90, 93, 96, 105}
q243_27_v4 = {60, 64, 68, 76, 80, 86, 94, 98, 102, 109}
q243_27_gaps = {56, 82, 106}

fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.2), gridspec_kw={"width_ratios": [1.05, 1.0]})

# Panel A: Q_9(sigma)^28 mod 9 (18/58, populating 4/24 in each desert)
ax = axes[0]
ks_a = np.arange(56, 114)
vals_a = []
colors_a = []
for k in ks_a:
    if k not in q9_28:
        vals_a.append(0.0); colors_a.append("#d9dde3")
    elif q9_28[k] % 3 != 0:
        vals_a.append(1.0); colors_a.append("#1f4e79")
    else:
        vals_a.append(0.62); colors_a.append("#c55a11")
ax.bar(ks_a, vals_a, width=0.82, color=colors_a, edgecolor="none")
ax.axvspan(58.5, 82.5, color="#f2f4f7", alpha=0.55, zorder=0)
ax.axvspan(85.5, 109.5, color="#f2f4f7", alpha=0.55, zorder=0)
ax.text(70.5, 1.07, "4/24 populated", ha="center", va="bottom", fontsize=7.0, color="#333333")
ax.text(97.5, 1.07, "4/24 populated", ha="center", va="bottom", fontsize=7.0, color="#333333")
ax.set_ylim(0, 1.25)
ax.set_xlim(54.5, 114.5)
ax.set_yticks([0.62, 1.0])
ax.set_yticklabels(["$v_3=1$", "$v_3=0$"], fontsize=7.5)
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(a) $Q_9(\sigma)^{28}\ \mathrm{mod}\ 9$: 18/58 (desert filling)", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel B: Q_243(sigma)^27 mod 243 (53/56, only 3 gaps left: 56, 82, 106)
ax = axes[1]
ks_b = np.arange(54, 110)
vals_b = []
colors_b = []
for k in ks_b:
    if k in q243_27_gaps:
        vals_b.append(0.16); colors_b.append("#c00000")
    elif k in q243_27_v0:
        vals_b.append(1.0); colors_b.append("#1f4e79")
    elif k in q243_27_v1:
        vals_b.append(0.84); colors_b.append("#ed7d31")
    elif k in q243_27_v2:
        vals_b.append(0.68); colors_b.append("#7030a0")
    elif k in q243_27_v4:
        vals_b.append(0.36); colors_b.append("#2e8b57")
    else:
        vals_b.append(0.52); colors_b.append("#2e75b6")
ax.bar(ks_b, vals_b, width=0.82, color=colors_b, edgecolor="none")
for k in sorted(q243_27_gaps):
    ax.text(k, 0.19, str(k), ha="center", va="bottom", fontsize=6.5, color="#900000")
ax.set_ylim(0, 1.18)
ax.set_xlim(52.5, 110.5)
ax.set_yticks([0.16, 0.36, 0.52, 0.68, 0.84, 1.0])
ax.set_yticklabels(["gap", "$v_3=4$", "$v_3=3$", "$v_3=2$", "$v_3=1$", "$v_3=0$"], fontsize=7.5)
ax.set_xlabel("Series index $k$", fontsize=9)
ax.set_title(r"(b) $Q_{243}(\sigma)^{27}\ \mathrm{mod}\ 243$: 53/56 (3 gaps)", fontsize=9.5, pad=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.2)
fig.savefig("paper/fig1_octacosic_3p86.pdf", bbox_inches="tight")
print("Saved paper/fig1_octacosic_3p86.pdf")
