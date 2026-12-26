from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def vmin(L, d):
    S = min(L, 1.0 - L)
    return d * d if d <= S else (S * S * d) / (2.0 * S - d)

def wall_W(L, d, v, k):
    T, S = max(L, 1.0 - L), min(L, 1.0 - L)
    w = S * (d - 2.0 * v) / (2.0 * S * T - d)
    pS = d / (2.0 * S)
    q = 1.0 - pS
    pT = (0.5 * d - w * q) / (T - w)
    pw = q - pT
    return pT * (T ** (2 * k)) + pw * (w ** (2 * k)) + pS * (S ** (2 * k))

def hermite_H(L, d, v, k):
    T = max(L, 1.0 - L)
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    return pT * (T ** (2 * k)) + (1.0 - pT) * (c ** (2 * k))

def high_Wp(L, d, v, k):
    T, S = max(L, 1.0 - L), min(L, 1.0 - L)
    z = T * (d - 2.0 * v) / (2.0 * S * T - d)
    qp = 1.0 - d / (2.0 * T)
    pS = (0.5 * d - z * qp) / (S - z)
    pz = qp - pS
    return 0.5 * d * (T ** (2 * k - 1)) + pz * (z ** (2 * k)) + pS * (S ** (2 * k))

def h132_min(L, d, v, k):
    S = min(L, 1.0 - L)
    if v <= S * d:
        return (v ** (2 * k - 1)) / (d ** (2 * k - 2))
    s = (2.0 * v) / d - S
    return 0.5 * d * (S ** (2 * k - 1) + s ** (2 * k - 1))

L, R = 0.8, 0.2
S, T = 0.2, 0.8
d = 0.30
v_min = vmin(L, d)
v_seam = d - S * T
v_hi = (T * T * d) / (2.0 * T - d)
v_max = 0.5 * d

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)

# Three exact upper regimes: [v_min, v_seam], [v_seam, v_hi], [v_hi, v_max]
vs_lo = np.linspace(v_min, v_seam, 180)
vs_mid = np.linspace(v_seam, v_hi, 120)
vs_hi = np.linspace(v_hi, v_max, 80)
vs_all = np.concatenate([vs_lo, vs_mid, vs_hi])

upper_all = np.concatenate([
    [wall_W(L, d, v, 2) for v in vs_lo],
    [hermite_H(L, d, v, 2) for v in vs_mid],
    [high_Wp(L, d, v, 2) for v in vs_hi],
])
H_on_lo = np.array([hermite_H(L, d, v, 2) for v in vs_lo])
H_on_hi = np.array([hermite_H(L, d, v, 2) for v in vs_hi])
lower_all = np.array([h132_min(L, d, v, 2) for v in vs_all])

ax1.fill_between(vs_all, lower_all, upper_all, color='#1f4e79', alpha=0.14, label='Exact feasible band')
ax1.plot(vs_lo, [wall_W(L, d, v, 2) for v in vs_lo], color='#1f4e79', linewidth=1.8, label=r'$W_4$ (exact, $v \leq 7/50$)')
ax1.plot(vs_mid, [hermite_H(L, d, v, 2) for v in vs_mid], color='#2e7d32', linewidth=1.8, label=r'$H_4$ (exact, $[7/50,\,48/325]$)')
ax1.plot(vs_hi, [high_Wp(L, d, v, 2) for v in vs_hi], color='#c65d07', linewidth=1.8, label=r"$W'_4$ (exact, $(48/325,\,3/20]$)")
ax1.plot(vs_lo, H_on_lo, color='#2e7d32', linestyle=':', linewidth=1.2, alpha=0.85, label=r'$H_4$ (valid, not attained)')
ax1.plot(vs_hi, H_on_hi, color='#2e7d32', linestyle=':', linewidth=1.2, alpha=0.85)
ax1.plot(vs_all, lower_all, color='#b85450', linestyle='--', linewidth=1.4, label=r'$M_4^{\min}$ (exact lower)')
ax1.axvline(v_seam, color='#555555', linestyle=':', linewidth=0.85)
ax1.axvline(v_hi, color='#777777', linestyle=':', linewidth=0.85)
ax1.set_title(r'$L=4/5,\ d=3/10$: exact $W_4$, $H_4$, and $W^\prime_4$', fontsize=8.3, fontweight='bold')
ax1.set_xlabel(r'Variance $v$', fontsize=8)
ax1.set_ylabel(r'$\mu_4(Y)$', fontsize=8)
ax1.grid(True, alpha=0.25, linewidth=0.5)
ax1.legend(fontsize=6.0, loc='upper left', frameon=True)
ax1.tick_params(labelsize=7)

# Panel B: Support nodes w(v), c(v) ending at v_hi, and z(v) on [v_hi, v_max]
w_lo = [S * (d - 2.0 * v) / (2.0 * S * T - d) for v in vs_lo]
c_mid = [(T * d - v) / (T - d) for v in vs_mid]
z_hi = [T * (d - 2.0 * v) / (2.0 * S * T - d) for v in vs_hi]
ax2.plot(vs_lo, w_lo, color='#1f4e79', linewidth=1.8, label=r'$w(v)$ on $[-T,-w,S]$')
ax2.plot(vs_mid, c_mid, color='#2e7d32', linewidth=1.8, label=r'$c(v)$ on $[-T,-c,c]$')
ax2.plot(vs_hi, z_hi, color='#c65d07', linewidth=1.8, label=r'$z(v)$ on $[-T,z,S]$')
ax2.axhline(S, color='#888888', linestyle='--', linewidth=1.0, label=r'Wall $S=0.2$')
ax2.axvline(v_seam, color='#555555', linestyle=':', linewidth=0.85, label=r'Seam $v=7/50$')
ax2.axvline(v_hi, color='#777777', linestyle=':', linewidth=0.85, label=r'$v_{\mathrm{hi}}=48/325$')
ax2.set_title(r'Interior support node across all three regimes', fontsize=8.3, fontweight='bold')
ax2.set_xlabel(r'Variance $v$', fontsize=8)
ax2.set_ylabel(r'Node location', fontsize=8)
ax2.grid(True, alpha=0.25, linewidth=0.5)
ax2.legend(fontsize=6.3, loc='upper right', frameon=True)
ax2.tick_params(labelsize=7)

plt.tight_layout(pad=0.6)
out = Path(__file__).resolve().parent.parent / 'fig1_wall_even_max.pdf'
fig.savefig(out, format='pdf', bbox_inches='tight')
print('SAVED', out)
