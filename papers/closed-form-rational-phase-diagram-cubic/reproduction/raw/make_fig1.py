from fractions import Fraction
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
TEAL = "#0F766E"
AMBER = "#B45309"
CORAL = "#BE123C"
SLATE = "#475569"

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.55), dpi=300)
fig.subplots_adjust(wspace=0.28, left=0.095, right=0.968, top=0.86, bottom=0.19)

# --- Panel (a): Exact (d, v) phase diagram at s=1/5, M=4/5 ---
s, M = 0.2, 0.8
d_max = 2 * s * M  # 0.32
d_lo = np.linspace(0.0, s, 200)
d_hi = np.linspace(s, d_max, 200)
d_all = np.linspace(0.0, d_max, 400)

vmin_lo = d_lo ** 2
vmin_hi = d_hi * s * s / (2 * s - d_hi)
vmin_all = np.where(d_all <= s, d_all ** 2, d_all * s * s / (2 * s - d_all))
vmax_all = d_all / 2.0
vlow_hi = d_hi - s * M
vhigh_all = M * M * d_all / (2 * M - d_all)

# Fill B (only for d > s)
ax1.fill_between(d_hi, vmin_hi, vlow_hi, color="#FDE68A", alpha=0.80, label=r"B: $\{-s, x, M\}$")
# Fill S
v_s_bot = np.maximum(vmin_all, d_all - s * M)
ax1.fill_between(d_all, v_s_bot, vhigh_all, color="#BFDBFE", alpha=0.80, label=r"S: $\{-x, x, M\}$")
# Fill C
ax1.fill_between(d_all, vhigh_all, vmax_all, color="#FECDD3", alpha=0.80, label=r"C: $\{-s, -y, M\}$")

# Curves
ax1.plot(d_all, vmin_all, color="#0F172A", lw=1.0)
ax1.plot(d_all, vmax_all, color="#0F172A", lw=1.0)
ax1.plot(d_hi, vlow_hi, color=AMBER, lw=1.25, ls="--")
ax1.plot(d_all, vhigh_all, color=CORAL, lw=1.25, ls="-.")
ax1.axvline(s, color=SLATE, lw=0.65, ls=":", alpha=0.75)

# Key points
ax1.scatter([s], [s * s], s=22, color=AMBER, zorder=5, edgecolor="white", linewidth=0.5)
ax1.scatter([d_max], [s * M], s=24, color=NAVY, zorder=5, edgecolor="white", linewidth=0.5)
ax1.scatter([4/15], [1/10], s=20, color=AMBER, marker="D", zorder=5, edgecolor="white", linewidth=0.5)
ax1.scatter([4/15], [8/75], s=18, color=NAVY, marker="s", zorder=5, edgecolor="white", linewidth=0.4)
ax1.scatter([4/15], [16/125], s=18, color=CORAL, marker="s", zorder=5, edgecolor="white", linewidth=0.4)

# Annotations (clean, non-overlapping)
ax1.text(0.115, 0.036, "S", fontsize=9, fontweight="bold", color=NAVY)
ax1.text(0.270, 0.068, "B", fontsize=8.5, fontweight="bold", color="#92400E")
ax1.text(0.168, 0.090, "C", fontsize=8.5, fontweight="bold", color="#9F1239")
ax1.annotate(r"$(s,s^2)$", xy=(s, s*s), xytext=(0.132, 0.011),
             fontsize=6.3, color=SLATE,
             arrowprops=dict(arrowstyle="->", lw=0.5, color=SLATE))
ax1.annotate(r"$(2sM,sM)$", xy=(d_max, s*M), xytext=(0.228, 0.148),
             fontsize=6.3, color=NAVY,
             arrowprops=dict(arrowstyle="->", lw=0.5, color=NAVY))
ax1.text(0.203, 0.125, r"$d=s$", fontsize=6.0, color=SLATE, rotation=90)

ax1.set_xlim(0.0, 0.335)
ax1.set_ylim(0.0, 0.172)
ax1.set_xlabel(r"Mean absolute deviation $d = \mathbb{E}|Y|$", fontsize=7.5)
ax1.set_ylabel(r"Variance $v = \mathbb{E}[Y^2]$", fontsize=7.5)
ax1.set_title(r"(a) Exact $(d,v)$ phase diagram ($s=1/5,\, M=4/5$)", fontsize=8.0, fontweight="bold", color=NAVY, pad=5)
ax1.legend(loc="upper left", fontsize=6.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1")
ax1.grid(True, lw=0.35, color="#CBD5E1", alpha=0.6)

# --- Panel (b): Exact regime shares across s = k/20 (1,881-point sweep) ---
s_vals = []
pB, pS, pC = [], [], []
for k in range(1, 10):
    sf = Fraction(k, 20)
    Mf = Fraction(1) - sf
    cnt = {"B": 0, "S": 0, "C": 0}
    for r_num in range(1, 12):
        df = 2 * sf * Mf * Fraction(r_num, 12)
        vmin = df * df if df <= sf else (df * sf * sf) / (2 * sf - df)
        vmax = df / 2
        vl = df - sf * Mf
        vh = (Mf * Mf * df) / (2 * Mf - df)
        for j in range(1, 20):
            vf = vmin + (vmax - vmin) * Fraction(j, 20)
            if vf < vl:
                cnt["B"] += 1
            elif vf <= vh:
                cnt["S"] += 1
            else:
                cnt["C"] += 1
    tot = 209
    s_vals.append(float(sf))
    pB.append(100.0 * cnt["B"] / tot)
    pS.append(100.0 * cnt["S"] / tot)
    pC.append(100.0 * cnt["C"] / tot)

x = np.arange(len(s_vals))
b1 = ax2.bar(x, pB, width=0.68, color="#F59E0B", alpha=0.88, label="B (211/1881)")
b2 = ax2.bar(x, pS, bottom=pB, width=0.68, color="#3B82F6", alpha=0.82, label="S (1227/1881)")
pBS = np.array(pB) + np.array(pS)
b3 = ax2.bar(x, pC, bottom=pBS, width=0.68, color="#E11D48", alpha=0.82, label="C (443/1881)")

ax2.set_xticks(x)
ax2.set_xticklabels([f"{k}/20" for k in range(1, 10)], fontsize=6.4)
ax2.set_ylim(0, 109)
ax2.set_xlabel(r"Shorter arm $s = \min(L,R)$ ($M = 1-s$)", fontsize=7.5)
ax2.set_ylabel("Share of grid points (%)", fontsize=7.5)
ax2.set_title(r"(b) Regime distribution ($1{,}881$-point exact sweep)", fontsize=8.0, fontweight="bold", color=NAVY, pad=5)
ax2.legend(loc="upper center", ncol=3, fontsize=5.6, frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CBD5E1", columnspacing=0.8, handlelength=1.1)
ax2.grid(True, axis="y", lw=0.35, color="#CBD5E1", alpha=0.6)

out = "artifacts/file_generation/ttl=63d/h79_rc1/fig1_phase_diagram.pdf"
fig.savefig(out, format="pdf")
print("SAVED:", out)
