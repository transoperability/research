"""Generate Figure 1 for the 3^81 hexacosic paper (run from package root).

Computes Q_3(sigma)^26 mod 3 and Q_81(sigma)^25 mod 81 directly from the
verification module rather than hardcoding support or valuation sets.
"""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT / "verification"))
import verify_mod443426488243037769948249630619149892803_hexacosic as v

S = v.hensel_S_mod(v.N_SERIES, v.MOD_Y)
q = [0] * (v.N_SERIES + 1)
for k in range(2, v.N_SERIES + 1):
    Tk = (pow(3, k - 1, v.MOD_Y) * S[k] * v.INV2) % v.MOD_Y
    q[k] = ((Tk // 27) * pow(2, -1, v.MOD_D)) % v.MOD_D

Q3_dict = {k: q[k] % 3 for k in range(2, v.N_SERIES + 1) if q[k] % 3 != 0}
Q3_26 = v.poly_pow_dict(Q3_dict, 26, 3)
ks3_supp = sorted(Q3_26.keys())
ks3 = np.arange(ks3_supp[0], ks3_supp[-1] + 1)
gaps3 = {int(k) for k in ks3 if int(k) not in Q3_26}

Q81_dict = {k: q[k] % 81 for k in range(2, v.N_SERIES + 1) if q[k] % 81 != 0}
Q81_25 = v.poly_pow_dict(Q81_dict, 25, 81)
ks81_supp = sorted(Q81_25.keys())
ks81 = np.arange(ks81_supp[0], ks81_supp[-1] + 1)
gap81 = {int(k) for k in ks81 if int(k) not in Q81_25}
v_sets = {0: set(), 1: set(), 2: set(), 3: set()}
for k, val in Q81_25.items():
    vv = v.v3(val)
    if vv in v_sets:
        v_sets[vv].add(int(k))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.3), gridspec_kw={"width_ratios": [1.3, 1.3]})

# Panel (a): Q_3(sigma)^26 mod 3
vals3 = np.array([0.25 if int(k) in gaps3 else 1.0 for k in ks3])
colors3 = ["#d9d9d9" if int(k) in gaps3 else "#1f5f8b" for k in ks3]
ax1.bar(ks3, vals3, width=0.82, color=colors3, edgecolor="none")
ax1.axvspan(75.5, 80.5, color="#e8f4f8", alpha=0.7, zorder=0)
ax1.text(78, 1.09, "solid\n[76,80]", ha="center", va="bottom", fontsize=6.5, color="#1f5f8b")
ax1.set_xlim(ks3[0] - 1, ks3[-1] + 1)
ax1.set_ylim(0, 1.35)
ax1.set_yticks([0.25, 1.0])
ax1.set_yticklabels([f"gap\n({len(gaps3)})", f"supp.\n({len(ks3_supp)})"], fontsize=8)
ax1.set_xlabel(r"Exponent $k$ in $Q_3(\sigma)^{26} \ \mathrm{mod}\ 3$", fontsize=9)
ax1.set_title(r"(a) Hexacosic Layer $Q_3(\sigma)^{26} \ \mathrm{mod}\ 3$", fontsize=9.5, fontweight="bold")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_81(sigma)^25 mod 81
heights = []
cols = []
for k in ks81:
    ki = int(k)
    if ki in gap81:
        heights.append(0.35)
        cols.append("#d9d9d9")
    elif ki in v_sets[3]:
        heights.append(4.0)
        cols.append("#8e44ad")
    elif ki in v_sets[2]:
        heights.append(3.0)
        cols.append("#2ecc71")
    elif ki in v_sets[1]:
        heights.append(2.0)
        cols.append("#e67e22")
    else:
        heights.append(1.0)
        cols.append("#1f5f8b")

ax2.bar(ks81, heights, width=0.82, color=cols, edgecolor="none")
for g in sorted(gap81):
    ax2.text(g, 0.45, str(g), ha="center", va="bottom", fontsize=7, color="#333333", fontweight="bold")
for k in (60, 90):
    if k in v_sets[3]:
        ax2.text(k, 4.08, str(k), ha="center", va="bottom", fontsize=6.5, color="#6c3483", fontweight="bold")
ax2.set_xlim(ks81[0] - 1, ks81[-1] + 1)
ax2.set_ylim(0, 4.7)
ax2.set_yticks([1, 2, 3, 4])
ax2.set_yticklabels([
    rf"$v_3=0$ ({len(v_sets[0])})",
    rf"$v_3=1$ ({len(v_sets[1])})",
    rf"$v_3=2$ ({len(v_sets[2])})",
    rf"$v_3=3$ ({len(v_sets[3])})",
], fontsize=7.5)
ax2.set_xlabel(r"Exponent $k$ in $Q_{81}(\sigma)^{25} \ \mathrm{mod}\ 81$", fontsize=9)
ax2.set_title(rf"(b) $Q_{{81}}(\sigma)^{{25}} \ \mathrm{{mod}}\ 81$ ({len(ks81_supp)}/{len(ks81)}, {len(gap81)} gap)", fontsize=9.5, fontweight="bold")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

plt.tight_layout(pad=1.2)
out_pdf = PKG_ROOT / "paper" / "fig1_hexacosic_3p81.pdf"
plt.savefig(out_pdf, bbox_inches="tight")
print(f"Saved {out_pdf.relative_to(PKG_ROOT)} ({out_pdf.stat().st_size} bytes)")
