"""Generate the two-panel vector figure fig_tricyclic_search.pdf."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.3,
    "xtick.labelsize": 7.6,
    "ytick.labelsize": 7.6,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.7), dpi=300, gridspec_kw={"width_ratios": [1.35, 1.0]})

# Panel (a): Exact graph counts tested across the 8 surviving tricyclic skeletons
labels = [
    r"$S_{14}$ (DoubleDigon-$C_4$, 0 loops)",
    r"$S_{15}$ ($K_4$, 0 loops; yields $K_4$)",
    r"$S_{13}$ (LoopBridgeTriDigon, 1 loop)",
    r"$S_{10}$ (DoubleDigonTri, 0 loops)",
    r"$S_{08}$ (LoopDoubleEdgeTri, 1 loop)",
    r"$S_{09}$ (LoopBridgeTheta, 1 loop)",
    r"$S_{05}$ ($\Theta_4$, 0 loops; yields $K_{2,4}$)",
    r"$S_{03}$ (LoopTheta, 1 loop)",
]
counts = [45278, 37604, 34352, 19474, 8588, 4712, 2517, 1178]
colors = [
    "#4e79a7", "#76b7b2", "#9c755f", "#4e79a7",
    "#9c755f", "#9c755f", "#e15759", "#9c755f",
]
y_pos = list(range(len(labels)))[::-1]

bars = ax1.barh(y_pos, counts, color=colors, edgecolor="#333333", linewidth=0.55, height=0.66)
ax1.set_yticks(y_pos)
ax1.set_yticklabels(labels)
ax1.set_xlim(0, 54500)
ax1.set_xlabel("Candidate graphs tested (total = 153,703)")
ax1.set_title("(a) Exhaustive Search Across the 8 Surviving Skeletons", fontweight="bold")
ax1.grid(axis="x", linestyle=":", alpha=0.45)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
for bar, cnt in zip(bars, counts):
    ax1.text(cnt + 700, bar.get_y() + bar.get_height() / 2.0, f"{cnt:,}",
             va="center", ha="left", fontsize=7.4, color="#222222")

# Panel (b): Unique connected tricyclic solution K_{2,4}
ax2.set_xlim(-0.2, 2.2)
ax2.set_ylim(-0.35, 3.35)
ax2.axis("off")
ax2.set_title(r"(b) Unique Solution $K_{2,4}$ ($n=6, m=8, c=3$)", fontweight="bold")

left_pts = [(0.35, 2.25), (0.35, 0.75)]
right_pts = [(1.75, 2.85), (1.75, 1.95), (1.75, 1.05), (1.75, 0.15)]

for lx, ly in left_pts:
    for rx, ry in right_pts:
        ax2.plot([lx, rx], [ly, ry], color="#555555", linewidth=1.25, zorder=1)

for idx, (lx, ly) in enumerate(left_pts, start=1):
    ax2.scatter([lx], [ly], s=230, color="#e15759", edgecolor="#222222", linewidth=1.0, zorder=3)
    ax2.text(lx, ly, rf"$u_{idx}$", color="white", fontsize=8.2, fontweight="bold",
             ha="center", va="center", zorder=4)

for idx, (rx, ry) in enumerate(right_pts, start=1):
    ax2.scatter([rx], [ry], s=230, color="#2166ac", edgecolor="#222222", linewidth=1.0, zorder=3)
    ax2.text(rx, ry, rf"$v_{idx}$", color="white", fontsize=8.2, fontweight="bold",
             ha="center", va="center", zorder=4)

ax2.text(
    1.02, -0.22,
    r"$\mathrm{Spec}(D(K_{2,4})) = \{4 + 2\sqrt{3},\; 4 - 2\sqrt{3},\; [-2]^4\}$",
    ha="center", va="center", fontsize=8.0,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="#f7f7f7", edgecolor="#cccccc", linewidth=0.7),
)

plt.tight_layout(w_pad=1.6)
plt.savefig("../fig_tricyclic_search.pdf", format="pdf", bbox_inches="tight")
print("Saved fig_tricyclic_search.pdf successfully.")
