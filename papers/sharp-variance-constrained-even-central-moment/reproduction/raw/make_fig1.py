from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def vmin(L, d):
    S = min(L, 1.0 - L)
    return d * d if d <= S else (S * S * d) / (2.0 * S - d)

def even_min(L, d, v, k):
    S = min(L, 1.0 - L)
    if v <= S * d:
        return (v ** (2 * k - 1)) / (d ** (2 * k - 2))
    s = (2.0 * v) / d - S
    return 0.5 * d * (S ** (2 * k - 1) + s ** (2 * k - 1))

L = 0.8
R = 0.2
S = min(L, R)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)

# Panel A: d = 0.15 < S = 0.20 (both regimes visible: v <= Sd and v > Sd)
d_a = 0.15
vs_a = np.linspace(vmin(L, d_a), 0.5 * d_a, 300)
seam_a = S * d_a
for k, col, ls in [(2, '#1f4e79', '-'), (3, '#b85450', '--')]:
    y = np.array([even_min(L, d_a, v, k) for v in vs_a])
    ax1.semilogy(vs_a, y, color=col, linestyle=ls, linewidth=1.6, label=f'$k={k}$')
ax1.axvline(seam_a, color='#555555', linestyle=':', linewidth=1.1, label=r'$v = Sd = 0.03$')
ax1.set_title(r'$L=4/5,\ d=3/20 < S$ (two regimes)', fontsize=8.5, fontweight='bold')
ax1.set_xlabel(r'Variance $v$', fontsize=8)
ax1.set_ylabel(r'$M_{2k}^{\min}(L,d,v)$ (log scale)', fontsize=8)
ax1.grid(True, which='both', alpha=0.25, linewidth=0.5)
ax1.legend(fontsize=7, loc='lower right', frameon=True)
ax1.tick_params(labelsize=7)

# Panel B: d = 0.20 = S (pure asymmetric three-point regime for v > Sd)
d_b = 0.20
vs_b = np.linspace(vmin(L, d_b), 0.5 * d_b, 300)
for k, col, ls in [(2, '#1f4e79', '-'), (3, '#b85450', '--')]:
    y = np.array([even_min(L, d_b, v, k) for v in vs_b])
    y_h131 = np.full_like(vs_b, even_min(L, d_b, vmin(L, d_b), k))
    ax2.semilogy(vs_b, y, color=col, linestyle=ls, linewidth=1.6, label=f'$M_{{{2*k}}}^{{\\min}}(L,d,v)$')
    ax2.semilogy(vs_b, y_h131, color=col, linestyle=':', linewidth=0.9, alpha=0.65)
ax2.set_title(r'$L=4/5,\ d=1/5 = S$ (vs.\ constant $v$-free floor)', fontsize=8.5, fontweight='bold')
ax2.set_xlabel(r'Variance $v$', fontsize=8)
ax2.set_ylabel(r'$M_{2k}^{\min}(L,d,v)$ (log scale)', fontsize=8)
ax2.grid(True, which='both', alpha=0.25, linewidth=0.5)
ax2.legend(fontsize=7, loc='lower right', frameon=True)
ax2.tick_params(labelsize=7)

plt.tight_layout(pad=0.6)
out = Path(__file__).resolve().parent.parent / 'fig1_var_even_min.pdf'
fig.savefig(out, format='pdf', bbox_inches='tight')
print('SAVED', out)
