#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  The sharp two-in-twenty-one supplement for three-agent matching on odd cliques.

Standard library only, integer arithmetic only, 0 float, 0 assert.
Run with: python3 -I -B verification/verify.py
"""

from itertools import combinations, permutations
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    raise SystemExit(1)


def pair_blocks_Ha(a, ui, uj):
    return ui >= 1 and uj >= 1 and ui + uj >= 2 * a + 2


def check_theorem1_Ha_all():
    # Verify exact threshold d*(H_a) = 2a - 1 for a = 1..10:
    # 1) Exhaustive over all (u0, u1, u2) with u0+u1+u2 >= 5a - (2a-2) = 3a+2 and 0 <= u_i <= 3a:
    #    every triple is blocked by some pair.
    # 2) Explicit witness (a+1, a, a) at d = 2a-1 passes singleton, all 3 pairs, grand coalition,
    #    and attainability from (3a, a, a) minus (2a-1, 0, 0).
    checked = 0
    for a in range(1, 11):
        target_sum = 3 * a + 2
        cap = 3 * a
        for u0 in range(cap + 1):
            for u1 in range(cap + 1):
                u2 = target_sum - u0 - u1
                if u2 < 0 or u2 > cap:
                    continue
                if not (
                    pair_blocks_Ha(a, u0, u1)
                    or pair_blocks_Ha(a, u0, u2)
                    or pair_blocks_Ha(a, u1, u2)
                ):
                    fail(f"H_{a} unblocked triple {(u0, u1, u2)} at d={2*a-2}")
        u = (a + 1, a, a)
        r = (3 * a, a, a)
        d = 2 * a - 1
        if r[0] - d != u[0] or r[1] != u[1] or r[2] != u[2]:
            fail(f"H_{a} donor allocation mismatch")
        if sum(r) != 5 * a or any(x > cap for x in u):
            fail(f"H_{a} singleton or raw count failure")
        if (
            pair_blocks_Ha(a, u[0], u[1])
            or pair_blocks_Ha(a, u[0], u[2])
            or pair_blocks_Ha(a, u[1], u[2])
        ):
            fail(f"H_{a} witness blocked by pair")
        if sum(u) >= 5 * a:
            fail(f"H_{a} witness blocked by grand coalition")
        checked += 1
    return checked


def check_theorem2_dual_all_orbits():
    # Check exact dual inequality 21*C - 9*S2 - 15*S1 - 30*R2 <= 2*N
    # across ALL S_3-symmetric odd-clique orbits of sizes v in {3, 5, 7, 9, 11, 13, 15}.
    total_orbits = 0
    tight_orbits = []
    for v in (3, 5, 7, 9, 11, 13, 15):
        for a in range(v, -1, -1):
            for b in range(min(a, v - a), -1, -1):
                c = v - a - b
                if c > b or c < 0:
                    continue
                perms = list(permutations((a, b, c)))
                C = len(perms)
                N = v * C
                S1 = sum(1 for p in perms if p[0] % 2 == 1)
                S2 = sum(1 for p in perms if (p[0] + p[1]) % 2 == 1)
                R2 = sum(1 for p in perms if p[0] % 2 == 1 and p[1] == 0)
                if S1 + 2 * R2 > C:
                    fail(f"disjointness violated at {(a, b, c)}")
                if 2 * S1 < S2:
                    fail(f"2*S1 < S2 violated at {(a, b, c)}")
                lhs = 21 * C - 9 * S2 - 15 * S1 - 30 * R2
                rhs = 2 * N
                if lhs > rhs:
                    fail(f"dual inequality violated at {(a, b, c)}: {lhs} > {rhs}")
                if lhs == rhs:
                    tight_orbits.append((a, b, c))
                total_orbits += 1
    if tight_orbits != [(1, 1, 1), (2, 2, 1)]:
        fail(f"unexpected tight orbits: {tight_orbits}")
    return total_orbits, tight_orbits


def matchings_3(n, labels):
    edges = list(combinations(range(n), 2))
    out = set()
    for mask in range(1 << len(edges)):
        used = 0
        counts = [0, 0, 0]
        ok = True
        for b, (i, j) in enumerate(edges):
            if not (mask >> b) & 1:
                continue
            if (used >> i) & 1 or (used >> j) & 1:
                ok = False
                break
            used |= (1 << i) | (1 << j)
            counts[labels[i]] += 1
            counts[labels[j]] += 1
        if ok:
            out.add(tuple(counts))
    return out


def exact_threshold_3org(cliques):
    tot = [sum(c[p] for c in cliques) for p in range(3)]
    s_max = [sum(2 * (c[p] >> 1) for c in cliques) for p in range(3)]
    frontiers = {}
    for p, q in ((0, 1), (0, 2), (1, 2)):
        steps = {(0, 0)}
        for c in cliques:
            labels = [0] * c[p] + [1] * c[q]
            local = {(m[0], m[1]) for m in matchings_3(len(labels), labels)}
            steps = {(x + dx, y + dy) for x, y in steps for dx, dy in local}
        frontiers[(p, q)] = steps
    reach = {(0, 0, 0)}
    for c in cliques:
        labels = [0] * c[0] + [1] * c[1] + [2] * c[2]
        local = matchings_3(len(labels), labels)
        reach = {(x + dx, y + dy, z + dz) for x, y, z in reach for dx, dy, dz in local}

    for d in range(len(cliques) + 1):
        for m0, m1, m2 in reach:
            base = [tot[0] - m0, tot[1] - m1, tot[2] - m2]
            for k0 in range(min(d, base[0]) + 1):
                for k1 in range(min(d - k0, base[1]) + 1):
                    k2 = d - k0 - k1
                    if k2 > base[2]:
                        continue
                    m = [m0 + k0, m1 + k1, m2 + k2]
                    if any(m[p] < s_max[p] for p in range(3)):
                        continue
                    blocked = False
                    for p, q in ((0, 1), (0, 2), (1, 2)):
                        if any(ap > m[p] and aq > m[q] for ap, aq in frontiers[(p, q)]):
                            blocked = True
                            break
                    if not blocked:
                        return d, sum(tot)
    fail("no core outcome found")


def check_remark1_boundary_family():
    sym210 = list(permutations((2, 1, 0)))
    expected = [(1, 0, 21), (2, 1, 24), (3, 2, 27), (4, 2, 30), (5, 2, 33), (6, 2, 36)]
    for a, exp_d, exp_v in expected:
        cl = [(1, 1, 1)] * a + sym210
        d, V = exact_threshold_3org(cl)
        if d != exp_d or V != exp_v:
            fail(f"boundary family mismatch at a={a}: got d={d}, V={V}")
        if 21 * d >= 2 * V:
            fail(f"boundary family exceeded 2/21 at a={a}")
    return len(expected)


def check_literature_comparison():
    # Exact integer check comparing CN2026v1 Thm 3.1 (|V|/18 - 3 on |V| = 54*a_cn)
    # against H_a (2*|V|/21 - 2 on |V| = 21*a_h) at common sizes |V| = 378*k.
    # Cross-multiplied slope difference: 2/21 - 1/18 = (12 - 7) / 126 = 5 / 126.
    if 2 * 6 - 1 * 7 != 5 or 21 * 6 != 126 or 18 * 7 != 126:
        fail("slope identity mismatch")
    checked = 0
    for k in range(1, 11):
        V = 378 * k
        a_cn = 7 * k
        a_h = 18 * k
        if 54 * a_cn != V or 21 * a_h != V:
            fail(f"common size mismatch at k={k}")
        d_cn_insufficient = 3 * a_cn - 3
        d_h_insufficient = 2 * a_h - 2
        if d_h_insufficient - d_cn_insufficient != 15 * k + 1:
            fail(f"gap mismatch at k={k}")
        if 126 * (d_h_insufficient - d_cn_insufficient) != 5 * V + 126:
            fail(f"slope gap identity mismatch at k={k}")
        checked += 1
    return checked


def check_falsification_counterchecks():
    checks_pass = 0

    # Countercheck 1: H_4 at budget d = 6 = 2*4 - 2 has NO unblocked outcome
    a = 4
    unblocked = False
    for u0 in range(3 * a + 1):
        for u1 in range(3 * a + 1):
            u2 = 3 * a + 2 - u0 - u1
            if 0 <= u2 <= 3 * a:
                if not (
                    pair_blocks_Ha(a, u0, u1)
                    or pair_blocks_Ha(a, u0, u2)
                    or pair_blocks_Ha(a, u1, u2)
                ):
                    unblocked = True
    if not unblocked:
        checks_pass += 1
    else:
        fail("countercheck 1 failed")

    # Countercheck 2: dropping 30*R2 violates 2/21 dual bound on sym(2, 1, 0)
    perms = list(permutations((2, 1, 0)))
    C = len(perms)
    N = 3 * C
    S1 = sum(1 for p in perms if p[0] % 2 == 1)
    S2 = sum(1 for p in perms if (p[0] + p[1]) % 2 == 1)
    lhs_no_R2 = 21 * C - 9 * S2 - 15 * S1
    if lhs_no_R2 > 2 * N:
        checks_pass += 1
    else:
        fail("countercheck 2 failed")

    # Countercheck 3: perturbing (a+1, a, a) to (a+1, a+1, a) at a=5 triggers pair block {0,1}
    if pair_blocks_Ha(5, 6, 6):
        checks_pass += 1
    else:
        fail("countercheck 3 failed")

    return checks_pass


def main():
    ha_n = check_theorem1_Ha_all()
    orb_n, tight = check_theorem2_dual_all_orbits()
    para_n = check_remark1_boundary_family()
    lit_n = check_literature_comparison()
    chk_n = check_falsification_counterchecks()

    print(
        f"ODD_CLIQUE_THRESHOLD_PASS "
        f"Ha_exact_1to10={ha_n}/10 "
        f"dual_orbits_v3to15={orb_n}/{orb_n} tight={len(tight)} "
        f"paradox_a1to6={para_n}/6 "
        f"literature_comparison={lit_n}/10 "
        f"counterchecks={chk_n}/3"
    )


if __name__ == "__main__":
    main()
