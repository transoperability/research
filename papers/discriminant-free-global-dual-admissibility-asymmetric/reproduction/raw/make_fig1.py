import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.5,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#334155",
    "xtick.color": "#334155",
    "ytick.color": "#334155",
})

NAVY = "#1B3A6B"
AMBER = "#B45309"
CORAL = "#BE123C"
TEAL = "#0F766E"
SLATE = "#475569"

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.48), dpi=300)
fig.subplots_adjust(wspace=0.29, left=0.092, right=0.968, top=0.855, bottom=0.195)

# --- Panel (a): Regime (B) strictly decreasing q_B(u) on [0, s] ---
s, M, x = 0.2, 0.8, 0.25
a0 = M * x**2 * (M + 2 * x)
a2 = M**2 + 2 * M * x + 3 * x**2
A1 = s**2 - a2
A0 = a0 / s
u_b = np.linspace(0.0, s, 300)
q_b = u_b**3 + s * u_b**2 + A1 * u_b + A0
q_s = q_b[-1]

ax1.plot(u_b, q_b, color=AMBER, lw=1.6, label=r"$q_B(u)$ (strictly decreasing)")
ax1.axhline(q_s, color=NAVY, lw=0.95, ls="--", label=rf"$q_B(s) = 207/2000 \approx {q_s:.4f}$")
ax1.axhline(0.0, color="#0F172A", lw=0.7)
ax1.fill_between(u_b, 0.0, q_b, color="#FDE68A", alpha=0.45)
ax1.scatter([s], [q_s], s=26, color=NAVY, zorder=5, edgecolor="white", linewidth=0.5)
ax1.text(0.015, 0.025, r"$q_B'(u) \leq q_B'(s) = -79/80 < 0$", fontsize=6.4, color=SLATE,
         bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#CBD5E1", alpha=0.92))
ax1.set_xlim(0.0, 0.208)
ax1.set_ylim(-0.012, 0.365)
ax1.set_xlabel(r"Opposite-side coordinate $u \in [0, s]$", fontsize=7.5)
ax1.set_ylabel(r"Quotient cubic $q_B(u)$", fontsize=7.5)
ax1.set_title(r"(a) Regime (B): $q_B(u) \geq q_B(s) > 0$", fontsize=8.0, fontweight="bold", color=NAVY, pad=5)
ax1.legend(loc="upper right", fontsize=6.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1")
ax1.grid(True, lw=0.35, color="#CBD5E1", alpha=0.6)

# --- Panel (b): Regime (C) dominance [0, s] + strict concavity [s, M] ---
sC, MC, yC = 0.3, 0.7, 7.0 / 110.0
a0c = sC * yC**2 * (sC + 2 * yC)
a2c = sC**2 + 2 * sC * yC + 3 * yC**2
b1c = -(2 * sC * yC * (sC + 2 * yC) + 2 * yC**3)
a1c = (MC**4 - a0c - a2c * MC**2) / MC
u_c1 = np.linspace(0.0, sC, 200)
u_c2 = np.linspace(sC, MC, 250)
f_c1 = a0c + a1c * u_c1 + a2c * u_c1**2 - u_c1**4
f_c2 = a0c + a1c * u_c2 + a2c * u_c2**2 - u_c2**4
f_sC = f_c1[-1]

ax2.fill_between(u_c1, 0.0, f_c1, color="#BFDBFE", alpha=0.65, label=r"$[0,s]$: dominance ($\Delta_C u \geq 0$)")
ax2.fill_between(u_c2, 0.0, f_c2, color="#FECDD3", alpha=0.65, label=r"$[s,M]$: strictly concave ($f''<0$)")
ax2.plot(u_c1, f_c1, color=NAVY, lw=1.5)
ax2.plot(u_c2, f_c2, color=CORAL, lw=1.5)
ax2.axvline(sC, color=SLATE, lw=0.75, ls=":", alpha=0.85)
ax2.axhline(0.0, color="#0F172A", lw=0.7)
ax2.scatter([sC, MC], [f_sC, 0.0], s=24, color=CORAL, zorder=5, edgecolor="white", linewidth=0.5)
ax2.annotate(r"$\Delta_C s > 0$", xy=(sC, f_sC), xytext=(0.115, 0.068),
             fontsize=6.3, color=NAVY,
             arrowprops=dict(arrowstyle="->", lw=0.55, color=NAVY))
ax2.text(0.42, 0.012, r"$f''(u) < 12(s^2 - u^2) \leq 0$", fontsize=6.0, color="#9F1239",
         bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor="#CBD5E1", alpha=0.92))
ax2.set_xlim(0.0, 0.72)
ax2.set_ylim(-0.006, 0.098)
ax2.set_xlabel(r"Opposite-side coordinate $u \in [0, M]$", fontsize=7.5)
ax2.set_ylabel(r"Dual residual $\phi_+(u) - u^4$", fontsize=7.5)
ax2.set_title(r"(b) Regime (C): $\phi_+(u) - u^4 \geq 0$ on $[0,M]$", fontsize=8.0, fontweight="bold", color=NAVY, pad=5)
ax2.legend(loc="upper left", fontsize=5.8, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1")
ax2.grid(True, lw=0.35, color="#CBD5E1", alpha=0.6)

out = "artifacts/file_generation/ttl=63d/h80_rc1/fig1_discriminant_free.pdf"
fig.savefig(out, format="pdf")
print("SAVED:", out)
