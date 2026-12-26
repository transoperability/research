"""Generate the two-panel vector figure fig_model_constants.pdf."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.5,
    "legend.fontsize": 7.4,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.85), dpi=300)

# Panel (a): One-step unchosen value q1(N) = 1 - alpha_c * N^(mu-1) at alpha_c = 1/4
N_vals = np.linspace(0.5, 5.5, 400)
alpha = 0.25
q1_mu1 = 1.0 - alpha * (N_vals ** 0)
q1_mu2 = 1.0 - alpha * (N_vals ** 1)
q1_mu3 = 1.0 - alpha * (N_vals ** 2)

ax1.axhspan(-1.6, 0.0, color="#fdecea", alpha=0.75, zorder=0)
ax1.axhline(0.0, color="#b2182b", linestyle="--", linewidth=1.0, zorder=1, label=r"Nonnegativity edge $q_1 = 0$")

ax1.plot(N_vals, q1_mu1, color="#1b7837", linewidth=2.0, linestyle="-", label=r"$\mu = 1$ (scale-invariant, $q_1 \equiv 3/4$)")
ax1.plot(N_vals, q1_mu2, color="#2166ac", linewidth=2.0, linestyle="-", label=r"$\mu = 2$ ($N_{\max} = 4$)")
ax1.plot(N_vals, q1_mu3, color="#d95f02", linewidth=2.0, linestyle="-.", label=r"$\mu = 3$ ($N_{\max} = 2$)")

# Mark exact rational witnesses
witnesses = [
    (1, 0.75, "#2166ac", r"$(1, 3/4)$", (8, 6)),
    (2, 0.50, "#2166ac", r"$(2, 1/2)$", (6, 5)),
    (4, 0.00, "#2166ac", r"$(4, 0)$", (4, 7)),
    (5, -0.25, "#b2182b", r"$(5, -1/4)$", (-42, -14)),
    (2, 0.00, "#d95f02", r"$(2, 0)$", (-30, -14)),
    (3, -1.25, "#d95f02", r"$(3, -5/4)$", (6, -3)),
]
for xw, yw, col, lbl, ofs in witnesses:
    ax1.scatter([xw], [yw], color=col, s=26, zorder=5)
    ax1.annotate(lbl, (xw, yw), xytext=ofs, textcoords="offset points", fontsize=7.2, color=col)

ax1.set_xlim(0.5, 5.5)
ax1.set_ylim(-1.55, 1.05)
ax1.set_xlabel(r"Reward normalizing constant $N$")
ax1.set_ylabel(r"One-step unchosen value $q_1 = 1 - \alpha_c N^{\mu-1}$")
ax1.set_title(r"(a) Scale-Invariance Breaking ($\alpha_c = 1/4, q_0 = 1$)", fontweight="bold")
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="lower left", frameon=True, framealpha=0.92)
ax1.text(
    5.38, -1.43,
    r"Sign-reversal region ($\alpha_c N^{\mu-1} > 1$)",
    fontsize=7.2, color="#8c1515", ha="right",
    bbox=dict(boxstyle="round,pad=0.2", facecolor="#fdecea", edgecolor="none", alpha=0.85),
)

# Panel (b): Angular selective-attention gate in R_{>=0}^2
ax2.set_aspect("equal")
# Well-posed selective cones for Theta = pi/4 (45 deg)
w1 = Wedge((0, 0), 1.0, 0, 32, facecolor="#d1e5f0", edgecolor="#2166ac", linewidth=1.0, alpha=0.85, label=r"Well-posed selective cones ($\Theta < \pi/4$)")
w2 = Wedge((0, 0), 1.0, 58, 90, facecolor="#d1e5f0", edgecolor="#2166ac", linewidth=1.0, alpha=0.85)
ax2.add_patch(w1)
ax2.add_patch(w2)

# Conflict wedge when Theta = 55 deg > 45 deg: overlaps on [35, 55] deg
w_conf = Wedge((0, 0), 1.0, 35, 55, facecolor="#f4a582", edgecolor="#b2182b", linewidth=1.1, linestyle="--", alpha=0.72, label=r"Double-selection overlap ($\Theta > \pi/4$)")
ax2.add_patch(w_conf)

# Quarter circle boundary
ang = np.linspace(0, np.pi / 2, 200)
ax2.plot(np.cos(ang), np.sin(ang), color="#333333", linewidth=1.1)

# Axes and bisector e1 + e2
ax2.annotate("", xy=(1.12, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#222222", lw=1.2))
ax2.annotate("", xy=(0, 1.12), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#222222", lw=1.2))
ax2.annotate("", xy=(0.74, 0.74), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#b2182b", lw=1.6))
ax2.plot([0, 0.96], [0, 0.96], color="#b2182b", linestyle=":", linewidth=0.9)

ax2.text(1.06, -0.07, r"$e_1$", fontsize=8.5, fontweight="bold")
ax2.text(-0.08, 1.07, r"$e_2$", fontsize=8.5, fontweight="bold")
ax2.text(
    0.84, 0.56,
    r"$v = e_1 + e_2$" + "\n" + r"$\theta_1 = \theta_2 = \pi/4$" + "\n" + r"$\cos^2\!\theta_i = 1/2$",
    fontsize=7.2, color="#8c1515", ha="left", va="center",
    bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#f4a582", alpha=0.92),
)
ax2.text(0.55, 0.14, r"Select $k=1$", fontsize=7.5, color="#1b4f72", ha="center")
ax2.text(0.18, 0.72, r"Select" + "\n" + r"$k=2$", fontsize=7.5, color="#1b4f72", ha="center")

ax2.set_xlim(-0.08, 1.28)
ax2.set_ylim(-0.10, 1.24)
ax2.set_xlabel(r"Unit projection $u_1 = \cos\theta_1$")
ax2.set_ylabel(r"Unit projection $u_2 = \cos\theta_2$")
ax2.set_title(r"(b) Angular Gate Uniqueness ($\Theta_{\mathrm{threshold}} \leq \pi/4$)", fontweight="bold")
ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=6.8)
ax2.grid(True, linestyle=":", alpha=0.40)

plt.tight_layout(w_pad=2.2)
plt.savefig("../fig_model_constants.pdf", format="pdf", bbox_inches="tight")
print("Saved fig_model_constants.pdf successfully.")
