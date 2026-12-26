"""Generate vector figure for the third enneacosic level modulo 3^90 (B_19 promotion)."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
VERIF_DIR = str(HERE.parent / "verification")
if VERIF_DIR not in sys.path:
    sys.path.insert(0, VERIF_DIR)

import verify_mod8727963568087712425891397479476727340041449_enneacosic as vm

S, _, _ = vm.hensel_quartic_mod(vm.N_SERIES, vm.MOD_Y)
q = [0] * (vm.N_SERIES + 1)
for k in range(2, vm.N_SERIES + 1):
    Tk = (pow(3, k - 1, vm.MOD_Y) * S[k] * vm.INV2) % vm.MOD_Y
    q[k] = ((Tk // 27) * vm.INV2_D) % vm.MOD_D

Q_dict = {k: q[k] for k in range(2, vm.N_SERIES) if q[k] != 0}
Q29_27 = vm.poly_pow_dict(Q_dict, 29, 27)
Q28_729 = vm.poly_pow_dict(Q_dict, 28, 729)
v3 = vm.v3

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 9.3,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.2, 4.9), sharex=False, gridspec_kw={"hspace": 0.60})

# Panel A: Q_{27}(sigma)^29 mod 27 on [58, 118] (53/61, 8 gaps remaining)
ks29 = list(range(58, 119))
xs_nz, ys_nz, c_nz = [], [], []
xs_gap = []
for k in ks29:
    if k in Q29_27:
        v = v3(Q29_27[k])
        xs_nz.append(k)
        ys_nz.append(v + 0.45)  # v3=0->0.45, v3=1->1.45, v3=2->2.45
        if k == 118:
            c_nz.append("#ff7f0e")  # new boundary entry at v3=2
        elif v == 2:
            c_nz.append("#d62728")  # 24 prior gaps closed at v3=2
        elif v == 1:
            c_nz.append("#9467bd")
        else:
            c_nz.append("#1f4e79")
    else:
        xs_gap.append(k)

ax1.bar(xs_nz, ys_nz, width=0.72, color=c_nz, edgecolor="none", zorder=3)
ax1.scatter(xs_gap, [0.10] * len(xs_gap), marker="x", s=26, color="#333333", linewidths=1.1, zorder=4)
ax1.set_xlim(57, 119)
ax1.set_ylim(0, 2.95)
ax1.set_yticks([0.45, 1.45, 2.45])
ax1.set_yticklabels(["0", "1", "2"])
ax1.set_ylabel(r"$v_3([\sigma^k] Q_{27}(\sigma)^{29})$")
ax1.set_title(r"(A) $Q_{27}(\sigma)^{29}\ \mathrm{mod}\ 27$ on $[58,118]$: $53/61$ Nonzero ($24$ gaps closed, $8$ gaps left)", pad=6)
ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.5, zorder=0)

leg1 = [
    Patch(facecolor="#1f4e79", label=r"$v_3=0$ (15)"),
    Patch(facecolor="#9467bd", label=r"$v_3=1$ (13)"),
    Patch(facecolor="#d62728", label=r"Prior gaps closed, $v_3=2$ (24)"),
    Patch(facecolor="#ff7f0e", label=r"New boundary, $v_3=2$ ({118})"),
    plt.Line2D([0], [0], marker="x", color="w", markeredgecolor="#333333", markersize=5.5, label="Remaining gaps (8)"),
]
ax1.legend(handles=leg1, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=False, fontsize=7.0)

# Panel B: Q_{729}(sigma)^28 mod 729 on [56, 116] (locked 61/61 closure)
ks28 = list(range(56, 117))
vs28 = [v3(Q28_729[k]) for k in ks28]
colors28 = []
for k, v in zip(ks28, vs28):
    if v == 4:
        colors28.append("#d62728")
    elif v == 3:
        colors28.append("#2ca02c")
    else:
        colors28.append("#1f4e79")

ax2.bar(ks28, vs28, width=0.72, color=colors28, edgecolor="none", zorder=3)
ax2.set_xlim(55, 117)
ax2.set_ylim(0, 4.9)
ax2.set_yticks([0, 1, 2, 3, 4])
ax2.set_xlabel(r"Degree $k$")
ax2.set_ylabel(r"$v_3([\sigma^k] Q_{729}(\sigma)^{28})$")
ax2.set_title(r"(B) $Q_{729}(\sigma)^{28}\ \mathrm{mod}\ 729$ on $[56,116]$: Locked Full Closure $61/61$ (no $v_3=5$)", pad=6)
ax2.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.5, zorder=0)

leg2 = [
    Patch(facecolor="#1f4e79", label=r"$v_3 \in \{0,1,2\}$ (52)"),
    Patch(facecolor="#2ca02c", label=r"$v_3=3$ (5)"),
    Patch(facecolor="#d62728", label=r"$v_3=4$ ({62,68,115,116})"),
]
ax2.legend(handles=leg2, loc="upper center", bbox_to_anchor=(0.5, -0.26), ncol=3, frameon=False, fontsize=7.2)

fig.subplots_adjust(left=0.09, right=0.97, top=0.93, bottom=0.13)
out_path = HERE / "fig1_enneacosic_3p90.pdf"
fig.savefig(out_path, format="pdf")
print(f"Saved {out_path.name}")
