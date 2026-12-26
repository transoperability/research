"""Exact rational verifier for the eleven-vertex profile-switching tree trio at c = 10."""

from fractions import Fraction
import math
import sys


def binom_W(d, a):
    return math.comb(a + d - 1, a) - d


def popcount(x):
    return bin(x).count("1")


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, x in enumerate(p):
        out[i] += x
    for i, x in enumerate(q):
        out[i] += x
    return poly_trim(out)


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return poly_trim(out)


def poly_shift(p, s):
    res = [Fraction(0)]
    for coeff in reversed(p):
        res = poly_add(poly_mul(res, [Fraction(s), Fraction(1)]), [coeff])
    return poly_trim(res)


def poly_div_exact(num, den):
    rem = poly_trim(num)
    den = poly_trim(den)
    q_len = len(rem) - len(den) + 1
    if q_len <= 0:
        return [Fraction(0)], rem
    q = [Fraction(0)] * q_len
    for i in range(q_len - 1, -1, -1):
        coeff = rem[i + len(den) - 1] / den[-1]
        q[i] = coeff
        for j, dval in enumerate(den):
            rem[i + j] -= coeff * dval
    return poly_trim(q), poly_trim(rem)


def poly_eval(p, x):
    val = 0
    for coeff in reversed(p):
        val = val * x + coeff
    return val


def poly_from_W(d):
    p = [Fraction(1)]
    for j in range(1, d):
        p = poly_mul(p, [Fraction(j), Fraction(1)])
    fac = math.factorial(d - 1)
    p = [x / fac for x in p]
    p[0] = p[0] - d
    return poly_trim(p)


def certificate_ints(c, degs):
    D = poly_from_W(c)
    N = [Fraction(0)]
    for d in degs:
        if d > 1:
            N = poly_add(N, poly_from_W(d))
    N1 = poly_shift(N, 1)
    D1 = poly_shift(D, 1)
    diff = poly_add(poly_mul(N1, D), [-x for x in poly_mul(N, D1)])
    q, rem = poly_div_exact(diff, [Fraction(0), Fraction(-1), Fraction(1)])
    qu = poly_shift(q, 3)
    scale = math.factorial(c - 1) * math.factorial(c)
    ints = []
    exact_int = True
    for x in qu:
        scaled = x * scale
        if scaled.denominator != 1:
            exact_int = False
        ints.append(scaled.numerator)
    return ints, rem == [Fraction(0)], exact_int


def is_connected_tree(n, edges):
    if len(edges) != n - 1:
        return False
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            return False
        if v in adj[u]:
            return False
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == n


def defect_ratio(c, degs, C, a):
    return Fraction(c - 1, C) * Fraction(sum(binom_W(d, a) for d in degs), binom_W(c, a))


def make_diff_tables(c, max_n):
    w2c = binom_W(c, 2)
    w3c = binom_W(c, 3)
    w4c = binom_W(c, 4)
    w5c = binom_W(c, 5)
    max_d = (max_n + 1) * c + 2
    d2 = [binom_W(d, 3) * w2c - binom_W(d, 2) * w3c for d in range(max_d)]
    d3 = [binom_W(d, 4) * w3c - binom_W(d, 3) * w4c for d in range(max_d)]
    d4 = [binom_W(d, 5) * w4c - binom_W(d, 4) * w5c for d in range(max_d)]
    return d2, d3, d4


