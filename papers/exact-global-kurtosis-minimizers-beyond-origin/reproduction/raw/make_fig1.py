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
    "legend.fontsize": 6.6,
    "axes.linewidth": 0.7,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.19)

# Panel (a): Kurtosis excess over Pearson 1 + S^2 along b/a in (1.25, 2.95) at t_w = 1/2
a = 1.0
b_vals = np.linspace(1.25, 2.95, 250)
x_vals = a * (3.0 * a + b_vals) / (b_vals - a)
p2 = 0.5 * a / (a + b_vals)
p3 = 0.5 * a / (a + x_vals)
p1 = 1.0 - p2 - p3
v = a**2 * p1 + b_vals**2 * p2 + x_vals**2 * p3
gam = -(a**3) * p1 + b_vals**3 * p2 + x_vals**3 * p3
k4 = a**4 * p1 + b_vals**4 * p2 + x_vals**4 * p3
s2 = gam**2 / v**3
kurt = k4 / v**2
pearson = 1.0 + s2
excess = kurt - pearson

ax1.plot(b_vals, excess, color="#1f4e79", lw=1.45, label=r"Excess $\operatorname{Kurt}_{\min} - (1+S^2)$")
ax1.axhline(0.0, color="#9e1b32", lw=0.9, ls="--", label=r"Pearson baseline ($0$)")
pts = [(1.5, "W1"), (2.0, "W2"), (2.5, "W3")]
for bv, lbl in pts:
    xv = a * (3.0 * a + bv) / (bv - a)
    p2v, p3v = 0.5 * a / (a + bv), 0.5 * a / (a + xv)
    p1v = 1.0 - p2v - p3v
    vv = a**2 * p1v + bv**2 * p2v + xv**2 * p3v
    gv = -(a**3) * p1v + bv**3 * p2v + xv**3 * p3v
    k4v = a**4 * p1v + bv**4 * p2v + xv**4 * p3v
    ex = k4v / vv**2 - (1.0 + gv**2 / vv**3)
    ax1.scatter([bv], [ex], color="#0d47a1", s=24, zorder=5, edgecolor="white", linewidth=0.5)
    ax1.annotate(lbl, (bv, ex), xytext=(bv + 0.05, ex + 0.25), fontsize=6.4, color="#0d47a1")

ax1.set_xlim(1.2, 3.05)
ax1.set_ylim(-0.2, 5.2)
ax1.set_xlabel(r"Node ratio $b/a \in (1, 3)$")
ax1.set_ylabel(r"Excess over Pearson bound")
ax1.set_title(r"(a) Strict improvement in outer regime ($t=1/2$)")
ax1.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

# Panel (b): Global quartic slack t^4 - Phi_4(t) at W2: (a, b, x) = (1, 2, 5)
a0, b0, x0 = 1.0, 2.0, 5.0
s1 = b0 + x0
tp = np.linspace(0.0, 5.6, 300)
sp = ((tp - b0) ** 2) * ((tp - x0) ** 2)
u = np.linspace(0.0, 2.0, 200)
sn = ((u - a0) ** 2) * ((u + s1 + a0) ** 2 + 4.0 * a0 * (s1 + 2.0 * a0))

ax2.plot(tp, sp, color="#1f4e79", lw=1.4, label=r"$t^4 - \Phi_4(t)$ on $\mathbb{R}$")
ax2.plot(-u, sn, color="#1f4e79", lw=1.4)
ax2.axhline(0.0, color="#555555", lw=0.5)
ax2.scatter([-a0, b0, x0], [0.0, 0.0, 0.0], color="#9e1b32", s=24, zorder=5, edgecolor="white", linewidth=0.5)
ax2.text(-a0, 5.0, r"$-a$", ha="center", fontsize=6.6, color="#9e1b32")
ax2.text(b0, 5.0, r"$b$", ha="center", fontsize=6.6, color="#9e1b32")
ax2.text(x0, 5.0, r"$x$", ha="center", fontsize=6.6, color="#9e1b32")

ax2.set_xlim(-2.1, 5.7)
ax2.set_ylim(-6.0, 145.0)
ax2.set_xlabel(r"Support coordinate $t \in \mathbb{R}$")
ax2.set_ylabel(r"Dual slack $t^4 - \Phi_4(t)$")
ax2.set_title(r"(b) Global slack at W2: $(a,b,x)=(1,2,5)$")
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, linestyle=":", linewidth=0.4, alpha=0.55)

out_path = Path(__file__).resolve().parent.parent / "fig1_kurt_outer.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
