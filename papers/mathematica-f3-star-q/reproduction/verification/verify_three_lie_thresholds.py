#!/usr/bin/env python3
"""Standalone verifier for the three-lie pathological liar game.

Run under Python 3.9 with:
  python3 -I -B -O verification/verify_three_lie_thresholds.py
Zero third-party packages and zero external C/SAT binaries required.
"""

from fractions import Fraction
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def find_asset(rel):
    base_name = os.path.basename(rel)
    for p in (
        os.path.join(HERE, rel),
        os.path.join(HERE, "..", rel),
        os.path.join(HERE, "..", "witnesses", base_name),
        os.path.join(HERE, "..", "certificates", base_name),
        os.path.join(HERE, "..", "inputs", base_name),
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"Missing bundled asset: {rel}")


def C(n, k):
    if k == 0:
        return 1
    if n < k or k < 0:
        return 0
    if k == 1:
        return n
    if k == 2:
        return n * (n - 1) // 2
    if k == 3:
        return n * (n - 1) * (n - 2) // 6
    raise ValueError(k)


def W3(r):
    return 1 + C(r, 1) + C(r, 2) + C(r, 3)


def W2(r):
    return 1 + C(r, 1) + C(r, 2)


def W1(r):
    return 1 + r


def wt_vec(r, s):
    return s[0] * W3(r) + s[1] * W2(r) + s[2] * W1(r) + s[3]


def verify_paul_tree(node, expected_r, expected_s):
    if "leaf" in node:
        require(expected_r == 0, f"Premature leaf at r={expected_r}")
        require(node["s"] == expected_s, f"Leaf state mismatch: {node['s']} != {expected_s}")
        require(sum(expected_s) >= 1, f"Paul lost at leaf {expected_s}")
        return 1
    require(node["r"] == expected_r, f"Round mismatch {node['r']} != {expected_r}")
    s = node["s"]
    a = node["a"]
    require(s == expected_s, f"Node state mismatch {s} != {expected_s}")
    require(len(a) == 4 and all(0 <= a[i] <= s[i] for i in range(4)), f"Illegal move {a} on {s}")
    y_next = [a[0], s[0] - a[0] + a[1], s[1] - a[1] + a[2], s[2] - a[2] + a[3]]
    n_next = [s[0] - a[0], a[0] + s[1] - a[1], a[1] + s[2] - a[2], a[2] + s[3] - a[3]]
    # Verify exact Berlekamp weight conservation at every internal split
    require(
        wt_vec(expected_r - 1, y_next) + wt_vec(expected_r - 1, n_next) == wt_vec(expected_r, s),
        "Weight conservation identity violated",
    )
    return verify_paul_tree(node["Y"], expected_r - 1, y_next) + verify_paul_tree(node["N"], expected_r - 1, n_next)


