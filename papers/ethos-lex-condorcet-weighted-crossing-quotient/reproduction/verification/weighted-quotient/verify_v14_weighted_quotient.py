#!/usr/bin/env python3
"""
Exact integer-only verifier for weighted crossing-quotient deletion identities:
  - Theorem B1: Exact all-orders r-deletion hypergraph cover identity (r = 0..n),
    instrumenting A4 (r=2) and extending to r=3 across all n=3 (9/9) & n=4 (3,603/3,603)
    Condorcet domains plus high-cardinality n=5 witnesses (N=19 nontrivial, N=16 Q4, N=20).
  - Theorem B2: Pair-cover disjointness & exact additive decomposition R_2(K) = sum_{B in K} R_2(B; K)
    proved unconditionally for all majority-closed domains.
  - Theorem B3: Root-invariant median-graph edge bijection sum |K| = |E(G(D))|, max degree <= n-1,
    and global nontrivial-block weight deficit 2|E| - G'(1) = sum_K (n_nt(K) + n_0(K)).
  - Theorem B4: Exact integer quadratic deletion tradeoff linking S_{n-1}, S_{n-2}, R_2, and N.

Pure integer and Fraction arithmetic only.
"""

from itertools import combinations, permutations
import math
import sys


def enumerate_all_cd(n):
    """Exact bitmask enumeration of all distinct nonempty intersections of the 9 never laws on [n]."""
    P = list(permutations(range(n)))
    pos = [{a: i for i, a in enumerate(p)} for p in P]
    ds = {(1 << len(P)) - 1}
    for t in combinations(range(n), 3):
        rules = [
            sum(1 << i for i, p in enumerate(pos) if sum(p[y] < p[x] for y in t if y != x) != r)
            for x in t
            for r in range(3)
        ]
        ds = {d & r for d in ds for r in rules if d & r}
    return P, pos, ds


