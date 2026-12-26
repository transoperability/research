import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 7.8,
    "mathtext.fontset": "cm",
})

fig = plt.figure(figsize=(11.2, 4.45), dpi=300)
gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.15], wspace=0.25)

# ------------------------------------------------------------------
# Panel A: Phase Transition in the (t, e) plane
# ------------------------------------------------------------------
ax = fig.add_subplot(gs[0, 0])

ts = np.arange(1, 8)
e_drop1 = ts + 1
e_type1 = ts + 2
e_type2 = 2 * ts - 1
e_drop2_univ = np.maximum(e_type1, e_type2)

# Shaded rigid Drop-2 zone (below universal ceiling max(t+2, 2t-1))
ax.fill_between(ts, 1, e_drop2_univ, color="#dbe7f3", alpha=0.72, zorder=1)
ax.fill_between(ts, 1, e_drop1, color="#c8dcf0", alpha=0.55, zorder=2)

# Boundary curves
ax.plot(ts, e_drop1, color="#5a6772", linestyle=":", linewidth=1.4,
        label=r"Drop-1 ceiling $e = t + 1$", zorder=3)
ax.plot(ts, e_type1, color="#0e6251", linestyle="-.", linewidth=1.75,
        label=r"Drop-2 Type I ceiling $e = t + 2$ ($T_t$)", zorder=4)
ax.plot(ts, e_type2, color="#1b4f72", linestyle="--", linewidth=1.8,
        label=r"Drop-2 Type II ceiling $e = 2t - 1$ ($S_{r,\ell}$)", zorder=4)

# Multi-layer Type II points on e = 2t - 1 for t = 3..7
t_s = np.arange(3, 8)
e_s = 2 * t_s - 1
ax.scatter(t_s, e_s, color="#1b4f72", s=46, marker="s", edgecolor="white",
           linewidth=0.7, zorder=6)

# Drop-3 unbounded rays U_{m,t} for t = 1..6
for t_val in range(1, 7):
    e_min = max(t_val + 3, 2 * t_val)
    e_pts = np.arange(e_min, 16)
    ax.plot([t_val, t_val], [e_min, 15.65], color="#c0392b", linewidth=1.55,
            alpha=0.85, zorder=5)
    ax.scatter([t_val] * len(e_pts), e_pts, color="#c0392b", s=20, zorder=6)
    ax.annotate("", xy=(t_val, 16.55), xytext=(t_val, 15.45),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.45),
                zorder=6)

# Dummy legend entry for U_{m,t}
ax.plot([], [], color="#c0392b", marker="o", markersize=4.5, linewidth=1.55,
        label=r"Drop-3 rays $U_{m,t}$ ($e = m - 1 \to \infty$)")

# Clean callout annotations with white pills so zero line collision
ax.annotate(r"$U_{10,1}$ ($e=9 > \max(t{+}2,2t{-}1)=3$)",
            xy=(1.04, 9.0), xytext=(1.35, 13.5),
            fontsize=7.6, color="#922b21",
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#c0392b", lw=0.65, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.95, connectionstyle="arc3,rad=0.14"),
            zorder=8)
ax.annotate(r"$S_{4,\ell}$ ($\ell \geq 1$, $g_F = 4(2\ell+1)$)",
            xy=(4.07, 7.05), xytext=(4.55, 7.6),
            fontsize=7.8, color="#1b4f72",
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#1b4f72", lw=0.65, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.95),
            zorder=8)

ax.set_xlim(0.55, 7.35)
ax.set_ylim(1.5, 16.9)
ax.set_xticks(range(1, 8))
ax.set_yticks(range(2, 17, 2))
ax.set_xlabel("Cohen\u2013Macaulay type $t$")
ax.set_ylabel(r"Embedding dimension $e$")
ax.set_title(r"(A) Drop-$d$ Phase Transition in the $(t, e)$ Plane", pad=8)
ax.grid(True, linestyle=":", alpha=0.45, zorder=0)
ax.legend(loc="lower right", frameon=True, framealpha=0.96, edgecolor="#cccccc")

# ------------------------------------------------------------------
# Panel B: Ceiling-Window Hole Signatures (U_{9,2} vs S_{4,2})
# ------------------------------------------------------------------
gs_b = gs[0, 1].subgridspec(2, 1, hspace=0.58)

# Top sub-panel: U_{9,2}
ax1 = fig.add_subplot(gs_b[0, 0])
u_weights = list(range(110, 120))
u_holes = {111, 113, 114, 115, 116, 118}
u_colors = ["#c0392b" if w in u_holes else "#1e8449" for w in u_weights]
u_heights = [0.34 if w in u_holes else 0.84 for w in u_weights]
u_hatches = ["///" if w in u_holes else "" for w in u_weights]

