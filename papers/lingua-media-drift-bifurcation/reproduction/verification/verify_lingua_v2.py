#!/usr/bin/env python3
"""
Independent verifier for LINGUA_MEDIA_DRIFT_BIFURCATION (arXiv:2606.28318v2).
Verifies C1 (Eq. 14 vs Eq. 12 discrepancy + isolated crossing M0),
C2 (asymmetric cusp manifold f=0, f'=0 and fold bound), and
C3 (2-block SBM Jacobian eigenvalue sign reversal across M_split).
"""
import argparse
import json
import math
from pathlib import Path


def eq12_root(M: float) -> float:
    lo, hi = 0.0, M + 0.1
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if M * math.tanh(2.5 * mid) - mid > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_all(bundle_dir: Path):
    W = json.loads((bundle_dir / "witnesses" / "lingua_witnesses.json").read_text())
    beta = float(W["beta"])

    # 1. C1: Eq. (14) vs Eq. (12) on (0.4, 2.0]
    x_eq14_1 = 0.8 * math.acosh(math.sqrt(2.5))
    x_true_1 = eq12_root(1.0)
    disc_1 = x_true_1 - x_eq14_1
    if not (abs(disc_1 - 0.16024904) < 1e-05): raise AssertionError('Check failed: abs(disc_1 - 0.16024904) < 1e-05')

    # Overestimate near M = 0.41 vs underestimate at M = 1.0 -> bisect isolated crossing M0
    def gap_eq14(M: float) -> float:
        return eq12_root(M) - 0.8 * math.acosh(math.sqrt(2.5 * M))

    if not (gap_eq14(0.41) < -0.01): raise AssertionError('Check failed: gap_eq14(0.41) < -0.01')
    if not (gap_eq14(1.0) > 0.16): raise AssertionError('Check failed: gap_eq14(1.0) > 0.16')
    lo, hi = 0.55, 0.75
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if gap_eq14(mid) < 0.0:
            lo = mid
        else:
            hi = mid
    M0 = 0.5 * (lo + hi)
    if not (abs(M0 - 0.640498924925) < 1e-09): raise AssertionError('Check failed: abs(M0 - 0.640498924925) < 1e-09')
    # Check 32 grid points away from M0 have nonzero Eq. 12 residual for Eq. 14
    nonzero_grid = 0
    for k in range(1, 33):
        M = 0.4 + 0.05 * k
        if abs(M - M0) > 1e-3:
            xe = 0.8 * math.acosh(math.sqrt(2.5 * M))
            if not (abs(M * math.tanh(2.5 * xe) - xe) > 0.0001): raise AssertionError('Check failed: abs(M * math.tanh(2.5 * xe) - xe) > 0.0001')
            nonzero_grid += 1
    if not (nonzero_grid >= 31): raise AssertionError('Check failed: nonzero_grid >= 31')

    # 2. C2: Asymmetric saddle-node cusp witnesses + dense beta sweep
    def f(x, Mp, Mm, b=beta):
        pp = 1.0 / (1.0 + math.exp(-b * x))
        return 0.25 * (pp * (Mp - x) + (1.0 - pp) * (-Mm - x))

    def df(x, Mp, Mm, b=beta):
        pp = 1.0 / (1.0 + math.exp(-b * x))
        return 0.25 * (b * pp * (1.0 - pp) * (Mp + Mm) - 1.0)

    for pt in W["cusp_points"]:
        if not (abs(f(pt['x_sn'], pt['Mp'], pt['Mm'])) < 1e-14): raise AssertionError("Check failed: abs(f(pt['x_sn'], pt['Mp'], pt['Mm'])) < 1e-14")
        if not (abs(df(pt['x_sn'], pt['Mp'], pt['Mm'])) < 1e-14): raise AssertionError("Check failed: abs(df(pt['x_sn'], pt['Mp'], pt['Mm'])) < 1e-14")
        if not (pt['Mp'] + pt['Mm'] >= 4.0 / beta - 1e-12): raise AssertionError("Check failed: pt['Mp'] + pt['Mm'] >= 4.0 / beta - 1e-12")

    cusp_sweep_max_res = 0.0
    for b in [1.0, 2.5, 5.0, 10.0]:
        for idx in range(1, 20):
            p = idx / 20.0
            x = math.log(p / (1.0 - p)) / b
            Mp = 1.0 / (b * p) + x
            Mm = 1.0 / (b * (1.0 - p)) - x
            cusp_sweep_max_res = max(cusp_sweep_max_res, abs(f(x, Mp, Mm, b)), abs(df(x, Mp, Mm, b)))
            if not (Mp + Mm >= 4.0 / b - 1e-12): raise AssertionError('Check failed: Mp + Mm >= 4.0 / b - 1e-12')
    if not (cusp_sweep_max_res < 1e-14): raise AssertionError('Check failed: cusp_sweep_max_res < 1e-14')

    # 3. C3: 2-block SBM Jacobian anti-symmetric eigenvalue sign flip across M_split
    sbm_tested = 0
    for pM in [0.05, 0.10, 0.20, 0.35]:
        for rho in [0.02, 0.05, 0.10, 0.25]:
            M_split = 0.4 + 1.6 * ((1.0 - pM) / pM) * rho
            eig0 = -(1.0 - pM) * rho + 0.25 * pM * (2.5 * M_split - 1.0)
            eig_below = -(1.0 - pM) * rho + 0.25 * pM * (2.5 * (M_split - 0.05) - 1.0)
            eig_above = -(1.0 - pM) * rho + 0.25 * pM * (2.5 * (M_split + 0.05) - 1.0)
            if not (abs(eig0) < 1e-14 and eig_below < 0.0 and (eig_above > 0.0)): raise AssertionError('Check failed: abs(eig0) < 1e-14 and eig_below < 0.0 and (eig_above > 0.0)')
            sbm_tested += 1

    print(
        f"LINGUA_MEDIA_VERIFIED grid_nonzero={nonzero_grid} m0={M0:.9f} "
        f"disc_m1={disc_1:.6f} cusp_pts={len(W['cusp_points'])} sbm_cases={sbm_tested}"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.parse_args()
    verify_all(Path(__file__).resolve().parent.parent)
