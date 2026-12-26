#!/usr/bin/env python3
"""Regenerate fig1_h162.png directly from TRANSITIONS in verify_h162.py."""

import ast
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_transitions(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "TRANSITIONS":
                    return ast.literal_eval(node.value)
    raise RuntimeError("TRANSITIONS not found in verify_h162.py")


def main():
    here = Path(__file__).resolve().parent
    tr = load_transitions(here / "verify_h162.py")
    sub = [row for row in tr if 120 <= row[1] <= 151]
    o_vals = [row[1] for row in sub]
    l_res = [row[7] - row[6] + 1 for row in sub]
    l_pre = [row[4] - row[3] + 1 for row in sub]
    drops = {126, 129, 137, 140, 151}

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(7.6, 4.45), dpi=220, sharex=True,
        gridspec_kw={"height_ratios": [1.2, 1.0], "hspace": 0.16}
    )

    # Top panel: L_res
    ax1.axvspan(131, 137, color="#f6c453", alpha=0.28, label="Block 26 (145)")
    ax1.axvspan(137, 147, color="#4caf50", alpha=0.20, label="Blocks 27–28 (121²)")
    ax1.plot(o_vals, l_res, "-o", color="#1b4f72", markersize=3.4, linewidth=1.25)

    for o, lr in zip(o_vals, l_res):
        if o == 138:
            ax1.annotate("+20", (o, lr), xytext=(0, 5), textcoords="offset points",
                         ha="center", fontsize=6.5, fontweight="bold", color="#7d3c98")
        elif o == 143:
            ax1.annotate("+19", (o, lr), xytext=(0, 5), textcoords="offset points",
                         ha="center", fontsize=6.5, fontweight="bold", color="#7d3c98")
        elif o == 148:
            ax1.annotate("27 (max, o<=151)", (o, lr), xytext=(-2, 5),
                         textcoords="offset points", ha="right",
                         fontsize=6.6, fontweight="bold", color="#b03a2e")

    ax1.set_ylabel(r"$L_{\mathrm{res}}(o)$", fontsize=8.5)
    ax1.set_ylim(0, 32)
    ax1.grid(True, linestyle=":", linewidth=0.5, alpha=0.6)
    ax1.legend(loc="lower left", fontsize=6.2, frameon=True, framealpha=0.88)
    ax1.tick_params(labelsize=7.5)

    # Bottom panel: L_pre
    ax2.plot(o_vals, l_pre, "-s", color="#2e4053", markersize=3.0, linewidth=1.15)
    dx = [o for o, lp in zip(o_vals, l_pre) if o in drops]
    dy = [lp for o, lp in zip(o_vals, l_pre) if o in drops]
    ax2.scatter(dx, dy, color="#c0392b", s=24, zorder=4, label="Strict -1 drop")
    for o, lp in zip(dx, dy):
        ax2.annotate(str(o), (o, lp), xytext=(0, -9), textcoords="offset points",
                     ha="center", fontsize=6.1, color="#c0392b")

    ax2.set_ylabel(r"$L_{\mathrm{pre}}(o)$", fontsize=8.5)
    ax2.set_xlabel(r"Transition index $o$", fontsize=8.5)
    ax2.set_xlim(119.3, 151.7)
    ax2.set_ylim(min(l_pre) - 2.5, max(l_pre) + 2.0)
    ax2.grid(True, linestyle=":", linewidth=0.5, alpha=0.6)
    ax2.legend(loc="upper left", fontsize=6.2, frameon=True, framealpha=0.88)
    ax2.tick_params(labelsize=7.5)

    fig.subplots_adjust(left=0.085, right=0.98, top=0.96, bottom=0.11)
    out = here / "fig1_h162.png"
    fig.savefig(out, dpi=220)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