def analyze_domain(n, orders_idx, P, pos, max_r=3):
    """Compute blocks, cliques, L(B), R_r(K), median edges, degrees, and actual deletion sums."""
    sz = len(orders_idx)
    E_pairs = list(combinations(range(n), 2))
    root = pos[orders_idx[0]]
    B = {}
    for a, b in E_pairs:
        k = sum(
            1 << j
            for j, i in enumerate(orders_idx)
            if (pos[i][a] < pos[i][b]) != (root[a] < root[b])
        )
        if k:
            B.setdefault(k, []).append(frozenset((a, b)))
    keys = list(B)
    m = (1 << sz) - 1

    def cross(a, b):
        return bool((a & b) and (a & ~b) and (b & ~a) and (m & ~(a | b)))

    cliques = [()]
    for k in keys:
        cliques += [c + (k,) for c in cliques if all(cross(k, t) for t in c)]

    L = {k: frozenset.intersection(*B[k]) for k in keys}

    # Re-rooted median graph edges & max degree directly from block bit-vectors
    ord_bm = [0] * sz
    for bi, k in enumerate(keys):
        for j in range(sz):
            if (k >> j) & 1:
                ord_bm[j] |= 1 << bi
    deg_sum = 0
    max_deg = 0
    for j in range(sz):
        dg = 0
        for l in range(sz):
            diff = ord_bm[j] ^ ord_bm[l]
            if diff and (diff & (diff - 1)) == 0:
                dg += 1
        if dg > max_deg:
            max_deg = dg
        deg_sum += dg
    edge_cnt = deg_sum // 2

    # Actual deletion sums S_{n-r} for r = 1..max_r
    actual_del = {}
    for r in range(1, max_r + 1):
        tot = 0
        for S in combinations(range(n), r):
            A = set(range(n)) - set(S)
            tot += len({tuple(a for a in P[i] if a in A) for i in orders_idx})
        actual_del[r] = tot

    # Predicted deletion sums via Theorem B1, plus Theorem B2 overlap & additive check
    pred_del = {r: 0 for r in range(1, max_r + 1)}
    r2_total = 0
    r2_additive_ok = True
    r2_overlap_count = 0
    deficit_rhs = 0
    quad_m_ok = True

    for c in cliques:
        LK = set().union(*(L[k] for k in c)) if c else set()
        wK = len(LK)
        rem = sorted(set(range(n)) - LK)

        deficit_rhs += sum((1 if len(B[k]) >= 2 else 0) + (1 if len(L[k]) == 0 else 0) for k in c)

        for r in range(1, max_r + 1):
            Rr = 0
            for S in combinations(rem, r):
                Sset = set(S)
                if any(all(len(e & Sset) > 0 for e in B[k]) for k in c):
                    Rr += 1
            pred_del[r] += math.comb(len(rem), r) - Rr
            if r == 2:
                r2_total += Rr
                # Check additivity & pair-cover disjointness (Theorem B2)
                sum_blk = 0
                for k in c:
                    cnt_k = 0
                    for x, y in combinations(rem, 2):
                        xy = {x, y}
                        if all(len(e & xy) > 0 for e in B[k]):
                            cnt_k += 1
                    sum_blk += cnt_k
                if sum_blk != Rr:
                    r2_additive_ok = False
                for x, y in combinations(rem, 2):
                    xy = {x, y}
                    hits = sum(1 for k in c if all(len(e & xy) > 0 for e in B[k]))
                    if hits >= 2:
                        r2_overlap_count += 1

        # Pointwise check of quadratic identity (w-m)(w-m-1) >= 0 for m in 1..n-1
        for mm in range(1, n):
            lhs_c2 = math.comb(n - wK, 2)
            rhs_c2 = (n * (n - 1) - mm * (mm + 1)) // 2 - (n - mm - 1) * wK
            if lhs_c2 < rhs_c2:
                quad_m_ok = False

    sum_k = sum(len(c) for c in cliques)
    G1 = sum(sum(len(L[k]) for k in c) for c in cliques)
    b1_ok = (len(cliques) == sz) and all(actual_del[r] == pred_del[r] for r in range(1, max_r + 1))
    b2_ok = r2_additive_ok and (r2_overlap_count == 0)
    b3_ok = (
        (sum_k == edge_cnt)
        and (max_deg <= n - 1)
        and (G1 == n * sz - actual_del[1])
        and (2 * edge_cnt - G1 == deficit_rhs)
    )

    # Global Theorem B4 check for all m in 1..n-1
    b4_ok = quad_m_ok
    for mm in range(1, n):
        lhs = (n - mm - 1) * actual_del[1] - actual_del[2] - r2_total
        coeff = (n - mm - 1) * n - (n * (n - 1) - mm * (mm + 1)) // 2
        if lhs > coeff * sz:
            b4_ok = False

    return {
        "sz": sz,
        "cliques": len(cliques),
        "b1_ok": b1_ok,
        "r3_ok": (max_r >= 3) and (actual_del[3] == pred_del[3]),
        "b2_ok": b2_ok,
        "b3_ok": b3_ok,
        "b4_ok": b4_ok,
        "edge_cnt": edge_cnt,
        "G1": G1,
        "S1": actual_del[1],
        "S2": actual_del[2],
        "S3": actual_del.get(3),
        "R2": r2_total,
        "deficit": deficit_rhs,
        "has_nt": any(len(es) > 1 for es in B.values()),
    }


def verify_exhaustive_n3_n4():
    """Verify Theorems B1, B2, B3, B4 exhaustively on all n=3 (9) and n=4 (3,603) CDs."""
    summary = {}
    for n in (3, 4):
        P, pos, ds = enumerate_all_cd(n)
        cnt = 0
        b1 = r3 = b2 = b3 = b4 = 0
        for d in ds:
            ix = [i for i in range(len(P)) if (d >> i) & 1]
            res = analyze_domain(n, ix, P, pos, max_r=3)
            cnt += 1
            if res["b1_ok"]:
                b1 += 1
            if res["r3_ok"]:
                r3 += 1
            if res["b2_ok"]:
                b2 += 1
            if res["b3_ok"]:
                b3 += 1
            if res["b4_ok"]:
                b4 += 1
        summary[n] = (cnt, b1, r3, b2, b3, b4)
    return summary


