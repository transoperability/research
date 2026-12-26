#!/usr/bin/env python3
"""Generate Figure 1 for the Second Dotriacontic Level Modulo 3^98."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np

OUT_PDF = Path(__file__).resolve().parent / "fig1_dotriacontic_3p98.pdf"

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verification"))
import verify_mod57264168970223481226273458862846808078011946889_dotriacontic as V


def main():
    S = V.hensel_S_mod(V.N_SERIES, V.MOD_Y)
    q = {}
    for k in range(2, V.N_SERIES):
        T_k = (pow(3, k - 1, V.MOD_Y) * S[k] * V.INV2) % V.MOD_Y
        q_k = ((T_k // 27) * V.INV2_D) % V.MOD_D
        if q_k != 0:
            q[k] = q_k

    new_32 = {68, 70, 75, 76, 78, 80, 81, 82, 83, 95, 97, 102, 109, 110, 111, 112, 114, 116, 117}
    layers = [
        ("A", r"$Q_9(\sigma)^{32} \,\mathrm{mod}\;9$ — 39/56 (+19 new, 17 gaps)", 32, 9, 64, new_32),
        ("B", r"$Q_{243}(\sigma)^{31} \,\mathrm{mod}\;243$ — 56/58 (+1 new: $k=80$, 2 gaps)", 31, 243, 62, {80}),
        ("C", r"$Q_{6561}(\sigma)^{30} \,\mathrm{mod}\;6561$ — frozen 60/60", 30, 6561, 60, set()),
        ("D", r"$Q_{177147}(\sigma)^{29} \,\mathrm{mod}\;177147$ — frozen 62/62", 29, 177147, 58, set()),
    ]

    fig, axes = plt.subplots(2, 2, figsize=(10.2, 5.4), dpi=180)
    axes = axes.ravel()

    color_old = "#3b6fa0"
    color_new = "#d1495b"
    color_gap = "#e5e7eb"

    for ax, (tag, title, m, mod, k0, new_set) in zip(axes, layers):
        poly = V.poly_pow_dict(q, m, mod)
        ks = np.arange(k0, 120)
        vals = []
        cols = []
        for k in ks:
            if k not in poly:
                vals.append(0.18)
                cols.append(color_gap)
            else:
                vals.append(V.v3(poly[k]) + 0.35)
                cols.append(color_new if k in new_set else color_old)
        ax.bar(ks, vals, width=0.82, color=cols, edgecolor="#1f2937", linewidth=0.25)
        ax.set_title(f"({tag}) {title}", fontsize=9.1, fontweight="bold", pad=5)
        ax.set_xlim(k0 - 1, 120)
        ax.set_ylabel(r"$v_3 + 0.35$", fontsize=8)
        ax.tick_params(labelsize=7.5)
        ax.grid(axis="y", linestyle=":", alpha=0.4)
        if tag in ("C", "D"):
            ax.set_xlabel(r"Degree $k$", fontsize=8)

    legend_handles = [
        Patch(facecolor=color_old, edgecolor="#1f2937", linewidth=0.4, label="Prior active entry"),
        Patch(facecolor=color_new, edgecolor="#1f2937", linewidth=0.4, label="New entry at $3^{98}$"),
        Patch(facecolor=color_gap, edgecolor="#1f2937", linewidth=0.4, label="Zero gap"),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=3, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(OUT_PDF, bbox_inches="tight")
    print("Saved", OUT_PDF, OUT_PDF.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
