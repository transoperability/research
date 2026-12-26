#!/usr/bin/env python3
"""
Exact rational verifier for:
  "The Exact Drop-3 Phase Transition (Unbounded Embedding Dimension at Every Fixed
   Type t >= 1) and Multi-Layer Type II Extremizers (e = 2t - 1) on Positive Syzygy Boxes"

Uses ONLY Python standard library `fractions.Fraction` and `sys`.
Zero floating-point arithmetic. Zero `assert` statements.
Runs identically under `python3 -I -S -B` and `python3 -I -S -B -O`.
Pass `--full` to additionally run the exhaustive g_F <= 21 census of all Type II
extremizers (e = 2t - 1, t >= 4) across 5,343 primitive numerical semigroups.
Pass `--negative` to execute the negative control (refuting any universal upper
bound e <= f(t) at Delta = 3 by exhibiting symmetric U_{10,1} with t=1, e=9, Delta=3,
expected exit code 2).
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
    Negative control: refute the universal Drop-2 ceiling e <= max(t + 2, 2t - 1)
    at Delta = 3 by exhibiting the symmetric semigroup
    U_{10,1} = <10,11,12,13,14,15,16,17,18> (t = 1, e = 9 > 3, Delta_10 = 3).
    Must exit with code 2.
    """
    a = (10, 11, 12, 13, 14, 15, 16, 17, 18)
    gF, pf, in_S = compute_invariants(a)
    e = len(a)
    t = len(pf)
    drop2_ceiling = max(t + 2, 2 * t - 1)
    Delta, best_mu, best_ts, A = exact_drop_for_gen(a, 0, gF, in_S)
    if Delta == 3 and t == 1 and e > drop2_ceiling:
        print(
            "NEGATIVE CONTROL CAUGHT: symmetric U_{10,1}="
            + str(a)
            + " (e="
            + str(e)
            + ", t="
            + str(t)
            + ", gF="
            + str(gF)
            + ") attains Delta_10=3 with e="
            + str(e)
            + " > max(t+2, 2t-1)="
            + str(drop2_ceiling)
            + " at t="
            + str(best_ts)
            + " (mu_10="
            + str(best_mu)
            + ")."
        )
        sys.exit(2)
    fail("Negative control failed to catch U_{10,1} Drop-3 breach.")


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        run_negative_control()
    full_mode = "--full" in args

    # Suite 1: Theorem 2.1 — Drop-3 Phase Transition family U_{m,t} (t=1..6, 6 values of m each = 36 members)
    u_checked = 0
    u_odd_checked = 0
    for t_val in range(1, 7):
        m_start = max(t_val + 4, 2 * t_val + 1)
        for m in range(m_start, m_start + 6):
            f = 2 * m - t_val
            a = tuple(x for x in range(m, 2 * m) if x != f)
            gF, pf, in_S = compute_invariants(a)
            e = len(a)
            if e != m - 1 or gF != f or len(pf) != t_val:
                fail("Theorem 2.1 invariants failed for U_{" + str(m) + "," + str(t_val) + "}")
            Delta, best_mu, best_ts, A = exact_drop_for_gen(a, 0, gF, in_S)
            if Delta != 3 or best_mu != m - 3 or t_val not in best_ts:
                fail("Theorem 2.1 Delta_m=3 failed for U_{" + str(m) + "," + str(t_val) + "}")
            # Verify 3-defect set D = {0, m+t, 3m-t} at C = 3m
            C = 3 * m
            Aset = set(A)
            defects = [w for w in A if (C - w) not in Aset]
            if defects != [0, m + t_val, 3 * m - t_val]:
                fail("Theorem 2.1 3-defect set mismatch for U_{" + str(m) + "," + str(t_val) + "}")
            # Positive syzygy box V = (3, 1^{e-1}) -> V + e_0
            V = [3] + [1] * (e - 1)
            d1, h1 = box_holes_exact(a, V, in_S)
            if d1 != 2 * m or len(h1) != 0:
                fail("Theorem 2.1 base box not hole-free for U_{" + str(m) + "," + str(t_val) + "}")
            V2 = [4] + [1] * (e - 1)
            d2, h2 = box_holes_exact(a, V2, in_S)
            s1 = sum(a)
            exp_u = [x for x in range(m + 1, 2 * m) if x != m + t_val and x != 2 * m - t_val]
            got_u = [h - s1 for h in h2]
            if d2 != 3 * m or got_u != exp_u or len(got_u) != m - 3:
                fail("Theorem 2.1 ceiling holes mismatch for U_{" + str(m) + "," + str(t_val) + "}")
            u_checked += 1
            if m % 2 == 1:
                u_odd_checked += 1

    print(
        "[Suite 1 PASS] Theorem 2.1 Drop-3 phase transition U_{m,t} (t=1..6, 6 widths each): "
        + str(u_checked)
        + " members verified ("
        + str(u_odd_checked)
        + " odd-m), all with e=m-1, Delta_m=3, D={0, m+t, 3m-t}, 0 base holes -> m-3 ceiling holes."
    )

    # Suite 2: Theorem 3.1 — Multi-layer Type II Extremizers S_{r,ell} (r=3..7, ell=1..5 = 25 members)
    s_checked = 0
    for r in range(3, 8):
        for ell in range(1, 6):
            a = tuple(
                [2 * r]
                + [x for x in range((ell + 1) * r + 1, (ell + 2) * r)]
                + [x for x in range((ell + 2) * r + 1, (ell + 3) * r)]
            )
            gF, pf, in_S = compute_invariants(a)
            e = len(a)
            # Check minimality of all generators
            for g in a:
                for u in range(1, g // 2 + 1):
                    if in_S[u] and in_S[g - u]:
                        fail("Theorem 3.1 generator not minimal in S_{" + str(r) + "," + str(ell) + "}")
            if e != 2 * r - 1 or len(pf) != r or gF != (2 * ell + 1) * r:
                fail("Theorem 3.1 invariants failed for S_{" + str(r) + "," + str(ell) + "}")
            Delta, best_mu, best_ts, A = exact_drop_for_gen(a, 0, gF, in_S)
            m = 2 * r
            if Delta != 2 or best_mu != m - 2 or r not in best_ts:
                fail("Theorem 3.1 Delta_{2r}=2 failed for S_{" + str(r) + "," + str(ell) + "}")
            # Verify Type II congruence C = (2*ell+4)*r == 0 mod 2r, u = M = (2*ell+3)*r == r mod 2r
            C = (2 * ell + 4) * r
            u_exp = (2 * ell + 3) * r
            if (C % m != 0) or ((2 * u_exp) % m != 0):
                fail("Theorem 3.1 Type II congruence failed")
            # Positive syzygy box V = (ell+2, 1^{e-1}) -> V + e_0 = (ell+3, 1^{e-1})
            V = [ell + 2] + [1] * (e - 1)
            d1, h1 = box_holes_exact(a, V, in_S)
            if d1 != (2 * ell + 2) * r or len(h1) != 0:
                fail("Theorem 3.1 base box not hole-free for S_{" + str(r) + "," + str(ell) + "}")
            V2 = [ell + 3] + [1] * (e - 1)
            d2, h2 = box_holes_exact(a, V2, in_S)
            s1 = sum(a)
            exp_u = [w for w in A if w != 0 and w != u_exp]
            got_u = [h - s1 for h in h2]
            if d2 != C or got_u != exp_u or len(got_u) != 2 * r - 2:
                fail("Theorem 3.1 ceiling holes mismatch for S_{" + str(r) + "," + str(ell) + "}")
            s_checked += 1

    print(
        "[Suite 2 PASS] Theorem 3.1 multi-layer Type II family S_{r,ell} (r=3..7, ell=1..5): "
        + str(s_checked)
        + " members verified with e=2r-1, t=r, gF=(2*ell+1)*r, Delta_{2r}=2, 0 base holes -> 2r-2 ceiling holes."
    )

    # Suite 3: Theorem 3.2 — Non-multiplicity & arithmetic-progression Type II extremizers at gF=20, 21
    sporadic = [
        ("S_{4,2}", (8, 13, 14, 15, 17, 18, 19), 0, 20, 7, 4, 4),
        ("AP-gap (gF=20)", (8, 11, 14, 15, 17, 18, 21), 0, 20, 7, 4, 4),
        ("Non-mult m=14 (a0=11)", (11, 12, 13, 14, 18, 19, 20), 3, 21, 7, 4, 7),
        ("Non-mult m=14 (a0=9)", (9, 13, 14, 16, 17, 20, 24), 2, 21, 7, 4, 7),
        ("AP-3 (gF=21)", (8, 11, 14, 17, 23, 26, 29), 0, 21, 7, 4, 11),
    ]
    for label, a, k, exp_gF, exp_e, exp_t, exp_td in sporadic:
        gF, pf, in_S = compute_invariants(a)
        if gF != exp_gF or len(a) != exp_e or len(pf) != exp_t:
            fail("Suite 3 invariants failed for " + label)
        Delta, best_mu, best_ts, A = exact_drop_for_gen(a, k, gF, in_S)
        m = a[k]
        if Delta != 2 or m % 2 != 0 or exp_td not in best_ts:
            fail("Suite 3 Drop-2 Type II failed for " + label)
        C = (gF + m) + exp_td
        Aset = set(A)
        defects = [w for w in A if w != 0 and (C - w) not in Aset]
        if len(defects) != 1 or (C % m != 0) or ((2 * defects[0]) % m != 0):
            fail("Suite 3 Type II modular check failed for " + label)

    print(
        "[Suite 3 PASS] Theorem 3.2 onset catalog (gF=20, 21): "
        + str(len(sporadic))
        + " multi-layer and non-multiplicity Type II extremizers (e=7, t=4, Delta_m=2) verified."
    )

    # Suite 4: Exact Q-rank Cauchy-Lorentz Gram extinction vs survival (U_{7,1}, U_{9,2}, S_{4,2}, S_{4,3})
    extinct_total = 0
    surviving_total = 0
    cl_cases = [
        ("U_{7,1}", (7, 8, 9, 10, 11, 12), [4, 1, 1, 1, 1, 1]),
        ("U_{9,2}", (9, 10, 11, 12, 13, 14, 15, 17), [4, 1, 1, 1, 1, 1, 1, 1]),
        ("S_{4,2}", (8, 13, 14, 15, 17, 18, 19), [5, 1, 1, 1, 1, 1, 1]),
        ("S_{4,3}", (8, 17, 18, 19, 21, 22, 23), [6, 1, 1, 1, 1, 1, 1]),
    ]
    for label, a, V2 in cl_cases:
        gF, pf, in_S = compute_invariants(a)
        d2, holes = box_holes_exact(a, V2, in_S)
        s1 = sum(a)
        for N in holes:
            sols = positive_box_solutions(a, V2, N)
            rk = cauchy_lorentz_gram_rank(sols)
            if len(sols) != 0 or rk != 0:
                fail("Suite 4 expected rank-0 extinction at N=" + str(N) + " on " + label)
            extinct_total += 1
        hole_set = set(holes)
        checked_here = 0
        for u in range(d2 + 1):
            N = s1 + u
            if N not in hole_set and in_S[u] and in_S[d2 - u]:
                sols = positive_box_solutions(a, V2, N)
                if 1 <= len(sols) <= 6:
                    rk = cauchy_lorentz_gram_rank(sols)
                    if rk != len(sols):
                        fail("Suite 4 expected full Q-rank at N=" + str(N) + " on " + label)
                    surviving_total += 1
                    checked_here += 1
                    if checked_here >= 4:
                        break

    print(
        "[Suite 4 PASS] Exact Q-rank Cauchy-Lorentz Gram matrices (U_{7,1}, U_{9,2}, S_{4,2}, S_{4,3}): "
        + str(extinct_total)
        + " ceiling holes rank-0 extinct, "
        + str(surviving_total)
        + " surviving weights full Q-rank."
    )

    if full_mode:
        full_sems = 0
        ext_pairs = 0
        non_sr_pairs = 0
        non_mult_pairs = 0
        for gF in range(1, 22):
            for a in enum_semigroups_gF(gF):
                full_sems += 1
                e = len(a)
                if e < 7 or e % 2 == 0:
                    continue
                gF2, pf, in_S = compute_invariants(a)
                t = len(pf)
                if t >= 4 and e == 2 * t - 1:
                    for k, m in enumerate(a):
                        if m % 2 != 0:
                            continue
                        Delta, _, _, _ = exact_drop_for_gen(a, k, gF, in_S)
                        if Delta == 2:
                            ext_pairs += 1
                            if gF != 3 * t:
                                non_sr_pairs += 1
                            if k > 0:
                                non_mult_pairs += 1
        if full_sems != 5343 or ext_pairs != 9 or non_sr_pairs != 5 or non_mult_pairs != 2:
            fail(
                "Full mode census mismatch: sems="
                + str(full_sems)
                + " ext="
                + str(ext_pairs)
                + " non_sr="
                + str(non_sr_pairs)
                + " non_mult="
                + str(non_mult_pairs)
            )
        print(
            "[Full Suite PASS] Exhaustive gF <= 21 census: "
            + str(full_sems)
            + " semigroups checked, "
            + str(ext_pairs)
            + " Type II (e=2t-1, t>=4) pairs (4 single-layer S_r, "
            + str(non_sr_pairs)
            + " multi-layer/sporadic at gF=20..21 including "
            + str(non_mult_pairs)
            + " non-multiplicity at m=14)."
        )

    print("ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).")


if __name__ == "__main__":
    main()
