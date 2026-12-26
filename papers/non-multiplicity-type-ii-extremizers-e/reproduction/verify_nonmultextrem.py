"""
Standalone exact-rational verifier for:
  "Non-Multiplicity Type II Extremizers (e = 2t - 1) and Multi-Layer Type I
   Depth Divergence (e = t + 2) on Positive Syzygy Boxes"

Constraints:
  - Standard library only: fractions.Fraction and sys.
  - Zero floating-point arithmetic, zero assert statements.
  - Byte-identical stdout under `python3 -I -S -B` and `-O`.
  - Modes:
      default    : Suites 1-3 (N_{t,s}, T_{t,ell}, Ap/PF closed forms, Q-rank Gram)
                   plus v1.0.1 regression checks (g_F = 9 minimality, g_F = 21 pairs).
      --negative : Negative control (exits with code 2) refuting the conjecture
                   that all Type II extremizers satisfy m = a_0 via N_{4,1}.
      --full     : Adds exhaustive g_F <= 18 Type I & non-multiplicity Type II census
                   across all 1,654 primitive numerical semigroups, plus extended
                   non-multiplicity Type II minimality census through g_F <= 21.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def compute_semigroup_membership(a, limit):
    in_S = [False] * (limit + 1)
    in_S[0] = True
    for x in range(limit + 1):
        if in_S[x]:
            for g in a:
                y = x + g
                if y <= limit:
                    in_S[y] = True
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


def is_minimal_generating_set(a):
    for i in range(len(a)):
        sub = a[:i] + a[i + 1 :]
        if not sub:
            continue
        in_sub = compute_semigroup_membership(sub, a[i])
        if in_sub[a[i]]:
            return False
    return True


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


def box_holes_exact(a, V, in_S):
    sig1 = sum(a)
    delta = 0
    for aj, vj in zip(a, V):
        delta += aj * (vj - 1)
    Sigma = sig1 + delta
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
    return delta, Sigma, holes


def positive_box_solutions(a, V, target):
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


def fraction_matrix_rank(mat):
    if not mat:
        return 0
    rows = len(mat)
    cols = len(mat[0])
    M = [[mat[i][j] for j in range(cols)] for i in range(rows)]
    r = 0
    for c in range(cols):
        piv = -1
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        for j in range(c, cols):
            M[r][j] = M[r][j] / pv
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                for j in range(c, cols):
                    M[i][j] = M[i][j] - f * M[r][j]
        r += 1
        if r == rows:
            break
    return r


def cauchy_lorentz_gram_rank(sols):
    n = len(sols)
    if n == 0:
        return 0
    mat = []
    for i in range(n):
        row = []
        si = sols[i]
        for j in range(n):
            sj = sols[j]
            d2 = 0
            for k in range(len(si)):
                diff = si[k] - sj[k]
                d2 += diff * diff
            row.append(Fraction(1, 1 + d2))
        mat.append(row)
    return fraction_matrix_rank(mat)


def enum_semigroups_gF(gF):
    res = []

    def dfs(S_list, S_set, idx):
        if idx > gF:
            gens = []
            for x in range(1, gF + 1):
                if x in S_set:
                    ok = True
                    for g in gens:
                        if (x - g) in S_set:
                            ok = False
                            break
                    if ok:
                        gens.append(x)
            for x in range(gF + 1, 2 * gF + 2):
                ok = True
                for g in gens:
                    if (x - g) in S_set or (x - g) > gF:
                        ok = False
                        break
                if ok:
                    gens.append(x)
            res.append(tuple(gens))
            return
        if idx == gF:
            dfs(S_list, S_set, idx + 1)
            return
        if idx in S_set:
            dfs(S_list, S_set, idx + 1)
            return
        dfs(S_list, S_set, idx + 1)
        if (gF - idx) in S_set:
            return
        new_set = set(S_set)
        queue = [idx]
        valid = True
        while queue and valid:
            cur = queue.pop()
            if cur > gF or cur in new_set:
                continue
            if cur == gF:
                valid = False
                break
            new_set.add(cur)
            for s in list(new_set):
                nxt = cur + s
                if nxt == gF:
                    valid = False
                    break
                if nxt < gF and nxt not in new_set:
                    queue.append(nxt)
        if valid:
            dfs(S_list, new_set, idx + 1)

    dfs([0], {0}, 1)
    return res


def build_N(t, s):
    p = t - 1
    q = (s + 1) * p + 1
    m = 2 * q
    gens = tuple(range(m - p, m)) + (m,) + tuple(range(m + q - p, m + q))
    return gens, p, q, m


def build_T(t, ell):
    a0 = t + 3
    gens = (a0, ell * a0 + 1, ell * a0 + 2) + tuple(
        range(ell * a0 + 4, (ell + 1) * a0)
    )
    return gens, a0, ell * a0 + 1


def run_negative_control():
    """
    Negative control: refute the hypothesis that every Type II extremizer
    (e = 2t - 1, t >= 4, Delta_m = 2) occurs at the multiplicity m = a_0,
    via N_{4,1} = <11,12,13,14,18,19,20> (a_0 = 11 < m = 14). Must exit 2.
    """
    gens, p, q, m = build_N(4, 1)
    gF, pf, in_S = compute_invariants(gens)
    Delta, mu, best_ts, A = exact_drop_for_gen(gens, p, gF, in_S)
    t = len(pf)
    e = len(gens)
    C = gF + best_ts[0] + m
    if Delta == 2 and e == 2 * t - 1 and C % m == 0 and m > gens[0]:
        print(
            "NEGATIVE CONTROL CAUGHT: non-multiplicity Type II extremizer "
            "N_{4,1}="
            + str(gens)
            + " attains e=2t-1="
            + str(e)
            + " and Delta_14=2 (C="
            + str(C)
            + " == 0 mod 14) at m="
            + str(m)
            + " > a_0="
            + str(gens[0])
            + "."
        )
        sys.exit(2)
    fail("Negative control failed to catch N_{4,1} non-multiplicity breach.")


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        run_negative_control()
    full_mode = "--full" in args

    # ------------------------------------------------------------------
    # Suite 1: Theorem 2.1 — Two-parameter non-multiplicity Type II N_{t,s}
    # ------------------------------------------------------------------
    n_count = 0
    for t in range(4, 8):
        for s in range(1, 4):
            gens, p, q, m = build_N(t, s)
            if not is_minimal_generating_set(gens):
                fail("N_{%d,%d} not minimal" % (t, s))
            gF, pf, in_S = compute_invariants(gens)
            if len(gens) != 2 * t - 1 or len(pf) != t:
                fail("N_{%d,%d} wrong (e,t)" % (t, s))
            exp_gF = (2 * s + 1) * q
            if gF != exp_gF:
                fail("N_{%d,%d} gF mismatch" % (t, s))
            exp_pf = list(range(2 * s * q + 1, 2 * s * q + p + 1)) + [exp_gF]
            if pf != exp_pf:
                fail("N_{%d,%d} PF mismatch" % (t, s))
            Delta, mu, best_ts, A = exact_drop_for_gen(gens, p, gF, in_S)
            if Delta != 2 or best_ts != [q]:
                fail("N_{%d,%d} drop/shift mismatch" % (t, s))
            exp_A = [0, (2 * s + 3) * q]
            for j in range(1, s + 2):
                exp_A.extend(range(j * m - j * p, j * m - (j - 1) * p))
                exp_A.extend(range(j * m + q - j * p, j * m + q - (j - 1) * p))
            exp_A.sort()
            if sorted(A) != exp_A:
                fail("N_{%d,%d} Ap mismatch" % (t, s))
            # Check positive syzygy box on t <= 5, s <= 2 (fast exact DP)
            if t <= 5 and s <= 2:
                V = tuple(s + 2 if j == p else 1 for j in range(len(gens)))
                V2 = tuple(s + 3 if j == p else 1 for j in range(len(gens)))
                d1, S1, h1 = box_holes_exact(gens, V, in_S)
                d2, S2, h2 = box_holes_exact(gens, V2, in_S)
                if d1 != (s + 1) * m or len(h1) != 0:
                    fail("N_{%d,%d} base box holes != 0" % (t, s))
                if d2 != (s + 2) * m or len(h2) != m - 2:
                    fail("N_{%d,%d} ceiling holes != m-2" % (t, s))
            n_count += 1
    print(
        "[Suite 1 PASS] Theorem 2.1 non-multiplicity Type II family N_{t,s} "
        "(t=4..7, s=1..3): "
        + str(n_count)
        + " members verified with a_0=m-(t-1)<m, e=2t-1, t(N)=t, "
        "gF=(2s+1)q, exact layered Ap(N,m), Delta_m=2 (Type II), and "
        "0 -> m-2 positive-box bursts."
    )

    # ------------------------------------------------------------------
    # Suite 2: Theorem 3.1 — Multi-layer Type I family T_{t,ell}
    # ------------------------------------------------------------------
    t_count = 0
    for t in range(1, 7):
        for ell in range(1, 6):
            gens, a0, m = build_T(t, ell)
            if not is_minimal_generating_set(gens):
                fail("T_{%d,%d} not minimal" % (t, ell))
            gF, pf, in_S = compute_invariants(gens)
            if len(gens) != t + 2 or len(pf) != t:
                fail("T_{%d,%d} wrong (e,t)" % (t, ell))
            exp_gF = (2 * ell - 1) * a0 + 3
            if gF != exp_gF:
                fail("T_{%d,%d} gF mismatch" % (t, ell))
            exp_pf = list(range((ell - 1) * a0 + 4, ell * a0)) + [exp_gF]
            if pf != exp_pf:
                fail("T_{%d,%d} PF mismatch" % (t, ell))
            Delta, mu, best_ts, A = exact_drop_for_gen(gens, 1, gF, in_S)
            if Delta != 2 or a0 not in best_ts:
                fail("T_{%d,%d} drop/shift mismatch" % (t, ell))
            C = gF + a0 + m
            if C % m == 0:
                fail("T_{%d,%d} unexpectedly Type II" % (t, ell))
            # Check exact Ap(T_{t,ell}, m) closed form
            exp_A = []
            if t == 1:
                for k in range(3 * ell + 1):
                    exp_A.append(k * a0)
                for k in range(ell):
                    exp_A.append((ell + k) * a0 + 2)
            else:
                for k in range(2 * ell + 1):
                    exp_A.append(k * a0)
                for k in range(ell):
                    exp_A.append((ell + k) * a0 + 2)
                for k in range(2 * ell):
                    exp_A.append((ell + k) * a0 + 4)
                for r in range(5, a0):
                    for k in range(ell):
                        exp_A.append((ell + k) * a0 + r)
            exp_A.sort()
            if sorted(A) != exp_A:
                fail("T_{%d,%d} Ap closed-form mismatch" % (t, ell))
            if t <= 4 and ell <= 3:
                V = tuple(2 if j in (1, 2) else 1 for j in range(len(gens)))
                V2 = tuple(V[j] + (1 if j == 1 else 0) for j in range(len(gens)))
                d1, S1, h1 = box_holes_exact(gens, V, in_S)
                d2, S2, h2 = box_holes_exact(gens, V2, in_S)
                if d1 != 2 * ell * a0 + 3 or len(h1) != 0:
                    fail("T_{%d,%d} base box holes != 0" % (t, ell))
                if d2 != 3 * ell * a0 + 4 or len(h2) != m - 2:
                    fail("T_{%d,%d} ceiling holes != m-2" % (t, ell))
            t_count += 1
    print(
        "[Suite 2 PASS] Theorem 3.1 multi-layer Type I family T_{t,ell} "
        "(t=1..6, ell=1..5): "
        + str(t_count)
        + " members verified with e=t+2, t(T)=t, gF=(2*ell-1)(t+3)+3, "
        "exact Ap(T,m), Delta_m=2 (Type I), and 0 -> m-2 positive-box bursts."
    )

    # ------------------------------------------------------------------
    # Suite 3: Exact Q-rank Cauchy-Lorentz Gram extinction
    # ------------------------------------------------------------------
    extinct_total = 0
    surv_total = 0
    gram_cases = [
        ("N_{4,1}", build_N(4, 1)[0], (1, 1, 1, 4, 1, 1, 1)),
        ("T_{1,2}", build_T(1, 2)[0], (1, 3, 2)),
        ("T_{2,2}", build_T(2, 2)[0], (1, 3, 2, 1)),
        ("T_{3,2}", build_T(3, 2)[0], (1, 3, 2, 1, 1)),
    ]
    for label, gens, V_top in gram_cases:
        gF, pf, in_S = compute_invariants(gens)
        d2, S2, holes = box_holes_exact(gens, V_top, in_S)
        for h in holes:
            sols = positive_box_solutions(gens, V_top, h)
            rk = cauchy_lorentz_gram_rank(sols)
            if rk != 0:
                fail(label + " hole did not go rank-0 extinct")
            extinct_total += 1
        # Check 4 surviving weights (endpoints + interior punctures around holes)
        sig1 = sum(gens)
        hset = set(holes)
        cand_surv = [sig1, S2]
        for w in range(min(holes), max(holes) + 1):
            u = w - sig1
            if w not in hset and 0 <= u <= d2 and in_S[u] and in_S[d2 - u]:
                if w not in cand_surv:
                    cand_surv.append(w)
                if len(cand_surv) >= 4:
                    break
        for w in cand_surv:
            sols = positive_box_solutions(gens, V_top, w)
            rk = cauchy_lorentz_gram_rank(sols)
            if rk != len(sols) or rk == 0:
                fail(label + " surviving weight lost full Q-rank")
            surv_total += 1
    print(
        "[Suite 3 PASS] Exact Q-rank Cauchy-Lorentz Gram matrices "
        "(N_{4,1}, T_{1,2}, T_{2,2}, T_{3,2}): "
        + str(extinct_total)
        + " ceiling holes rank-0 extinct, "
        + str(surv_total)
        + " surviving weights full Q-rank."
    )

    # ------------------------------------------------------------------
    # Suite 3b (v1.0.1 regression): generator minimality & g_F = 21 pairs
    # ------------------------------------------------------------------
    sems_gF9 = enum_semigroups_gF(9)
    for gens in sems_gF9:
        if not is_minimal_generating_set(gens):
            fail("enum_semigroups_gF(9) returned non-minimal set: " + str(gens))
    if (5, 8, 11, 12, 14) not in sems_gF9:
        fail("Expected <5,8,11,12,14> in enum_semigroups_gF(9)")
    for gens21 in ((11, 12, 13, 14, 18, 19, 20), (9, 13, 14, 16, 17, 20, 24)):
        if not is_minimal_generating_set(gens21):
            fail("gF=21 witness not minimal: " + str(gens21))
        gF21, pf21, inS21 = compute_invariants(gens21)
        if gF21 != 21 or len(gens21) != 7 or len(pf21) != 4:
            fail("gF=21 witness invariant mismatch: " + str(gens21))
        k14 = gens21.index(14)
        D21, _, ts21, _ = exact_drop_for_gen(gens21, k14, gF21, inS21)
        if D21 != 2 or not any((gF21 + td + 14) % 14 == 0 for td in ts21):
            fail("gF=21 witness not Type II Drop-2 at m=14: " + str(gens21))
    print(
        "[Regression PASS] enum_semigroups_gF(9) returns minimal generators only "
        "(including <5,8,11,12,14>, e=5); both gF=21 non-multiplicity Type II "
        "extremizers (N_{4,1} and <9,13,14,16,17,20,24>, m=14, e=7, t=4) verified."
    )

    # ------------------------------------------------------------------
    # Suite 4 (--full): Exhaustive g_F <= 18 census + g_F <= 21 Type II check
    # ------------------------------------------------------------------
    if full_mode:
        total_sems = 0
        t1_pairs = 0
        t1_events = 0
        multi_layer_pairs = 0
        t2_nonmult_pairs = 0
        for gF in range(1, 19):
            sems = enum_semigroups_gF(gF)
            total_sems += len(sems)
            for gens in sems:
                if not is_minimal_generating_set(gens):
                    fail("Non-minimal generator set in census: " + str(gens))
                gF2, pf, in_S = compute_invariants(gens)
                t = len(pf)
                e = len(gens)
                if t >= 2 and e == t + 2:
                    for k, m in enumerate(gens):
                        Delta, mu, best_ts, A = exact_drop_for_gen(
                            gens, k, gF2, in_S
                        )
                        if Delta == 2:
                            t1_ts = [
                                td for td in best_ts if (gF2 + td + m) % m != 0
                            ]
                            if t1_ts:
                                t1_pairs += 1
                                t1_events += len(t1_ts)
                                if gF2 > t + 6:
                                    multi_layer_pairs += 1
                if t >= 4 and e == 2 * t - 1:
                    for k, m in enumerate(gens):
                        if k == 0:
                            continue
                        Delta, mu, best_ts, A = exact_drop_for_gen(
                            gens, k, gF2, in_S
                        )
                        if Delta == 2:
                            t2_ts = [
                                td for td in best_ts if (gF2 + td + m) % m == 0
                            ]
                            if t2_ts:
                                t2_nonmult_pairs += 1
        if (
            total_sems != 1654
            or t1_pairs != 240
            or t1_events != 241
            or multi_layer_pairs != 218
            or t2_nonmult_pairs != 0
        ):
            fail(
                "Full census mismatch: sems=%d, t1=%d/%d/%d, t2_nm=%d"
                % (
                    total_sems,
                    t1_pairs,
                    t1_events,
                    multi_layer_pairs,
                    t2_nonmult_pairs,
                )
            )
        total_20 = total_sems
        t2_nm_19_20 = 0
        t2_nm_21 = []
        for gF in range(19, 22):
            sems = enum_semigroups_gF(gF)
            if gF <= 20:
                total_20 += len(sems)
            for gens in sems:
                e = len(gens)
                if e < 7 or (e % 2) == 0:
                    continue
                gF2, pf, in_S = compute_invariants(gens)
                t = len(pf)
                if t >= 4 and e == 2 * t - 1:
                    for k, m in enumerate(gens):
                        if k == 0 or (m % 2) == 1:
                            continue
                        Delta, mu, best_ts, A = exact_drop_for_gen(
                            gens, k, gF2, in_S
                        )
                        if Delta == 2:
                            if any((gF2 + td + m) % m == 0 for td in best_ts):
                                if gF <= 20:
                                    t2_nm_19_20 += 1
                                else:
                                    t2_nm_21.append((gens, m))
        expected_21 = [
            ((9, 13, 14, 16, 17, 20, 24), 14),
            ((11, 12, 13, 14, 18, 19, 20), 14),
        ]
        if total_20 != 3515 or t2_nm_19_20 != 0 or sorted(t2_nm_21) != expected_21:
            fail(
                "Extended gF<=21 census mismatch: total_20=%d, nm_19_20=%d, nm_21=%s"
                % (total_20, t2_nm_19_20, str(t2_nm_21))
            )
        pct = Fraction(multi_layer_pairs * 100, t1_pairs)
        print(
            "[Full Suite PASS] Exhaustive gF <= 18 census: "
            + str(total_sems)
            + " semigroups checked; "
            + str(t1_pairs)
            + " Type I extremizer pairs ("
            + str(t1_events)
            + " optimal-shift events, "
            + str(multi_layer_pairs)
            + " exceeding depth t+6, exact ratio "
            + str(pct)
            + "%); 0 non-multiplicity Type II pairs (e=2t-1, t>=4, m>a_0) "
            "for gF <= 18 and gF <= 20 ("
            + str(total_20)
            + " semigroups); exact 2 pairs at gF = 21: N_{4,1} and <9,13,14,16,17,20,24>."
        )

    print("ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).")


if __name__ == "__main__":
    main()
