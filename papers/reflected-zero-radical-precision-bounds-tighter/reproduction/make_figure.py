"""Generate two-panel vector figure unified_precision.pdf for H58."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.labelsize": 8.0,
    "axes.titlesize": 8.5,
    "legend.fontsize": 6.8,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
})

u = np.linspace(0.0, 2.0 / 3.0, 400)
q = 1.0 + 4.0 * u - 8.0 * u**2 + 4.0 * u**3
U = np.minimum(1.0 + 2.0 * u, 4.0 / 3.0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.6, 2.25))
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.21)

# Panel (a): Normalized discriminant bounds
ax1.plot(u, q, color="#1f4e79", lw=1.6, label=r"$q(u) = 1 + 4u - 8u^2 + 4u^3$")
ax1.plot(u, U**2, color="#c0392b", lw=1.4, ls="--", label=r"$U(u)^2 = \min(1+2u,\,4/3)^2$")
ax1.axhline(4.0, color="#7f8c8d", lw=1.1, ls=":", label=r"Prior bound $4$")
ax1.scatter([1.0/3.0], [43.0/27.0], color="#1f4e79", s=20, zorder=5)
ax1.annotate(
    r"peak $(1/3,\,43/27)$",
    xy=(1.0/3.0, 43.0/27.0),
    xytext=(0.35, 2.35),
    fontsize=6.6,
    arrowprops=dict(arrowstyle="->", lw=0.7, color="#1f4e79"),
    color="#1f4e79",
)
ax1.axvline(1.0/6.0, color="#c0392b", lw=0.7, ls="-.", alpha=0.55)
ax1.text(0.175, 0.72, r"$u=1/6$", fontsize=6.4, color="#c0392b", rotation=90, va="bottom")
ax1.set_xlim(0, 2.0/3.0)
ax1.set_ylim(0.65, 4.35)
ax1.set_xlabel(r"Normalized MAD  $u = d/R$")
ax1.set_ylabel(r"Bound on $D_{\mathrm{ir}}/R^4$")
ax1.set_title(r"(a) Sharp discriminant upper bound $U(u)^2$")
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, lw=0.35, alpha=0.4)

# Panel (b): Multiplicative gain ratios over uniform 2R^2 bound
gain_kc = 3.0 / (U + 1.0)
gain_edge = 2.0 / U
ax2.plot(u, gain_edge, color="#27ae60", lw=1.6, label=r"$g_{\mathrm{edge}}^*/g_{\mathrm{edge}} = 2/U(u)$")
ax2.plot(u, gain_kc, color="#2980b9", lw=1.6, ls="--", label=r"$g_{\mathrm{kc}}^*/g_{\mathrm{kc}} = 3/(U(u)+1)$")
ax2.axhline(1.5, color="#27ae60", lw=0.7, ls=":", alpha=0.5)
ax2.axhline(9.0/7.0, color="#2980b9", lw=0.7, ls=":", alpha=0.5)
ax2.text(0.28, 1.535, r"uniform $3/2$ (+50%)", fontsize=6.5, color="#1e8449")
ax2.text(0.26, 1.19, r"uniform $9/7$ (+28.6%)", fontsize=6.5, color="#1f618d")
ax2.set_xlim(0, 2.0/3.0)
ax2.set_ylim(1.12, 2.08)
ax2.set_xlabel(r"Normalized MAD  $u = d/R$")
ax2.set_ylabel(r"Gain factor vs.\ prior bound")
ax2.set_title(r"(b) Multiplicative gap sharpening")
ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, lw=0.35, alpha=0.4)

fig.savefig("unified_precision.pdf")
plt.close(fig)
print("Saved unified_precision.pdf")
