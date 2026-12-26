from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.0,
    "axes.titlesize": 8.4,
    "axes.labelsize": 7.9,
    "legend.fontsize": 6.8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.38), gridspec_kw={"width_ratios": [1.32, 1.0]})

# Panel (a): Asymmetric slice L = 4/5, R = 1/5, d = 11/50 (> R = 1/5)
# Plotted over [v_min, L^2 d / (2L - d)] subset [v_min, d/2]
L, R = 0.8, 0.2
M = max(L, R)
d = 0.22  # in (R, 2LR] = (0.20, 0.32]
vmin = R * R * d / (2.0 * R - d)
vmax = L * L * d / (2.0 * L - d)
v = np.linspace(vmin, vmax, 500)
dv = np.maximum(0.0, v - d * d)

w_fl_sym = (1.0 + 4.0 * d) * dv + 4.0 * d * d * np.sqrt(dv)
# Since d > R, U_fl^sl(L, d, v) = 0; only U_fl(R, d, v) = (L + 2d) dv + 2d^2 sqrt(dv) remains
w_fl_sl = (L + 2.0 * d) * dv + 2.0 * d * d * np.sqrt(dv)
w_cs = 2.0 * (M + d) * np.sqrt(v * dv)
u_kc_l = np.where(v >= R * d / 4.0, v * (2.0 * R - 2.0 * v / d), R * (v + d * R / 8.0))
u_kc_r = np.where(v >= L * d / 4.0, v * (2.0 * L - 2.0 * v / d), L * (v + d * L / 8.0))
w_kc = u_kc_l + u_kc_r

ax1.plot(v, w_fl_sym, color="#8C8C8C", lw=1.15, ls=":", label=r"$W_{\mathrm{fl}}$ (prior)")
ax1.plot(v, w_kc, color="#4C72B0", lw=1.2, ls="--", label=r"$W_{\mathrm{kc}}$")
ax1.plot(v, w_cs, color="#DD8452", lw=1.15, ls="-.", label=r"$W_{\mathrm{cs}}$")
ax1.plot(v, w_fl_sl, color="#55A868", lw=1.55, label=r"$W_{\mathrm{fl}}^{\mathrm{sl}}$ (sign-locked)")
ax1.fill_between(v, w_fl_sl, w_fl_sym, color="#55A868", alpha=0.12)

ax1.set_title(r"(a) Asymmetric slice $(L,d)=(4/5,\,11/50)$, $d>R$")
ax1.set_xlabel(r"Variance $v = \mathbb{E}[(X-\mu)^2]$")
ax1.set_ylabel("Width upper bound")
ax1.set_xlim(vmin - 0.002, vmax + 0.002)
ax1.set_ylim(0.0, np.max(w_fl_sym) * 1.08)
ax1.grid(alpha=0.25, lw=0.5)
ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

# Panel (b): Three-way winner counts on 1,150 distinct benchmark points
# FL includes 23 tie-at-0 points at v = d^2 (strict: 434 -> 484; total incl. ties: 457 -> 507)
labels = [r"$W_{\mathrm{fl}}$", r"$W_{\mathrm{kc}}$", r"$W_{\mathrm{cs}}$"]
sym_counts = [457, 521, 172]
sl_counts = [507, 473, 170]
x = np.arange(len(labels))
w = 0.36
b1 = ax2.bar(x - w / 2, sym_counts, width=w, color="#9DB8D2", edgecolor="#333333", lw=0.55, label="Symmetric")
b2 = ax2.bar(x + w / 2, sl_counts, width=w, color="#55A868", edgecolor="#333333", lw=0.55, label="Sign-locked")
for bar in b1:
    c = int(bar.get_height())
    ax2.text(bar.get_x() + bar.get_width() / 2, c + 10, f"{c}", ha="center", va="bottom", fontsize=6.6, color="#444444")
for bar in b2:
    c = int(bar.get_height())
    ax2.text(bar.get_x() + bar.get_width() / 2, c + 10, f"{c}", ha="center", va="bottom", fontsize=6.8, fontweight="bold")

ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_title(r"(b) Winners (1,150 distinct pts; 23 tie-at-0)")
ax2.set_ylabel("Distinct grid points")
ax2.set_ylim(0, 620)
ax2.grid(axis="y", alpha=0.25, lw=0.5)
ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

plt.tight_layout(pad=0.8)
out_path = Path(__file__).resolve().parent.parent / "fig1_sign_lock.pdf"
fig.savefig(out_path, format="pdf")
print("SAVED", out_path)
