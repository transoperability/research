#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Modular Dichotomy, Odd-Generator Rigidity (e <= t + 2), and the Exact Drop-2
   Ceiling (e <= max(t + 2, 2t - 1)) for Numerical Semigroups on Positive Syzygy Boxes"

Uses ONLY Python standard library `fractions.Fraction` and `sys`.
Zero floating-point arithmetic. Zero `assert` statements.
Runs identically under `python3 -I -S -B` and `python3 -I -S -B -O`.
Pass `--full` to additionally run the exhaustive g_F <= 21 type-3 check (5,343 semigroups).
Pass `--negative` to execute the negative control (refuting e <= t + 2 on even generators
at S_4 = <8,9,10,11,13,14,15>, expected exit code 2).
"""
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def compute_semigroup_membership(a, limit):
    in_S = [False] * (limit + 1)
    in_S[0] = True
    for x in range(limit + 1):
        if in_S[x]:
            for g in a:
                nx = x + g
                if nx <= limit:
                    in_S[nx] = True
    return in_S


def compute_invariants(a):
    mmax = max(a)
    probe = a[0] * mmax + 4 * mmax + 20
    in_S = compute_semigroup_membership(a, probe)
    gF = -1
    for x in range(probe, -1, -1):
        if not in_S[x]:
            gF = x
            break
    need = 2 * gF + 2 * mmax + 30
    if need > probe:
        in_S = compute_semigroup_membership(a, need)
    pf = []
    for x in range(1, gF + 1):
        if not in_S[x]:
            ok = True
            for g in a:
                if not in_S[x + g]:
                    ok = False
                    break
            if ok:
                pf.append(x)
    return gF, pf, in_S


def apery_set(m, in_S):
    res = []
    x = 0
    while len(res) < m:
        if in_S[x] and (x < m or not in_S[x - m]):
            res.append(x)
        x += 1
    return res


def exact_drop_for_gen(a, k, gF, in_S):
    m = a[k]
    A = apery_set(m, in_S)
    Aset = set(A)
    M = gF + m
    best_mu = -1
    best_ts = []
    for delta in range(0, 2 * gF + m + 1):
        if in_S[delta]:
            td = delta - gF
            C = M + td
            mu = 0
            for w in A:
                if (C - w) in Aset:
                    mu += 1
            if mu > best_mu:
                best_mu = mu
                best_ts = [td]
            elif mu == best_mu:
                best_ts.append(td)
    return m - best_mu, best_mu, best_ts, A


def enum_semigroups_gF(gF):
    if gF == 1:
        return [(2, 3)]
    results = []

    def bt(x, mask):
        if x == gF:
            in_S = [False] * (2 * gF + 2)
            in_S[0] = True
            for i in range(1, gF):
                if (mask >> i) & 1:
                    in_S[i] = True
            for i in range(gF + 1, 2 * gF + 2):
                in_S[i] = True
            gens = []
            for i in range(1, 2 * gF + 2):
                if in_S[i]:
                    rep = False
                    for u in range(1, i // 2 + 1):
                        if in_S[u] and in_S[i - u]:
                            rep = True
                            break
                    if not rep:
                        gens.append(i)
            results.append(tuple(gens))
            return
        forced = False
        for u in range(1, x // 2 + 1):
            if ((mask >> u) & 1) and ((mask >> (x - u)) & 1):
                forced = True
                break
        can_include = (gF % x != 0) and (not ((mask >> (gF - x)) & 1))
        if forced:
            if can_include:
                bt(x + 1, mask | (1 << x))
        else:
            bt(x + 1, mask)
            if can_include:
                bt(x + 1, mask | (1 << x))

    bt(2, 0)
    return results


def box_holes_exact(a, V, in_S):
    sig1 = sum(a)
    delta = 0
    for aj, vj in zip(a, V):
        delta += aj * (vj - 1)
    ach = [False] * (delta + 1)
    ach[0] = True
    for aj, vj in zip(a, V):
        ub = vj - 1
        if ub <= 0:
            continue
        new_ach = list(ach)
        for s in range(delta + 1):
            if ach[s]:
                for c in range(1, ub + 1):
                    ns = s + c * aj
                    if ns <= delta:
                        new_ach[ns] = True
        ach = new_ach
    holes = []
    for u in range(delta + 1):
        if in_S[u] and in_S[delta - u] and not ach[u]:
            holes.append(sig1 + u)
    return delta, holes


def fraction_matrix_rank(mat):
    if not mat:
        return 0
    nrows = len(mat)
    ncols = len(mat[0])
    A = [list(row) for row in mat]
    rank = 0
    for col in range(ncols):
        pivot = -1
        for r in range(rank, nrows):
            if A[r][col] != 0:
                pivot = r
                break
        if pivot == -1:
            continue
        if pivot != rank:
            A[rank], A[pivot] = A[pivot], A[rank]
        piv_val = A[rank][col]
        for r in range(rank + 1, nrows):
            if A[r][col] != 0:
                factor = A[r][col] / piv_val
                for c in range(col, ncols):
                    A[r][c] = A[r][c] - factor * A[rank][c]
        rank += 1
    return rank


def positive_box_solutions(a, V, target):
    e = len(a)
    sols = []
    suffix_min = [0] * (e + 1)
    suffix_max = [0] * (e + 1)
    for i in range(e - 1, -1, -1):
        suffix_min[i] = suffix_min[i + 1] + a[i]
        suffix_max[i] = suffix_max[i + 1] + a[i] * V[i]
    cur = [0] * e

    def dfs(idx, rem):
        if idx == e:
            if rem == 0:
                sols.append(tuple(cur))
            return
        if rem < suffix_min[idx] or rem > suffix_max[idx]:
            return
        ai = a[idx]
        vi = V[idx]
        for c in range(1, vi + 1):
            nrem = rem - c * ai
            if nrem < suffix_min[idx + 1]:
                break
            if nrem > suffix_max[idx + 1]:
                continue
            cur[idx] = c
            dfs(idx + 1, nrem)

    dfs(0, target)
    return sols


def cauchy_lorentz_gram_rank(sols):
    if not sols:
        return 0
    r = len(sols)
    # Distinct rational probe points s_q = q + 1 (q = 1..r) in exact Q
    mat = []
    for p in range(r):
        row = []
        sol = sols[p]
        for q in range(r):
            s = Fraction(q + 1, 1)
            val = Fraction(1, 1)
            for idx, c in enumerate(sol):
                val *= Fraction(1, 1 + (s + Fraction(idx, 1)) * Fraction(c, 1))
            row.append(val)
        mat.append(row)
    return fraction_matrix_rank(mat)


def run_negative_control():
    """
    Negative control: test the FALSE claim that odd-generator rigidity (e <= t + 2)
    extends to even minimal generators. S_4 = <8,9,10,11,13,14,15> (e=7, t=4, m=8)
    attains Delta_8 = 2 in Type II with e = 7 > t + 2 = 6. Must exit with code 2.
    """
    a = (8, 9, 10, 11, 13, 14, 15)
    gF, pf, in_S = compute_invariants(a)
    e = len(a)
    t = len(pf)
    Delta, best_mu, best_ts, A = exact_drop_for_gen(a, 0, gF, in_S)
    if Delta == 2 and e > t + 2:
        print(
            "NEGATIVE CONTROL CAUGHT: even generator m=8 on S_4="
            + str(a)
            + " (e="
            + str(e)
            + ", t="
            + str(t)
            + ", gF="
            + str(gF)
            + ") attains Delta_8=2 in Type II with e="
            + str(e)
            + " > t+2="
            + str(t + 2)
            + " at t="
            + str(best_ts)
            + " (mu_8="
            + str(best_mu)
            + ")."
        )
        sys.exit(2)
    fail("Negative control failed to catch S_4 even-generator breach of e <= t + 2.")


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        run_negative_control()
    full_mode = "--full" in args

    # Suite 1: Exhaustive check of Theorems 2.1, 2.2, and Corollary 2.3 on all gF <= 16
    total_sems = 0
    total_pairs = 0
    drop2_pairs = 0
    type1_events = 0
    type2_events = 0
    odd_drop2_pairs = 0
    odd_max_diff = -1000
    t3_e6_count = 0
    t3_e6_min_drop = 1000

    for gF in range(1, 17):
        sems = enum_semigroups_gF(gF)
        for a in sems:
            total_sems += 1
            e = len(a)
            gF2, pf, in_S = compute_invariants(a)
            if gF2 != gF:
                fail("gF mismatch for " + str(a))
            t = len(pf)
            pf_set = set(pf)
            a_set = set(a)
            ceil_univ = max(t + 2, 2 * t - 1)
            for k, m in enumerate(a):
                total_pairs += 1
                Delta, best_mu, best_ts, A = exact_drop_for_gen(a, k, gF, in_S)
                if t == 3 and e >= 6:
                    t3_e6_count += 1
                    if Delta < t3_e6_min_drop:
                        t3_e6_min_drop = Delta
                    if Delta < 3:
                        fail("Corollary 2.3 violated at t=3, e>=6: " + str(a))
                if e >= max(t + 3, 2 * t) and Delta < 3:
                    fail("Corollary 2.3 universal 3-plateau violated: " + str(a))
                if (m % 2 == 1) and (e >= t + 3) and Delta < 3:
                    fail("Corollary 2.3 odd-generator 3-plateau violated: " + str(a))
                if Delta == 2:
                    drop2_pairs += 1
                    if e > ceil_univ:
                        fail("Theorem 2.2 universal ceiling violated: " + str(a))
                    if m % 2 == 1:
                        odd_drop2_pairs += 1
                        if e > t + 2:
                            fail("Theorem 2.2 odd-generator rigidity violated: " + str(a))
                        if e - t > odd_max_diff:
                            odd_max_diff = e - t
                    Aset = set(A)
                    M = gF + m
                    for td in best_ts:
                        C = M + td
                        if (C - 0) in Aset:
                            fail("Theorem 2.1(i): 0 must not be in A cap (C-A)")
                        defects = [w for w in A if w != 0 and (C - w) not in Aset]
                        if len(defects) != 1:
                            fail("Theorem 2.1(i): unique nonzero defect failed")
                        u = defects[0]
                        is_t1 = ((C - u) % m == 0)
                        is_t2 = ((C % m == 0) and ((2 * u) % m == 0))
                        if is_t1 == is_t2:
                            fail("Theorem 2.1(ii): modular dichotomy failed")
                        if is_t1:
                            type1_events += 1
                            if e > t + 2:
                                fail("Theorem 2.2: Type I bound e <= t+2 violated")
                            is_min = (u in a_set)
                            is_max = ((u - m) in pf_set)
                            if is_max and not is_min and e != t:
                                fail("Theorem 2.2(ii): Type I purely maximal must give e = t")
                        else:
                            type2_events += 1
                            if m % 2 != 0:
                                fail("Theorem 2.1(ii): Type II requires even m")
                            if e > ceil_univ:
                                fail("Theorem 2.2: Type II bound violated")

    print(
        "[Suite 1 PASS] Exhaustive gF <= 16: "
        + str(total_sems)
        + " semigroups, "
        + str(total_pairs)
        + " generator pairs, "
        + str(drop2_pairs)
        + " Drop-2 pairs (Type I events="
        + str(type1_events)
        + ", Type II events="
        + str(type2_events)
        + ", odd-gen Drop-2 pairs="
        + str(odd_drop2_pairs)
        + ", odd-gen max(e-t)="
        + str(odd_max_diff)
        + ", t=3 & e>=6 pairs="
        + str(t3_e6_count)
        + " with min Delta="
        + str(t3_e6_min_drop)
        + ")."
    )

    # Suite 2: Theorem 3.1(i) — Type I Odd-Generator Extremal Family T_t (t = 1..10)
    t_checked = 0
    for t_val in range(1, 11):
        m0 = t_val + 3
        f = t_val + 6
        a = tuple(x for x in range(m0, 2 * m0) if x != f)
        gF, pf, in_S = compute_invariants(a)
        if len(a) != t_val + 2 or gF != f or len(pf) != t_val:
            fail("Theorem 3.1(i) invariants failed for T_" + str(t_val))
        k = 1 if (t_val + 4) % 2 == 1 else 2
        m = a[k]
        if m % 2 != 1:
            fail("Theorem 3.1(i) chosen generator not odd for T_" + str(t_val))
        Delta, best_mu, best_ts, A = exact_drop_for_gen(a, k, gF, in_S)
        if Delta != 2 or best_mu != m - 2 or (t_val + 3) not in best_ts:
            fail("Theorem 3.1(i) Drop-2 attainment failed for T_" + str(t_val))
        # Verify Type I Swap Defect at td = t_val + 3
        M = gF + m
        C = M + (t_val + 3)
        u_exp = t_val + 5 if k == 1 else t_val + 4
        if (C - u_exp) % m != 0:
            fail("Theorem 3.1(i) Type I congruence failed for T_" + str(t_val))
        # Verify positive syzygy box V = (1, 2, 2, 1^{e-3}) -> V + e_k
        e = len(a)
        V = [1] * e
        V[1] = 2
        V[2] = 2
        d1, h1 = box_holes_exact(a, V, in_S)
        if d1 != 2 * t_val + 9 or len(h1) != 0:
            fail("Theorem 3.1(i) base box V not hole-free for T_" + str(t_val))
        V2 = list(V)
        V2[k] += 1
        d2, h2 = box_holes_exact(a, V2, in_S)
        s1 = sum(a)
        exp_u = [w for w in A if w != 0 and w != u_exp]
        got_u = [h - s1 for h in h2]
        if d2 != 2 * t_val + 9 + m or got_u != exp_u or len(got_u) != m - 2:
            fail("Theorem 3.1(i) ceiling hole set mismatch for T_" + str(t_val))
        t_checked += 1

    print(
        "[Suite 2 PASS] Theorem 3.1(i) Type I odd-generator family T_t (t=1..10): "
        + str(t_checked)
        + " members verified with e=t+2, odd m in {t+4,t+5}, Delta_m=2, 0 base holes, m-2 ceiling holes."
    )

    # Suite 3: Theorem 3.1(ii) — Type II Even-Generator Extremal Family S_r (r = 3..10)
    s_checked = 0
    for r in range(3, 11):
        a = tuple([x for x in range(2 * r, 3 * r)] + [x for x in range(3 * r + 1, 4 * r)])
        gF, pf, in_S = compute_invariants(a)
        if len(a) != 2 * r - 1 or gF != 3 * r or len(pf) != r:
            fail("Theorem 3.1(ii) invariants failed for S_" + str(r))
        Delta, best_mu, best_ts, A = exact_drop_for_gen(a, 0, gF, in_S)
        m = 2 * r
        if Delta != 2 or best_mu != m - 2 or r not in best_ts:
            fail("Theorem 3.1(ii) Drop-2 attainment failed for S_" + str(r))
        C = (gF + m) + r
        u_exp = 5 * r
        if C != 6 * r or (C % m != 0) or ((2 * u_exp) % m != 0):
            fail("Theorem 3.1(ii) Type II congruence failed for S_" + str(r))
        e = len(a)
        V = [3] + [1] * (e - 1)
        d1, h1 = box_holes_exact(a, V, in_S)
        if d1 != 4 * r or len(h1) != 0:
            fail("Theorem 3.1(ii) base box V not hole-free for S_" + str(r))
        V2 = [4] + [1] * (e - 1)
        d2, h2 = box_holes_exact(a, V2, in_S)
        s1 = sum(a)
        exp_u = [w for w in A if w != 0 and w != u_exp]
        got_u = [h - s1 for h in h2]
        if d2 != 6 * r or got_u != exp_u or len(got_u) != 2 * r - 2:
            fail("Theorem 3.1(ii) ceiling hole set mismatch for S_" + str(r))
        s_checked += 1

    print(
        "[Suite 3 PASS] Theorem 3.1(ii) Type II even-generator family S_r (r=3..10): "
        + str(s_checked)
        + " members verified with e=2t-1, m=2r, Delta_{2r}=2, 0 base holes, 2r-2 ceiling holes."
    )

    # Suite 4: Theorem 3.1(iii) — Exact Q-rank Cauchy-Lorentz Gram extinction vs survival
    extinct_total = 0
    surviving_total = 0
    # Test T_1, T_2, T_3, T_4 (Type I) and S_4 (Type II)
    test_cases = []
    for t_val in [1, 2, 3, 4]:
        m0 = t_val + 3
        f = t_val + 6
        a = tuple(x for x in range(m0, 2 * m0) if x != f)
        e = len(a)
        k = 1 if (t_val + 4) % 2 == 1 else 2
        V = [1] * e
        V[1] = 2
        V[2] = 2
        V2 = list(V)
        V2[k] += 1
        test_cases.append(("T_" + str(t_val), a, V2))
    a_s4 = (8, 9, 10, 11, 13, 14, 15)
    test_cases.append(("S_4", a_s4, [4, 1, 1, 1, 1, 1, 1]))

    for label, a, V2 in test_cases:
        gF, pf, in_S = compute_invariants(a)
        d2, holes = box_holes_exact(a, V2, in_S)
        s1 = sum(a)
        for N in holes:
            sols = positive_box_solutions(a, V2, N)
            rk = cauchy_lorentz_gram_rank(sols)
            if len(sols) != 0 or rk != 0:
                fail("Suite 4: expected rank-0 extinction at hole N=" + str(N) + " on " + label)
            extinct_total += 1
        # Check surviving palindromic endpoints and interior achievable weights
        hole_set = set(holes)
        checked_here = 0
        for u in range(d2 + 1):
            N = s1 + u
            if N not in hole_set and in_S[u] and in_S[d2 - u]:
                sols = positive_box_solutions(a, V2, N)
                if 1 <= len(sols) <= 6:
                    rk = cauchy_lorentz_gram_rank(sols)
                    if rk != len(sols):
                        fail("Suite 4: expected full Q-rank at surviving N=" + str(N) + " on " + label)
                    surviving_total += 1
                    checked_here += 1
                    if checked_here >= 4:
                        break

    print(
        "[Suite 4 PASS] Theorem 3.1(iii) exact Q-rank Cauchy-Lorentz Gram matrices (T_1..T_4, S_4): "
        + str(extinct_total)
        + " ceiling holes rank-0 extinct, "
        + str(surviving_total)
        + " surviving weights full Q-rank."
    )

    if full_mode:
        full_sems = 0
        full_t3_e6_pairs = 0
        for gF in range(1, 22):
            sems = enum_semigroups_gF(gF)
            for a in sems:
                full_sems += 1
                if len(a) < 6:
                    continue
                gF2, pf, in_S = compute_invariants(a)
                if len(pf) != 3:
                    continue
                for k, m in enumerate(a):
                    Delta, _, _, _ = exact_drop_for_gen(a, k, gF, in_S)
                    full_t3_e6_pairs += 1
                    if Delta < 3:
                        fail("Full mode: Corollary 2.3 violated at gF=" + str(gF) + ", a=" + str(a))
        print(
            "[Full Suite PASS] Exhaustive gF <= 21: "
            + str(full_sems)
            + " semigroups checked, "
            + str(full_t3_e6_pairs)
            + " (t=3, e>=6) generator pairs all satisfy Delta >= 3."
        )

    print("ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).")


if __name__ == "__main__":
    main()
