"""Generate crisp 3-panel valuation profile figure for the first triacosic level (3^91, M_D = 3^88)."""
import sys
sys.path.insert(0, '/working_dir/c_ea8f14afb053dbf1/triacosic_3p91_pkg/verification')
import verify_mod26183890704263137277674192438430182020124347_triacosic as v

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

S = v.hensel_S_mod(v.N_SERIES, v.MOD_Y)
q = {}
for k in range(2, v.N_SERIES):
    Tk = (pow(3, k - 1, v.MOD_Y) * S[k] * v.INV2) % v.MOD_Y
    val = ((Tk // 27) * v.INV2_D) % v.MOD_D
    if val != 0:
        q[k] = val

P30 = v.poly_pow_dict(q, 30, 3)
P29 = v.poly_pow_dict(q, 29, 81)
P28 = v.poly_pow_dict(q, 28, 2187)

fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.15), dpi=180)
plt.subplots_adjust(left=0.055, right=0.985, top=0.80, bottom=0.19, wspace=0.23)

# Panel A: Q_3^30 mod 3
ax = axes[0]
ks30 = list(range(58, 120))
vs30 = [1 if k in P30 else 0 for k in ks30]
cols30 = ['#0d9488' if k in P30 else '#e2e8f0' for k in ks30]
ax.bar(ks30, vs30, width=0.82, color=cols30, edgecolor='none')
ax.set_title(r'(A) $Q_3(\sigma)^{30}\ \mathrm{mod}\ 3$ ($8/58$, $(8,0,0)$)', fontsize=8.8, pad=8)
ax.set_xlabel('Series index $k$', fontsize=8)
ax.set_ylabel('Nonzero indicator', fontsize=8)
ax.set_ylim(0, 1.35)
ax.set_yticks([0, 1])
ax.set_xlim(57, 120)
ax.grid(axis='y', linestyle=':', alpha=0.45)
ax.tick_params(labelsize=7.5)
ax.legend(handles=[Patch(color='#0d9488', label=r'$v_3 = 0$ ($k \equiv 0\ \mathrm{mod}\ 3$)')],
          fontsize=6.8, loc='upper center', ncol=2, frameon=True)

# Panel B: Q_81^29 mod 81 (full closure 61/61 on [58,118])
ax = axes[1]
ks29 = list(range(58, 119))
gaps_prev = {66, 73, 76, 80, 83, 94, 98, 101}
vs29 = [v.v3(P29[k]) + 1 for k in ks29]
cols29 = ['#dc2626' if k in gaps_prev else '#2563eb' for k in ks29]
ax.bar(ks29, vs29, width=0.82, color=cols29, edgecolor='none')
ax.set_title(r'(B) $Q_{81}(\sigma)^{29}\ \mathrm{mod}\ 81$ ($61/61$, $0$ gaps)', fontsize=8.8, pad=8)
ax.set_xlabel('Series index $k$', fontsize=8)
ax.set_ylabel(r'$v_3(\mathrm{coeff})$', fontsize=8)
ax.set_ylim(0, 5.8)
ax.set_yticks([1, 2, 3, 4])
ax.set_yticklabels(['0', '1', '2', '3'])
ax.set_xlim(57, 119)
ax.grid(axis='y', linestyle=':', alpha=0.45)
ax.tick_params(labelsize=7.5)
ax.legend(handles=[
    Patch(color='#2563eb', label=r'Prior $v_3 \leq 2$ (53)'),
    Patch(color='#dc2626', label=r'Closed at $v_3 = 3$ (8)'),
], fontsize=6.8, loc='upper center', ncol=2, frameon=True)

# Panel C: Q_2187^28 mod 2187 (62/62 on [56,117], k=117 at v_3=6)
ax = axes[2]
ks28 = list(range(56, 118))
vs28 = [v.v3(P28[k]) + 1 for k in ks28]
cols28 = ['#ea580c' if k == 117 else '#475569' for k in ks28]
ax.bar(ks28, vs28, width=0.82, color=cols28, edgecolor='none')
ax.set_title(r'(C) $Q_{2187}(\sigma)^{28}\ \mathrm{mod}\ 2187$ ($62/62$)', fontsize=8.8, pad=8)
ax.set_xlabel('Series index $k$', fontsize=8)
ax.set_ylabel(r'$v_3(\mathrm{coeff})$', fontsize=8)
ax.set_ylim(0, 8.4)
ax.set_yticks([1, 2, 3, 4, 5, 6, 7])
ax.set_yticklabels(['0', '1', '2', '3', '4', '5', '6'])
ax.set_xlim(55, 118.5)
ax.grid(axis='y', linestyle=':', alpha=0.45)
ax.tick_params(labelsize=7.5)
ax.legend(handles=[
    Patch(color='#475569', label=r'Locked $[56,116]$ (61)'),
    Patch(color='#ea580c', label=r'New $k=117$ at $v_3=6$'),
], fontsize=6.8, loc='upper left', frameon=True)

fig.suptitle(r'First Triacosic Level ($M_Y = 3^{91}$, $M_D = 3^{88}$): Active Layer 3-Adic Valuation Profiles',
             fontsize=10.5, fontweight='bold', y=0.96)
fig.savefig('/working_dir/c_ea8f14afb053dbf1/triacosic_3p91_pkg/paper/fig1_triacosic_3p91.pdf')
fig.savefig('/tmp/fig1_triacosic_3p91.png', dpi=150)
print('Saved fig1_triacosic_3p91.pdf')
