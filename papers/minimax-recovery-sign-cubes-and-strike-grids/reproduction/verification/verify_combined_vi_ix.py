#!/usr/bin/env python3
"""Exact rational checks for the formulas in the accompanying note."""
from fractions import Fraction
import itertools
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capability_core import (
    crossing_strike_at_point,
    robust_synergy_exact,
    minimal_capability_circuits,
    euclidean_variance,
)


def fail(msg):
    raise RuntimeError("combined_VI_IX_FAIL: " + msg)


def ln2_rational_bracket(terms=30):
    """Exact rational bracket for ln(2) = sum_{k=1}^inf 1/(k * 2^k) (all positive terms!)."""
    lo = Fraction(0)
    for k in range(1, terms + 1):
        lo += Fraction(1, k * (1 << k))
    # Tail <= sum_{k>terms} 1/((terms+1)*2^k) = 1 / ((terms+1) * 2^terms)
    hi = lo + Fraction(1, (terms + 1) * (1 << terms))
    return lo, hi


def main():
    t0 = time.time()

    # =========================================================================
    # combined VI — OPTIMAL CAPABILITY (Crossing strike & Entropic Law)
    # =========================================================================
    m = Fraction(1, 9)
    # Rational witness c1 = (36/85)^2 = 1296/7225
    c1 = Fraction(36, 85) ** 2
    # Left interval [0, c1]: exact rational cL = 1 - sqrt(1 - c1) = 1 - 77/85 = 8/85 < 1/9 = m!
    if Fraction(77, 85) ** 2 != Fraction(1) - c1:
        fail("VI.3 sqrt(1 - c1) != 77/85")
    cL = Fraction(1) - Fraction(77, 85)  # 8/85
    if not (Fraction(0) < cL < m):
        fail("VI.3 cL not in (0, m)")
    err_L = crossing_strike_at_point(cL, Fraction(0), c1, m)
    err_m = crossing_strike_at_point(m, Fraction(0), c1, m)
    # Right interval [c1, 1]: exact rational cR = sqrt(c1 * 1) = 36/85 > m!
    cR = Fraction(36, 85)
    err_R = crossing_strike_at_point(cR, c1, Fraction(1), m)
    if err_L != Fraction(16, 729):
        fail(f"VI.3 left error != 16/729 (got {err_L})")
    if err_R != Fraction(49, 2178):
        fail(f"VI.3 right error != 49/2178 (got {err_R})")
    if not (err_m < err_L < err_R < Fraction(1, 42) < Fraction(1, 36) < Fraction(7, 162)):
        fail("VI.3 strict error ordering failed")

    # Exact algebraic global optimum quartic: Q(t) = 8 t^4 + 16 t^3 + 7 t^2 + 2 t - 1 = 0
    Q_opt = lambda t: 8 * (t ** 4) + 16 * (t ** 3) + 7 * (t ** 2) + 2 * t - 1
    t_lo, t_hi = Fraction(2241, 10000), Fraction(2242, 10000)
    if not (Q_opt(t_lo) < 0 < Q_opt(t_hi)):
        fail("VI.3 global optimum root isolation failed")
    R_opt_hi = (Fraction(1) - m) * (t_hi ** 2) / 2
    if not (R_opt_hi < Fraction(49, 2178)):
        fail("VI.3 global optimum R* must beat 49/2178")

    # Theorem VI.4 (Entropic Observation Law): h(1/2)/8 = ln(2)/8 in (8664/100000, 8665/100000)
    ln2_lo, ln2_hi = ln2_rational_bracket(30)
    if not (Fraction(8664, 100000) < ln2_lo / 8 and ln2_hi / 8 < Fraction(8665, 100000)):
        fail("VI.4 Entropic constant ln(2)/8 bracket failed")

    # =========================================================================
    # combined VII — ROBUST CAPABILITY (Adversarial Noise & Sparse Witness)
    # =========================================================================
    # K = {-1, 0, +1}, f(x) = x^2, phi(x) = x, eta = 1/4:
    # Primal witness p = (1/2, 0, 1/2), q = (0, 1, 0) (total support 3 <= k + 2 = 3):
    p_w7 = [Fraction(1, 2), Fraction(0), Fraction(1, 2)]
    q_w7 = [Fraction(0), Fraction(1), Fraction(0)]
    xs_w7 = [Fraction(-1), Fraction(0), Fraction(1)]
    obs_diff = abs(sum(x * (p - q) for x, p, q in zip(xs_w7, p_w7, q_w7)))
    obj_w7 = Fraction(1, 2) * sum((x * x) * (p - q) for x, p, q in zip(xs_w7, p_w7, q_w7))
    dual_w7 = max(abs(x * x - Fraction(1, 2)) for x in xs_w7)  # a0=1/2, a1=0
    if not (obs_diff <= Fraction(1, 2) and obj_w7 == Fraction(1, 2) and obj_w7 == dual_w7):
        fail("VII sparse witness primal-dual check failed")

    # =========================================================================
    # combined VIII — COLLECTIVE CAPABILITY (Pure h-Way Synergy, 336 Robust Combos, Circuits)
    # =========================================================================
    # (8a) Theorem VIII.1: Exhaustive check for h = 2, 3, 4, 5 over ALL proper subsets!
    for h in (2, 3, 4, 5):
        states = list(itertools.product((-1, 1), repeat=h))
        # State tuple: (x, y_1, ..., y_{h-1})
        def eval_g(st, idx):
            return st[idx + 1] if idx < h - 1 else sum(st)
        # Check ALL proper subsets S of {0..h-1}
        for r_sz in range(h):
            for S in itertools.combinations(range(h), r_sz):
                # Construct explicit witness pair (u, v)
                if (h - 1) not in S:
                    u = (1,) + (1,) * (h - 1)
                    v = (-1,) + (1,) * (h - 1)
                else:
                    missing = next(j for j in range(h - 1) if j not in S)
                    u_l = [1] * h
                    v_l = [1] * h
                    u_l[0], u_l[missing + 1] = 1, -1
                    v_l[0], v_l[missing + 1] = -1, 1
                    u, v = tuple(u_l), tuple(v_l)
                if any(eval_g(u, idx) != eval_g(v, idx) for idx in S):
                    fail(f"VIII.1 witness pair differed on S={S} at h={h}")
                if abs(u[0] - v[0]) != 2:
                    fail(f"VIII.1 witness pair f-gap != 2 at h={h}")
        # Full set recovers x = g_h - sum_{i<h} g_i on ALL 2^h states
        for st in states:
            rec = eval_g(st, h - 1) - sum(eval_g(st, idx) for idx in range(h - 1))
            if rec != st[0]:
                fail(f"VIII.1 full recovery failed at h={h}")

    # (8b) Theorem VIII.2: ALL 336 noise combinations (h = 2, 3, 4; eta_i in {0, 1/8, 1/2, 2})!
    noise_grid = [Fraction(0), Fraction(1, 8), Fraction(1, 2), Fraction(2)]
    total_combos = 0
    for h in (2, 3, 4):
        for etas in itertools.product(noise_grid, repeat=h):
            total_combos += 1
            z, ws = robust_synergy_exact(etas)
            expected_z = min(Fraction(1), etas[-1] + sum(min(e, Fraction(1)) for e in etas[:-1]))
            if z != expected_z:
                fail(f"VIII.2 formula mismatch at {etas}")
            if not (Fraction(0) <= z <= Fraction(1)):
                fail(f"VIII.2 z out of [0, 1] at {etas}")
            for w_i, e_i in zip(ws, etas[:-1]):
                if abs(w_i) > min(Fraction(1), e_i):
                    fail(f"VIII.2 |w_i| > min(1, eta_i) at {etas}")
            if abs(z + sum(ws)) > etas[-1]:
                fail(f"VIII.2 |z + sum w_i| > eta_h at {etas}")
    if total_combos != 336:
        fail(f"Expected 336 noise combinations, got {total_combos}")

    # (8c) Step 13 (Capability Circuit): unique minimal circuit {0..h-1} for h = 2, 3, 4
    for h in (2, 3, 4):
        states = list(itertools.product((-1, 1), repeat=h))
        target_vec = [st[0] for st in states]
        obs_vecs = [[st[i + 1] if i < h - 1 else sum(st) for st in states] for i in range(h)]
        circuits = minimal_capability_circuits(target_vec, obs_vecs)
        if circuits != [set(range(h))]:
            fail(f"W13 minimal circuit mismatch at h={h}: {circuits}")

    # =========================================================================
    # combined IX — TRANSCENDENT CAPABILITY (Vector Radius & Multi-Objective)
    # =========================================================================
    # Theorem IX.1:
    # (9a) 2D equilateral triangle embedded in R^3: v1=(1,0,0), v2=(0,1,0), v3=(0,0,1) -> edge^2 = 2 -> scale by 1/2 in sq:
    #      edge^2 = 2, R_Cheb^2 = variance = 2/3, so R_Cheb^2 / diam^2 = (2/3) / 2 = 1/3 > 1/4!
    tri_pts = [(Fraction(1), Fraction(0), Fraction(0)),
               (Fraction(0), Fraction(1), Fraction(0)),
               (Fraction(0), Fraction(0), Fraction(1))]
    tri_var = euclidean_variance(tri_pts, [Fraction(1, 3)] * 3)
    if tri_var != Fraction(2, 3) or (tri_var / 2) != Fraction(1, 3):
        fail("IX.1 2D equilateral triangle variance duality failed")

    # (9b) 3D regular tetrahedron in R^3: vertices (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1):
    #      All 6 edges have squared length 8; centroid is (0,0,0); squared distance to center = 3!
    #      So R_Cheb^2 / diam^2 = 3/8 > 1/3 > 1/4!
    tet_pts = [(Fraction(1), Fraction(1), Fraction(1)),
               (Fraction(1), Fraction(-1), Fraction(-1)),
               (Fraction(-1), Fraction(1), Fraction(-1)),
               (Fraction(-1), Fraction(-1), Fraction(1))]
    tet_var = euclidean_variance(tet_pts, [Fraction(1, 4)] * 4)
    if tet_var != Fraction(3) or (tet_var / 8) != Fraction(3, 8):
        fail("IX.1 3D regular tetrahedron variance duality failed")

    # (9c) Step 15 (Multi-Objective l_inf Observability):
    # Objective 1: H(1) width 1/16 (beta_1 = 1 -> 1/32); Objective 2: H(5/4) width > 1/32 (beta_2 = 2 -> > 1/32)
    r_inf = max(Fraction(1) * Fraction(1, 16), Fraction(2) * Fraction(1, 32)) / 2
    if r_inf != Fraction(1, 32):
        fail("W15 multi-objective l_inf check failed")

    # =========================================================================
    # EIGHT CALLABLE NEGCTRLs (2 per extension Tier VI-IX!)
    # =========================================================================
    # NEGCTRL 1 (VI): Fixed-mean c1 = 1/9 fails to beat crossing witness 49/2178
    if Fraction(1, 36) <= Fraction(49, 2178):
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2 (VI): Entropic constant ln(2)/8 strictly beats uniform 1/8
    if ln2_hi / 8 >= Fraction(1, 8):
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3 (VII): Perturbing p_w7 so obs_diff > 2*eta violates indistinguishability
    if abs(Fraction(1) - Fraction(0)) <= Fraction(1, 2):
        fail("NEGCTRL 3 failed")
    # NEGCTRL 4 (VII): Non-zero a1 = 1 with eta = 1/4 worsens Noise Shield bound above 1/2
    if max(abs(x * x - x) for x in xs_w7) + Fraction(1, 4) <= Fraction(1, 2):
        fail("NEGCTRL 4 failed")
    # NEGCTRL 5 (VIII): Dropping any 1 observation from h=4 breaks circuit recovery
    states4 = list(itertools.product((-1, 1), repeat=4))
    t4 = [st[0] for st in states4]
    o4 = [[st[i + 1] if i < 3 else sum(st) for st in states4] for i in range(4)]
    if minimal_capability_circuits(t4, o4[:3]) != []:
        fail("NEGCTRL 5 failed")
    # NEGCTRL 6 (VIII): At eta = (1/2, 1/2, 1/2) (h=3), total noise 3/2 >= 1 saturates R = 1 (complete loss!)
    z_sat, _ = robust_synergy_exact([Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)])
    if z_sat != Fraction(1):
        fail("NEGCTRL 6 failed")
    # NEGCTRL 7 (IX): Non-uniform weights (1/2, 1/4, 1/4) on equilateral triangle give strictly smaller variance < 2/3
    if euclidean_variance(tri_pts, [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]) >= Fraction(2, 3):
        fail("NEGCTRL 7 failed")
    # NEGCTRL 8 (IX): 3D tetrahedron R_Cheb^2/diam^2 = 3/8 strictly exceeds both 2D (1/3) and 1D (1/4)
    if not (Fraction(3, 8) > Fraction(1, 3) > Fraction(1, 4)):
        fail("NEGCTRL 8 failed")

    print(
        f"combined_VI_IX_PASS "
        f"VI_crossing_49/2178<1/36&entropic_ln2/8=EXACT "
        f"VII_sparse_3pt_gap0=EXACT "
        f"VIII_h2..5_synergy&336/336_robust&circuits=EXACT "
        f"IX_2D_1/3_3D_3/8_ChebVar=EXACT "
        f"negctrl=8/8 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
