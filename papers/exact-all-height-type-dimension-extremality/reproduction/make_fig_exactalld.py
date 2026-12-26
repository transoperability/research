"""Generate vector Figure 1 for Exact All-Height Type-Dimension Extremality."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10.5,
    "axes.titlesize": 11,
    "legend.fontsize": 8.4,
    "xtick.labelsize": 9.2,
    "ytick.labelsize": 9.2,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.25), dpi=180)

# Panel (a): Exact all-height T_max^{mingen}(d) vs prior bounds (d = 3..14)
ds = list(range(3, 15))
old_ub = [(d - 1) * (d - 2) // 2 - 1 if d >= 4 else 1 for d in ds]
new_exact = [(d * d - 4 * d + 2) // 2 if d >= 5 else (d - 2) for d in ds]
h3_prev = [(d * d - 6 * d + 8) // 2 if d >= 6 else 0 for d in ds]
h2_ub = [(d * d - 4 * d + 1) // 3 if d >= 4 else 0 for d in ds]

ax1.plot(ds, old_ub, "--", color="#7f8c8d", linewidth=1.4, label=r"Prior ceiling $\binom{d-1}{2}-1$")
ax1.plot(ds, new_exact, "-", color="#b71c1c", linewidth=2.2, label=r"Exact $T_{\max}^{\mathrm{mingen}}(d)=\lfloor(d^2-4d+2)/2\rfloor$ ($d \geq 5$)")
odd_d = [d for d in ds if d >= 5 and d % 2 == 1]
even_d = [d for d in ds if d >= 6 and d % 2 == 0]
ax1.scatter(odd_d, [(d*d - 4*d + 1)//2 for d in odd_d], color="#b71c1c", s=34, zorder=5, label=r"$\mathcal{Z}_3^{\mathrm{odd}}$ ($C^*=6m$, odd $d \geq 5$)")
ax1.scatter(even_d, [(d*d - 4*d + 2)//2 for d in even_d], color="#e65100", marker="s", s=32, zorder=5, label=r"$\mathcal{Z}_3^{\mathrm{even}}$ ($C^*=6m+1$, even $d \geq 6$)")
ax1.plot(ds[3:], h3_prev[3:], ":", color="#1565c0", linewidth=1.6, label=r"Prior height-3 $\lfloor(d^2-6d+8)/2\rfloor$")
ax1.plot(ds[1:], h2_ub[1:], "-.", color="#2e7d32", linewidth=1.5, label=r"Height-2 ceiling $\lfloor(d^2-4d+1)/3\rfloor$")

ax1.annotate(r"$d=5: 3=d-2$", xy=(5, 3), xytext=(3.2, 22),
             arrowprops=dict(arrowstyle="->", color="#424242", lw=0.9),
             fontsize=8.5, color="#212121")
ax1.annotate(r"$d=6: 7>4$", xy=(6, 7), xytext=(8.6, 4.5),
             arrowprops=dict(arrowstyle="->", color="#b71c1c", lw=0.9),
             fontsize=8.5, color="#b71c1c")

ax1.set_title(r"(a) Exact All-Height Extremality ($d = 3 \dots 14$)")
ax1.set_xlabel("Apéry drop $d = d_m(S)$")
ax1.set_ylabel(r"Type-dimension excess $t(S) - e(S)$")
ax1.set_xticks(ds)
ax1.set_ylim(-2, 84)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.93)

# Panel (b): Normalized ratio (t-e)/d^2 (d = 5..30)
ds_b = list(range(5, 31))
ratio_new = [((d*d - 4*d + 2)//2) / (d*d) for d in ds_b]
ratio_old_ub = [((d - 1)*(d - 2)//2 - 1) / (d*d) for d in ds_b]
ratio_prev_h3 = [((d*d - 6*d + 8)//2) / (d*d) for d in ds_b]
ratio_h2 = [((d*d - 4*d + 1)//3) / (d*d) for d in ds_b]

ax2.axhline(0.5, color="#212121", linestyle="--", linewidth=1.1, label=r"Universal limit $1/2$")
ax2.axhline(1.0 / 3.0, color="#2e7d32", linestyle=":", linewidth=1.1, label=r"Height-2 limit $1/3$")
ax2.plot(ds_b, ratio_old_ub, "--", color="#7f8c8d", linewidth=1.3, label=r"Prior ceiling ($\frac{1}{2}-\frac{3}{2d}$)")
ax2.plot(ds_b, ratio_new, "-", color="#b71c1c", linewidth=2.2, label=r"Exact $T_{\max}^{\mathrm{mingen}}(d)/d^2$ ($\frac{1}{2}-\frac{2}{d}$)")
ax2.plot(ds_b[1:], ratio_prev_h3[1:], ":", color="#1565c0", linewidth=1.6, label=r"Prior height-3 ($\frac{1}{2}-\frac{3}{d}$)")
ax2.plot(ds_b, ratio_h2, "-.", color="#2e7d32", linewidth=1.5, label=r"Height-2 ceiling ($\frac{1}{3}-\frac{4}{3d}$)")

ax2.set_title(r"(b) Normalized Excess $(t(S)-e(S))/d^2$ ($d = 5 \dots 30$)")
ax2.set_xlabel("Apéry drop $d = d_m(S)$")
ax2.set_ylabel(r"Normalized ratio $(t-e)/d^2$")
ax2.set_ylim(0.05, 0.54)
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="lower right", frameon=True, framealpha=0.93)

plt.tight_layout()
plt.savefig("fig_exactalld.pdf")
plt.savefig("fig_exactalld.png", dpi=180)
print("FIG_EXACTALLD_FIXED")
