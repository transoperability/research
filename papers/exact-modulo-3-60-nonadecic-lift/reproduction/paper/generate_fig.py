import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.5,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)

# Panel (a): Mismatch stratification for octadecic truncation (m <= 18) mod 3^57
classes = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
v55_counts = np.array([12, 0, 13])
v56_counts = np.array([11, 6, 8])
x = np.arange(len(classes))
w = 0.52

b1 = ax1.bar(x, v55_counts, w, label=r"$v_3 = 55$ core (25)", color="#2B4C7E", edgecolor="white", linewidth=0.6)
b2 = ax1.bar(x, v56_counts, w, bottom=v55_counts, label=r"$v_3 = 56$ lift (25)", color="#C0392B", edgecolor="white", linewidth=0.6)
for i in range(3):
    tot = v55_counts[i] + v56_counts[i]
    ax1.text(x[i], tot + 0.65, str(tot), ha="center", va="bottom", fontsize=8, fontweight="bold")
ax1.set_xticks(x)
ax1.set_xticklabels(classes)
ax1.set_ylim(0, 29.5)
ax1.set_ylabel("Mismatches ($0 \\leq k < 120$)")
ax1.set_title(r"(a) Octadecic-only mismatches mod $3^{57}$")
ax1.legend(loc="upper center", frameon=True, fontsize=7.2, ncol=2)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_9(sigma)^19 mod 9 (33 nonzero terms: 15 units, 18 multiples of 3)
terms = [
    (38, 1), (39, 2), (40, 2), (42, 6), (43, 6),
    (47, 1), (48, 2), (49, 2), (50, 3), (51, 3),
    (52, 3), (53, 3), (54, 6), (55, 6), (56, 5),
    (57, 1), (58, 1), (60, 3), (61, 3), (62, 6),
    (63, 3), (64, 3), (65, 8), (66, 7), (67, 7),
    (68, 3), (71, 6), (72, 3), (73, 3), (74, 1),
    (75, 2), (76, 2), (77, 6),
]
ku = [k for k, v in terms if v % 3 != 0]
vu = [v for k, v in terms if v % 3 != 0]
km = [k for k, v in terms if v % 3 == 0]
vm = [v for k, v in terms if v % 3 == 0]

for j in range(4, 9):
    ax2.axvspan(9 * j + 1.6, 9 * j + 4.4, color="#EBF1F6", zorder=0)

markerline1, stemlines1, _ = ax2.stem(ku, vu, linefmt="#2B4C7E", markerfmt="o", basefmt=" ")
plt.setp(markerline1, color="#2B4C7E", markersize=4.0, label="Units (15)")
plt.setp(stemlines1, linewidth=1.0)
markerline2, stemlines2, _ = ax2.stem(km, vm, linefmt="#D97706", markerfmt="s", basefmt=" ")
plt.setp(markerline2, color="#D97706", markersize=3.8, label=r"Multiples of 3 (18)")
plt.setp(stemlines2, linewidth=0.95)

ax2.set_xlim(36, 79)
ax2.set_ylim(0, 9.7)
ax2.set_yticks([0, 3, 6, 9])
ax2.set_xlabel(r"Shift index $k$ (shaded: $9j + \{2,3,4\}$ blocks)")
ax2.set_ylabel(r"Residue $\;\mathrm{mod}\; 9$")
ax2.set_title(r"(b) $Q_9(\sigma)^{19}\;(\mathrm{mod}\;9)$ (33 terms, 11/11/11)")
ax2.legend(loc="upper center", frameon=True, fontsize=7.2, ncol=2)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

plt.tight_layout(pad=1.1)
plt.savefig("fig1_nonadecic_3p60.pdf", bbox_inches="tight")
print("Saved fig1_nonadecic_3p60.pdf")
