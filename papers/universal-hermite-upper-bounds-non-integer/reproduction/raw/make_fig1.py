from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def hermite_H(L, d, v, phi):
    T = max(L, 1.0 - L)
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    return pT * phi(T) + (1.0 - pT) * phi(c)

L, R = 0.8, 0.2
d, v = 0.2, 0.07
T = max(L, R)
c = (T * d - v) / (T - d)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)

# Panel A: Hermite quadratic majorant P(t) vs f(t) = exp(t) on [0, T]
ts = np.linspace(0, T, 300)
f = np.exp(ts)
fc, fT, dfc = np.exp(c), np.exp(T), np.exp(c)
a2 = (fT - fc - dfc * (T - c)) / ((T - c) ** 2)
a1 = dfc - 2.0 * a2 * c
a0 = fc - a1 * c - a2 * c * c
P = a0 + a1 * ts + a2 * ts * ts

ax1.plot(ts, P, color='#1f4e79', linewidth=1.7, label=r'Hermite majorant $P(t)$')
ax1.plot(ts, f, color='#b85450', linestyle='--', linewidth=1.6, label=r'$\phi(t) = e^t$ ($\phi^{\prime\prime\prime}>0$)')
ax1.scatter([c, T], [fc, fT], color='#111111', zorder=5, s=22, label=r'Contact nodes $\{c, T\}$')
ax1.set_title(r'Hermite majorant for $\phi(t)=e^t$ on $[0, 4/5]$', fontsize=8.3, fontweight='bold')
ax1.set_xlabel(r'$t = |y|$', fontsize=8)
ax1.set_ylabel(r'Value', fontsize=8)
ax1.grid(True, alpha=0.25, linewidth=0.5)
ax1.legend(fontsize=6.6, loc='upper left', frameon=True)
ax1.tick_params(labelsize=7)

# Panel B: Sharp vs naive Jensen bound on E[cosh(lambda Y)]
lams = np.linspace(0.0, 5.0, 200)
H_cosh = np.array([hermite_H(L, d, v, lambda t, lm=lm: np.cosh(lm * t)) for lm in lams])
J_cosh = np.cosh(lams * d)
ax2.semilogy(lams, H_cosh, color='#2e7d32', linewidth=1.7, label=r'$H_{\cosh}(L,d,v)$ (exact)')
ax2.semilogy(lams, J_cosh, color='#777777', linestyle=':', linewidth=1.4, label=r'Jensen $\cosh(\lambda d)$')
ax2.set_title(r'Exact MGF bound $\mathbb{E}[\cosh(\lambda Y)]$ at $(L,d,v)=(\frac{4}{5},\frac{1}{5},\frac{7}{100})$', fontsize=7.9, fontweight='bold')
ax2.set_xlabel(r'$\lambda$', fontsize=8)
ax2.set_ylabel(r'Upper bound (log scale)', fontsize=8)
ax2.grid(True, which='both', alpha=0.25, linewidth=0.5)
ax2.legend(fontsize=6.8, loc='upper left', frameon=True)
ax2.tick_params(labelsize=7)

plt.tight_layout(pad=0.6)
out = Path(__file__).resolve().parent.parent / 'fig1_general_hermite.pdf'
fig.savefig(out, format='pdf', bbox_inches='tight')
print('SAVED', out)
