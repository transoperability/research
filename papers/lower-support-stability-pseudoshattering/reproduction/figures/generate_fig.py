"""Generate stability threshold figure for INTAKE-LM-63 1.0.0."""
from fractions import Fraction
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def S_b(b: int, q: int, even_c3_half: bool = False) -> float:
    k = b * q + b - 1
    w = math.factorial(b - 1) * math.factorial(q) * (math.factorial(q + 1) ** (b - 1))
    tot = Fraction(0)
    for t in range(2, b):
        Q, r = divmod(k, t)
        mu = math.factorial(t - 1) * (math.factorial(Q) ** (t - r)) * (math.factorial(Q + 1) ** r)
        if b == 3:
            L = 2
        elif even_c3_half and b == 4:
            L = 2 if t == 3 else 3
        else:
            L = max(4, t - 1)
        tot += Fraction(L * Q * (q + 2) * w, mu)
    return float(tot)


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    qs = list(range(4, 13))

    series = [
        (3, False, "b = 3 (L = 2, Thm. 4.3)", "#1f4e79", "o", "-"),
        (4, True, "b = 4 (even C3: 1/2, C2: 1/3)", "#b22222", "s", "-"),
        (4, False, "b = 4 (base L = 4)", "#d97706", "s", "--"),
        (5, False, "b = 5 (base L = 4)", "#2e7d32", "^", "-"),
        (8, False, "b = 8 (base L = max(4, t-1))", "#6a1b9a", "D", "-"),
        (12, False, "b = 12 (base L = max(4, t-1))", "#4b5563", "v", "-"),
    ]

    fig, ax = plt.subplots(figsize=(6.8, 3.9))
    for b, ev, label, color, marker, ls in series:
        ys = [S_b(b, q, ev) for q in qs]
        ax.plot(qs, ys, label=label, color=color, marker=marker, linestyle=ls,
                linewidth=1.7, markersize=4.8)

    ax.axhline(1.0, color="#111827", linestyle=":", linewidth=1.3, label="Exactness threshold S = 1")
    ax.set_yscale("log")
    ax.set_ylim(1e-3, 12.0)
    ax.set_xlim(3.8, 12.2)
    ax.set_xticks(qs)
    ax.set_xlabel("Parameter q  (with k = bq + b - 1, top residue r = b - 1)")
    ax.set_ylabel("Stability sum  S_b(q)  (log scale)")
    ax.set_title("Stability Sum Decay Across Alphabet Sizes b = 3..12")
    ax.grid(True, which="both", linestyle=":", linewidth=0.5, alpha=0.55)
    ax.legend(fontsize=7.6, frameon=True, framealpha=0.92, loc="upper right")
    fig.tight_layout()
    fig.savefig(out_dir / "fig_stability_thresholds.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
