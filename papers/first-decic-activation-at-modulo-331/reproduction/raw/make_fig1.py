import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.linewidth": 1.1,
    "mathtext.fontset": "stix",
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.25), dpi=200)
fig.subplots_adjust(left=0.08, right=0.98, top=0.86, bottom=0.19, wspace=0.28)

# Panel (a): Empty middle class (m=7 vs m=10 mod 3)
x = np.arange(3)
w = 0.34
m7_counts = [18, 0, 15]
m10_counts = [16, 0, 17]

b1 = ax1.bar(x - w/2, m7_counts, width=w, color="#3b6ea5", edgecolor="black", linewidth=0.7,
             label=r"$m=7\ (3^{23})$: 18/0/15")
b2 = ax1.bar(x + w/2, m10_counts, width=w, color="#d95f02", edgecolor="black", linewidth=0.7,
             label=r"$m=10\ (3^{31})$: 16/0/17")

for bars in (b1, b2):
    for bar in bars:
        h = int(bar.get_height())
        ax1.text(bar.get_x() + bar.get_width()/2, h + 0.6, f"{h}",
                 ha="center", va="bottom", fontsize=8.5, fontweight="bold")

ax1.set_xticks(x)
ax1.set_xticklabels([r"$k \equiv 0$" + "\n(mod 3)", r"$k \equiv 1$" + "\n(mod 3)", r"$k \equiv 2$" + "\n(mod 3)"])
ax1.set_ylabel("Nonzero count (out of 40 per class)")
ax1.set_ylim(0, 24.5)
ax1.set_title(r"(a) Empty middle class: $m=7$ vs. $m=10$ (mod 3)", fontsize=10, pad=8)
ax1.grid(axis="y", color="#dddddd", linewidth=0.7)
ax1.set_axisbelow(True)
ax1.legend(loc="upper center", frameon=True, facecolor="white", edgecolor="#eeeeee", fontsize=8)

# Panel (b): Twin repunit tower (m = 4 ... 18)
ms = np.arange(4, 19)
vals = ms + 12

ax2.plot(ms, vals, "-o", color="#1f4e79", markersize=4.5, linewidth=1.6,
         label=r"$v_3(y_k)=m+12$")
ax2.plot(17, 29, "o", color="#d95f02", markersize=9.5, markeredgecolor="black", markeredgewidth=1.0,
         zorder=5, label=r"$m=17$ split ($7\cdot 3^{29}$ vs $4\cdot 3^{29}$)")
ax2.plot(18, 30, "s", color="#2e7d32", markersize=8.5, markeredgecolor="black", markeredgewidth=1.0,
         zorder=5, label=r"$m=18$ match ($2\cdot 3^{30}$)")
ax2.axhline(31, linestyle=":", color="#b71c1c", linewidth=1.2,
            label=r"Modulus $3^{31}$ ($m=19$ vanishes)")

ax2.set_xlabel(r"Tower level $m$")
ax2.set_ylabel(r"$v_3(y_k)$")
ax2.set_xlim(3.3, 18.7)
ax2.set_ylim(15, 32.8)
ax2.set_xticks(range(4, 19, 2))
ax2.set_title(r"(b) Twin repunit tower ($m=4\dots 18$)", fontsize=10, pad=8)
ax2.grid(color="#dddddd", linewidth=0.7)
ax2.set_axisbelow(True)
ax2.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#eeeeee", fontsize=7.5)

out_pdf = "artifacts/file_generation/ttl=63d/intermediate/decic_101/paper/fig_mod617673396283947_decic.pdf"
fig.savefig(out_pdf, metadata={"CreationDate": None})
print("Saved", out_pdf)
