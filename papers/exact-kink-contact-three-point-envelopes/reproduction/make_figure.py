import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

mu = 0.5
d = 0.25
v_min = (mu ** 2 * d) / (2.0 * mu - d) # 1/12 = 0.08333...
v_max = 0.5 * d                          # 1/8  = 0.125

v = np.linspace(v_min, v_max, 300)
mu3_R = v * (2.0 * (1.0 - mu) - 2.0 * v / d)
mu3_L = v * (2.0 * v / d - 2.0 * mu)

fig, ax = plt.subplots(figsize=(5.8, 2.4), dpi=300)

ax.fill_between(v, mu3_L, mu3_R, color="#e8eef7", alpha=0.9,
                label=r"Gap $\mu_3^{\mathrm{kc},R} - \mu_3^{\mathrm{kc},L} = 2v(1 - 2v/d)$")
ax.plot(v, mu3_R, color="#1f4e79", lw=1.7,
        label=r"Right-anchored $\{\mu - a^*, \mu, 1\}$: $\mu_3^{\mathrm{kc},R}$")
ax.plot(v, mu3_L, color="#a83232", lw=1.7, ls="--",
        label=r"Left-anchored $\{0, \mu, \mu + b^*\}$: $\mu_3^{\mathrm{kc},L}$")
ax.axhline(0.0, color="#666666", lw=0.75, ls=":")

# Witness K1 (v = 1/10)
v_k1 = 0.1
mR_k1 = 0.02
mL_k1 = -0.02
ax.scatter([v_k1, v_k1, v_max], [mR_k1, mL_k1, 0.0], color=["#1f4e79", "#a83232", "#111111"], s=24, zorder=5)
ax.vlines(v_k1, mL_k1, mR_k1, color="#333333", lw=1.0)
ax.annotate(r"$K_1$: gap $= \frac{1}{25}$", xy=(v_k1, 0.008), xytext=(v_k1 + 0.0035, 0.020),
            arrowprops=dict(arrowstyle="->", lw=0.7, color="#333333"), fontsize=7.0)
ax.annotate(r"$(1/8,\, 0)$", (v_max, 0.0), xytext=(-36, -12), textcoords="offset points", fontsize=7.0)

ax.set_xlim(v_min - 0.002, v_max + 0.003)
ax.set_ylim(-0.036, 0.036)
ax.set_xlabel(r"Variance $v$", fontsize=8.8)
ax.set_ylabel(r"Third central moment $\mu_3$", fontsize=8.8)
ax.set_title(r"Kink-contact twin curves at $\mu = 1/2$, $d = 1/4$ ($v \in [1/12,\, 1/8]$)", fontsize=9.1, pad=6)
ax.tick_params(labelsize=7.6)
ax.grid(True, lw=0.35, color="#e0e0e0")
ax.legend(loc="lower left", fontsize=6.3, frameon=True, facecolor="white", edgecolor="#cccccc")

fig.tight_layout(pad=0.6)
fig.savefig("kink_contact_envelope.pdf", format="pdf")
print("SAVED kink_contact_envelope.pdf")
