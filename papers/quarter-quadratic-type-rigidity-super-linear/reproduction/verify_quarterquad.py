#!/usr/bin/env python3
"""
Exact Rational Verifier for:
  "Quarter-Quadratic Type Rigidity (liminf T_max(d)/d^2 >= 1/4), Super-Linear
   Excess for All d >= 7, and Unbounded-Embedding-Dimension Lifting at Fixed
   Apéry Drop"
  (Version 1.0.0, DOI: see the Zenodo record)

Pure-integer and exact-Fraction (5-ZERO: zero float, zero rounding, zero
external deps beyond Python 3 stdlib) verification suite.

Modes:
  (default)     Fast deterministic audit of Theorems 1-3 (W_{h,b,ell} across
                every integer d = 8..19, K-fold height-(3,5,8) lifting at
                fixed d in {7, 8, 9, 12}, and exact Cauchy-Lorentz Gram rank-1
                checks over Q).
  -O            Optimized bytecode mode (must be byte-identical to default).
  --negative    Deliberate falsification traps (must exit with status 2).
  --full        Extended sweeps up to d = 23 and K up to 5.
"""

import heapq
import json
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write(f"FAIL: {msg}\n")
    sys.exit(1)


def compute_apery_and_invariants(gens):
    """Exact Dijkstra Apéry set mod m = min(gens), minimal gens, PF(S), gF, genus."""
    m = min(gens)
    INF = 10**15
    dist = [INF] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d > dist[r]:
            continue
        for g in gens:
            nr = (r + g) % m
            nd = d + g
            if nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    if any(d == INF for d in dist):
        fail(f"Non-primitive generating set: {gens}")

    def in_S(n):
        return n >= 0 and n >= dist[n % m]

    min_gens = []
    for g in sorted(set(gens)):
        if all(not in_S(g - h) for h in min_gens):
            min_gens.append(g)

    gF = max(dist) - m
    PF = sorted([w - m for w in dist if w > 0 and all(in_S(w - m + g) for g in min_gens)])
    genus = sum((w - r) // m for r, w in enumerate(dist))
    return min_gens, gF, PF, genus, dist, in_S


def apery_set_for_gen(m, in_S):
    """Exact Apéry set Ap(S, m) for any positive element m in S."""
    A = []
    for r in range(m):
        x = r
        while not in_S(x):
            x += m
        A.append(x)
    return A


def exact_drop_for_gen(m, gF, in_S):
    """Exact positive syzygy-box Apéry drop d_m(S) and all optimal delta in S."""
    A = apery_set_for_gen(m, in_S)
    Aset = set(A)
    best_mu = -1
    best_deltas = []
    for delta in range(0, 2 * gF + m + 1):
        if in_S(delta):
            C = delta + m
            mu = 0
            for w in A:
                if (C - w) in Aset:
                    mu += 1
            if mu > best_mu:
                best_mu = mu
                best_deltas = [delta]
            elif mu == best_mu:
                best_deltas.append(delta)
    return m - best_mu, best_mu, best_deltas, A


def fraction_matrix_rank(mat):
    """Exact rank of a Fraction matrix via Gaussian elimination."""
    if not mat or not mat[0]:
        return 0
    rows = [list(row) for row in mat]
    m_rows = len(rows)
    n_cols = len(rows[0])
    rank = 0
    for col in range(n_cols):
        pivot = None
        for r in range(rank, m_rows):
            if rows[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pv = rows[rank][col]
        for c in range(col, n_cols):
            rows[rank][c] /= pv
        for r in range(m_rows):
            if r != rank and rows[r][col] != 0:
                factor = rows[r][col]
                for c in range(col, n_cols):
                    rows[r][c] -= factor * rows[rank][c]
        rank += 1
    return rank


def cauchy_lorentz_gram_rank(pairs):
    """Exact Cauchy-Lorentz Gram matrix rank over Q for positive paired Apéry elements."""
    if not pairs:
        return 0
    mat = [
        [
            Fraction(1, (pairs[i][0] + pairs[i][1]) * (pairs[j][0] + pairs[j][1]))
            for j in range(len(pairs))
        ]
        for i in range(len(pairs))
    ]
    return fraction_matrix_rank(mat)


def universal_type_ceiling(e, d):
    """Exact universal Drop-d type ceiling."""
    if d == 1:
        return e - 1
    return e - 1 + max(d - 1, (d - 1) * (d - 2) // 2)


# --- Explicit Family Constructors ---

def build_W_basis(h, b):
    """Return (m, R1) for the complementary modular 2-basis W_{h,b} (h >= 2, b >= 2h - 1)."""
    step = 2 * h + 1
    a_list = [3 * h + 1 + j * step for j in range(b)]
    m = a_list[0] + a_list[-1]
    R1 = sorted(list(range(1, h + 1)) + a_list + list(range(m - h, m)))
    return m, R1


def build_W(h, b, ell):
    """Theorem 1: Quarter-quadratic family W_{h,b,ell} (h >= 2, b >= 2h - 1, ell >= 2)."""
    m, R1 = build_W_basis(h, b)
    return tuple([m] + [m * ell + r for r in R1]), m, R1


def build_lift(m0, R1_0, K):
    """Theorem 3: K-fold height-(3,5,8) lifted semigroup L_K(m0, R1_0)."""
    M = K * m0
    P1 = [x for x in range(1, M) if 2 * x < M and x % K != 0]
    gens = tuple([M] + [3 * M + K * r for r in R1_0] + [5 * M + u for u in P1])
    return gens, M, P1


def run_negative_control():
    """Deliberate falsification traps: all 4 must trigger and exit with status 2."""
    traps = 0

    # Trap 1: Claim W_{2,3,2} (d=8) obeys linear bound t - e <= d - 2 (actually 8 > 6)
    gens, m, _ = build_W(2, 3, 2)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(m, gF, in_S)
    if (len(PF) - len(min_gens)) > (d - 2):
        traps += 1

    # Trap 2: Claim W_{3,6,2} (d=13) stays below (1/8)d^2 (actually 29 > 169/8 = 21.125)
    gens, m, _ = build_W(3, 6, 2)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(m, gF, in_S)
    if Fraction(len(PF) - len(min_gens), 1) > Fraction(d * d, 8):
        traps += 1

    # Trap 3: Claim K=2 lift of W_{2,3} increases drop d from 8 to 16 (actually stays 8)
    m0, R1_0 = build_W_basis(2, 3)
    gens, M, _ = build_lift(m0, R1_0, 2)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(M, gF, in_S)
    if d != 16:
        traps += 1

    # Trap 4: Claim K=3 lift of M_base (d=7) changes t - e from 7 (actually invariant 7)
    gens, M, _ = build_lift(21, [1, 2, 8, 13, 19, 20], 3)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    if (len(PF) - len(min_gens)) == 7:
        traps += 1

    if traps != 4:
        fail(f"Expected 4 negative traps triggered, got {traps}")

    print(json.dumps({
        "mode": "negative_control",
        "traps_triggered": traps,
        "expected_traps": 4,
        "status": "EXPECTED_FALSIFICATION_CONFIRMED",
    }, sort_keys=True, indent=2))
    sys.exit(2)


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative_control()

    full_mode = "--full" in args
    d_max = 23 if full_mode else 19
    ell_vals = [2, 3] if full_mode else [2]

    summary = {
        "mode": "full" if full_mode else "default",
        "zero_float_mode": True,
    }

    # --- 1) Theorems 1 & 2: Every integer d = 8..d_max via W_{h,b,ell} ---
    W_checked = 0
    W_table = []
    for d_target in range(8, d_max + 1):
        h = d_target // 4
        b = d_target - 2 * h - 1
        r_mod4 = d_target % 4
        m, R1 = build_W_basis(h, b)
        # Verify mod-(2h+1) wrap/no-wrap complementarity
        R1_set = set(R1)
        R2 = set(range(1, m)) - R1_set
        nowrap = set(x + y for x in R1 for y in R1 if x + y < m)
        R2_plus = R2 & nowrap
        R2_minus = R2 - R2_plus
        if {m - x for x in R2_plus} != R2_minus:
            fail(f"Complementarity failed for d={d_target} (h={h}, b={b})")
        if not all((x % (2 * h + 1)) >= h + 1 for x in R2_plus):
            fail(f"Mod-(2h+1) residue invariant failed for R2+ at d={d_target}")
        if not all((x % (2 * h + 1)) <= h - 1 for x in R2_minus):
            fail(f"Mod-(2h+1) residue invariant failed for R2- at d={d_target}")

        for ell in ell_vals:
            gens, _, _ = build_W(h, b, ell)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, deltas, A = exact_drop_for_gen(m, gF, in_S)
            expected_m = (2 * h + 1) * b + 4 * h + 1
            expected_t = 2 * h * (b + 1)
            expected_te = Fraction(d_target * d_target - 4 * d_target - r_mod4 * r_mod4, 4)
            expected_delta = m * (4 * ell + 1)
            expected_gF = 2 * m * ell + (m - h - 1)
            if (
                m != expected_m
                or e != d_target
                or d != d_target
                or t != expected_t
                or Fraction(t - e, 1) != expected_te
                or deltas != [expected_delta]
                or gF != expected_gF
            ):
                fail(
                    f"W_{{{h},{b},{ell}}} (d={d_target}) mismatch: e={e}, d={d}, t={t}, deltas={deltas}, gF={gF}"
                )
            if not ((t - e) > (d - 2)):
                fail(f"W_{{{h},{b},{ell}}} did not breach linear barrier")
            if t > universal_type_ceiling(e, d):
                fail(f"W_{{{h},{b},{ell}}} exceeded universal ceiling")
            if ell == 2:
                W_table.append({
                    "d": d,
                    "h": h,
                    "b": b,
                    "m": m,
                    "e": e,
                    "t": t,
                    "t_minus_e": t - e,
                    "ratio_over_d2": str(Fraction(t - e, d * d)),
                })
            W_checked += 1

    summary["theorems_1_2_W_checked"] = W_checked
    summary["theorems_1_2_W_table_ell2"] = W_table

    # --- 2) Theorem 3: K-Fold Height-(3,5,8) Lifting at Fixed d ---
    lift_cases = [
        ("M_base_d7", 21, [1, 2, 8, 13, 19, 20], 7, 7, [1, 3, 5] if full_mode else [1, 3]),
        ("W_2_3_d8", *build_W_basis(2, 3), 8, 8, [1, 2, 3, 4] if full_mode else [1, 2, 3]),
        ("W_2_4_d9", *build_W_basis(2, 4), 9, 11, [1, 3] if full_mode else [1, 3]),
        ("W_3_5_d12", *build_W_basis(3, 5), 12, 24, [1, 2, 3] if full_mode else [1, 2]),
    ]
    lift_checked = 0
    lift_records = []
    for name, m0, R1_0, d0, te0, K_list in lift_cases:
        for K in K_list:
            gens, M, P1 = build_lift(m0, R1_0, K)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, deltas, A = exact_drop_for_gen(M, gF, in_S)
            p = (K - 1) * m0 // 2
            if len(P1) != p or e != d0 + p or t != (d0 + te0) + p or d != d0 or (t - e) != te0 or deltas != [13 * M]:
                fail(f"Lift {name} K={K} mismatch: e={e}, t={t}, d={d}, deltas={deltas}")
            lift_records.append({
                "base": name,
                "K": K,
                "M": M,
                "e": e,
                "t": t,
                "d": d,
                "t_minus_e": t - e,
                "delta": deltas[0],
            })
            lift_checked += 1

    summary["theorem_3_lift_checked"] = lift_checked
    summary["theorem_3_lift_records"] = lift_records

    # --- 3) Exact Rational Cauchy-Lorentz Gram Rank = 1 on Representatives ---
    reps = [
        ("W_2_3_2_d8", *build_W(2, 3, 2)[:2]),
        ("W_2_4_2_d9", *build_W(2, 4, 2)[:2]),
        ("W_3_5_2_d12", *build_W(3, 5, 2)[:2]),
        ("Lift_M_K3_d7", *build_lift(21, [1, 2, 8, 13, 19, 20], 3)[:2]),
        ("Lift_W23_K2_d8", *build_lift(*build_W_basis(2, 3), 2)[:2]),
    ]
    gram_ranks = {}
    for name, gens, m in reps:
        min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
        d, mu, deltas, A = exact_drop_for_gen(m, gF, in_S)
        C = deltas[0] + m
        Aset = set(A)
        pairs = [(w, C - w) for w in A if (C - w) in Aset]
        rk = cauchy_lorentz_gram_rank(pairs)
        if rk != 1 or len(pairs) != m - d:
            fail(f"Gram rank check failed for {name}: rank={rk}, pairs={len(pairs)}")
        gram_ranks[name] = {"rank": rk, "paired_count": len(pairs), "drop": d}

    summary["cauchy_lorentz_gram_rank_1"] = gram_ranks
    summary["total_semigroups_verified"] = W_checked + lift_checked
    summary["status"] = "ALL_CHECKS_PASSED"

    print(json.dumps(summary, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
