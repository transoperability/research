"""Read-only structural and bound check for the circle centralizer regularity note."""

import math
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent.parent
    tex = (root / "paper" / "main.tex").read_text(encoding="utf-8")
    required = [
        "Konstantin Khanin",
        "0<\\eta_n<1/(4\\pi)",
        "h_n'\\ge 1/2",
        "24921074",
        "CritReg",
        "CritCent",
    ]
    for token in required:
        if token not in tex:
            raise ValueError(f"Missing expected manuscript token: {token}")
    eta_bound = 1.0 / (4.0 * math.pi)
    min_deriv = 1.0 - 2.0 * math.pi * eta_bound
    if min_deriv < 0.5 - 1e-12:
        raise ValueError("Derivative lower bound check failed")
    print(f"CIRCLE_CENTRALIZER_PASS tokens={len(required)} min_deriv={min_deriv:.1f}")


if __name__ == "__main__":
    main()
