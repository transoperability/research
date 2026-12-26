"""
Exact rational verifier for:
  "The Subsum-Exclusion Ceiling, Exact 1/4 Sharpness for Height-2 Symmetric
   Apery Sets, and Super-Linear Non-Multiplicity Excess for All d >= 15"

Pure-integer and fractions.Fraction arithmetic only (zero floating-point
operations, zero external dependencies, zero assert statements).

Usage:
  python3 -I -S -B verify_subsumbound.py            # Default certification (42 semigroups + 4 Gram checks)
  python3 -O -I -S -B verify_subsumbound.py         # Byte-identical optimized run
  python3 -I -S -B verify_subsumbound.py --negative # Four deliberate falsification traps (exits 2)
  python3 -I -S -B verify_subsumbound.py --full     # Extended sweep (64 semigroups up to d=26, K=4)
"""

from fractions import Fraction
import heapq
import json
import sys


def compute_apery(gens, m):
    dist = [None] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d != dist[r]:
            continue
        for g in gens:
            nd = d + g
            nr = nd % m
            if dist[nr] is None or nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return dist


def analyze_semigroup(gens, m):
    gens_sorted = sorted(set(gens))
    ap = compute_apery(gens_sorted, m)
    if any(w is None for w in ap):
        raise ValueError("Semigroup is not cofinite modulo m")
    ap_set = set(ap)

    # Exact minimal generating set G(S)
    min_g = []
    cands = sorted(set([m] + ap[1:]))
    for g in cands:
        if g == m:
            reach = [False] * (m + 1)
            reach[0] = True
            for x in min_g:
                for v in range(x, m + 1):
                    if reach[v - x]:
                        reach[v] = True
            if not reach[m]:
                min_g.append(m)
        else:
            is_min = True
            for x in ap[1:]:
                if x < g and (g - x) in ap_set:
                    is_min = False
                    break
            if is_min:
                min_g.append(g)

    min_g_set = set(min_g)
    m_is_min = m in min_g_set
    mult = min(min_g)

    # Exact maximal Apery elements -> type t(S)
    max_ap = []
    for w in ap:
        is_max = True
        for g in min_g:
            if g != m and (w + g) in ap_set:
                is_max = False
                break
        if is_max:
            max_ap.append(w)
    max_ap_set = set(max_ap)

    # Exact positive syzygy-box Apery drop d_m(S) (delta in S)
    counts = {}
    for w1 in ap:
        for w2 in ap:
            C = w1 + w2
            counts[C] = counts.get(C, 0) + 1

    best_mu = -1
    best_deltas = []
    runner_up_mu = -1
    for C, cnt in counts.items():
        delta = C - m
        if delta >= 0 and delta >= ap[delta % m]:
            if cnt > best_mu:
                runner_up_mu = best_mu
                best_mu = cnt
                best_deltas = [delta]
            elif cnt == best_mu:
                best_deltas.append(delta)
            elif cnt > runner_up_mu:
                runner_up_mu = cnt

    best_deltas.sort()
    dm = m - best_mu
    g_f = max(ap) - m
    C_opt = best_deltas[0] + m

    P = {w for w in ap if (C_opt - w) in ap_set}
    U = ap_set - P
    zero_in_P = 0 in P

    # Theorem 1: Unconditional 0 in U and Subsum-Exclusion Ceiling
    U_star = U - {0}
    M = U_star & max_ap_set
    A = U_star - M
    A0 = A & min_g_set

    # A_gen = A cap <A0>
    max_a = max(A) if A else 0
    reach_a0 = [False] * (max_a + 1)
    reach_a0[0] = True
    for g in A0:
        for val in range(g, max_a + 1):
            if reach_a0[val - g]:
                reach_a0[val] = True
    A_gen = {a for a in A if reach_a0[a]}

    P_red = {v for v in P if (C_opt - v) in max_ap_set and v not in min_g_set}
    AA_minus = {x + y for x in A_gen for y in A_gen} - A_gen

    # Verify every proper non-empty Apery subsum of every v in P_red lies in A_gen
    all_proper_in_A_gen = True
    for v in P_red:
        for x in ap[1:]:
            if x < v and (v - x) in ap_set:
                if x not in A_gen:
                    all_proper_in_A_gen = False
                    break
        if not all_proper_in_A_gen:
            break

    refined_bound = len(M - min_g_set) + len(AA_minus) - len(A0) - 1
    subsum_ok = (
        (not zero_in_P)
        and (len(U_star) == dm - 1)
        and P_red.issubset(AA_minus)
        and all_proper_in_A_gen
        and ((len(max_ap) - len(min_g)) <= refined_bound)
    )

    return {
        "m": m,
        "multiplicity": mult,
        "m_is_minimal": m_is_min,
        "m_is_non_multiplicity": m_is_min and (m > mult),
        "e": len(min_g),
        "t": len(max_ap),
        "dm": dm,
        "excess": len(max_ap) - len(min_g),
        "g_F": g_f,
        "best_mu": best_mu,
        "runner_up_mu": runner_up_mu,
        "gap": best_mu - runner_up_mu,
        "best_deltas": best_deltas,
        "zero_in_P": zero_in_P,
        "a_size": len(A),
        "a0_size": len(A0),
        "a_gen_size": len(A_gen),
        "sumset_minus_size": len(AA_minus),
        "refined_bound": refined_bound,
        "subsum_ok": subsum_ok,
        "ap": ap,
    }