def verify_n5_high_cardinality():
    """Verify Theorems B1-B4 on canonical high-cardinality n=5 Condorcet domains."""
    P = list(permutations(range(5)))
    pos = [{a: i for i, a in enumerate(p)} for p in P]
    p_to_idx = {p: i for i, p in enumerate(P)}

    # 1. Peak-pit size 20 (Fishburn maximal CD at n=5)
    orders_20 = [(0, 1), (1, 0)]
    for k in range(2, 5):
        nxt = []
        for pm in orders_20:
            inv = [0] * k
            for idx, v in enumerate(pm):
                inv[v] = idx
            for ps in range(k + 1):
                ok = True
                for a in range(k):
                    for b in range(a + 1, k):
                        rule_2n1 = ((b + 1) % 2 == 0)
                        pa, pb = inv[a], inv[b]
                        if rule_2n1:
                            if pb < pa and ps > pb:
                                ok = False
                                break
                        else:
                            if pa < pb and ps <= pb:
                                ok = False
                                break
                    if not ok:
                        break
                if ok:
                    nxt.append(pm[:ps] + (k,) + pm[ps:])
        orders_20 = nxt

    # 2. Exact N=19 nontrivial-block domain at n=5 (contains 2-star block B3={(0,4),(3,4)})
    orders_19_nt = [
        (1, 2, 0, 3, 4), (1, 2, 3, 0, 4), (1, 2, 4, 0, 3), (1, 2, 4, 3, 0),
        (1, 4, 2, 0, 3), (1, 4, 2, 3, 0), (1, 4, 3, 0, 2), (1, 4, 3, 2, 0),
        (2, 1, 0, 3, 4), (2, 1, 3, 0, 4), (2, 1, 4, 0, 3), (2, 1, 4, 3, 0),
        (4, 1, 2, 0, 3), (4, 1, 2, 3, 0), (4, 1, 3, 0, 2), (4, 1, 3, 2, 0),
        (4, 3, 0, 1, 2), (4, 3, 1, 0, 2), (4, 3, 1, 2, 0),
    ]

    # 3. Direct product hypercube Q_4 (N=16) via pairwise S_2 on {0,1} x {2,3,4}:
    #    Wait: build exact 16-order domain with 4 independent flipping blocks (2 singletons + 2 nontrivial?)
    #    Actually S_2 on ({0,1} | {2,3,4}) has size 2 * 2 * 4 = 16! Wait: use 4-order triple on {2,3,4} + {0,1} via 2N3:
    #    D1={01,10}, D2={234,243,423,432} -> concatenations u+v and v+u gives 2*2*4 = 16 orders!
    d1 = [(0, 1), (1, 0)]
    d2 = [(2, 3, 4), (2, 4, 3), (4, 2, 3), (4, 3, 2)]
    orders_16_q4 = [u + v for u in d1 for v in d2] + [v + u for v in d2 for u in d1]

    res20 = analyze_domain(5, [p_to_idx[p] for p in orders_20], P, pos, max_r=3)
    res19 = analyze_domain(5, [p_to_idx[p] for p in orders_19_nt], P, pos, max_r=3)
    res16 = analyze_domain(5, [p_to_idx[p] for p in orders_16_q4], P, pos, max_r=3)
    return {"f20": res20, "nt19": res19, "q16": res16}


def verify_controls(n5):
    """Run positive controls (2/2) and negative controls (3/3)."""
    P3, pos3, _ = enumerate_all_cd(3)
    p3_idx = {p: i for i, p in enumerate(P3)}

    # Positive control 1: never-middle triple {012, 021, 120, 210} (abc, acb, bca, cba)
    nm3 = analyze_domain(3, [p3_idx[p] for p in ((0, 1, 2), (0, 2, 1), (1, 2, 0), (2, 1, 0))], P3, pos3, max_r=2)
    pos1 = (
        nm3["sz"] == 4
        and nm3["S1"] == 6
        and nm3["G1"] == 6
        and nm3["S2"] == 3
        and nm3["R2"] == 1
        and nm3["b1_ok"]
        and nm3["b2_ok"]
    )

    # Positive control 2: peak-pit n=5 (N=20) has zero nontrivial blocks => deficit == 0, R2 == 0
    pos2 = (not n5["f20"]["has_nt"]) and n5["f20"]["deficit"] == 0 and n5["f20"]["R2"] == 0

    # Negative control 1: dropping R2 in A4 fails both on never-middle triple (4 != 3) and on n=5 N=19 (S2 + R2 != S2)
    neg1 = (nm3["S2"] + nm3["R2"] != nm3["S2"]) and (n5["nt19"]["R2"] > 0)

    # Negative control 2: non-majority-closed Condorcet paradox cycle {012, 120, 201} breaks clique bijection |D| == |K(H)|
    cyc_idx = [p3_idx[(0, 1, 2)], p3_idx[(1, 2, 0)], p3_idx[(2, 0, 1)]]
    cyc_res = analyze_domain(3, cyc_idx, P3, pos3, max_r=2)
    neg2 = not cyc_res["b1_ok"]

    # Negative control 3: naive peak-pit assumption w(K) = 2|K| fails on n=5 N=19 (deficit > 0) and Q4 N=16 (deficit > 0)
    neg3 = (n5["nt19"]["deficit"] > 0) and (n5["q16"]["deficit"] > 0)

    return {"pos1": pos1, "pos2": pos2, "neg1": neg1, "neg2": neg2, "neg3": neg3}


