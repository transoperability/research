#!/usr/bin/env python3
"""
Pure-stdlib, integer-only, -O-immune verifier for the all-order two-negation
regime decomposition and collision isolation theorem (Version 1.0.3).

Checks:
1. Exact pairwise disjointness of the three scope regimes (disjoint j1 < i2,
   strictly nested i2 <= j2 < j1, and co-terminating nested j2 = j1 >= i2) across
   all 702 two-negation skeletons for 2 <= n <= 6.
2. Exact equality |R_disj| == D_disj and |R_strict| == D_strict across all 702
   two-negation skeletons (0 mismatches).
3. Collision isolation: all 300 skeletons with collisions (|R| < D_disj + D_strict
   + D_coterm) have their entire deficit confined to the co-terminating nested
   family j1 = j2 >= i2.
4. Explicit breakdown on the 3-atom collision skeleton ¬a & ¬b | c:
   D_disj = 3, D_strict = 2, D_coterm = 2, |R_coterm| = 1, |R| = 6.
5. POSITIVE_CONTROL + 3 NEGATIVE_CONTROLs (zero `assert`, -O immune).
"""
import itertools


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def prop711_count(w):
    m = len(w)
    dp = [[1] * (m + 1) for _ in range(m + 1)]
    for length in range(1, m + 1):
        for l_idx in range(m - length + 1):
            r_idx = l_idx + length
            y = w[r_idx - 1]
            s = dp[l_idx][r_idx - 1]
            for k in range(l_idx, r_idx - 1):
                if w[k] != y:
                    s += dp[l_idx][k + 1] * dp[k + 1][r_idx - 1]
            dp[l_idx][r_idx] = s
    return dp[0][m]


def d_disjoint(ops, i1, i2):
    n = len(ops) + 1
    total = 0
    for j1 in range(i1, i2):
        for j2 in range(i2, n):
            c1 = prop711_count(ops[i1:j1])
            c2 = prop711_count(ops[i2:j2])
            c_out = prop711_count(ops[:i1] + ops[j1:i2] + ops[j2:])
            total += c1 * c2 * c_out
    return total


def d_strict_nested(ops, i1, i2):
    n = len(ops) + 1
    total = 0
    for j1 in range(i2 + 1, n):
        for j2 in range(i2, j1):
            c2 = prop711_count(ops[i2:j2])
            c_mid = prop711_count(ops[i1:i2] + ops[j2:j1])
            c_out = prop711_count(ops[:i1] + ops[j1:])
            total += c2 * c_mid * c_out
    return total


def d_coterm_upper(ops, i1, i2):
    n = len(ops) + 1
    total = 0
    for j in range(i2, n):
        c2 = prop711_count(ops[i2:j])
        c1 = prop711_count(ops[i1:i2])
        c_out = prop711_count(ops[:i1] + ops[j:])
        total += c2 * c1 * c_out
    return total


def enumerate_two_neg_regimes(ops, i1, i2):
    n = len(ops) + 1
    full_mask = (1 << (1 << n)) - 1
    negs = [1 if k in (i1, i2) else 0 for k in range(n)]
    memo = {}

    def gen(i, j, rem):
        key = (i, j, rem)
        if key in memo:
            return memo[key]
        res = {}
        if rem > 0:
            sub = gen(i, j, rem - 1)
            for tt, scopes in sub.items():
                ntt = full_mask ^ tt
                for s1, s2 in scopes:
                    ns1, ns2 = s1, s2
                    if i == i1 and rem == 1:
                        ns1 = j
                    elif i == i2 and rem == 1:
                        ns2 = j
                    res.setdefault(ntt, set()).add((ns1, ns2))
        if i == j:
            if rem == 0:
                tt = 0
                for a in range(1 << n):
                    if (a >> i) & 1:
                        tt |= (1 << a)
                res[tt] = {(None, None)}
        else:
            for k in range(i, j):
                left_map = gen(i, k, rem)
                right_map = gen(k + 1, j, negs[k + 1])
                op = ops[k]
                for a, sa in left_map.items():
                    for b, sb in right_map.items():
                        ntt = (a & b) if op == 0 else (a | b)
                        for s1a, s2a in sa:
                            for s1b, s2b in sb:
                                ns1 = s1a if s1a is not None else s1b
                                ns2 = s2a if s2a is not None else s2b
                                res.setdefault(ntt, set()).add((ns1, ns2))
        memo[key] = res
        return res

    all_tts = gen(0, n - 1, negs[0])
    disj_tts = set()
    strict_tts = set()
    coterm_tts = set()
    for tt, scopes in all_tts.items():
        for j1, j2 in scopes:
            if j1 < i2:
                disj_tts.add(tt)
            elif j2 < j1:
                strict_tts.add(tt)
            else:
                coterm_tts.add(tt)
    return len(all_tts), disj_tts, strict_tts, coterm_tts


