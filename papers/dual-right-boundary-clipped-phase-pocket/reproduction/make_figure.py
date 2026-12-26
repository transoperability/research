import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

mu = np.linspace(0.0, 1.0, 500)
d_max = 2.0 * mu * (1.0 - mu)
d_lc = mu * (1.0 + mu)
d_rc = (1.0 - mu) * (2.0 - mu)

mu_L = np.linspace(0.0, 1.0 / 3.0, 200)
mu_R = np.linspace(2.0 / 3.0, 1.0, 200)

fig, ax = plt.subplots(figsize=(6.0, 2.55), dpi=300)

# Global feasible arch
ax.fill_between(mu, 0.0, d_max, color="#f4f5f7", alpha=0.95, label=r"Feasible $(\mu, d)$ region ($d \leq 2\mu(1-\mu)$)")

# Left-clipped pocket (0 < mu < 1/3)
ax.fill_between(mu_L, d_lc_L := mu_L * (1.0 + mu_L), 2.0 * mu_L * (1.0 - mu_L),
                color="#c9def2", alpha=0.95, label=r"Left-clipped 3-pt pocket ($0 < \mu < 1/3$)")

# Right-clipped dual pocket (2/3 < mu < 1)
ax.fill_between(mu_R, d_rc_R := (1.0 - mu_R) * (2.0 - mu_R), 2.0 * mu_R * (1.0 - mu_R),
                color="#f5d0c9", alpha=0.95, label=r"Right-clipped 3-pt pocket ($2/3 < \mu < 1$)")

# Middle-third exclusion guides
ax.axvline(1.0 / 3.0, color="#666666", lw=0.85, ls=":")
ax.axvline(2.0 / 3.0, color="#666666", lw=0.85, ls=":")
ax.axvline(0.5, color="#999999", lw=0.7, ls="-.")

# Boundary curves
ax.plot(mu, d_max, color="#111111", lw=1.6, label=r"$d_{\max}(\mu) = 2\mu(1-\mu)$")
ax.plot(mu_L, d_lc_L, color="#1f4e79", lw=1.4, ls="--", label=r"$d_{\mathrm{lc}}(\mu) = \mu(1+\mu)$")
ax.plot(mu_R, d_rc_R, color="#a83232", lw=1.4, ls="--", label=r"$d_{\mathrm{rc}}(\mu) = (1-\mu)(2-\mu)$")

# Collapse points and max-width markers
ax.scatter([1.0/3.0, 2.0/3.0], [4.0/9.0, 4.0/9.0], color="#111111", s=24, zorder=5)
ax.annotate(r"$(1/3,\,4/9)$", (1.0/3.0, 4.0/9.0), xytext=(-40, 7), textcoords="offset points", fontsize=7.0)
ax.annotate(r"$(2/3,\,4/9)$", (2.0/3.0, 4.0/9.0), xytext=(5, 7), textcoords="offset points", fontsize=7.0)

# Max width vertical bars at mu=1/6 and mu=5/6
ax.vlines([1.0/6.0], d_lc_16 := (1.0/6.0)*(7.0/6.0), 2.0*(1.0/6.0)*(5.0/6.0), color="#1f4e79", lw=1.1)
ax.vlines([5.0/6.0], (1.0/6.0)*(7.0/6.0), 2.0*(1.0/6.0)*(5.0/6.0), color="#a83232", lw=1.1)
ax.text(0.5, 0.305, "Middle-third\nexclusion zone\n$[1/3,\\,2/3]$", fontsize=7.3, color="#333333", ha="center", va="center")
ax.text(1.0/6.0, 0.165, "max width\n$1/12$", fontsize=6.6, color="#1f4e79", ha="center")
ax.text(5.0/6.0, 0.165, "max width\n$1/12$", fontsize=6.6, color="#a83232", ha="center")

ax.set_xlim(0.0, 1.0)
ax.set_ylim(0.0, 0.56)
ax.set_xlabel(r"Mean $\mu$", fontsize=8.8)
ax.set_ylabel(r"Mean absolute deviation $d$", fontsize=8.8)
ax.set_title(r"Global $(\mu, d)$ phase map of three-point boundary-clipped pockets on $[0, 1]$", fontsize=9.2, pad=7)
ax.tick_params(labelsize=7.6)
ax.grid(True, lw=0.35, color="#e0e0e0")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 0.01), ncol=2, fontsize=6.0, frameon=True, facecolor="white", edgecolor="#cccccc")

fig.tight_layout(pad=0.6)
fig.savefig("global_mu_d_map.pdf", format="pdf")
print("SAVED global_mu_d_map.pdf")