def q_gram_rank(pairs):
    """Exact rank over Q of the Cauchy-Lorentz Gram matrix G_{ij} = 1/((w_i+w'_i)(w_j+w'_j))."""
    n = len(pairs)
    if n == 0:
        return 0
    mat = [
        [
            Fraction(1, (pairs[i][0] + pairs[i][1]) * (pairs[j][0] + pairs[j][1]))
            for j in range(n)
        ]
        for i in range(n)
    ]
    rank = 0
    for col in range(n):
        pivot = None
        for r in range(rank, n):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        pv = mat[rank][col]
        for c in range(col, n):
            mat[rank][c] /= pv
        for r in range(n):
            if r != rank and mat[r][col] != 0:
                factor = mat[r][col]
                for c in range(col, n):
                    mat[r][c] -= factor * mat[rank][c]
        rank += 1
    return rank


def build_Nstar(h, b):
    """Theorem 3: Shifted-start non-multiplicity family N*_{h,b} (h >= 4, b >= 4)."""
    step = h + 1
    a_list = [2 * h + j * step for j in range(b)]
    m = a_list[0] + a_list[-1]
    R1 = sorted(list(range(1, h + 1)) + a_list + list(range(m - h, m)))
    gens = [m - 1, m] + [m + r for r in R1 if r != m - 1]
    return gens, m, R1


def build_lift_nm(m0, R1_0, K):
    """Theorem 4: All-K height-(0,1,2) lifted family L_K^{nm}(N*_{h,b}) for all K >= 1."""
    M = K * m0
    gens = (
        [M - K, M]
        + [M + K * r for r in R1_0 if r != m0 - 1]
        + [2 * M + x for x in range(1, M) if x % K != 0]
    )
    return gens, M


def build_sym_h2(m, R1):
    """Height-2 symmetric Apery set semigroup with R1 = m - R1."""
    gens = [m] + [m + r for r in R1]
    return gens, m


def universal_excess_Nstar(d):
    """Exact closed-form excess (d^2 - 6d - 23 - r^2)/8 for d >= 15, d+1 = 4h + r."""
    h = (d + 1) // 4
    r = (d + 1) % 4
    b = d - 2 * h - 1
    exc = (d * d - 6 * d - 23 - r * r) // 8
    return h, b, r, exc


def run_negative_control():
    traps = 0

    # Trap 1: Claim N*_{4,6} (d = 15) obeys linear bound t - e <= d - 2 (actually 14 > 13)
    gens, m, _ = build_Nstar(4, 6)
    res = analyze_semigroup(gens, m)
    if res["dm"] == 15 and res["excess"] > res["dm"] - 2:
        traps += 1

    # Trap 2: Claim N*_{4,7} (d = 16) does not strictly beat N_{4,7} excess 12 (actually 17 > 12)
    gens, m, _ = build_Nstar(4, 7)
    res = analyze_semigroup(gens, m)
    if res["dm"] == 16 and res["excess"] > 12:
        traps += 1

    # Trap 3: Claim 0 can belong to P for delta in S on a symmetric semigroup <4, 5, 6> (actually 0 not in P)
    res0 = analyze_semigroup([4, 5, 6], 4)
    if (not res0["zero_in_P"]) and res0["subsum_ok"]:
        traps += 1

    # Trap 4: Claim a height-2 symmetric semigroup with |R1| = 6 can have |R2| > floor(36/4) = 9
    gens_s, m_s = build_sym_h2(16, [1, 2, 5, 11, 14, 15])
    res_s = analyze_semigroup(gens_s, m_s)
    r2_size = m_s - 1 - 6
    if r2_size <= (6 * 6) // 4 and res_s["t"] <= (6 * 6) // 4 + 6:
        traps += 1

    out = {
        "mode": "negative_control",
        "traps_triggered": traps,
        "expected_traps": 4,
        "status": "NEGATIVE_CONTROL_PASSED" if traps == 4 else "NEGATIVE_CONTROL_FAILED",
    }
    print(json.dumps(out, sort_keys=True))
    sys.exit(2 if traps == 4 else 1)


