#!/usr/bin/env python3
"""
Exact Rational Verifier for:
  "Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups"
  (Version 1.0.3, Concept DOI: 10.5281/zenodo.25468031)

Pure-integer and exact-Fraction (zero float, zero rounding, zero assert,
zero external dependencies beyond Python 3 standard library) verification suite.

Exhaustiveness of the shift scan delta in [0, 2*gF + m]:
  Every Apéry element w in Ap(S, m) satisfies w <= gF + m. Therefore any
  involution pair w + w' = delta + m with w, w' in Ap(S, m) obeys
  delta + m <= 2*(gF + m), i.e., delta <= 2*gF + m.

Modes:
  (default)     Deterministic audit of Theorems 1-3, Corollary 1, the extended
                b = 2h - 2 (h >= 3) regime, the five small-d improved symmetric
                complementary witnesses (d = 8..12) and their K-fold lifts,
                including exact second-best pairing margin (best_mu - second_mu).
  -O            Optimized bytecode mode (byte-identical to default).
  --negative    Genuine boundary-violation and mutation falsification controls
                (exits with status 2).
  --full        Extended sweep up to d = 23, ell in {2, 3, 5}, off-diagonal b,
                and lifts up to K = 7.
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
    INF = 10**18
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
    """
    Exact positive syzygy-box Apéry drop d_m(S), all optimal shifts delta in S,
    and the second-best pairing count second_mu (for uniqueness margin).
    Scan range delta in [0, 2*gF + m] is exhaustive because max Ap(S, m) <= gF + m.
    """
    A = apery_set_for_gen(m, in_S)
    Aset = set(A)
    best_mu = -1
    second_mu = 0
    best_deltas = []
    for delta in range(0, 2 * gF + m + 1):
        if in_S(delta):
            C = delta + m
            mu = 0
            for w in A:
                if (C - w) in Aset:
                    mu += 1
            if mu > best_mu:
                if best_mu > second_mu:
                    second_mu = best_mu
                best_mu = mu
                best_deltas = [delta]
            elif mu == best_mu:
                best_deltas.append(delta)
            elif mu > second_mu:
                second_mu = mu
    return m - best_mu, best_mu, second_mu, best_deltas, A


def universal_type_ceiling(e, d):
    """Exact universal Drop-d type ceiling (doi:10.5281/zenodo.25466944)."""
    if d == 1:
        return e - 1
    return e - 1 + max(d - 1, (d - 1) * (d - 2) // 2)


# --- Explicit Family Constructors ---

def build_W_basis(h, b):
    """Return (m, R1) for the complementary modular 2-basis W_{h,b}."""
    step = 2 * h + 1
    a_list = [3 * h + 1 + j * step for j in range(b)]
    m = a_list[0] + a_list[-1]
    R1 = sorted(list(range(1, h + 1)) + a_list + list(range(m - h, m)))
    return m, R1


def build_W(h, b, ell):
    """Theorem 1: Quarter-quadratic family W_{h,b,ell}."""
    m, R1 = build_W_basis(h, b)
    return tuple([m] + [m * ell + r for r in R1]), m, R1


def build_lift(m0, R1_0, K):
    """Theorem 3: K-fold height-(3,5,8) lifted semigroup L_K(m0, R1_0)."""
    M = K * m0
    P1 = [x for x in range(1, M) if 2 * x < M and x % K != 0]
    gens = tuple([M] + [3 * M + K * r for r in R1_0] + [5 * M + u for u in P1])
    return gens, M, P1


def check_basis_hypotheses(m0, R1):
    """Verify all symmetric complementary 2-basis hypotheses of Theorem 3."""
    R1_set = set(R1)
    if {m0 - x for x in R1_set} != R1_set:
        return False, "symmetry failed"
    R2 = set(range(1, m0)) - R1_set
    nowrap = {x + y for x in R1 for y in R1 if x + y < m0}
    R2_plus = R2 & nowrap
    R2_minus = R2 - R2_plus
    if {m0 - x for x in R2_plus} != R2_minus:
        return False, "complementarity failed"
    if len(R2) <= 2 * len(R1):
        return False, "|R2| <= 2|R1|"
    pts = [0] + sorted(R1) + [m0]
    max_gap = max(pts[i + 1] - pts[i] for i in range(len(pts) - 1))
    if 2 * max_gap >= m0:
        return False, f"gap {max_gap} >= {m0}/2"
    gens0 = tuple([m0] + [3 * m0 + r for r in R1])
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens0)
    if len(min_gens) != 1 + len(R1) or len(PF) != len(R2):
        return False, "non-maximality of R1 in S(m0, R1, 3) failed"
    return True, {"max_gap": max_gap, "R2_plus_size": len(R2_plus), "R2_minus_size": len(R2_minus)}


def run_negative_control():
    """
    Genuine boundary-violation and mutation falsification controls.
    Each trap violates one hypothesis of Theorem 1 or Theorem 3 and confirms
    that the theorem's conclusion actually fails. Exits with status 2.
    """
    traps = []

    # Trap 1 (Boundary b = 1 in Theorem 1): uniqueness of optimal shift fails (2 optimal shifts)
    gens, m, _ = build_W(2, 1, 2)
    _, gF, _, _, _, in_S = compute_apery_and_invariants(gens)
    _, _, _, deltas, _ = exact_drop_for_gen(m, gF, in_S)
    if len(deltas) != 1:
        traps.append({"trap": "W_2_1_2_uniqueness_broken", "optimal_deltas": deltas})

    # Trap 2 (Boundary ell = 1 in Theorem 1): type and drop formulas collapse for W_{2,3,1}
    gens, m, _ = build_W(2, 3, 1)
    min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _, _ = exact_drop_for_gen(m, gF, in_S)
    if len(PF) != 16 or d != 8:
        traps.append({"trap": "W_2_3_1_formulas_collapsed", "observed_t": len(PF), "observed_d": d})

    # Trap 3 (Boundary h = 1 in Theorem 1): uniqueness fails for W_{1,3,2}
    gens, m, _ = build_W(1, 3, 2)
    _, gF, _, _, _, in_S = compute_apery_and_invariants(gens)
    _, _, _, deltas, _ = exact_drop_for_gen(m, gF, in_S)
    if len(deltas) != 1:
        traps.append({"trap": "W_1_3_2_uniqueness_broken", "optimal_delta_count": len(deltas)})

    # Trap 4 (Parity violation in Theorem 3): m0 = 21 odd, K = 2 even breaks drop invariance (d = 8 != 7)
    gens, M, P1 = build_lift(21, [1, 2, 8, 13, 19, 20], 2)
    _, gF, _, _, _, in_S = compute_apery_and_invariants(gens)
    d, _, _, _, _ = exact_drop_for_gen(M, gF, in_S)
    if d != 7 or 2 * len(P1) != (2 - 1) * 21:
        traps.append({"trap": "parity_violation_m21_K2", "observed_d": d, "observed_P1": len(P1)})

    # Trap 5 (Mutation of W_{2,3} residue set): removing a_0 = 7 breaks symmetry and complementarity
    m_mut, R1_mut = build_W_basis(2, 3)
    R1_mut = [r for r in R1_mut if r != 7]
    ok, reason = check_basis_hypotheses(m_mut, R1_mut)
    if not ok:
        traps.append({"trap": "mutated_R1_rejected", "reason": reason})

    if len(traps) != 5:
        fail(f"Expected 5 negative traps triggered, got {len(traps)}")

    print(json.dumps({
        "mode": "negative_control",
        "traps_triggered": len(traps),
        "expected_traps": 5,
        "traps": traps,
        "status": "EXPECTED_FALSIFICATION_CONFIRMED",
    }, sort_keys=True, indent=2))
    sys.exit(2)


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative_control()

    full_mode = "--full" in args
    d_max = 23 if full_mode else 19
    ell_vals = [2, 3, 5] if full_mode else [2]

    summary = {
        "mode": "full" if full_mode else "default",
        "zero_float_mode": True,
    }

    # --- 1) Theorems 1 & 2: Diagonal W_{h,b,ell} for every integer d = 8..d_max ---
    W_checked = 0
    W_table = []
    for d_target in range(8, d_max + 1):
        h = d_target // 4
        b = d_target - 2 * h - 1
        r_mod4 = d_target % 4
        m, R1 = build_W_basis(h, b)
        ok, info = check_basis_hypotheses(m, R1)
        if not ok:
            fail(f"Basis check failed for d={d_target} (h={h}, b={b}): {info}")

        # Verify mod-(2h+1) residue partition
        R1_set = set(R1)
        R2 = set(range(1, m)) - R1_set
        nowrap = {x + y for x in R1 for y in R1 if x + y < m}
        R2_plus = R2 & nowrap
        R2_minus = R2 - R2_plus
        if not all((x % (2 * h + 1)) >= h + 1 for x in R2_plus):
            fail(f"Mod-(2h+1) residue invariant failed for R2+ at d={d_target}")
        if not all((x % (2 * h + 1)) <= h - 1 for x in R2_minus):
            fail(f"Mod-(2h+1) residue invariant failed for R2- at d={d_target}")

        for ell in ell_vals:
            gens, _, _ = build_W(h, b, ell)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, second_mu, deltas, A = exact_drop_for_gen(m, gF, in_S)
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
                or second_mu >= mu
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
                    "best_mu": mu,
                    "second_best_mu": second_mu,
                    "uniqueness_margin": mu - second_mu,
                })
            W_checked += 1

    # --- 2) Extended b = 2h - 2 (h >= 3) regime (+2 excess for d == 3 mod 4, d >= 11) ---
    ext_records = []
    ext_pairs = [(3, 4), (4, 6), (5, 8)] if not full_mode else [(3, 4), (4, 6), (5, 8), (6, 10), (3, 9), (4, 10)]
    for h, b in ext_pairs:
        m, R1 = build_W_basis(h, b)
        ok, info = check_basis_hypotheses(m, R1)
        if not ok:
            fail(f"Extended basis W_{{{h},{b}}} failed hypotheses: {info}")
        for ell in ([2, 3] if full_mode else [2]):
            gens, _, _ = build_W(h, b, ell)
            min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, second_mu, deltas, _ = exact_drop_for_gen(m, gF, in_S)
            if e != 2 * h + b + 1 or d != e or t != 2 * h * (b + 1) or deltas != [m * (4 * ell + 1)]:
                fail(f"Extended W_{{{h},{b},{ell}}} mismatch")
            if ell == 2:
                ext_records.append({
                    "h": h,
                    "b": b,
                    "m": m,
                    "d": d,
                    "t": t,
                    "t_minus_e": t - e,
                    "ratio_over_d2": str(Fraction(t - e, d * d)),
                    "uniqueness_margin": mu - second_mu,
                })
            W_checked += 1

    summary["theorems_1_2_W_checked"] = W_checked
    summary["theorems_1_2_W_table_ell2"] = W_table
    summary["extended_b_records"] = ext_records

    # --- 3) Theorem 3: K-Fold Height-(3,5,8) Lifting at Fixed d ---
    lift_cases = [
        ("M_base_d7", 21, [1, 2, 8, 13, 19, 20], 7, 7, [1, 3, 5, 7] if full_mode else [1, 3]),
        ("W_2_3_d8", *build_W_basis(2, 3), 8, 8, [1, 2, 3, 4, 5] if full_mode else [1, 2, 3]),
        ("W_2_4_d9", *build_W_basis(2, 4), 9, 11, [1, 3, 5] if full_mode else [1, 3]),
        ("W_3_5_d12", *build_W_basis(3, 5), 12, 24, [1, 2, 3] if full_mode else [1, 2]),
    ]
    lift_checked = 0
    lift_records = []
    for name, m0, R1_0, d0, te0, K_list in lift_cases:
        ok, info = check_basis_hypotheses(m0, R1_0)
        if not ok:
            fail(f"Lift base {name} failed hypotheses: {info}")
        for K in K_list:
            gens, M, P1 = build_lift(m0, R1_0, K)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            e = len(min_gens)
            t = len(PF)
            d, mu, second_mu, deltas, A = exact_drop_for_gen(M, gF, in_S)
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
                "best_mu": mu,
                "second_best_mu": second_mu,
                "uniqueness_margin": mu - second_mu,
            })
            lift_checked += 1

    summary["theorem_3_lift_checked"] = lift_checked
    summary["theorem_3_lift_records"] = lift_records

    # --- 4) Small-d Improved Symmetric Complementary Witnesses (d = 8..12) + Lifts ---
    small_d_witnesses = [
        (8, 26, [4, 10, 11, 13, 15, 16, 22], 10, 2),
        (9, 35, [1, 6, 7, 10, 25, 28, 29, 34], 17, 3),
        (10, 42, [1, 5, 14, 17, 21, 25, 28, 37, 41], 22, 2),
        (11, 51, [1, 4, 11, 14, 20, 31, 37, 40, 47, 50], 29, 3),
        (12, 56, [9, 18, 22, 23, 26, 28, 30, 33, 34, 38, 47], 32, 2),
    ]
    small_d_records = []
    small_d_checked = 0
    for d0, m0, R1_0, te0, K_lift in small_d_witnesses:
        ok, info = check_basis_hypotheses(m0, R1_0)
        if not ok:
            fail(f"Small-d witness d={d0} failed hypotheses: {info}")
        gens0 = tuple([m0] + [3 * m0 + r for r in R1_0])
        min_gens, gF, PF, _, _, in_S = compute_apery_and_invariants(gens0)
        e0, t0 = len(min_gens), len(PF)
        d_obs, mu0, smu0, deltas0, _ = exact_drop_for_gen(m0, gF, in_S)
        if e0 != d0 or d_obs != d0 or (t0 - e0) != te0 or deltas0 != [13 * m0]:
            fail(f"Small-d witness d={d0} base mismatch")
        small_d_checked += 1

        gensK, M, P1 = build_lift(m0, R1_0, K_lift)
        min_gensK, gFK, PFK, _, _, in_SK = compute_apery_and_invariants(gensK)
        eK, tK = len(min_gensK), len(PFK)
        dK, muK, smuK, deltasK, _ = exact_drop_for_gen(M, gFK, in_SK)
        p = (K_lift - 1) * m0 // 2
        if eK != d0 + p or tK != t0 + p or dK != d0 or (tK - eK) != te0 or deltasK != [13 * M]:
            fail(f"Small-d witness d={d0} K={K_lift} lift mismatch")
        small_d_checked += 1
        small_d_records.append({
            "d": d0,
            "m0": m0,
            "t0": t0,
            "t_minus_e": te0,
            "ratio_over_d2": str(Fraction(te0, d0 * d0)),
            "max_gap": info["max_gap"],
            "base_margin": mu0 - smu0,
            "lift_K": K_lift,
            "lift_M": M,
            "lift_e": eK,
            "lift_t": tK,
            "lift_margin": muK - smuK,
        })

    summary["small_d_improved_checked"] = small_d_checked
    summary["small_d_improved_witnesses"] = small_d_records
    summary["total_semigroups_verified"] = W_checked + lift_checked + small_d_checked
    summary["status"] = "ALL_CHECKS_PASSED"

    print(json.dumps(summary, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
