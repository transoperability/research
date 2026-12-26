from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 7.5,
    "axes.labelsize": 8,
    "axes.titlesize": 8.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75))
fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, bottom=0.19, top=0.87)

# Panel (a): Admissible (a/M, b/M) parameter map for pinned-endpoint duality
a_grid = np.linspace(0.004, 0.499, 400)
b_min = a_grid + 2.0 * a_grid**2
b_unc = a_grid * (1.0 + 3.0 * a_grid) / (1.0 - a_grid)
b_max = np.minimum(1.0, b_unc)

# Region 1: Unconstrained outer regime (x_unc < M)
a_left = np.linspace(0.004, 1.0 / 3.0, 250)
b_unc_left = a_left * (1.0 + 3.0 * a_left) / (1.0 - a_left)
ax1.fill_between(a_left, b_unc_left, np.minimum(1.0, 3.0 * a_left),
                 color="#d9eaf7", alpha=0.85, label="Unconstrained ($x<M$)")

# Region 2: Pinned-endpoint optimal regime
ax1.fill_between(a_grid, b_min, b_max, color="#ccebd6", alpha=0.92,
                 label="Pinned optimal ($r>M$)")

# Region 3: Failure below b_min (r < 0, S_+(0) < 0)
ax1.fill_between(a_grid, a_grid, np.minimum(1.0, b_min), color="#f8d7da", alpha=0.75,
                 label="Slack fails ($r<0$)")

ax1.plot(a_grid, b_min, color="#b02a37", lw=1.35, ls="-")
ax1.plot(a_left, b_unc_left, color="#1f5aa6", lw=1.45, ls="-")
ax1.plot([0, 0.5], [0, 0.5], color="#555555", lw=0.7, ls=":")
ax1.axvline(1.0 / 3.0, color="#666666", lw=0.7, ls="--")

# Plot witnesses P1..P5
pts = [
    ("P1", 1/4, 2/4, (-16, 4)),
    ("P2", 1/3, 2/3, (-15, 6)),
    ("P3", 2/5, 4/5, (5, -10)),
    ("P4", 1/4, 1/2, (6, -9)),
    ("P5", 1/3, 2/3, (6, 4)),
]
for lbl, ax_v, by_v, off in pts:
    if lbl == "P5":
        continue  # P2 and P5 share normalized (1/3, 2/3)
    show_lbl = "P2,P5" if lbl == "P2" else lbl
    ax1.scatter([ax_v], [by_v], s=22, color="#145a32", zorder=5, edgecolors="white", linewidths=0.4)
    ax1.annotate(show_lbl, (ax_v, by_v), xytext=off, textcoords="offset points",
                 fontsize=6.5, fontweight="bold", color="#145a32")

# Plot C1 crossover point (a/M = 1/5, b/M = 2/5)
ax1.scatter([1/5], [2/5], s=24, color="#1f5aa6", marker="D", zorder=6, edgecolors="white", linewidths=0.4)
ax1.annotate("C1", (1/5, 2/5), xytext=(-14, 5), textcoords="offset points",
             fontsize=6.5, fontweight="bold", color="#1f5aa6")

ax1.text(0.11, 0.63, "$x=M$", fontsize=6.5, color="#1f5aa6", rotation=42, fontweight="bold")
ax1.text(0.355, 0.56, "$b_{\\min}$", fontsize=6.5, color="#b02a37", rotation=44, fontweight="bold")

ax1.set_xlim(0.0, 0.52)
ax1.set_ylim(0.0, 1.03)
ax1.set_xlabel("$a / M$")
ax1.set_ylabel("$b / M$")
ax1.set_title("(a) Pinned-endpoint phase map on $[-M,M]$")
ax1.legend(loc="upper left", fontsize=6.0, frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax1.grid(True, lw=0.35, alpha=0.45)

# Panel (b): Dual slack S(u) at P1 (a=1, b=2, M=4, r=13/2) vs failure F1 (a=1, b=3/2, M=2, r=-17/2)
# Plot scaled S_+(u) / max on [0, M] with normalized u/M
t = np.linspace(0.0, 1.0, 300)

# P1: a=1, b=2, M=4, r=6.5
u_p1 = 4.0 * t
sp_p1 = (u_p1 - 2.0)**2 * (u_p1 - 4.0) * (u_p1 - 6.5)
sp_p1_norm = sp_p1 / np.max(np.abs(sp_p1))

# F1: a=1, b=1.5, M=2, r=-8.5
u_f1 = 2.0 * t
sp_f1 = (u_f1 - 1.5)**2 * (u_f1 - 2.0) * (u_f1 + 8.5)
sp_f1_norm = sp_f1 / np.max(np.abs(sp_f1))

ax2.axhline(0.0, color="#333333", lw=0.7)
ax2.plot(t, sp_p1_norm, color="#145a32", lw=1.55, label="P1: $b/M=1/2 > b_{\\min}$ ($r=13/2$)")
ax2.plot(t, sp_f1_norm, color="#b02a37", lw=1.45, ls="--", label="F1: $b/M=3/4 < b_{\\min}$ ($r=-17/2$)")
ax2.scatter([0.5, 1.0], [0.0, 0.0], s=22, color="#145a32", zorder=5)
ax2.scatter([0.0], [sp_f1_norm[0]], s=24, color="#b02a37", zorder=5)
ax2.annotate("$S_+(0)<0$", (0.0, sp_f1_norm[0]), xytext=(8, 6),
             textcoords="offset points", fontsize=6.5, fontweight="bold", color="#b02a37")

ax2.set_xlim(-0.02, 1.03)
ax2.set_ylim(-1.12, 1.12)
ax2.set_xlabel("$u / M$")
ax2.set_ylabel("Normalized $S_+(u)$")
ax2.set_title("(b) Dual slack $S_+(u)$ on $[0,M]$: valid vs. failing")
ax2.legend(loc="upper right", fontsize=6.0, frameon=True, framealpha=0.92, edgecolor="#cccccc")
ax2.grid(True, lw=0.35, alpha=0.45)

out_path = Path(__file__).resolve().parent.parent / "fig1_kurt_pinned_crossover.pdf"
fig.savefig(out_path, bbox_inches="tight")
print(f"WROTE {out_path.name} ({out_path.stat().st_size} bytes)")