def run_certification(full_mode=False):
    failures = []

    # --- Part 1: Theorem 1 (Unconditional 0 in U & Subsum-Exclusion Ceiling) ---
    thm1_cases = [
        ("sym_a", 4, [4, 5, 6]),
        ("sym_b", 5, [5, 7, 9, 11]),
        ("sym_c", 7, [7, 8, 10, 12]),
        ("d4_ext", 14, [14, 15, 22, 24, 25]),
        ("d5_sym", 13, [13, 17, 19, 20, 22]),
        ("d5_asym", 19, [19, 20, 21, 27, 32]),
        ("d6_sym", 16, [16, 21, 23, 24, 25, 27]),
        ("M_nonempty_a", 11, [11, 13, 15, 19]),
        ("M_nonempty_b", 15, [15, 16, 19, 23, 29]),
        ("nm_d15", 41, build_Nstar(4, 6)[0]),
        ("nm_d16", 46, build_Nstar(4, 7)[0]),
        ("W_2_3_2", 21, [21] + [42 + r for r in [1, 2, 7, 12, 17, 19, 20]]),
    ]
    if full_mode:
        thm1_cases.extend([
            ("sym_d", 11, [11, 12, 14, 16, 18, 20]),
            ("sym_e", 8, [8, 9, 11, 13]),
            ("d4_b", 12, [12, 13, 17, 19, 23]),
            ("d5_c", 17, [17, 18, 20, 25, 31]),
            ("d6_b", 20, [20, 21, 24, 29, 34, 39]),
            ("M_nonempty_c", 18, [18, 19, 23, 28, 35]),
            ("nm_d17", 51, build_Nstar(4, 8)[0]),
            ("W_3_5_2", 48, [48] + [96 + r for r in [1, 2, 3, 10, 17, 24, 31, 38, 45, 46, 47]]),
        ])

    for label, m, gens in thm1_cases:
        res = analyze_semigroup(gens, m)
        if not res["m_is_minimal"] or not res["subsum_ok"]:
            failures.append(f"Thm1 failure on {label}")

    # --- Part 2: Theorem 2 (Exact floor(k^2/4) Height-2 Symmetric Ceiling) ---
    sym_h2_cases = []
    sym_specs = [(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4), (4, 5)]
    if full_mode:
        sym_specs.extend([(5, 4), (5, 5), (5, 6), (6, 5)])
    for h, b in sym_specs:
        step = h + 1
        a_list = [2 * h + j * step for j in range(b)]
        m = a_list[0] + a_list[-1]
        R1 = sorted(list(range(1, h + 1)) + a_list + list(range(m - h, m)))
        gens, m = build_sym_h2(m, R1)
        res = analyze_semigroup(gens, m)
        k = len(R1)
        max_h = max(w // m for w in res["ap"])
        r2_size = m - 1 - k
        ceil_h2 = (k * k) // 4
        if max_h != 2 or r2_size > ceil_h2:
            failures.append(f"Thm2 failure on ({h},{b}): max_h={max_h}, |R2|={r2_size}, ceil={ceil_h2}")
        sym_h2_cases.append((h, b, m, k, r2_size, ceil_h2))

    # --- Part 3: Theorem 3 (Shifted-start non-multiplicity family N*_{h,b}) ---
    nstar_specs = [
        (4, 4), (4, 5), (4, 6), (4, 7), (4, 8),
        (4, 9), (5, 5), (5, 6), (5, 7), (5, 8),
    ]
    if full_mode:
        nstar_specs.extend([(5, 9), (6, 6), (6, 7), (6, 8), (6, 9), (7, 11)])

    nstar_records = []
    for h, b in nstar_specs:
        gens, m, _ = build_Nstar(h, b)
        res = analyze_semigroup(gens, m)
        exp_m = (h + 1) * b + 3 * h - 1
        exp_e = 2 * h + b
        exp_t = h * b + 2 * h - 4
        exp_d = 2 * h + b + 1
        exp_exc = h * b - b - 4
        exp_gF = 2 * m - h - 1
        exp_gap = 1 if (h == 4 and b == 4) else (3 if (b == 4 or (h == 4 and b == 5)) else 4)
        ok = (
            m == exp_m
            and res["m_is_non_multiplicity"]
            and res["multiplicity"] == m - 1
            and res["e"] == exp_e
            and res["t"] == exp_t
            and res["dm"] == exp_d
            and res["excess"] == exp_exc
            and res["g_F"] == exp_gF
            and res["best_deltas"] == [4 * m]
            and res["gap"] == exp_gap
            and res["subsum_ok"]
        )
        if not ok:
            failures.append(f"Thm3 failure on N*_{h},{b}")
        if exp_d >= 15:
            uh, ub, ur, uexc = universal_excess_Nstar(exp_d)
            if (h, b) == (uh, ub):
                if exp_exc != uexc or exp_exc <= exp_d - 2:
                    failures.append(f"Thm3 universal formula mismatch at d={exp_d}")
        nstar_records.append({
            "h": h, "b": b, "m": m, "e": res["e"], "t": res["t"],
            "d": res["dm"], "excess": res["excess"], "gap": res["gap"],
            "ratio": str(Fraction(res["excess"], res["dm"] * res["dm"])),
        })

    # --- Part 4: Theorem 4 (All-K lifting L_K^{nm}(N*_{h,b})) + Q-Gram checks ---
    lift_bases = [(4, 6), (4, 7), (5, 5), (5, 6)]
    K_vals = [1, 2, 3] if not full_mode else [1, 2, 3, 4]
    lift_count = 0
    gram_checks = 0
    for h, b in lift_bases:
        _, m0, R1_0 = build_Nstar(h, b)
        e0 = 2 * h + b
        t0 = h * b + 2 * h - 4
        d0 = 2 * h + b + 1
        for K in K_vals:
            gens, M = build_lift_nm(m0, R1_0, K)
            res = analyze_semigroup(gens, M)
            ok = (
                res["m_is_non_multiplicity"]
                and res["multiplicity"] == M - K
                and res["e"] == e0 + (K - 1) * (m0 - 1)
                and res["t"] == t0 + (K - 1) * (m0 - 1)
                and res["dm"] == d0
                and res["excess"] == t0 - e0
                and res["best_deltas"] == [4 * M]
                and res["gap"] >= 4
                and res["subsum_ok"]
            )
            if not ok:
                failures.append(f"Thm4 failure on L_{K}^nm(N*_{h},{b})")
            lift_count += 1
            if K == 1:
                ap_set = set(res["ap"])
                C_opt = 5 * M
                pairs = sorted((w, C_opt - w) for w in res["ap"] if (C_opt - w) in ap_set and w <= C_opt - w)
                if q_gram_rank(pairs) != 1:
                    failures.append(f"Q-Gram rank != 1 on N*_{h},{b}")
                gram_checks += 1

    total_semigroups = len(thm1_cases) + len(sym_h2_cases) + len(nstar_records) + lift_count
    result = {
        "mode": "full" if full_mode else "default",
        "math_defects": len(failures),
        "thm1_semigroups": len(thm1_cases),
        "thm2_sym_h2_semigroups": len(sym_h2_cases),
        "thm3_nstar_semigroups": len(nstar_records),
        "thm4_lifted_semigroups": lift_count,
        "total_semigroups_certified": total_semigroups,
        "q_gram_rank1_checks": gram_checks,
        "d15_witness": {
            "family": "N*_{4,6}",
            "m": 41, "multiplicity": 40, "e": 14, "t": 28, "d": 15,
            "excess": 14, "linear_d_minus_2": 13, "gap": 4,
        },
        "d16_witness": {
            "family": "N*_{4,7}",
            "m": 46, "multiplicity": 45, "e": 15, "t": 32, "d": 16,
            "excess": 17, "linear_d_minus_2": 14, "gap": 4,
        },
        "d17_witness": {
            "family": "N*_{4,8}",
            "m": 51, "multiplicity": 50, "e": 16, "t": 36, "d": 17,
            "excess": 20, "linear_d_minus_2": 15, "gap": 4,
        },
        "failures": failures,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--negative" in args:
        run_negative_control()
    elif "--full" in args:
        run_certification(full_mode=True)
    else:
        run_certification(full_mode=False)