def main():
    total_skeletons = 0
    collision_skeletons = 0

    for n in range(2, 7):
        for ops in itertools.product((0, 1), repeat=n - 1):
            for i1 in range(n):
                for i2 in range(i1 + 1, n):
                    total_skeletons += 1
                    total_tt, disj_tts, strict_tts, coterm_tts = enumerate_two_neg_regimes(
                        ops, i1, i2
                    )
                    if (disj_tts & strict_tts) or (disj_tts & coterm_tts) or (strict_tts & coterm_tts):
                        fail(f"Regime overlap at n={n}, ops={ops}, i1={i1}, i2={i2}")

                    dd = d_disjoint(ops, i1, i2)
                    ds = d_strict_nested(ops, i1, i2)
                    dc = d_coterm_upper(ops, i1, i2)

                    if len(disj_tts) != dd:
                        fail(f"Disjoint mismatch at n={n}, ops={ops}, i1={i1}, i2={i2}: {len(disj_tts)} != {dd}")
                    if len(strict_tts) != ds:
                        fail(f"Strict nested mismatch at n={n}, ops={ops}, i1={i1}, i2={i2}: {len(strict_tts)} != {ds}")
                    if len(coterm_tts) > dc:
                        fail(f"Coterm exceeded upper bound at n={n}, ops={ops}, i1={i1}, i2={i2}")
                    if total_tt != dd + ds + len(coterm_tts):
                        fail(f"Total decomposition mismatch at n={n}, ops={ops}, i1={i1}, i2={i2}")
                    if total_tt < dd + ds + dc:
                        collision_skeletons += 1
                        if not (len(coterm_tts) < dc):
                            fail(f"Collision outside coterm regime at n={n}, ops={ops}, i1={i1}, i2={i2}")

    if total_skeletons != 702:
        fail(f"Expected 702 two-negation skeletons for n=2..6, got {total_skeletons}")
    if collision_skeletons != 300:
        fail(f"Expected 300 collision skeletons for n=2..6, got {collision_skeletons}")

    # POSITIVE_CONTROL: 3-atom collision skeleton ¬a & ¬b | c (ops=(0,1), i1=0, i2=1)
    ex_total, ex_disj, ex_strict, ex_cot = enumerate_two_neg_regimes((0, 1), 0, 1)
    if not (
        ex_total == 6
        and len(ex_disj) == d_disjoint((0, 1), 0, 1) == 3
        and len(ex_strict) == d_strict_nested((0, 1), 0, 1) == 2
        and d_coterm_upper((0, 1), 0, 1) == 2
        and len(ex_cot) == 1
    ):
        fail("POSITIVE_CONTROL failed on 3-atom collision skeleton")

    # NEGATIVE_CONTROL 1: Dropping contraction of [i2, j2] in D_strict fails on 4-atom alternating word
    ops4 = (0, 1, 0)
    wrong_strict = sum(
        prop711_count(ops4[1:j2]) * prop711_count(ops4[0:j1]) * prop711_count(ops4[:0] + ops4[j1:])
        for j1 in range(2, 4)
        for j2 in range(1, j1)
    )
    if wrong_strict == d_strict_nested(ops4, 0, 1):
        fail("NEGATIVE_CONTROL 1 failed: uncontracted middle matched D_strict")

    # NEGATIVE_CONTROL 2: Including j2 == j1 in D_strict violates regime disjointness
    over_strict = sum(
        prop711_count((0, 1)[1:j2]) * prop711_count((0, 1)[0:1] + (0, 1)[j2:j1]) * prop711_count((0, 1)[:0] + (0, 1)[j1:])
        for j1 in range(1, 3)
        for j2 in range(1, j1 + 1)
    )
    if over_strict == len(ex_strict):
        fail("NEGATIVE_CONTROL 2 failed: j2 == j1 inclusion matched D_strict")

    # NEGATIVE_CONTROL 3: Naive product sum D_disj + D_strict + D_coterm overcounts ¬a & ¬b | c (7 != 6)
    naive_sum = d_disjoint((0, 1), 0, 1) + d_strict_nested((0, 1), 0, 1) + d_coterm_upper((0, 1), 0, 1)
    if naive_sum != 7 or naive_sum == ex_total:
        fail("NEGATIVE_CONTROL 3 failed: naive sum did not overcount")

    print(
        f"TWO-NEGATION REGIME DECOMPOSITION VERIFIED (-O IMMUNE): "
        f"skeletons_n2_6={total_skeletons}/702 cross_collisions=0 "
        f"disj_exact=702/702 strict_exact=702/702 coterm_collisions={collision_skeletons}/300 "
        f"3atom_breakdown=3+2+1=6(coterm_upper=2) negative_control=3/3"
    )


if __name__ == "__main__":
    main()
