from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def vmin(L, d):
    S = min(L, 1.0 - L)
    return d * d if d <= S else (S * S * d) / (2.0 * S - d)

def hermite_max(L, d, v, k):
    T = max(L, 1.0 - L)
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    return pT * (T ** (2 * k)) + (1.0 - pT) * (c ** (2 * k))

def hstar_max(L, d, v, k):
    S = min(L, 1.0 - L)
    T = max(L, 1.0 - L)
    q = 1.0 - d / (2.0 * T)
    w = (S * d / 2.0 - (v - T * d / 2.0)) / (S * q - d / 2.0)
    a = (S * q - d / 2.0) / (S - w)
    b = q - a
    return 0.5 * d * (T ** (2 * k - 1)) + a * (w ** (2 * k)) + b * (S ** (2 * k))

def h132_min(L, d, v, k):
    S = min(L, 1.0 - L)
    if v <= S * d:
        return (v ** (2 * k - 1)) / (d ** (2 * k - 2))
    s = (2.0 * v) / d - S
    return 0.5 * d * (S ** (2 * k - 1) + s ** (2 * k - 1))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)

# Panel A: Asymmetric L=0.8, R=0.2, d=0.2; exact H_4 on [1/25, 16/175], H*_4 on (16/175, 1/10]
L_a, d_a = 0.8, 0.2
S_a, T_a = min(L_a, 1.0 - L_a), max(L_a, 1.0 - L_a)
v_cut = (T_a * T_a * d_a) / (2.0 * T_a - d_a)  # 16/175
vs_lo = np.linspace(vmin(L_a, d_a), v_cut, 220)
vs_hi = np.linspace(v_cut, 0.5 * d_a, 80)

hi_a_lo = np.array([hermite_max(L_a, d_a, v, 2) for v in vs_lo])
hi_a_dot = np.array([hermite_max(L_a, d_a, v, 2) for v in vs_hi])
hi_a_star = np.array([hstar_max(L_a, d_a, v, 2) for v in vs_hi])
lo_a_lo = np.array([h132_min(L_a, d_a, v, 2) for v in vs_lo])
lo_a_hi = np.array([h132_min(L_a, d_a, v, 2) for v in vs_hi])

vs_all = np.concatenate([vs_lo, vs_hi[1:]])
lo_all = np.concatenate([lo_a_lo, lo_a_hi[1:]])
env_all = np.concatenate([hi_a_lo, hi_a_star[1:]])

ax1.fill_between(vs_all, lo_all, env_all, color='#1f4e79', alpha=0.14, label='Exact feasible band')
ax1.plot(vs_lo, hi_a_lo, color='#1f4e79', linewidth=1.7, label=r'$H_4$ (exact, $v\leq 16/175$)')
ax1.plot(vs_hi, hi_a_dot, color='#1f4e79', linestyle=':', linewidth=1.4, label=r'$H_4$ (upper bound, $p_{\mathrm{same}}<0$)')
ax1.plot(vs_hi, hi_a_star, color='#6a1b9a', linestyle='-', linewidth=1.7, label=r'$H_4^*$ (exact, $v>16/175$)')
ax1.plot(vs_all, lo_all, color='#b85450', linestyle='--', linewidth=1.5, label=r'$M_4^{\min}$ (lower, exact)')
ax1.axvline(v_cut, color='#666666', linestyle='--', linewidth=0.7, alpha=0.7)
ax1.set_title(r'$L=4/5,\ d=1/5$: $H_4$ and $H_4^*$ band', fontsize=8.5, fontweight='bold')
ax1.set_xlabel(r'Variance $v$', fontsize=8)
ax1.set_ylabel(r'$\mu_4(Y)$', fontsize=8)
ax1.grid(True, alpha=0.25, linewidth=0.5)
ax1.legend(fontsize=6.1, loc='upper left', frameon=True)
ax1.tick_params(labelsize=7)

# Panel B: Symmetric L=0.5, R=0.5, d=0.2
L_b, d_b = 0.5, 0.2
vs_b = np.linspace(vmin(L_b, d_b), 0.5 * d_b, 300)
hi_b2 = np.array([hermite_max(L_b, d_b, v, 2) for v in vs_b])
lo_b2 = np.array([h132_min(L_b, d_b, v, 2) for v in vs_b])
ax2.fill_between(vs_b, lo_b2, hi_b2, color='#2e7d32', alpha=0.14, label='Exact feasible band')
ax2.plot(vs_b, hi_b2, color='#2e7d32', linewidth=1.7, label=r'$H_4(\frac{1}{2},d,v)$ (upper, exact)')
ax2.plot(vs_b, lo_b2, color='#b85450', linestyle='--', linewidth=1.5, label=r'$M_4^{\min}(\frac{1}{2},d,v)$ (lower, exact)')
ax2.set_title(r'$L=1/2,\ d=1/5$: symmetric exact band', fontsize=8.5, fontweight='bold')
ax2.set_xlabel(r'Variance $v$', fontsize=8)
ax2.set_ylabel(r'$\mu_4(Y)$', fontsize=8)
ax2.grid(True, alpha=0.25, linewidth=0.5)
ax2.legend(fontsize=6.8, loc='upper left', frameon=True)
ax2.tick_params(labelsize=7)

plt.tight_layout(pad=0.6)
out = Path(__file__).resolve().parent.parent / 'fig1_hermite_even_max.pdf'
fig.savefig(out, format='pdf', bbox_inches='tight')
print('SAVED', out)
