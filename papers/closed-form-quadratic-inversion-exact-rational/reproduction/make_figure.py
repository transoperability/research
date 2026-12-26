import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Plot exact curve v(R, D, t) for mu = 2/5 (R = 3/5), D = 1/8 (d = 1/4)
R = 0.6
D = 0.125
L = 0.4
v2R = R**2 * D / (R - D)  # 9/95 = 0.094737
t_min = (R + D) / (R - D) # 29/19 = 1.526316
t_max = 1.72

ts = np.linspace(t_min, t_max, 400)
vs = 0.5 * R * (D * (ts + 1.0)**2 - R * ts * (ts - 1.0))

# Highlight ENC_LP_2_5: v = 1/12
v_lp = 1.0 / 12.0
Del_lp = R**2 + 8*D*R - 8*v_lp*(R-D)/R
t_lp = (2*D + R + np.sqrt(Del_lp)) / (2*(R - D))

# Admissible floor v2L = L^2 D / (L - D) = 4/55 = 0.072727
v2L = L**2 * D / (L - D)

fig, ax = plt.subplots(figsize=(6.4, 2.2), dpi=150)
ax.plot(ts, vs, color="#1f4e79", lw=1.8, label=r"Forward map $v(R,D,t) = \frac{R}{2}[D(t+1)^2 - Rt(t-1)]$")
ax.axhline(v2R, color="#666666", lw=0.9, ls="--", label=r"Kink-contact threshold $v_{\mathrm{2pt}}^R = \frac{9}{95}$")
ax.axhline(v2L, color="#a83232", lw=0.9, ls=":", label=r"Lower threshold $v_{\mathrm{2pt}}^L = \frac{4}{55}$")

ax.scatter([t_min], [v2R], color="#1f4e79", s=34, zorder=5)
ax.scatter([t_lp], [v_lp], color="#b25900", s=40, zorder=6, marker="D")

ax.annotate(r"join $(t_{\min}, v_{\mathrm{2pt}}^R) = (\frac{29}{19}, \frac{9}{95})$",
            xy=(t_min, v2R), xytext=(1.545, 0.0985), fontsize=7.0, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.8))
ax.annotate(r"ENC1: $v=\frac{1}{12},\ t^*\approx 1.5868$",
            xy=(t_lp, v_lp), xytext=(1.608, 0.0875), fontsize=7.0, color="#b25900",
            arrowprops=dict(arrowstyle="->", color="#b25900", lw=0.8))

ax.set_title(r"Exact quadratic inversion $t^*(R, D, v)$ at $\mu = 2/5$, $d = 1/4$ ($D = 1/8$)", fontsize=8.6, pad=5)
ax.set_xlabel(r"Support ratio $t = b / a$", fontsize=7.8)
ax.set_ylabel(r"Variance $v$", fontsize=7.8)
ax.tick_params(labelsize=7.3)
ax.set_xlim(1.51, 1.72)
ax.set_ylim(0.068, 0.106)
ax.grid(True, alpha=0.25, lw=0.5)
ax.legend(fontsize=6.7, loc="lower left", frameon=True, facecolor="white", framealpha=0.92)

fig.tight_layout(pad=0.55)
fig.savefig("/working_dir/c_c7bde8bca2df5c08/artifacts/file_generation/ttl=63d/h52_rc1/ir_quadratic_inversion.pdf")
print("SAVED ir_quadratic_inversion.pdf")