def tree_switches_local(n, edges, c, d2, d3, d4):
    """Return True if tree has >= 2 distinct local-U signatures (s2 < 0 < s3, s4)."""
    adj_m = [0] * n
    deg = [0] * n
    for u, v in edges:
        adj_m[u] |= (1 << v)
        adj_m[v] |= (1 << u)
        deg[u] += 1
        deg[v] += 1
    sigs = set()
    for mask in range(1, (1 << n) - 1):
        C = 0
        s2 = 0
        s3 = 0
        s4 = 0
        m = mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            C += deg[v] - 1
            wd = deg[v] + (c - 1) * popcount(adj_m[v] & mask)
            s2 += d2[wd]
            s3 += d3[wd]
            s4 += d4[wd]
        if C > 0 and s2 < 0 and s3 > 0 and s4 > 0:
            wds = []
            m = mask
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                wd = deg[v] + (c - 1) * popcount(adj_m[v] & mask)
                if wd > 1:
                    wds.append(wd)
            sigs.add((C, tuple(sorted(wds))))
            if len(sigs) >= 2:
                return True
    return False


def main():
    args = sys.argv[1:]
    negative = False
    if args == ["--negative"]:
        negative = True
    elif args:
        print(f"FAIL: unexpected arguments {args}", file=sys.stderr)
        raise SystemExit(2)

    checks = 0
    errors = 0

    def check(cond, msg):
        nonlocal checks, errors
        checks += 1
        if not cond:
            errors += 1
            print(f"FAIL: {msg}")

    c = 10
    scale = math.factorial(c - 1) * math.factorial(c)
    check(scale == 1316818944000, "scale 9!*10!")

    # Exact monic degree-16 certificates in u = a - 3
    p1_expected = [
        872392550400000, 2359102475520000, 2442436013030400, 1436620664085120,
        559628769201888, 156041472950792, 32547602606396, 5212387574558,
        650390299475, 63635826866, 4877600558, 290321974,
        13171036, 440542, 10246, 148, 1,
    ]
    if negative:
        p1_expected[0] += 1

    p2_expected = [
        701206087680000, 2232840266496000, 2401755815116800, 1429277780027520,
        558831050097888, 155989472246792, 32545722887996, 5212358544158,
        650390299475, 63635826866, 4877600558, 290321974,
        13171036, 440542, 10246, 148, 1,
    ]

    p1_ints, p1_rem0, p1_intok = certificate_ints(c, (6, 10, 11))
    p2_ints, p2_rem0, p2_intok = certificate_ints(c, (2, 6, 10, 11))
    check(p1_rem0 and p1_intok, "P1 exact factorization")
    check(p2_rem0 and p2_intok, "P2 exact factorization")
    check(p1_ints == p1_expected, "P1 coefficients match")
    check(p2_ints == p2_expected, "P2 coefficients match")
    check(len(p1_ints) == 17 and p1_ints[-1] == 1 and all(x > 0 for x in p1_ints), "P1 monic deg-16 strictly positive")
    check(len(p2_ints) == 17 and p2_ints[-1] == 1 and all(x > 0 for x in p2_ints), "P2 monic deg-16 strictly positive")

    # Cross-check certificate identity against direct rational differences on a in {2..17}
    for label, ds, C, poly in [("P1", (6, 10, 11), 6, p1_ints), ("P2", (2, 6, 10, 11), 7, p2_ints)]:
        for a in range(2, 18):
            lhs = defect_ratio(c, ds, C, a + 1) - defect_ratio(c, ds, C, a)
            rhs = Fraction(c - 1, C * binom_W(c, a) * binom_W(c, a + 1)) * Fraction(a * (a - 1), scale) * poly_eval(poly, a - 3)
            check(lhs == rhs, f"{label} identity at a={a}")

    # Exact Table values
    t1_vals = {2: Fraction(23, 6), 3: Fraction(107, 28), 4: Fraction(363, 94), 5: Fraction(2615, 664)}
    t2_vals = {2: Fraction(116, 35), 3: Fraction(1611, 490), 4: Fraction(5454, 1645), 5: Fraction(7851, 2324)}
    for a, val in t1_vals.items():
        check(defect_ratio(c, (6, 10, 11), 6, a) == val, f"P1 R({a})")
    for a, val in t2_vals.items():
        check(defect_ratio(c, (2, 6, 10, 11), 7, a) == val, f"P2 R({a})")
    check(t1_vals[2] > t1_vals[3] < t1_vals[4] < t1_vals[5], "P1 local U-shape")
    check(t2_vals[2] > t2_vals[3] < t2_vals[4] < t2_vals[5], "P2 local U-shape")
    check(t2_vals[2] < t1_vals[2], "R2(2) < R1(2)")

    # Exact isolated degree-2 inclusion identity on a in {2..12}
    for a in range(2, 13):
        lhs = defect_ratio(c, (2, 6, 10, 11), 7, a)
        rhs = Fraction(6, 7) * defect_ratio(c, (6, 10, 11), 6, a) + Fraction(c - 1, 7) * Fraction(a - 1, binom_W(c, a))
        check(lhs == rhs, f"deg-2 inclusion identity at a={a}")

    # Exact quadratic window q_6(c) = (c - 9)(20 - c) and full global switching certificates for 10 <= c <= 19
    for cc in range(3, 30):
        q6 = 30 * (cc - 6) - cc * (cc + 1)
        check(q6 == (cc - 9) * (20 - cc), f"q6 factorization at c={cc}")
        check((q6 > 0) == (10 <= cc <= 19), f"q6 sign at c={cc}")
    for cc in (9, 20):
        check(defect_ratio(cc, (6, cc, cc + 1), 6, 2) == defect_ratio(cc, (6, cc, cc + 1), 6, 3), f"P1 boundary equality at c={cc}")
        check(defect_ratio(cc, (2, 6, cc, cc + 1), 7, 2) > defect_ratio(cc, (2, 6, cc, cc + 1), 7, 3), f"P2 left drop at c={cc}")
    for cc in range(10, 20):
        q1, r1, ok1 = certificate_ints(cc, (6, cc, cc + 1))
        q2, r2, ok2 = certificate_ints(cc, (2, 6, cc, cc + 1))
        check(r1 and ok1 and all(x > 0 for x in q1), f"P1 global certificate all-positive at c={cc}")
        check(r2 and ok2 and all(x > 0 for x in q2), f"P2 global certificate all-positive at c={cc}")
        r1_2 = defect_ratio(cc, (6, cc, cc + 1), 6, 2)
        r1_3 = defect_ratio(cc, (6, cc, cc + 1), 6, 3)
        r2_2 = defect_ratio(cc, (2, 6, cc, cc + 1), 7, 2)
        r2_3 = defect_ratio(cc, (2, 6, cc, cc + 1), 7, 3)
        check(r1_2 > r1_3 and r2_2 > r2_3 and r2_2 < r1_2, f"window switching inequalities at c={cc}")

    # Three extremal 11-vertex trees and exhaustive subset censuses (2^11 - 2 = 2046 each)
    trio = [
        (
            "T11_10_1",
            ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 7), (1, 8), (7, 9), (8, 10)),
            (6, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1),
            {(6, (6, 10, 11)): 4, (7, (2, 6, 10, 11)): 2},
        ),
        (
            "T11_10_2",
            ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 7), (2, 8), (7, 9), (8, 10)),
            (6, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1),
            {(6, (6, 10, 11)): 4, (7, (2, 6, 10, 11)): 2},
        ),
        (
            "T11_10_3",
            ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 7), (7, 8), (8, 9), (9, 10)),
            (6, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1),
            {(6, (6, 10, 11)): 1, (7, (2, 6, 10, 11)): 1},
        ),
    ]

    d2, d3, d4 = make_diff_tables(c, 11)

    for name, edges, expected_ds, expected_counts in trio:
        n = 11
        check(is_connected_tree(n, edges), f"{name} is a connected tree")
        adj_m = [0] * n
        deg = [0] * n
        for u, v in edges:
            adj_m[u] |= (1 << v)
            adj_m[v] |= (1 << u)
            deg[u] += 1
            deg[v] += 1
        check(tuple(sorted(deg, reverse=True)) == expected_ds, f"{name} degree sequence")

        counts = {}
        for mask in range(1, (1 << n) - 1):
            C = 0
            s2 = 0
            s3 = 0
            s4 = 0
            m = mask
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                C += deg[v] - 1
                wd = deg[v] + (c - 1) * popcount(adj_m[v] & mask)
                s2 += d2[wd]
                s3 += d3[wd]
                s4 += d4[wd]
            if C > 0 and s2 < 0 and s3 > 0 and s4 > 0:
                wds = []
                m = mask
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    m ^= lsb
                    wd = deg[v] + (c - 1) * popcount(adj_m[v] & mask)
                    if wd > 1:
                        wds.append(wd)
                sig = (C, tuple(sorted(wds)))
                counts[sig] = counts.get(sig, 0) + 1
        check(counts == expected_counts, f"{name} exact subset census {counts}")

    # Exhaustive proof that c=10 has exactly 3 switching trees on n=11;
    # sweeps below: 0 switching trees for n=11, c=3..9 and for 3<=n<=10, c=3..40
    # (local necessary condition s2<0<s3,s4; global U-shape implies it)
    def tree_centers(n, adj):
        deg = [len(adj[i]) for i in range(n)]
        rem = n
        q = [i for i in range(n) if deg[i] <= 1]
        while rem > 2:
            rem -= len(q)
            nq = []
            for u in q:
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        nq.append(v)
            q = nq
        return q

    def rooted_canon(root, parent, adj):
        sub = sorted(rooted_canon(v, root, adj) for v in adj[root] if v != parent)
        return "(" + "".join(sub) + ")"

    def canonical_tree(n, edges):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        return min(rooted_canon(ctr, -1, adj) for ctr in tree_centers(n, adj))

    trees = {2: [((0, 1),)]}
    for k in range(3, 12):
        seen = set()
        cur = []
        for e in trees[k - 1]:
            for p in range(k - 1):
                ne = e + ((p, k - 1),)
                can = canonical_tree(k, ne)
                if can not in seen:
                    seen.add(can)
                    cur.append(ne)
        trees[k] = cur

    expected_a000055 = {3: 1, 4: 2, 5: 3, 6: 6, 7: 11, 8: 23, 9: 47, 10: 106, 11: 235}
    for k, cnt in expected_a000055.items():
        check(len(trees[k]) == cnt, f"A000055 n={k}")

    # Check c=10 on all 235 trees of n=11
    hits_c10 = set()
    for e in trees[11]:
        if tree_switches_local(11, e, c, d2, d3, d4):
            hits_c10.add(canonical_tree(11, e))
    trio_canons = {canonical_tree(11, e) for _, e, _, _ in trio}
    check(hits_c10 == trio_canons, "exactly the 3 trio trees switch at n=11, c=10")

    # Sweep A: n=11, c=3..9 (local necessary condition s2<0<s3,s4)
    hits_n11_low = 0
    for cc in range(3, 10):
        sd2, sd3, sd4 = make_diff_tables(cc, 11)
        for e in trees[11]:
            if tree_switches_local(11, e, cc, sd2, sd3, sd4):
                hits_n11_low += 1
    check(hits_n11_low == 0, f"sweep n=11, c=3..9 has 0 switching trees (found {hits_n11_low})")

    # Sweep B: 3<=n<=10, c=3..40 (199 trees x 38 weights; local necessary condition s2<0<s3,s4)
    hits_small_n = 0
    for cc in range(3, 41):
        sd2, sd3, sd4 = make_diff_tables(cc, 10)
        for k in range(3, 11):
            for e in trees[k]:
                if tree_switches_local(k, e, cc, sd2, sd3, sd4):
                    hits_small_n += 1
    check(hits_small_n == 0, f"sweep 3<=n<=10, c=3..40 has 0 switching trees (found {hits_small_n})")

    print(f"checks={checks} errors={errors} STATUS={'PASS' if errors == 0 else 'FAIL'}")
    raise SystemExit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
