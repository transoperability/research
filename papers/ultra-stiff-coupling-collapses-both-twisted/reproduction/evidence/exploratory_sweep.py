"""Exploratory (NOT certified) float64 all-mode sweep for C_12 mapping tori
over grids (6,4), (7,3), (7,4) (873 nonconstant modes per seam family).

Uses numpy.linalg.eigh to compute all eigenvectors across wz_base values
extending Table 1 from 10,000 through 10,000,000 (and up to 10^9 via optional CLI args). Reuses the exact graph
builder and lower-star Morse link counter from evidence/verify.py.
This script is exploratory only and does NOT produce exact integer
upper-bound certificates.
"""
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import verify  # noqa: E402

DEFAULT_WZ = [
    10000,
    11000,
    12000,
    13000,
    14000,
    15000,
    20000,
    30000,
    50000,
    100000,
    150000,
    200000,
    300000,
    500000,
    1000000,
    2000000,
    10000000,
]
VARIANTS = ["untwisted", "half_twist", "point_inv"]


def run_sweep(wz_values):
    wpath = ROOT.joinpath("witnesses", "c12_ultra_stiff_1e6_witnesses.json")
    data = json.loads(wpath.read_text(encoding="utf-8"))
    for wz in wz_values:
        parts = []
        for var in VARIANTS:
            prof = []
            for g in data["grids"]:
                m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
                L = np.array(
                    verify.build_3d_laplacian_c12(m, k, wh, wv, wz, var),
                    dtype=np.float64,
                )
                evals, evecs = np.linalg.eigh(L)
                cnt = 0
                for idx in range(1, len(evals)):
                    v = evecs[:, idx].tolist()
                    neg_v = [-x for x in v]
                    if (
                        verify.lower_star_morse_3d_c12(v, m, k, var) == (1, 3, 3, 1)
                        and verify.lower_star_morse_3d_c12(neg_v, m, k, var) == (1, 3, 3, 1)
                    ):
                        cnt += 1
                prof.append(cnt)
            parts.append(f"{var}={sum(prof)} {prof}")
        print(f"wz={wz:8d} | " + " | ".join(parts), flush=True)


def main():
    if len(sys.argv) > 1:
        try:
            wz_values = [int(a) for a in sys.argv[1:]]
        except ValueError:
            sys.stderr.write("Usage: python3 evidence/exploratory_sweep.py [wz ...]\n")
            return 2
        if any(w <= 0 for w in wz_values):
            sys.stderr.write("Usage: python3 evidence/exploratory_sweep.py [wz ...]\n")
            return 2
        run_sweep(wz_values)
        return 0
    run_sweep(DEFAULT_WZ)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
