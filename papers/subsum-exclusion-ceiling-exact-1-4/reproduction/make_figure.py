import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

# --- Panel (a): Exact floor(k^2/4) height-2 symmetric ceiling ---
ks = np.arange(4, 27)
ceil_h2 = (ks * ks) // 4
ach_k = []
ach_r2 = []
for k in ks:
    best = 0
    for h in range(1, k // 2 + 1):
        b = k - 2 * h
        if b >= 2:
            r2 = h * b + h - 2
            if r2 > best:
                best = r2
    if best > 0:
        ach_k.append(k)
        ach_r2.append(best)

ax1.plot(ks, ceil_h2, color="#1f4e79", lw=2.0, label=r"Theorem 3.1 ceiling $\lfloor k^2/4 \rfloor$")
ax1.plot(ach_k, ach_r2, "o-", color="#c0392b", ms=4.2, lw=1.4, label=r"Shifted-start $R_1^*$ ($k^2/8 + O(k)$)")
ax1.fill_between(ks, ceil_h2, np.max(ceil_h2) * 1.06, color="#1f4e79", alpha=0.07)
ax1.text(11.8, 112, "Forbidden for ALL height-2\nsymmetric Ap\u00e9ry sets", color="#1f4e79",
         fontsize=8.3, ha="center", va="center", fontweight="bold")
ax1.set_title("(a) Height-2 Symmetric Ap\u00e9ry Ceiling (Theorem 3.1)")
ax1.set_xlabel(r"Symmetric generator count $k = |R_1|$")
ax1.set_ylabel(r"Height-2 count $|R_2|$")
ax1.set_xlim(4, 26.5)
ax1.set_ylim(0, 178)
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.94)

# --- Panel (b): Non-multiplicity excess t(S) - e(S) vs d_m(S) ---
ds = np.arange(13, 29)
linear_bound = ds - 2

def best_prev_N(d):
    best = None
    for h in range(4, d // 2):
        b = d - 2 * h - 1
        if b >= 4:
            val = h * b - 2 * h - b - 1
            if best is None or val > best:
                best = val
    return best

def best_new_Nstar(d):
    best = None
    for h in range(4, d // 2):
        b = d - 2 * h - 1
        if b >= 4:
            val = h * b - b - 4
            if best is None or val > best:
                best = val
    return best

prev_vals = [best_prev_N(int(d)) for d in ds]
new_vals = [best_new_Nstar(int(d)) for d in ds]

ax2.plot(ds, linear_bound, "--", color="#555555", lw=1.6, label=r"Linear threshold $d - 2$")
ax2.plot(ds, prev_vals, "s-", color="#2e86ab", ms=4.5, lw=1.6, label=r"Prior $N_{h,b}$ (super-linear $d \geq 18$)")
ax2.plot(ds, new_vals, "o-", color="#c0392b", ms=5.0, lw=2.0, label=r"New $N^*_{h,b}$ (super-linear $d \geq 15$)")

ax2.scatter([15, 16], [14, 17], color="#c0392b", s=58, zorder=5, edgecolor="white", linewidth=0.9)
ax2.annotate(r"$d=15$: $14 > 13$" + "\n" + r"($N^*_{4,6}$, $m=41$)",
             xy=(15, 14), xytext=(13.3, 30),
             arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.1),
             fontsize=8.2, color="#922b21", fontweight="bold")
ax2.annotate(r"Gain $+2h-3$",
             xy=(24, 51), xytext=(23.6, 30),
             arrowprops=dict(arrowstyle="->", color="#444444", lw=1.0),
             fontsize=8.2, color="#333333")

ax2.set_title("(b) Non-Multiplicity Excess $t(S) - e(S)$ (Theorem 4.2)")
ax2.set_xlabel("Non-multiplicity Ap\u00e9ry drop $d = d_m(S)$")
ax2.set_ylabel(r"Type-minus-embedding excess $t(S) - e(S)$")
ax2.set_xlim(12.6, 28.5)
ax2.set_ylim(2, 76)
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", frameon=True, framealpha=0.94)

plt.tight_layout(w_pad=2.2)
plt.savefig("fig_subsumbound.pdf", bbox_inches="tight")
plt.savefig("fig_subsumbound.png", bbox_inches="tight", dpi=220)
print("Saved updated fig_subsumbound.pdf and fig_subsumbound.png")
