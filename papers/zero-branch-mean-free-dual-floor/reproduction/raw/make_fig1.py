from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.2,
    "axes.titlesize": 8.6,
    "axes.labelsize": 8.0,
    "legend.fontsize": 7.0,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.35), gridspec_kw={"width_ratios": [1.35, 1.0]})

# Panel (a): L = R = 1/2, d = 11/120 across [d^2, d/2]
L = R = 0.5
d = 11.0 / 120.0
vmin = d * d
vmax = d / 2.0
v = np.linspace(vmin, vmax, 500)
dv = np.maximum(0.0, v - d * d)

w_fl = (1.0 + 4.0 * d) * dv + 4.0 * d * d * np.sqrt(dv)
w_cs = 2.0 * (0.5 + d) * np.sqrt(v * dv)
u_kc = np.where(v >= R * d / 4.0, v * (2.0 * R - 2.0 * v / d), R * (v + d * R / 8.0))
w_kc = 2.0 * u_kc
w_tri = np.minimum(np.minimum(w_fl, w_cs), w_kc)

ax1.plot(v, w_kc, color="#4C72B0", lw=1.2, ls="--", label=r"$W_{\mathrm{kc}}$")
ax1.plot(v, w_cs, color="#DD8452", lw=1.2, ls="-.", label=r"$W_{\mathrm{cs}}$")
ax1.plot(v, w_fl, color="#55A868", lw=1.25, label=r"$W_{\mathrm{fl}}$ (new)")
ax1.plot(v, w_tri, color="#1F1F1F", lw=1.5, label=r"$W_{\mathrm{tri}}=\min$")

vw = 17.0 / 1440.0
ww_true = 7.0 / 1440.0
ww_fl = (1.0 + 4.0 * d) * (vw - d * d) + 4.0 * d * d * np.sqrt(vw - d * d)
ax1.scatter([vw], [ww_true], color="#C44E52", s=22, zorder=5, label=r"Witness $\geq 7/1440$")
ax1.scatter([vw], [ww_fl], color="#55A868", s=20, zorder=5)

ax1.set_title(r"(a) Slice $(L,d)=(1/2,\,11/120)$: $W_{\mathrm{fl}}<W_{\mathrm{cs}}<W_{\mathrm{kc}}$ at witness")
ax1.set_xlabel(r"Variance $v = \mathbb{E}[(X-\mu)^2]$")
ax1.set_ylabel("Width upper bound")
ax1.set_xlim(vmin - 0.001, vmax + 0.001)
ax1.set_ylim(-0.002, 0.052)
ax1.grid(alpha=0.25, lw=0.5)
ax1.legend(loc="upper right", frameon=True, framealpha=0.9)

# Panel (b): Three-way winner counts across 1,230 grid points
labels = [r"$W_{\mathrm{fl}}$ (new)", r"$W_{\mathrm{kc}}$", r"$W_{\mathrm{cs}}$"]
counts = [537, 521, 172]
colors = ["#55A868", "#4C72B0", "#DD8452"]
bars = ax2.bar(labels, counts, color=colors, width=0.58, edgecolor="#333333", lw=0.6)
for b, c in zip(bars, counts):
    ax2.text(b.get_x() + b.get_width() / 2.0, c + 14, f"{c}\n({100*c/1230:.1f}%)",
             ha="center", va="bottom", fontsize=7.0)
ax2.set_title(r"(b) Strict minimum on 1,230-point grid")
ax2.set_ylabel("Grid points won")
ax2.set_ylim(0, 680)
ax2.grid(axis="y", alpha=0.25, lw=0.5)

plt.tight_layout(pad=0.8)
out_path = Path(__file__).resolve().parent.parent / "fig1_floor_envelope.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
