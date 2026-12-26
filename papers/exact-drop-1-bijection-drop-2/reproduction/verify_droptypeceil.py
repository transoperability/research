#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Exact Drop-1 Bijection, the Drop-2 Type Ceiling (t <= e), and
   Universal Quadratic-in-d Type Rigidity on Positive Syzygy Boxes"
  (SELF-25357858-DROPTYPECEIL, Version 1.0.0)

Modes:
  default (no flags) : Fast exact certification of Theorems 1-4 (families F_{k,l},
                       H_{k,l}, Drop-1 bijection checks, universal Drop-d bound
                       algebra, and exact positive syzygy-box / Cauchy-Lorentz
                       Gram ranks via pure Fraction arithmetic).
  --full             : Full certification including the exhaustive g_F <= 18
                       census (1,654 semigroups, 11,373 generator pairs).
  --negative         : Intentional falsification control (tests a known false
                       claim and exits with code 2).

Zero floating-point arithmetic: all matrix ranks and Gram entries use
fractions.Fraction exclusively.
"""

import sys
import json
from fractions import Fraction


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def compute_apery_and_invariants(gens):
    """Exact Dijkstra Apéry set mod m = min(gens), minimal gens, PF(S), gF, genus."""
    m = min(gens)
    INF = 10**12
    dist = [INF] * m
    dist[0] = 0
    # Simple deterministic O(m * |gens| * passes) Bellman-Ford / priority queue
    import heapq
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
    A = []
    for r in range(m):
        w = r
        while not in_S(w):
            w += m
        A.append(w)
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


def positive_box_solutions(a, V, target):
    """All integer tuples c with 1 <= c_i <= V_i and sum(c_i * a_i) == target."""
    e = len(a)
    suffix_min = [0] * (e + 1)
    for i in range(e - 1, -1, -1):
        suffix_min[i] = suffix_min[i + 1] + a[i]
    sols = []

    def rec(idx, rem, cur):
        if idx == e - 1:
            g = a[idx]
            if rem >= g and rem % g == 0:
                c = rem // g
                if 1 <= c <= V[idx]:
                    sols.append(tuple(cur + [c]))
            return
        g = a[idx]
        rem_after_min = rem - suffix_min[idx + 1]
        if rem_after_min < g:
            return
        max_c = V[idx]
        if rem_after_min // g < max_c:
            max_c = rem_after_min // g
        for c in range(1, max_c + 1):
            rec(idx + 1, rem - c * g, cur + [c])

    rec(0, target, [])
    return sols


def box_holes_exact(a, V, in_S):
    """Compute exact positive syzygy-box holes in [S_min, S_max] for box [1, V_i]."""
    S_min = sum(a)
    S_max = sum(a[i] * V[i] for i in range(len(a)))
    # DP reachable sums in [S_min, S_max]
    reach = {0}
    for g, vmax in zip(a, V):
        nxt = set()
        for val in reach:
            for c in range(1, vmax + 1):
                nxt.add(val + c * g)
        reach = nxt
    holes = [n for n in range(S_min, S_max + 1) if n not in reach and in_S(n)]
    return S_min, S_max, holes


def fraction_matrix_rank(mat):
    """Exact Gaussian elimination over Q using Fraction."""
    if not mat:
        return 0
    rows = [list(r) for r in mat]
    m_rows = len(rows)
    n_cols = len(rows[0])
    rank = 0
    for col in range(n_cols):
        piv = None
        for r in range(rank, m_rows):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][col]
        for r in range(rank + 1, m_rows):
            if rows[r][col] != 0:
                factor = rows[r][col] / pv
                for c in range(col, n_cols):
                    rows[r][c] -= factor * rows[rank][c]
        rank += 1
    return rank


def cauchy_lorentz_gram_rank(sols):
    """Exact rank of K_{ij} = 1 / (1 + ||s_i - s_j||_2^2) over Q."""
    n = len(sols)
    if n == 0:
        return 0
    mat = []
    for i in range(n):
        si = sols[i]
        row = []
        for j in range(n):
            sj = sols[j]
            d2 = 0
            for k in range(len(si)):
                diff = si[k] - sj[k]
                d2 += diff * diff
            row.append(Fraction(1, 1 + d2))
        mat.append(row)
    return fraction_matrix_rank(mat)


def universal_type_ceiling(e, d):
    """Exact universal Drop-d type ceiling: e - 1 + max(d - 1, (d-1)*(d-2)//2)."""
    s = d - 1
    return e - 1 + max(s, s * (s - 1) // 2)


def build_F(k, ell):
    """Drop-2 Type-extremizer family F_{k,ell} (k >= 4, ell >= 1): e = t = k, d_{2k} = 2."""
    m = 2 * k
    return tuple([m] + [m * ell + r for r in range(1, k - 1)] + [m * ell + k + 1])


def build_H(k, ell):
    """Drop-3 Type-extremizer family H_{k,ell} (k >= 4, ell >= 1): e = k, t = k+1, d_{2k+1} = 3."""
    m = 2 * k + 1
    return tuple([m, m * ell + 1] + [m * ell + r for r in range(3, k + 1)])


def enum_semigroups_gF(gF):
    """Exhaustively enumerate all primitive numerical semigroups with exact Frobenius number gF."""
    res = []

    def dfs(S_set, idx):
        if idx > gF:
            def in_S(y):
                return y >= 0 and (y > gF or y in S_set)
            gens = []
            for x in range(1, gF + 1):
                if x in S_set and all(not in_S(x - g) for g in gens):
                    gens.append(x)
            m = gens[0] if gens else gF + 1
            for x in range(gF + 1, gF + m + 1):
                if all(not in_S(x - g) for g in gens):
                    gens.append(x)
            res.append((tuple(gens), S_set))
            return
        if idx == gF or idx in S_set:
            dfs(S_set, idx + 1)
            return
        dfs(S_set, idx + 1)
        if (gF - idx) in S_set:
            return
        new_set = set(S_set)
        q = [idx]
        ok = True
        while q and ok:
            cur = q.pop()
            if cur > gF or cur in new_set:
                continue
            if cur == gF:
                ok = False
                break
            new_set.add(cur)
            for s in list(new_set):
                nxt = cur + s
                if nxt == gF:
                    ok = False
                    break
                if nxt < gF and nxt not in new_set:
                    q.append(nxt)
        if ok:
            dfs(new_set, idx + 1)

    dfs({0}, 1)
    return res


def run_negative_control():
    """Intentional falsification: claim t(S) <= e(S) - 1 holds for ALL Drop-2 pairs (false for even m)."""
    gens = build_F(4, 1)  # <8, 9, 10, 13>
    min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
    d, mu, deltas, A = exact_drop_for_gen(min_gens[0], gF, in_S)
    e = len(min_gens)
    t = len(PF)
    if d == 2 and t > e - 1:
        sys.stderr.write(
            f"NEGATIVE CONTROL TRIGGERED (expected): F_{{4,1}}={min_gens} has d_8={d}, "
            f"e={e}, t={t} > e-1={e-1}, refuting the false claim that t <= e-1 holds for even m.\n"
        )
        sys.exit(2)
    fail("Negative control failed to trigger!")


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative_control()
    full_mode = "--full" in args

    summary = {}

    # 1) Verify algebraic maximum of universal Drop-d bound for s = 0..25
    for s in range(0, 26):
        best = -10**9
        for a0 in range(s + 1):
            for b0 in range(s + 1 - a0):
                for c in range(s + 1 - a0 - b0):
                    val = (b0 - a0) + (a0 * (a0 + 1)) // 2 + a0 * (s - a0 - c - b0)
                    if val > best:
                        best = val
        expected = max(s, s * (s - 1) // 2)
        if best != expected:
            fail(f"Universal bound algebra mismatch at s={s}: {best} != {expected}")
    summary["universal_bound_algebra_s_0_to_25"] = "PASS"

    # 2) Verify Drop-2 Type-extremizer family F_{k,ell} for k=4..10, ell=1..3
    f_checks = 0
    f_gram_checks = []
    for k in range(4, 11):
        for ell in range(1, 4):
            gens = build_F(k, ell)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            if tuple(min_gens) != gens:
                fail(f"F_{{{k},{ell}}} not minimal: {min_gens} vs {gens}")
            e = len(min_gens)
            t = len(PF)
            if e != k or t != k:
                fail(f"F_{{{k},{ell}}} invariant mismatch: e={e}, t={t}, expected {k}")
            if gF != 4 * k * ell - 1:
                fail(f"F_{{{k},{ell}}} gF mismatch: {gF} != {4*k*ell - 1}")
            d, mu, deltas, A = exact_drop_for_gen(2 * k, gF, in_S)
            if d != 2 or deltas != [6 * k * ell]:
                fail(f"F_{{{k},{ell}}} drop mismatch: d={d}, deltas={deltas}")
            # Verify midline w_k = 4*k*ell + k is maximal and non-minimal
            w_mid = A[k]
            if w_mid != 4 * k * ell + k:
                fail(f"F_{{{k},{ell}}} midline mismatch: {w_mid}")
            if (w_mid - 2 * k) not in PF or w_mid in min_gens:
                fail(f"F_{{{k},{ell}}} midline characterization failed")
            f_checks += 1
            if k <= 5 and ell == 1:
                V = [3] * e
                S_min, S_max, holes = box_holes_exact(min_gens, V, in_S)
                # Pick a target in the box interior with multiple positive solutions
                best_t, best_sols = None, []
                for cand in range(S_min, S_max + 1):
                    sc = positive_box_solutions(min_gens, V, cand)
                    if len(sc) > len(best_sols):
                        best_t, best_sols = cand, sc
                target, sols = best_t, best_sols
                if len(sols) < 2:
                    fail(f"F_{{{k},{ell}}} expected >=2 box solutions")
                rk = cauchy_lorentz_gram_rank(sols)
                if rk != len(sols):
                    fail(f"F_{{{k},{ell}}} CL Gram rank deficiency: {rk} != {len(sols)}")
                f_gram_checks.append({
                    "family": f"F_{{{k},{ell}}}",
                    "e": e, "t": t, "gF": gF, "delta": deltas[0],
                    "V": V, "n_holes": len(holes),
                    "sample_target": target, "n_sols": len(sols), "cl_rank": rk
                })
    summary["F_family_verified_count"] = f_checks
    summary["F_gram_checks"] = f_gram_checks

    # 3) Verify Drop-3 Type-extremizer family H_{k,ell} for k=4..10, ell=1..3
    h_checks = 0
    h_gram_checks = []
    for k in range(4, 11):
        for ell in range(1, 4):
            gens = build_H(k, ell)
            min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
            if tuple(min_gens) != gens:
                fail(f"H_{{{k},{ell}}} not minimal: {min_gens} vs {gens}")
            e = len(min_gens)
            t = len(PF)
            if e != k or t != k + 1:
                fail(f"H_{{{k},{ell}}} invariant mismatch: e={e}, t={t}, expected ({k},{k+1})")
            if gF != 2 * (2 * k + 1) * ell - 1:
                fail(f"H_{{{k},{ell}}} gF mismatch: {gF} != {2*(2*k+1)*ell - 1}")
            d, mu, deltas, A = exact_drop_for_gen(2 * k + 1, gF, in_S)
            if d != 3 or deltas != [3 * (2 * k + 1) * ell]:
                fail(f"H_{{{k},{ell}}} drop mismatch: d={d}, deltas={deltas}")
            h_checks += 1
            if k <= 5 and ell == 1:
                V = [3] * e
                S_min, S_max, holes = box_holes_exact(min_gens, V, in_S)
                best_t, best_sols = None, []
                for cand in range(S_min, S_max + 1):
                    sc = positive_box_solutions(min_gens, V, cand)
                    if len(sc) > len(best_sols):
                        best_t, best_sols = cand, sc
                target, sols = best_t, best_sols
                if len(sols) < 2:
                    fail(f"H_{{{k},{ell}}} expected >=2 box solutions")
                rk = cauchy_lorentz_gram_rank(sols)
                if rk != len(sols):
                    fail(f"H_{{{k},{ell}}} CL Gram rank deficiency: {rk} != {len(sols)}")
                h_gram_checks.append({
                    "family": f"H_{{{k},{ell}}}",
                    "e": e, "t": t, "gF": gF, "delta": deltas[0],
                    "V": V, "n_holes": len(holes),
                    "sample_target": target, "n_sols": len(sols), "cl_rank": rk
                })
    summary["H_family_verified_count"] = h_checks
    summary["H_gram_checks"] = h_gram_checks

    # 4) Verify Drop-1 bijection on canonical family S_t = <t+1, t+2, ..., 2t+1> for t=1..12
    d1_fam_checks = 0
    for t_val in range(1, 13):
        gens = tuple(range(t_val + 1, 2 * t_val + 2))
        min_gens, gF, PF, genus, dist, in_S = compute_apery_and_invariants(gens)
        d, mu, deltas, A = exact_drop_for_gen(t_val + 1, gF, in_S)
        if d != 1 or len(min_gens) != t_val + 1 or len(PF) != t_val:
            fail(f"Drop-1 family failed at t={t_val}")
        expected_delta = gF + (t_val + 2)
        if deltas != [expected_delta] or expected_delta % (t_val + 1) != 0:
            fail(f"Drop-1 delta failed at t={t_val}: {deltas}")
        mapped = sorted([expected_delta - g for g in min_gens[1:]])
        if mapped != PF:
            fail(f"Drop-1 bijection failed at t={t_val}: {mapped} != {PF}")
        d1_fam_checks += 1
    summary["Drop1_family_verified_count"] = d1_fam_checks

    # 5) Full mode: exhaustive gF <= 18 census (1,654 semigroups, 11,373 generator pairs)
    if full_mode:
        total_S = 0
        total_pairs = 0
        d1_pairs = 0
        d2_pairs = 0
        d2_odd_pairs = 0
        d2_even_pairs = 0
        d2_shifted_pairs = 0
        d2_t_eq_e_pairs = []
        d3_pairs = 0
        d3_t_eq_ep1_pairs = []
        d4_pairs = 0
        d4_max_t_minus_e = -999
        max_drop_seen = 0

        for gF in range(1, 19):
            for gens, S_set in enum_semigroups_gF(gF):
                total_S += 1
                def in_S_fn(y, _gF=gF, _S=S_set):
                    return y >= 0 and (y > _gF or y in _S)
                e = len(gens)
                PF = sorted([x for x in range(1, gF + 1) if (x not in S_set) and all(in_S_fn(x + g) for g in gens)])
                t = len(PF)
                for k_idx, m in enumerate(gens):
                    total_pairs += 1
                    d, mu, deltas, A = exact_drop_for_gen(m, gF, in_S_fn)
                    if d > max_drop_seen:
                        max_drop_seen = d
                    # Universal Drop-d Type Bound
                    ceil_t = universal_type_ceiling(e, d)
                    if t > ceil_t:
                        fail(f"Universal Drop-{d} bound violated: {gens}, m={m}, e={e}, t={t} > {ceil_t}")
                    if d == 1:
                        d1_pairs += 1
                        if e != t + 1:
                            fail(f"Theorem 1 (e=t+1) violated: {gens}, m={m}")
                        min_other = min(g for g in gens if g != m)
                        exp_delta = gF + min_other
                        if deltas != [exp_delta] or exp_delta % m != 0:
                            fail(f"Theorem 1 (unique delta) violated: {gens}, m={m}, deltas={deltas}")
                        mapped = sorted([exp_delta - g for g in gens if g != m])
                        if mapped != PF:
                            fail(f"Theorem 1 (bijection) violated: {gens}, m={m}")
                    elif d == 2:
                        d2_pairs += 1
                        if t > e:
                            fail(f"Theorem 2 (t<=e) violated: {gens}, m={m}, e={e}, t={t}")
                        if m % 2 == 1:
                            d2_odd_pairs += 1
                            if t > e - 1 or e > t + 2:
                                fail(f"Theorem 2 (odd band) violated: {gens}, m={m}, e={e}, t={t}")
                        else:
                            d2_even_pairs += 1
                        if all(dl % m != 0 for dl in deltas):
                            d2_shifted_pairs += 1
                            if t > e - 1:
                                fail(f"Theorem 2 (shifted t<=e-1) violated: {gens}, m={m}")
                        if t == e:
                            if m % 2 != 0 or not any(dl % m == 0 for dl in deltas):
                                fail(f"Theorem 2 (t=e even-midline) violated: {gens}, m={m}")
                            d2_t_eq_e_pairs.append([list(gens), k_idx, m, gF, e, t])
                    elif d == 3:
                        d3_pairs += 1
                        if t > e + 1:
                            fail(f"Theorem 3 (d=3, t<=e+1) violated: {gens}, m={m}, e={e}, t={t}")
                        if t == e + 1:
                            d3_t_eq_ep1_pairs.append([list(gens), k_idx, m, gF, e, t])
                    elif d == 4:
                        d4_pairs += 1
                        if t - e > d4_max_t_minus_e:
                            d4_max_t_minus_e = t - e

        summary["full_census_gF_le_18"] = {
            "total_semigroups": total_S,
            "total_generator_pairs": total_pairs,
            "max_drop_seen": max_drop_seen,
            "d1_pairs": d1_pairs,
            "d2_pairs": d2_pairs,
            "d2_odd_pairs": d2_odd_pairs,
            "d2_even_pairs": d2_even_pairs,
            "d2_shifted_only_pairs": d2_shifted_pairs,
            "d2_t_eq_e_count": len(d2_t_eq_e_pairs),
            "d2_t_eq_e_pairs": d2_t_eq_e_pairs,
            "d3_pairs": d3_pairs,
            "d3_t_eq_ep1_count": len(d3_t_eq_ep1_pairs),
            "d3_t_eq_ep1_pairs": d3_t_eq_ep1_pairs,
            "d4_pairs": d4_pairs,
            "d4_max_t_minus_e": d4_max_t_minus_e,
            "violations": 0,
        }

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