for w, h, c, ht in zip(u_weights, u_heights, u_colors, u_hatches):
    ax1.bar(w, h, width=0.68, color="white" if w in u_holes else c,
            edgecolor=c, linewidth=1.3, hatch=ht, zorder=3)
    if w in u_holes:
        ax1.text(w, h + 0.06, "0", ha="center", va="bottom",
                 fontsize=8.0, color="#922b21", fontweight="bold")
    else:
        ax1.text(w, h * 0.5, "full", ha="center", va="center",
                 fontsize=7.4, color="white", fontweight="bold", zorder=4)

ax1.annotate(r"puncture $112 = \Sigma'-16$", xy=(112, 0.87), xytext=(111.7, 1.22),
             fontsize=7.9, color="#145a32", ha="center",
             arrowprops=dict(arrowstyle="->", color="#145a32", lw=0.9))
ax1.annotate(r"puncture $117 = \Sigma'-11$", xy=(117, 0.87), xytext=(117.0, 1.22),
             fontsize=7.9, color="#145a32", ha="center",
             arrowprops=dict(arrowstyle="->", color="#145a32", lw=0.9))

ax1.set_xlim(109.3, 119.7)
ax1.set_ylim(0, 1.44)
ax1.set_xticks(u_weights)
ax1.set_yticks([])
ax1.set_title(r"(B1) Drop-3 Doubly Punctured Block: $U_{9,2}$ ($V+e_0=(4,1^7),\ \Sigma'=128$)",
              fontsize=9.4, pad=6)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.spines["left"].set_visible(False)

# Bottom sub-panel: S_{4,2}
ax2 = fig.add_subplot(gs_b[1, 0])
s_weights = list(range(116, 125))
s_holes = {117, 118, 119, 121, 122, 123}
s_colors = ["#1b4f72" if w in s_holes else "#1e8449" for w in s_weights]
s_heights = [0.34 if w in s_holes else 0.84 for w in s_weights]
s_hatches = ["///" if w in s_holes else "" for w in s_weights]

for w, h, c, ht in zip(s_weights, s_heights, s_colors, s_hatches):
    ax2.bar(w, h, width=0.68, color="white" if w in s_holes else c,
            edgecolor=c, linewidth=1.3, hatch=ht, zorder=3)
    if w in s_holes:
        ax2.text(w, h + 0.06, "0", ha="center", va="bottom",
                 fontsize=8.0, color="#1b4f72", fontweight="bold")
    else:
        ax2.text(w, h * 0.5, "full", ha="center", va="center",
                 fontsize=7.4, color="white", fontweight="bold", zorder=4)

ax2.annotate(r"central puncture $120 = \Sigma'-16$", xy=(120, 0.87), xytext=(120.0, 1.22),
             fontsize=7.9, color="#145a32", ha="center",
             arrowprops=dict(arrowstyle="->", color="#145a32", lw=0.9))

ax2.set_xlim(115.3, 124.7)
ax2.set_ylim(0, 1.44)
ax2.set_xticks(s_weights)
ax2.set_yticks([])
ax2.set_xlabel("Target box weight $N$ (bar label: Cauchy\u2013Lorentz Gram $\\mathbb{Q}$-rank)")
ax2.set_title(r"(B2) Multi-Layer Type II Block: $S_{4,2}$ ($\ell=2,\ V+e_0=(5,1^6),\ \Sigma'=136$)",
              fontsize=9.4, pad=6)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.spines["left"].set_visible(False)

# Shared legend for Panel B
surv_patch = mpatches.Patch(facecolor="#1e8449", edgecolor="#1e8449", label="Surviving weight (full rank)")
hole_d3 = mpatches.Patch(facecolor="white", edgecolor="#c0392b", hatch="///", label="Drop-3 hole (rank-0 extinct)")
hole_d2 = mpatches.Patch(facecolor="white", edgecolor="#1b4f72", hatch="///", label="Type II hole (rank-0 extinct)")
fig.legend(handles=[surv_patch, hole_d3, hole_d2], loc="lower center",
           bbox_to_anchor=(0.73, -0.015), ncol=3, frameon=True,
           framealpha=0.96, edgecolor="#cccccc", fontsize=7.6)

fig.subplots_adjust(left=0.065, right=0.985, top=0.90, bottom=0.14)
fig.savefig("fig_drop3collapse.pdf", bbox_inches="tight")
fig.savefig("fig_drop3collapse.png", dpi=300, bbox_inches="tight")
print("Regenerated fig_drop3collapse.pdf and fig_drop3collapse.png with e = t + 2")