def canonical_moves(s):
    res = []
    for a0 in range(s[0] // 2 + 1):
        for a1 in range(s[1] + 1):
            if 2 * a0 == s[0] and 2 * a1 > s[1]:
                continue
            for a2 in range(s[2] + 1):
                if 2 * a0 == s[0] and 2 * a1 == s[1] and 2 * a2 > s[2]:
                    continue
                for a3 in range(s[3] + 1):
                    if 2 * a0 == s[0] and 2 * a1 == s[1] and 2 * a2 == s[2] and 2 * a3 > s[3]:
                        continue
                    res.append([a0, a1, a2, a3])
    return res


def verify_carole_tree(node, expected_r, expected_s):
    if "prune" in node:
        require(node["prune"] == "WEIGHT_LT_2R", "Unknown prune tag")
        require(node["r"] == expected_r and node["s"] == expected_s, "Pruned node mismatch")
        wt = wt_vec(expected_r, expected_s)
        tgt = 1 << expected_r
        require(wt < tgt, f"Invalid weight prune: {wt} >= {tgt}")
        return 1
    if "leaf" in node:
        require(expected_r == 0 and node["s"] == [0, 0, 0, 0], f"Bad Carole win leaf {node}")
        return 1
    require(node["r"] == expected_r and node["s"] == expected_s, "Carole node mismatch")
    moves = node["moves"]
    expected_moves = canonical_moves(expected_s)
    got_moves = [m["a"] for m in moves]
    require(sorted(got_moves) == sorted(expected_moves), f"Missing canonical moves at r={expected_r}, s={expected_s}")
    cnt = 0
    for m in moves:
        a = m["a"]
        pick = m["pick"]
        require(pick in ("Y", "N"), f"Bad pick {pick}")
        if pick == "Y":
            nxt = [a[0], expected_s[0] - a[0] + a[1], expected_s[1] - a[1] + a[2], expected_s[2] - a[2] + a[3]]
        else:
            nxt = [expected_s[0] - a[0], a[0] + expected_s[1] - a[1], a[1] + expected_s[2] - a[2], a[2] + expected_s[3] - a[3]]
        cnt += verify_carole_tree(m["next"], expected_r - 1, nxt)
    return cnt


def make_py_dp():
    memo = {}

    def solve(r, x0, x1, x2, cap):
        if r == 0:
            return 0 if (x0 + x1 + x2 >= 1) else 1
        if x0 == 0 and x1 == 0 and x2 == 0:
            n = 1 << r
            return n if n <= cap else 10**15
        tgt = 1 << r
        wb = x0 * W3(r) + x1 * W2(r) + x2 * W1(r)
        wt_lb = 0 if wb >= tgt else (tgt - wb)
        if wt_lb > cap:
            return 10**15
        if r == 1:
            return 0 if (x0 + x1 + x2 >= 1) else 2
        key = (r, x0, x1, x2)
        if key in memo:
            ex, lb = memo[key]
            if ex is not None:
                return ex if ex <= cap else 10**15
            if lb > cap:
                return 10**15
        best = cap + 1
        t_sub = 1 << (r - 1)
        c3, c2, c1 = C(r - 1, 3), C(r - 1, 2), C(r - 1, 1)
        max_D = wb - tgt + 2 * (best - 1)
        M12 = x1 * c2 + x2 * c1
        a0_lo = max(0, (x0 - (max_D + M12) // c3 + 1) // 2) if c3 > 0 else 0
        for a0 in range(x0 // 2, a0_lo - 1, -1):
            D0 = (2 * a0 - x0) * c3
            max_D = wb - tgt + 2 * (best - 1)
            a1_hi = x1 // 2 if 2 * a0 == x0 else x1
            a1_lo = 0
            if c2 > 0:
                lo_v = (-max_D - x2 * c1 - D0 + c2 - 1) // c2 + x1
                hi_v = (max_D + x2 * c1 - D0) // c2 + x1
                a1_lo = max(a1_lo, (lo_v + 1) // 2)
                a1_hi = min(a1_hi, hi_v // 2)
            if a1_lo > a1_hi:
                continue
            mid1 = min(a1_hi, max(a1_lo, (x1 - (D0 // c2 if c2 > 0 else 0)) // 2))
            order1 = list(range(mid1, a1_lo - 1, -1)) + list(range(mid1 + 1, a1_hi + 1))
            for a1 in order1:
                D01 = D0 + (2 * a1 - x1) * c2
                max_D = wb - tgt + 2 * (best - 1)
                a2_hi = x2 // 2 if (2 * a0 == x0 and 2 * a1 == x1) else x2
                a2_lo = 0
                if c1 > 0:
                    lo_v = (-max_D - D01 + c1 - 1) // c1 + x2
                    hi_v = (max_D - D01) // c1 + x2
                    a2_lo = max(a2_lo, (lo_v + 1) // 2)
                    a2_hi = min(a2_hi, hi_v // 2)
                if a2_lo > a2_hi:
                    continue
                mid2 = min(a2_hi, max(a2_lo, (x2 - (D01 // c1 if c1 > 0 else 0)) // 2))
                order2 = list(range(mid2, a2_lo - 1, -1)) + list(range(mid2 + 1, a2_hi + 1))
                for a2 in order2:
                    y0, y1, y2, y3c = a0, x0 - a0 + a1, x1 - a1 + a2, x2 - a2
                    n0, n1, n2, n3c = x0 - a0, a0 + x1 - a1, a1 + x2 - a2, a2
                    wy = y0 * W3(r - 1) + y1 * W2(r - 1) + y2 * W1(r - 1) + y3c
                    wn = n0 * W3(r - 1) + n1 * W2(r - 1) + n2 * W1(r - 1) + n3c
                    lby = 0 if wy >= t_sub else (t_sub - wy)
                    lbn = 0 if wn >= t_sub else (t_sub - wn)
                    if lby + lbn >= best:
                        continue
                    ry = solve(r - 1, y0, y1, y2, best - 1 - lbn + y3c)
                    need_y = 0 if ry <= y3c else (ry - y3c)
                    if need_y + lbn >= best:
                        continue
                    rn = solve(r - 1, n0, n1, n2, best - 1 - need_y + n3c)
                    need_n = 0 if rn <= n3c else (rn - n3c)
                    if need_y + need_n < best:
                        best = need_y + need_n
                        if best == wt_lb:
                            memo[key] = (best, best)
                            return best
        old_ex, old_lb = memo.get(key, (None, 0))
        if best <= cap:
            memo[key] = (best, max(old_lb, best))
            return best
        memo[key] = (old_ex, max(old_lb, cap + 1))
        return 10**15

    return solve


def exact_3round_survives(q, n):
    def rec(step, x0, x1, x2, x3):
        r = q - step
        t_r = 1 << r
        wt = wt_vec(r, (x0, x1, x2, x3))
        if wt < t_r:
            return False
        if step == 3:
            return True
        c3, c2, c1 = C(r - 1, 3), C(r - 1, 2), C(r - 1, 1)
        max_D = wt - t_r
        a0_lo = max(0, (x0 - (max_D + x1 * c2 + x2 * c1 + x3) // c3 + 1) // 2) if c3 > 0 else 0
        for a0 in range(x0 // 2, a0_lo - 1, -1):
            D0 = (2 * a0 - x0) * c3
            M23 = x2 * c1 + x3
            a1_hi = x1 // 2 if 2 * a0 == x0 else x1
            a1_lo = 0
            if c2 > 0:
                a1_lo = max(0, ((-max_D - M23 - D0 + c2 - 1) // c2 + x1 + 1) // 2)
                a1_hi = min(a1_hi, ((max_D + M23 - D0) // c2 + x1) // 2)
            for a1 in range(a1_lo, a1_hi + 1):
                D01 = D0 + (2 * a1 - x1) * c2
                a2_hi = x2 // 2 if (2 * a0 == x0 and 2 * a1 == x1) else x2
                a2_lo = 0
                if c1 > 0:
                    a2_lo = max(0, ((-max_D - x3 - D01 + c1 - 1) // c1 + x2 + 1) // 2)
                    a2_hi = min(a2_hi, ((max_D + x3 - D01) // c1 + x2) // 2)
                for a2 in range(a2_lo, a2_hi + 1):
                    if rec(step + 1, a0, x0 - a0 + a1, x1 - a1 + a2, x2 - a2) and rec(
                        step + 1, x0 - a0, a0 + x1 - a1, a1 + x2 - a2, a2
                    ):
                        return True
        return False

    return rec(0, n, 0, 0, 0)


def main():
    wpath = find_asset("threshold_witnesses.json")
    with open(wpath, "r") as f:
        data = json.load(f)

    f3_map = {int(k): v for k, v in data["exact_f3_star_1_to_16"].items()}
    opening_map = {int(k): v for k, v in data["opening_thresholds_4_to_35"].items()}
    f2_map = {int(k): v for k, v in data["ep05_table1_f2_star_1_to_24"].items()}

    # 1. Explicit Paul winning strategy trees q=1..10
    ptrees = data["paul_strategy_trees_q1_to_10"]
    tot_leaves = 0
    for q in range(1, 11):
        tree = ptrees[str(q)]
        tot_leaves += verify_paul_tree(tree, q, [f3_map[q], 0, 0, 0])
    print(f"[PASS] Explicit Paul winning strategy trees verified for q=1..10 (n={ [f3_map[q] for q in range(1,11)] }, {tot_leaves} leaves)")

    # 2. Explicit Carole refutation trees (NEGCTRL) for q=4 (n=1), q=8 (n=3), q=9 (n=5), q=10 (n=7)
    ctrees = data["carole_refutation_trees_negctrl"]
    neg_cnt = 0
    for key_str, expect_q, expect_n in [("4_n1", 4, 1), ("8_n3", 8, 3), ("9_n5", 9, 5), ("10_n7", 10, 7)]:
        neg_cnt += verify_carole_tree(ctrees[key_str], expect_q, [expect_n, 0, 0, 0])
    print(f"[PASS] NEGCTRL Carole refutation trees verified for (4,n=1), (8,n=3), (9,n=5), (10,n=7) ({neg_cnt} canonical branches)")

    # 3. Independent pure-Python DP check: POSCTRL EPY05 F2*(1..14) & F3*(1..16) + j=10 1,209/1,209 base audit
    solve = make_py_dp()
    for q in range(1, 15):
        n = ((1 << q) + W2(q) - 1) // W2(q)
        while solve(q, 0, n, 0, 0) > 0:
            n += 1
        require(n == f2_map[q], f"POSCTRL F2* mismatch at q={q}: {n} != {f2_map[q]}")
    print("[PASS] POSCTRL pure-Python DP reproduced EPY05 Table 1 F2*(1..14) 14/14")

    for q in range(1, 17):
        n = f3_map[q]
        require(solve(q, n, 0, 0, 0) == 0, f"Full game q={q}: n={n} did not win")
        require(solve(q, n - 1, 0, 0, 0) > 0, f"Full game q={q}: n={n - 1} was not ruled out")
    print("[PASS] Independent pure-Python DP verified exact F3*(1..16) 16/16")

    # Verify all 1,209 Fictitious-Play j=10 states (u0<=1, u0+u1<=9, u3>=8, wt_10=1024)
    checked_j10 = 0
    for u0 in (0, 1):
        for u1 in range(0, 10 - u0):
            rem1 = 1024 - 8 - u0 * W3(10) - u1 * W2(10)
            for u2 in range(0, rem1 // W1(10) + 1):
                need_w = 1024 - (u0 * W3(10) + u1 * W2(10) + u2 * W1(10))
                res = solve(10, u0, u1, u2, need_w)
                require(res == need_w, f"j=10 base state {(u0,u1,u2)} failed exact weight!")
                checked_j10 += 1
    require(checked_j10 == 1209, f"Expected 1209 j=10 states, got {checked_j10}")
    print(f"[PASS] Pure-Python DP exhaustively proved {checked_j10}/1209 j=10 Fictitious-Play states win with 0 excess")

    # 4. Test the minimum opening population, which lower-bounds the full game.
    for q in range(4, 36):
        n = opening_map[q]
        require(exact_3round_survives(q, n), f"L3({q})={n} did not survive 3 rounds")
        require(not exact_3round_survives(q, n - 1), f"3 rounds did not rule out n-1={n-1} at q={q}")
    print("[PASS] Three-question lower bounds L3(q) verified for q=4..35 (32/32)")

    # 5. Compare deficit coefficients with nine computed opening boundaries.
    mod24 = data["mod24_3round_deficit_table"]
    require(len(mod24) == 192, f"Expected 192 mod-24 entries, got {len(mod24)}")
    for q in (24, 25, 27, 29, 30, 32, 33, 34, 35):
        n = opening_map[q]
        c3, c2, c1, c0 = [Fraction(x) for x in mod24[f"{n%8}_{q%24}"]]
        defc = c3 * C(q - 1, 3) + c2 * C(q - 2, 2) + c1 * C(q - 3, 1) + c0
        require(defc.denominator == 1, f"Non-integer deficit at q={q}: {defc}")
        require(n * W3(q) - int(defc) >= (1 << q), f"Mod-24 deficit formula failed for winner n={n} at q={q}")
        n_m = n - 1
        c3m, c2m, c1m, c0m = [Fraction(x) for x in mod24[f"{n_m%8}_{q%24}"]]
        defcm = c3m * C(q - 1, 3) + c2m * C(q - 2, 2) + c1m * C(q - 3, 1) + c0m
        require(n_m * W3(q) - defcm < (1 << q), f"Mod-24 deficit formula failed to refute n-1={n_m} at q={q}")
    print("[PASS] 192 coefficient entries counted; nine opening boundaries verified")

    for q in list(range(33, 55)) + [100]:
        r = q - 3
        sb = ((1 << q) + W3(q) - 1) // W3(q)
        u3_min = sb // 8 - (2 * q * q + W3(r))
        rem = Fraction((1 << r) - u3_min)
        d10 = r - 10
        require(rem / W3(r) < (1 << d10), f"q={q} violated pp_0(10) < 1")
        require(max((rem / W2(r)) / (1 << d10), (rem / W3(r)) * (1 + d10) / (1 << d10)) <= 7, f"q={q} violated S_1(10) <= 7")
        for j in range(10, r):
            d = r - j
            Ej = C(j, 3) + 2 * C(j, 2) + 3 * C(j, 1) + 3 + (8 if j == 10 else 0)
            v2 = (u3_min + (rem / W1(r)) * C(d, 1)) / (1 << d)
            v1 = (u3_min + (rem / W2(r)) * C(d, 2)) / (1 << d)
            v0 = (u3_min + (rem / W3(r)) * C(d, 3)) / (1 << d)
            require(min(v2, v1, v0) >= Ej, f"q={q}, j={j} vertex bound margin negative")
    print("[PASS] Exact rational simplex vertex inequalities verified for q=33..54 and q=100")

    print("ALL STANDALONE VERIFICATIONS PASSED")


if __name__ == "__main__":
    main()
