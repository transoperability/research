"""
Standalone exact-Fraction (-O -I safe) verifier for ABC_PAV_MES:
Reads witnesses/oikos_abc_pav_mes_witnesses.json and verifies all witnesses
from first principles (zero floats, zero external solvers).
"""
from fractions import Fraction
from math import comb
import itertools
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check(cond, msg="verification check failed"):
    if not cond:
        raise AssertionError(msg)


def H(r):
    return sum((Fraction(1, j) for j in range(1, r + 1)), Fraction(0))


def pav_score(ballots, W):
    Wset = set(W)
    s = Fraction(0)
    for mult, A in ballots:
        r = len(A & Wset)
        if r > 0:
            s += mult * H(r)
    return s


def mes_run_with_tie_check(ballots, m, k, equiv_classes=None, tie_idx=0):
    """Exact rational MES returning (W, rem_money, non_equiv_tie_detected)."""
    n = sum(mult for mult, _ in ballots)
    p = Fraction(n, k)
    groups = [[mult, A, Fraction(1)] for mult, A in ballots]
    W = []
    used = set()
    bad_tie = False
    while len(W) < k:
        best_q = None
        tied = []
        for c in range(m):
            if c in used:
                continue
            sup_idx = [idx for idx, (_, A, _) in enumerate(groups) if c in A]
            if sum(groups[idx][0] * groups[idx][2] for idx in sup_idx) < p:
                continue
            sup_sorted = sorted(sup_idx, key=lambda idx: groups[idx][2])
            rem_need = p
            rem_count = sum(groups[idx][0] for idx in sup_sorted)
            q_val = None
            for idx in sup_sorted:
                b = groups[idx][2]
                if b * rem_count >= rem_need:
                    q_val = rem_need / rem_count
                    break
                rem_need -= groups[idx][0] * b
                rem_count -= groups[idx][0]
            if best_q is None or q_val < best_q:
                best_q = q_val
                tied = [c]
            elif q_val == best_q:
                tied.append(c)
        if not tied:
            break
        if len(tied) > 1 and equiv_classes is not None:
            classes = {equiv_classes[c] for c in tied}
            if len(classes) > 1:
                for i in range(len(tied)):
                    for j in range(i + 1, len(tied)):
                        c1, c2 = tied[i], tied[j]
                        if equiv_classes[c1] != equiv_classes[c2]:
                            sup1 = {idx for idx, (_, A, _) in enumerate(groups) if c1 in A}
                            sup2 = {idx for idx, (_, A, _) in enumerate(groups) if c2 in A}
                            if sup1 & sup2:
                                bad_tie = True
        best_c = tied[tie_idx]
        W.append(best_c)
        used.add(best_c)
        for idx, (_, A, b) in enumerate(groups):
            if best_c in A:
                groups[idx][2] = max(Fraction(0), b - best_q)
    rem_money = sum(mult * b for mult, _, b in groups)
    return set(W), rem_money, bad_tie


def check_blocker(ballots, k, W, T):
    n = sum(mult for mult, _ in ballots)
    Wset = set(W)
    Tset = set(T)
    check(1 <= len(Tset) <= k)
    sup = sum(mult for mult, A in ballots if len(A & Tset) > len(A & Wset))
    hare_rhs = Fraction(len(Tset) * n, k)
    droop_rhs = Fraction(len(Tset) * n, k + 1)
    return sup, hare_rhs, droop_rhs, (sup >= hare_rhs), (sup > droop_rhs)


def build_pA_gen(u, t3, p):
    check(((u + 2) * p) % 2 == 0)
    g1 = ((u + 2) * p) // 2
    g3 = (t3 - 2) * p
    k = u + t3
    ballots = [
        (g1, set(range(0, u)) | {u}),
        (g1, set(range(0, u)) | {u + 1}),
        (g3, set(range(u + 2, u + 2 + t3))),
    ]
    m = u + 2 + t3
    eq = [0] * u + [1, 2] + [3] * t3
    return ballots, m, k, g1, g3, eq


