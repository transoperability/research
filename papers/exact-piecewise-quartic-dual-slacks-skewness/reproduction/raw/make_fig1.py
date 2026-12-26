from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.8,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.19)

# Panel (a): Valid quartic slack at (M, a, x) = (1, 2/5, 3/5), D = 3/25 > 0
M, a, x = 1.0, 0.4, 0.6
D = 2*a**2 - M*(x - a)
r = a**2 * (2*M + x + 3*a) / D
B = M * x**2 * (2*M + x + 3*a) / D
C = r - M - 2*x - 2*a
u = np.linspace(0.0, M, 300)
sp = (M - u) * (u - x)**2 * (u + r)
sn = (u - a)**2 * (-u**2 + C*u + B)

ax1.plot(-u, sn, color="#1f4e79", lw=1.4, label=r"$\Psi_4(t)-t^4$ ($D=\frac{3}{25}>0$)")
ax1.plot(u, sp, color="#1f4e79", lw=1.4)
ax1.axhline(0.0, color="#555555", lw=0.5)
ax1.scatter([-a, x, M], [0.0, 0.0, 0.0], color="#1f4e79", s=24, zorder=5, edgecolor="white", linewidth=0.5)
ax1.text(-a, 0.35, r"$-a$", ha="center", fontsize=6.8, color="#1f4e79")
ax1.text(x, 0.35, r"$x$", ha="center", fontsize=6.8, color="#1f4e79")
ax1.text(M - 0.04, 0.35, r"$M$", ha="center", fontsize=6.8, color="#1f4e79")
ax1.set_xlim(-1.03, 1.03)
ax1.set_ylim(-0.35, 6.2)
ax1.set_xlabel(r"Support coordinate $t \in [-M, M]$")
ax1.set_ylabel(r"Quartic dual slack $\Psi_4(t)-t^4$")
ax1.set_title(r"(a) Exact slack at $(M,a,x)=(1,\frac{2}{5},\frac{3}{5})$")
ax1.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

# Panel (b): Sign-flipped quartic slack at (M, a, x) = (1, 3/10, 49/100), D = -1/100 < 0
Mf, af, xf = 1.0, 0.3, 0.49
Df = 2*af**2 - Mf*(xf - af)
rf = af**2 * (2*Mf + xf + 3*af) / Df
Bf = Mf * xf**2 * (2*Mf + xf + 3*af) / Df
Cf = rf - Mf - 2*xf - 2*af
uf = np.linspace(0.0, Mf, 300)
spf = (Mf - uf) * (uf - xf)**2 * (uf + rf)
snf = (uf - af)**2 * (-uf**2 + Cf*uf + Bf)

ax2.plot(-uf, snf, color="#9e1b32", lw=1.4, label=r"$\Psi_4(t)-t^4$ ($D=-\frac{1}{100}<0$)")
ax2.plot(uf, spf, color="#9e1b32", lw=1.4)
ax2.axhline(0.0, color="#555555", lw=0.5)
ax2.scatter([0.0], [rf * Mf * xf**2], color="#9e1b32", marker="x", s=34, linewidths=1.3, zorder=5)
ax2.annotate(r"$\Psi_4(0)<0$", (0.0, rf * Mf * xf**2), xytext=(-0.52, -26.0), fontsize=6.8, color="#9e1b32",
             arrowprops=dict(arrowstyle="->", color="#9e1b32", lw=0.6))
ax2.set_xlim(-1.03, 1.03)
ax2.set_ylim(-60.0, 10.0)
ax2.set_xlabel(r"Support coordinate $t \in [-M, M]$")
ax2.set_ylabel(r"Quartic dual slack $\Psi_4(t)-t^4$")
ax2.set_title(r"(b) Dual failure at $(M,a,x)=(1,\frac{3}{10},\frac{49}{100})$")
ax2.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

out_path = Path(__file__).resolve().parent.parent / "fig1_quartic_slack.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