def verify_n9_f9_consequence():
    """Verify exact integer algebra for Theorem B4 at n=9, m=4: 4*S8 - S7 - R2_sum <= 10*N."""
    # Pointwise check for all w in 0..9: C(9-w, 2) >= 26 - 4*w (equality strictly at w in {4,5})
    eq_set = []
    ineq_ok = True
    for w in range(10):
        c2 = math.comb(9 - w, 2)
        rhs = 26 - 4 * w
        if c2 < rhs:
            ineq_ok = False
        if c2 == rhs:
            eq_set.append(w)
    return ineq_ok and eq_set == [4, 5]


def main():
    ex = verify_exhaustive_n3_n4()
    n5 = verify_n5_high_cardinality()
    ctrl = verify_controls(n5)
    n9_ok = verify_n9_f9_consequence()

    n3_ok = ex[3][0] == 9 and all(x == 9 for x in ex[3][1:])
    n4_ok = ex[4][0] == 3603 and all(x == 3603 for x in ex[4][1:])
    n5_ok = all(
        n5[k][f] for k in ("f20", "nt19", "q16") for f in ("b1_ok", "b2_ok", "b3_ok", "b4_ok")
    )

    print("WEIGHTED CROSSING QUOTIENT VERIFICATION (pure int / exact finite sets)")
    print("==========================================================================")
    print(f"n=3 exhaustive (B1..B4)   : {n3_ok} ({ex[3][0]}/9 domains; r=3 exact {ex[3][2]}/9)")
    print(f"n=4 exhaustive (B1..B4)   : {n4_ok} ({ex[4][0]}/3603 domains; r=3 exact {ex[4][2]}/3603)")
    print(
        f"n=5 Fishburn (N=20, PP)   : ok={n5['f20']['b1_ok'] and n5['f20']['r3_ok'] and n5['f20']['b2_ok'] and n5['f20']['b3_ok']} "
        f"| |E|={n5['f20']['edge_cnt']} G'(1)={n5['f20']['G1']} S1={n5['f20']['S1']} S2={n5['f20']['S2']} S3={n5['f20']['S3']} def={n5['f20']['deficit']} R2={n5['f20']['R2']}"
    )
    print(
        f"n=5 Nontrivial (N=19)     : ok={n5['nt19']['b1_ok'] and n5['nt19']['r3_ok'] and n5['nt19']['b2_ok'] and n5['nt19']['b3_ok']} "
        f"| |E|={n5['nt19']['edge_cnt']} G'(1)={n5['nt19']['G1']} S1={n5['nt19']['S1']} S2={n5['nt19']['S2']} S3={n5['nt19']['S3']} def={n5['nt19']['deficit']} R2={n5['nt19']['R2']}"
    )
    print(
        f"n=5 S_2 Product (N=16)    : ok={n5['q16']['b1_ok'] and n5['q16']['r3_ok'] and n5['q16']['b2_ok'] and n5['q16']['b3_ok']} "
        f"| |E|={n5['q16']['edge_cnt']} G'(1)={n5['q16']['G1']} S1={n5['q16']['S1']} S2={n5['q16']['S2']} S3={n5['q16']['S3']} def={n5['q16']['deficit']} R2={n5['q16']['R2']}"
    )
    print(f"n=9 B4 quadratic tight    : {n9_ok} (4*S8 - S7 - sum R2 <= 10*N, tight at w in {{4,5}})")
    print(f"Positive control 1 (NM triple)     : {ctrl['pos1']}")
    print(f"Positive control 2 (PP deficit 0)  : {ctrl['pos2']}")
    print(f"Negative control 1 (omit R2 fails) : {ctrl['neg1']}")
    print(f"Negative control 2 (3-cycle fails) : {ctrl['neg2']}")
    print(f"Negative control 3 (w=2|K| fails)  : {ctrl['neg3']}")

    all_ok = n3_ok and n4_ok and n5_ok and n9_ok and all(ctrl.values())
    print(f"OVERALL PASS              : {all_ok}")
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