def exact_best_pav_A(u, t3, p):
    bA, mA, kA, g1, g3, _ = build_pA_gen(u, t3, p)
    res = {}
    for s in range(mA + 1):
        best = Fraction(-1)
        cnt_best = 0
        best_tuples = []
        for a in range(min(u, s) + 1):
            for lr in range(min(2, s - a) + 1):
                c3 = s - a - lr
                if c3 < 0 or c3 > t3:
                    continue
                if lr == 1:
                    sc = g1 * (H(a + 1) + H(a)) + g3 * H(c3)
                    mult = 2
                else:
                    half = lr // 2
                    sc = 2 * g1 * H(a + half) + g3 * H(c3)
                    mult = 1
                ways = comb(u, a) * mult * comb(t3, c3)
                if sc > best:
                    best = sc
                    cnt_best = ways
                    best_tuples = [(a, lr, c3)]
                elif sc == best:
                    cnt_best += ways
                    best_tuples.append((a, lr, c3))
        res[s] = (best, cnt_best, best_tuples)
    return res


def build_prop4_gen(p, a1, a2, g3, n1p, v32):
    n1 = a1 * p
    n3 = g3 * p
    check(v32 * a2 == n3)
    k = 2 * a1 + g3
    ballots = []
    for i in range(n1):
        A = set(range(0, a1))
        if i < n1p:
            A |= set(range(k, k + a2))
        ballots.append((1, A))
    for i in range(n1):
        A = set(range(a1, 2 * a1))
        if i < n1p:
            A |= set(range(k + a2, k + 2 * a2))
        ballots.append((1, A))
    for r in range(n3):
        ballots.append((1, {2 * a1 + (r // p), k + (r % a2), k + a2 + (r % a2)}))
    m = k + 2 * a2
    eq = [10] * a1 + [11] * a1 + list(range(12, 12 + g3)) + list(range(100, 100 + 2 * a2))
    return ballots, m, k, n1, n3, eq


def exact_best_pav_B_all_s(p, a1, a2, g3, n1p, v32):
    n1 = a1 * p
    n3 = g3 * p
    k = 2 * a1 + g3
    mB = k + 2 * a2
    slot_voters = [[] for _ in range(a2)]
    for r in range(n3):
        slot_voters[r % a2].append(r // p)

    best_v3_by_counts = {}
    for z_mask in range(1 << g3):
        z_cnt = bin(z_mask).count("1")
        dp = {(0, 0): Fraction(0)}
        for t in range(a2):
            js = slot_voters[t]
            step_scores = []
            for ba in (0, 1):
                for bb in (0, 1):
                    sc = Fraction(0)
                    for j in js:
                        hits = ((z_mask >> j) & 1) + ba + bb
                        if hits > 0:
                            sc += H(hits)
                    step_scores.append((ba, bb, sc))
            ndp = {}
            for (y1, y2), cur in dp.items():
                for ba, bb, add_sc in step_scores:
                    key = (y1 + ba, y2 + bb)
                    val = cur + add_sc
                    if key not in ndp or val > ndp[key]:
                        ndp[key] = val
            dp = ndp
        for (y1, y2), val in dp.items():
            key3 = (y1, y2, z_cnt)
            if key3 not in best_v3_by_counts or val > best_v3_by_counts[key3]:
                best_v3_by_counts[key3] = val

    best_by_s = {s: Fraction(-1) for s in range(mB + 1)}
    for (y1, y2, z_cnt), v3_sc in best_v3_by_counts.items():
        for x1 in range(a1 + 1):
            v1_sc = (n1 - n1p) * H(x1) + n1p * H(x1 + y1)
            for x2 in range(a1 + 1):
                v2_sc = (n1 - n1p) * H(x2) + n1p * H(x2 + y2)
                s = x1 + x2 + y1 + y2 + z_cnt
                tot = v1_sc + v2_sc + v3_sc
                if tot > best_by_s[s]:
                    best_by_s[s] = tot
    return best_by_s


def verify_glued_entry(entry):
    A = entry["A_params"]
    B = entry["B_params"]
    E = entry["expected"]
    u, t3, pA = A["u"], A["t3"], A["p"]
    pB, a1, a2, g3, n1p, v32 = B["p"], B["a1"], B["a2"], B["g3"], B["n1p"], B["v32"]
    check(pA == pB == E["p"])
    bA, mA, kA, g1, g3A, eqA = build_pA_gen(u, t3, pA)
    bB, mB, kB, n1B, n3B, eqB = build_prop4_gen(pB, a1, a2, g3, n1p, v32)
    nA = 2 * g1 + g3A
    nB = 2 * n1B + n3B
    k = kA + kB
    m = mA + mB
    check(nA + nB == E["n"] and k == E["k"] and m == E["m"])
    check(Fraction(nA, kA) == Fraction(nB, kB) == Fraction(nA + nB, k) == Fraction(pA))

    pavA = exact_best_pav_A(u, t3, pA)
    pavB = exact_best_pav_B_all_s(pB, a1, a2, g3, n1p, v32)
    tots = []
    for sA in range(max(0, k - mB), min(mA, k) + 1):
        sB = k - sA
        tots.append((pavA[sA][0] + pavB[sB], sA, sB))
    tots.sort(reverse=True)
    best_tot, best_sA, best_sB = tots[0]
    gap = best_tot - tots[1][0]
    check([best_sA, best_sB] == E["pav_split"] == [kA, kB])
    check(gap == Fraction(E["pav_gap"]) and gap > 0)
    check(pavA[kA][1] == 1 and pavA[kA][2] == [(u, 0, t3)])

    W_A_star = set(range(0, u)) | set(range(u + 2, u + 2 + t3))
    T_A = set(range(0, u + 2))
    b_tot = bA + [(mult, {c + mA for c in Ab}) for mult, Ab in bB]
    eq_tot = eqA + eqB
    sup_TA, _, _, fail_h_TA, fail_d_TA = check_blocker(b_tot, k, W_A_star, T_A)
    check(fail_h_TA and fail_d_TA and sup_TA == E["T_A_support"])

    for tidx in (0, -1):
        Wm, rem, bad_tie = mes_run_with_tie_check(b_tot, m, k, equiv_classes=eq_tot, tie_idx=tidx)
        check(len(Wm) == k and rem == 0 and not bad_tie)
        C2_shifted = set(range(mA + kB, mA + kB + 2 * a2))
        check(not (Wm & C2_shifted))
        sup_C2, _, _, fail_h_C2, fail_d_C2 = check_blocker(b_tot, k, Wm, C2_shifted)
        check(fail_h_C2 and fail_d_C2 and sup_C2 == E["C2_support"])


def verify_n3_witnesses(W_data):
    k12 = W_data["n3_k12_unique_pav"]
    b12 = [(1, set(A)) for A in k12["ballots"]]
    all_W = sorted([(pav_score(b12, W), set(W)) for W in itertools.combinations(range(14), 12)],
                   key=lambda x: x[0], reverse=True)
    mx = all_W[0][0]
    winners = [W for sc, W in all_W if sc == mx]
    check(len(winners) == 1 and winners[0] == set(k12["unique_winner"]))
    check(mx == Fraction(k12["score"]) and mx - all_W[1][0] == Fraction(k12["gap"]))
    sup, h_rhs, _, fh, fd = check_blocker(b12, 12, winners[0], set(k12["blocker"]))
    check(fh and fd and sup == 2 and h_rhs == 2)

    pmp = k12["pmp_witness"]
    W_pmp = set(pmp["committee"])
    p_val = Fraction(pmp["price"])
    pay = [{c: Fraction(0) for c in range(14)} for _ in range(3)]
    for c in range(6):
        pay[0][c] = Fraction(4, 30)
        pay[1][c] = Fraction(2, 30)
    pay[1][13] = p_val
    for c in range(6, 11):
        pay[2][c] = p_val
    for i in range(3):
        check(sum(pay[i].values()) <= 1)
        for c in range(14):
            check(pay[i][c] == 0 or (c in b12[i][1] and c in W_pmp))
    for c in range(14):
        tot_c = sum(pay[i][c] for i in range(3))
        if c in W_pmp:
            check(tot_c == p_val)
        else:
            unspent = sum(1 - sum(pay[i].values()) for i in range(3) if c in b12[i][1])
            check(unspent <= p_val)
    check([len(b12[i][1] & W_pmp) for i in range(3)] == pmp["utilities"] == [6, 7, 5])

    m9 = W_data["n3_k9_mes_tie_dependent"]
    b_mes = [(1, set(A)) for A in m9["ballots"]]
    Wm, rem, bad_tie = mes_run_with_tie_check(b_mes, m9["m"], m9["k"], equiv_classes=m9["equiv_classes"], tie_idx=0)
    check(len(Wm) == 9 and rem == 0 and bad_tie and Wm == set(m9["first_tie_outcome"]))
    check([len(A & Wm) for _, A in b_mes] == m9["first_tie_utilities"])
    T_p = set(m9["pareto_blocker"])
    sup_m, h_m, _, fhm, fdm = check_blocker(b_mes, 9, Wm, T_p)
    check(fhm and fdm and sup_m == 3 and h_m == 3)
    Wm_alt, rem_alt, _ = mes_run_with_tie_check(b_mes, m9["m"], m9["k"], equiv_classes=m9["equiv_classes"], tie_idx=-1)
    check(len(Wm_alt) == 9 and rem_alt == 0 and [len(A & Wm_alt) for _, A in b_mes] == m9["last_tie_utilities"])


def verify_n3_strict_1swap_k_le_11():
    S_list = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
    for k in range(2, 12):
        max_T = (2 * k) // 3
        for u0 in range(0, max_T):
            for u1 in range(u0, max_T):
                for u2 in range(0, k + 1):
                    if u0 + u1 + u2 < k:
                        continue
                    thresh = Fraction(1, u0 + 1)

                    def loss(S):
                        l = Fraction(0)
                        if 0 in S and u0 > 0:
                            l += Fraction(1, u0)
                        if 1 in S and u1 > 0:
                            l += Fraction(1, u1)
                        if 2 in S and u2 > 0:
                            l += Fraction(1, u2)
                        return l

                    def gain(S):
                        g = Fraction(0)
                        if 0 in S:
                            g += Fraction(1, u0 + 1)
                        if 1 in S:
                            g += Fraction(1, u1 + 1)
                        if 2 in S:
                            g += Fraction(1, u2 + 1)
                        return g

                    allowed_W = [i for i, S in enumerate(S_list) if loss(S) > thresh]
                    if not allowed_W:
                        continue

                    def check_w_valid(min_L, w_vec):
                        allowed_Tnew = [S_list[j] for j in range(7) if gain(S_list[j]) < min_L]
                        can_new_0 = any(0 in S and 1 not in S for S in allowed_Tnew)
                        can_new_1 = any(1 in S and 0 not in S for S in allowed_Tnew)
                        can_new_01 = any(0 in S and 1 in S for S in allowed_Tnew)
                        if not (can_new_0 or can_new_01) or not (can_new_1 or can_new_01):
                            return
                        w_both = w_vec[3] + w_vec[6]
                        w_only0 = w_vec[0] + w_vec[4]
                        w_only1 = w_vec[1] + w_vec[5]
                        for tw_b in range(w_both + 1):
                            for tn_b in range(max_T - tw_b + 1 if can_new_01 else 1):
                                def0 = max(0, u0 + 1 - tw_b - tn_b)
                                def1 = max(0, u1 + 1 - tw_b - tn_b)
                                if def0 > 0 and not (w_only0 >= def0 or can_new_0):
                                    continue
                                if def1 > 0 and not (w_only1 >= def1 or can_new_1):
                                    continue
                                if tw_b + tn_b + def0 + def1 <= max_T:
                                    raise AssertionError(f"Unexpected strict 1-swap fail at k={k}")

                    def dfs_w2(pos, rem_k, r0, r1, r2, min_L, w_vec):
                        if rem_k == 0:
                            if r0 == 0 and r1 == 0 and r2 == 0 and min_L is not None:
                                check_w_valid(min_L, w_vec)
                            return
                        if r0 < 0 or r1 < 0 or r2 < 0 or r0 + r1 + r2 < rem_k or pos == len(allowed_W):
                            return
                        idx = allowed_W[pos]
                        S = S_list[idx]
                        mx = rem_k
                        if 0 in S:
                            mx = min(mx, r0)
                        if 1 in S:
                            mx = min(mx, r1)
                        if 2 in S:
                            mx = min(mx, r2)
                        lS = loss(S)
                        for val in range(mx + 1):
                            w_vec[idx] = val
                            nl = min_L if val == 0 else (lS if min_L is None else min(min_L, lS))
                            dfs_w2(pos + 1, rem_k - val,
                                   r0 - (val if 0 in S else 0),
                                   r1 - (val if 1 in S else 0),
                                   r2 - (val if 2 in S else 0),
                                   nl, w_vec)
                        w_vec[idx] = 0

                    dfs_w2(0, k, u0, u1, u2, None, [0] * 7)


def main():
    W_data = json.loads((ROOT / "witnesses" / "oikos_abc_pav_mes_witnesses.json").read_text())
    glued = W_data["glued_pav_mes_failures"]
    for entry in glued:
        verify_glued_entry(entry)
    verify_n3_witnesses(W_data)
    verify_n3_strict_1swap_k_le_11()
    print(f"ABC_PAV_MES_VERIFIED glued={len(glued)} n3_k12=True n3_k9_mes=True n3_pav_1swap_impossible=2..11")


if __name__ == "__main__":
    main()
