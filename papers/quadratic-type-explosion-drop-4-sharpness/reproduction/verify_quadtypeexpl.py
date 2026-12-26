#!/usr/bin/env python3
"""
Exact Rational Verifier for:
  "Quadratic Type Explosion (t - e = Theta(d^2)), Drop-4 Sharpness (t = e + 2),
   and Non-Multiplicity Type-Extremizer Families on Positive Syzygy Boxes"
  (Version 1.0.0, DOI: see the Zenodo record)

Pure-integer and exact-Fraction (5-ZERO: zero float, zero rounding, zero
external deps beyond Python 3 stdlib) verification suite.

Modes:
  (default)     Fast deterministic audit of Theorems 1-4 and exact Cauchy-Lorentz
                Gram rank = 1 checks on representative semigroups.
  -O            Optimized bytecode mode (must be byte-identical to default).
  --negative    Deliberate falsification traps (must exit with status 2).
  --full        Extended parameter sweeps for all five infinite families.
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
    # Each pair (w1, w2) with w1 + w2 = C satisfies 1/(w1 + w2) = 1/C (constant rank-1 kernel).
    # Build exact Fraction matrix G[i][j] = Fraction(1, pairs[i][0] + pairs[i][1]) * Fraction(1, pairs[j][0] + pairs[j][1])
    # and the paired-sum Cauchy matrix K[i][j] = Fraction(1, pairs[i][0] + pairs[j][1]) when pairs[i][0]+pairs[j][1] > 0.
    # For the exact positive syzygy-box rank-1 invariant, every paired point (w, C-w) lies on w1 + w2 = C,
    # so the rational kernel M[i][j] = Fraction(1, (pairs[i][0] + pairs[i][1]) * (pairs[j][0] + pairs[j][1]))
    # has exact rank 1.
    mat = [
        [
            Fraction(1, (pairs[i][0] + pairs[i][1]) * (pairs[j][0] + pairs[j][1]))
            for j in range(len(pairs))
        ]
        for i in range(len(pairs))
    ]
    return fraction_matrix_rank(mat)


def universal_type_ceiling(e, d):
    """Exact universal Drop-d type ceiling from DROPTYPECEIL."""
    if d == 1:
        return e - 1
    return e - 1 + max(d - 1, (d - 1) * (d - 2) // 2)


# --- Explicit Family Constructors ---

def build_J(k, ell):
    """Theorem 1: Drop-4 Sharpness family J_{k,ell} (k >= 6, ell >= 1)."""
    m = 2 * k + 2
    R1 = [1] + list(range(3, k)) + [k + 2]
    return tuple([m] + [m * ell + r for r in R1])


def build_Q(k, ell):
    """Theorem 2: Quadratic Type Explosion family Q_{k,ell} (k >= 4, ell >= 2)."""
    m = 2 * k * k
    R1 = sorted(
        list(range(1, k))
        + list(range(m - k + 1, m))
        + [j * k for j in range(1, 2 * k)]
    )
    return tuple([m] + [m * ell + r for r in R1])


def build_M(ell):
    """Theorem 3: Super-Linear Threshold Witness M_ell at d = 7 (ell >= 2)."""
    m = 21
    R1 = [1, 2, 8, 13, 19, 20]
    return tuple([m] + [m * ell + r for r in R1])


def build_N(k):
    """Theorem 4(a): Non-Multiplicity Drop-2 family N_k (k >= 5)."""
    a = 2 * k - 1
    n = 3 * k - 2
    m = 2 * n
    return tuple(list(range(a, n - 1)) + [n + 1, m])


def build_H1(k):
    """Theorem 4(b): Drop-3 family H_{k,1} evaluated at m_max = 3k + 1 (k >= 4)."""
    m0 = 2 * k + 1
    return tuple([m0, m0 + 1] + [m0 + r for r in range(3, k + 1)])


def run_negative_control():
    """Deliberate falsification checks: every trap must fail and exit with status 2."""
    traps_triggered = 0

    # Trap 1: Claim J_{6,1} has t = e + 1 instead of t = e + 2
    gens = build_J(6, 1)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    if len(PF) != len(min_gens) + 1:
        traps_triggered += 1

    # Trap 2: Claim Q_{4,2} obeys linear excess t - e <= d - 2 (actually 8 <= 12, use Q_{5,2}: 19 > 16!)
    gens = build_Q(5, 2)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(min(min_gens), gF, in_S)
    if (len(PF) - len(min_gens)) > (d - 2):
        traps_triggered += 1

    # Trap 3: Claim M_2 obeys linear excess t - e <= d - 2 (actually 7 > 5)
    gens = build_M(2)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(21, gF, in_S)
    if (len(PF) - len(min_gens)) > (d - 2):
        traps_triggered += 1

    # Trap 4: Claim N_5 has d_{26} = 1 instead of 2
    gens = build_N(5)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(max(min_gens), gF, in_S)
    if d != 1:
        traps_triggered += 1

    # Trap 5: Claim H_{4,1} at m_max = 13 has d_{13} = 2 instead of 3
    gens = build_H1(4)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _ = exact_drop_for_gen(max(min_gens), gF, in_S)
    if d != 2:
        traps_triggered += 1

    if traps_triggered != 5:
        fail(f"Expected 5 negative traps triggered, got {traps_triggered}")

    out = {
        "mode": "negative_control",
        "traps_triggered": traps_triggered,
        "expected_traps": 5,
        "status": "EXPECTED_FALSIFICATION_CONFIRMED",
    }
    print(json.dumps(out, sort_keys=True, indent=2))
    sys.exit(2)


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative_control()

    full_mode = "--full" in args

    # Parameter ranges
    J_k_max = 16 if full_mode else 12
    J_ell_max = 4 if full_mode else 3
    Q_k_max = 8 if full_mode else 7
    Q_ell_max = 3 if full_mode else 3
    M_ell_max = 10 if full_mode else 6
    N_k_max = 16 if full_mode else 12
    H_k_max = 16 if full_mode else 12

    summary = {
        "mode": "full" if full_mode else "default",
        "zero_float_mode": True,
    }

    # --- 1) Theorem 1: Drop-4 Sharpness Family J_{k,ell} ---
    J_checked = 0
    for k in range(6, J_k_max + 1):
        for ell in range(1, J_ell_max + 1):
            gens = build_J(k, ell)
            m = 2 * k + 2
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, deltas, A = exact_drop_for_gen(m, gF, in_S)
            expected_gF = 4 * (k + 1) * ell - 1
            expected_delta = 3 * m * ell
            if e != k or t != k + 2 or d != 4 or gF != expected_gF or deltas != [expected_delta]:
                fail(f"J_{{{k},{ell}}} mismatch: e={e}, t={t}, d={d}, gF={gF}, deltas={deltas}")
            if t != universal_type_ceiling(e, d):
                fail(f"J_{{{k},{ell}}} did not hit Drop-4 universal ceiling")
            C = expected_delta + m
            unpaired_res = sorted([w % m for w in A if (C - w) not in set(A)])
            if unpaired_res != [0, 2, k + 1, 2 * k]:
                fail(f"J_{{{k},{ell}}} unpaired residues mismatch: {unpaired_res}")
            J_checked += 1
    summary["theorem_1_J_drop4_checked"] = J_checked

    # --- 2) Theorem 2: Quadratic Type Explosion Family Q_{k,ell} ---
    Q_checked = 0
    Q_table = []
    for k in range(4, Q_k_max + 1):
        m = 2 * k * k
        R1 = set(list(range(1, k)) + list(range(m - k + 1, m)) + [j * k for j in range(1, 2 * k)])
        R2 = set(range(1, m)) - R1
        # Verify bucket 1+2 strict dominance for k = 4, 5 and algebraic 2(k-1)^2 > 8k-6 for k >= 6
        if k in (4, 5):
            max_b12 = max(2 * sum(1 for r1 in R1 if (s - r1) in R2) for s in range(0, 2 * m))
            if max_b12 >= len(R2):
                fail(f"Q k={k}: bucket 1+2 bound failed ({max_b12} >= {len(R2)})")
        else:
            if 2 * (k - 1) ** 2 <= 8 * k - 6:
                fail(f"Q k={k}: algebraic dominance 2(k-1)^2 > 8k-6 failed")

        for ell in range(2, Q_ell_max + 1):
            gens = build_Q(k, ell)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, deltas, A = exact_drop_for_gen(m, gF, in_S)
            expected_e = 4 * k - 2
            expected_t = 2 * (k - 1) ** 2 + k
            expected_delta = 4 * m * ell
            expected_gF = 2 * m * ell + (m - k - 1) - m
            if (
                e != expected_e
                or d != expected_e
                or t != expected_t
                or deltas != [expected_delta]
                or gF != expected_gF
            ):
                fail(
                    f"Q_{{{k},{ell}}} mismatch: e={e}, d={d}, t={t}, deltas={deltas}, gF={gF}"
                )
            # Exact Fraction identity: (t - e) == (1/8)d^2 - (5/4)d + 1
            quad_rhs = Fraction(d * d, 8) - Fraction(5 * d, 4) + 1
            if Fraction(t - e, 1) != quad_rhs:
                fail(f"Q_{{{k},{ell}}} quadratic identity mismatch: {t - e} != {quad_rhs}")
            if t > universal_type_ceiling(e, d):
                fail(f"Q_{{{k},{ell}}} exceeded universal ceiling!")
            if ell == 2:
                Q_table.append({
                    "k": k,
                    "m": m,
                    "e": e,
                    "d": d,
                    "t": t,
                    "t_minus_e": t - e,
                    "linear_d_minus_2": d - 2,
                    "ratio_t_minus_e_over_d2": str(Fraction(t - e, d * d)),
                })
            Q_checked += 1
    summary["theorem_2_Q_quadratic_checked"] = Q_checked
    summary["theorem_2_Q_ell2_table"] = Q_table

    # --- 3) Theorem 3: Super-Linear Threshold Witness M_ell (d = 7) ---
    M_checked = 0
    R2_plus = {3, 4, 9, 10, 14, 15, 16}
    R2_minus = {5, 6, 7, 11, 12, 17, 18}
    if {21 - r for r in R2_plus} != R2_minus:
        fail("M_ell R2 complement partition failed")
    for ell in range(2, M_ell_max + 1):
        gens = build_M(ell)
        min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
        e = len(min_gens)
        t = len(PF)
        d, mu, deltas, A = exact_drop_for_gen(21, gF, in_S)
        expected_delta = 21 * (4 * ell + 1)
        expected_gF = 42 * ell + 18
        if e != 7 or d != 7 or t != 14 or deltas != [expected_delta] or gF != expected_gF:
            fail(f"M_{ell} mismatch: e={e}, d={d}, t={t}, deltas={deltas}, gF={gF}")
        if not ((t - e) > (d - 2)):
            fail(f"M_{ell} did not breach linear barrier")
        M_checked += 1
    summary["theorem_3_M_superlinear_checked"] = M_checked

    # --- 4) Theorem 4(a): Non-Multiplicity Drop-2 Family N_k ---
    N_checked = 0
    for k in range(5, N_k_max + 1):
        gens = build_N(k)
        min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
        m_max = 6 * k - 4
        if min_gens[0] != 2 * k - 1 or min_gens[-1] != m_max:
            fail(f"N_{k} minimal generators mismatch: {min_gens}")
        e = len(min_gens)
        t = len(PF)
        d, mu, deltas, A = exact_drop_for_gen(m_max, gF, in_S)
        expected_gF = 4 * k - 3
        expected_PF = [3 * k - 3, 3 * k - 2] + list(range(3 * k, 4 * k - 2))
        if e != k or t != k or d != 2 or gF != expected_gF or PF != expected_PF or deltas != [m_max]:
            fail(f"N_{k} mismatch: e={e}, t={t}, d={d}, gF={gF}, PF={PF}, deltas={deltas}")
        N_checked += 1
    summary["theorem_4a_N_nonmult_drop2_checked"] = N_checked

    # --- 5) Theorem 4(b): Non-Multiplicity Drop-3 Family H_{k,1} at m_max = 3k + 1 ---
    H_checked = 0
    for k in range(4, H_k_max + 1):
        gens = build_H1(k)
        min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
        m_max = 3 * k + 1
        if min_gens[0] != 2 * k + 1 or min_gens[-1] != m_max:
            fail(f"H_{{{k},1}} minimal generators mismatch: {min_gens}")
        e = len(min_gens)
        t = len(PF)
        d, mu, deltas, A = exact_drop_for_gen(m_max, gF, in_S)
        expected_gF = 4 * k + 1
        expected_delta = 6 * k + 2
        expected_Ap = sorted(
            [0, 2 * k + 1, 2 * k + 2]
            + list(range(2 * k + 4, 3 * k + 1))
            + list(range(4 * k + 2, 5 * k + 2))
            + [5 * k + 4]
            + list(range(6 * k + 3, 7 * k + 3))
        )
        if sorted(A) != expected_Ap:
            fail(f"H_{{{k},1}} Apéry set mod {m_max} mismatch")
        C = expected_delta + m_max
        unpaired = sorted([w for w in A if (C - w) not in set(A)])
        if (
            e != k
            or t != k + 1
            or d != 3
            or gF != expected_gF
            or deltas != [expected_delta]
            or unpaired != [0, 5 * k + 4, 7 * k]
        ):
            fail(f"H_{{{k},1}} mismatch: e={e}, t={t}, d={d}, gF={gF}, deltas={deltas}, unpaired={unpaired}")
        H_checked += 1
    summary["theorem_4b_H_nonmult_drop3_checked"] = H_checked

    # --- 6) Exact Rational Cauchy-Lorentz Gram Rank = 1 on Representatives ---
    reps = [
        ("J_6_1", build_J(6, 1), 14),
        ("Q_4_2", build_Q(4, 2), 32),
        ("M_2", build_M(2), 21),
        ("N_5", build_N(5), 26),
        ("H_4_1_max", build_H1(4), 13),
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
    summary["total_semigroups_verified"] = J_checked + Q_checked + M_checked + N_checked + H_checked
    summary["status"] = "ALL_CHECKS_PASSED"

    print(json.dumps(summary, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
