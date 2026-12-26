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

COLORS = {2: "#1B3A6B", 3: "#0F766E", 4: "#B45309", 5: "#BE123C"}
LS = {2: "-", 3: "--", 4: "-.", 5: ":"}
SLATE = "#475569"

def a2_val(k, r, u):
    return sum((j + 1) * (u ** j) * (r ** (2 * k - 2 - j)) for j in range(2 * k - 1))

def a0_val(k, r, u):
    return u * u * (a2_val(k, r, u) - (2 * k - 1) * (u ** (2 * k - 2)))

def a1_val(k, r, u):
    return 2 * k * (u ** (2 * k - 1)) - 2 * a2_val(k, r, u) * u

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.45), dpi=300)
fig.subplots_adjust(wspace=0.29, left=0.090, right=0.968, top=0.855, bottom=0.195)

s, M, xB, yC = 0.2, 0.8, 0.25, 0.1
u_b = np.linspace(0.0, s, 250)
u_c = np.linspace(0.0, M, 350)

for k in (2, 3, 4, 5):
    a2B = a2_val(k, M, xB)
    a0B = a0_val(k, M, xB)
    q_b = sum((s ** (2 * k - 1 - p)) * (u_b ** p) for p in range(2, 2 * k)) + (s ** (2 * k - 2) - a2B) * u_b + a0B / s
    ax1.plot(u_b, q_b / q_b[0], color=COLORS[k], ls=LS[k], lw=1.45, label=rf"$k={k}\;(2k={2*k})$")

    a2C = a2_val(k, s, yC)
    a0C = a0_val(k, s, yC)
    b1C = a1_val(k, s, yC)
    a1C = (M ** (2 * k) - a0C - a2C * M * M) / M
    dC = a1C - b1C
    f_c = a0C + a1C * u_c + a2C * u_c ** 2 - u_c ** (2 * k)
    ax2.plot(u_c, f_c / (dC * s), color=COLORS[k], ls=LS[k], lw=1.45, label=rf"$k={k}\;(2k={2*k})$")

ax1.axhline(0.0, color="#0F172A", lw=0.7)
ax1.set_xlim(0.0, 0.205)
ax1.set_ylim(-0.04, 1.07)
ax1.set_xlabel(r"Opposite-side coordinate $u \in [0, s]$", fontsize=7.5)
ax1.set_ylabel(r"Normalized $q_{B,k}(u)/q_{B,k}(0)$", fontsize=7.5)
ax1.set_title(r"(a) Regime (B): strictly decreasing $\forall\,k \geq 2$", fontsize=8.0, fontweight="bold", color="#1B3A6B", pad=5)
ax1.legend(loc="upper right", fontsize=6.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1")
ax1.grid(True, lw=0.35, color="#CBD5E1", alpha=0.6)

ax2.axvspan(0.0, s, color="#BFDBFE", alpha=0.30)
ax2.axvspan(s, M, color="#FECDD3", alpha=0.28)
ax2.axvline(s, color=SLATE, lw=0.75, ls=":", alpha=0.85)
ax2.axhline(0.0, color="#0F172A", lw=0.7)
ax2.scatter([s, M], [1.0, 0.0], s=22, color="#BE123C", zorder=5, edgecolor="white", linewidth=0.5)
ax2.text(0.035, 0.12, r"$[0,s]$", fontsize=6.3, color="#1B3A6B")
ax2.text(0.45, 0.12, r"$[s,M]$: strictly concave ($f_k''<0$)", fontsize=5.9, color="#9F1239",
         bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#CBD5E1", alpha=0.9))
ax2.set_xlim(0.0, 0.82)
ax2.set_ylim(-0.06, 1.24)
ax2.set_xlabel(r"Opposite-side coordinate $u \in [0, M]$", fontsize=7.5)
ax2.set_ylabel(r"Normalized $(\phi_+(u)-u^{2k})/(\Delta_{C,k}s)$", fontsize=7.5)
ax2.set_title(r"(b) Regime (C): dominance + concavity $\forall\,k \geq 2$", fontsize=8.0, fontweight="bold", color="#1B3A6B", pad=5)
ax2.legend(loc="upper right", fontsize=6.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1")
ax2.grid(True, lw=0.35, color="#CBD5E1", alpha=0.6)

out = "artifacts/file_generation/ttl=63d/h81_rc1/fig1_all_even_moments.pdf"
fig.savefig(out, format="pdf")
print("SAVED:", out)
