"""Independent check of the package's Theorems 3-4 (odd-order lower bounds),
built on the odd-order construction in the proof of Theorem 2.9 of Han,
arXiv:2612.40990v1 (forms supported at indices 0,1,2,h+1; invariant degrees in
2<p,p+1,p+2>, p = h-1; only two list entries may lie in that monoid).

For n = 2h+1 the divisibility test (Proposition 2.1, odd n) on an all-even list
reads: for every t >= 2, #{i : 2t | D_i} >= floor(2h/t); odd e is implied.

1. Gaps of M_p = <p,p+1,p+2> by dynamic programming (not by formula);
   Frobenius number vs floor(p/2) p - 1 (Brauer 1942 / Roberts 1956 formula).
2. E(h) = min over t = 2..s of G_t, G_t = largest gap of M_p divisible by t,
   s = floor(2h/3). This is the exact best value of the construction "two huge
   entries + 3 copies of 2 d_t + fill". Compared with the package's closed
   forms B_odd(h), B_1mod4(h) and with Han's printed 2(q(h+1)+1).
3. For each h the full list is built and the test is run from scratch; the
   number of entries in 2 M_p is counted (must be <= 2).
4. Lemma 3.2 (run expansion): exhaustive over ALL nonempty proper subsets S of
   Z_t for t <= TSET and all residues of p with t not dividing p, p+1, p+2.
5. Small orders n = 11..25: the package's witness bounds vs E(h).
"""
import sys
from itertools import combinations

HMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
TSET = 13


def gaps(p):
    limit = (p // 2 + 2) * p + 10
    rep = bytearray(limit + 1)
    rep[0] = 1
    for x in range(1, limit + 1):
        for g in (p, p + 1, p + 2):
            if x >= g and rep[x - g]:
                rep[x] = 1
                break
    return [x for x in range(1, limit + 1) if not rep[x]], rep


def han_bound(h):
    s = (2 * h) // 3
    q = (h - 2 - s) // 2
    return 2 * (q * (h + 1) + 1)


def claimed_bounds(h):
    p = h - 1
    s = (2 * h) // 3
    F = (p // 2) * p - 1
    c1 = ((p - 2) // 4) * (p + 2) + 1
    c2b = F - ((p + 2) // 4) * (p + 2)
    c2c = F - ((s + 1) // 3) * (p + 2)
    Bodd = min(c1, c2b, c2c)
    B14 = None
    if h % 2 == 0 and h >= 6:
        ca = ((p - 1 - p // 3) // 2) * (p + 2) + 1
        cb = F - (((p + 2) // 3) // 2) * (p + 2)
        B14 = min(ca, cb, c2c)
    return Bodd, B14


def test_list(h, L):
    for t in range(2, 2 * h + 1):
        if sum(1 for x in L if x % (2 * t) == 0) < (2 * h) // t:
            return False
    return all(x % 2 == 0 for x in L) and len(L) == 2 * h - 1


def part_frob_and_E():
    ok = True
    rows = []
    worst = {}
    for h in range(5, HMAX + 1):
        p = h - 1
        G, rep = gaps(p)
        F = max(G)
        if F != (p // 2) * p - 1:
            print("FROB_FAIL p=%d F=%d" % (p, F))
            ok = False
        s = (2 * h) // 3
        Gt = {}
        for t in range(2, s + 1):
            Gt[t] = max(g for g in G if g % t == 0)
        E = min(Gt.values())
        tstar = min(Gt, key=lambda t: Gt[t])
        Bodd, B14 = claimed_bounds(h)
        if E < Bodd or (B14 is not None and E < B14):
            print("BOUND_FAIL h=%d E=%d Bodd=%d B14=%s" % (h, E, Bodd, B14))
            ok = False
        if Bodd <= 0:
            print("NONPOS h=%d Bodd=%d" % (h, Bodd))
        # build the list and test from scratch
        big = 1
        for k in range(1, 2 * h + 2):
            big *= k
        L = [big, big]
        for t in range(2, s + 1):
            L += [2 * Gt[t]] * 3
        L += [2 * F] * (2 * h - 3 * s)
        in_monoid = sum(1 for x in L if x // 2 < len(rep) and rep[x // 2]) + sum(1 for x in L if x // 2 >= len(rep))
        if not test_list(h, L) or in_monoid != 2:
            print("LIST_FAIL h=%d in_monoid=%d" % (h, in_monoid))
            ok = False
        n = 2 * h + 1
        cls = "n=1mod4" if h % 2 == 0 else "n=3mod4"
        worst.setdefault(cls, []).append((h, 2 * E / n ** 2))
        if h <= 12 or h in (20, 50, 100, 200, 300, HMAX):
            rows.append((n, h, han_bound(h), 2 * Bodd, (2 * B14) if B14 is not None else "-", 2 * E, tstar))
    print("n | h | Han Thm 2.9 (C_n >) | package 2B_odd | package 2B_1mod4 | exact best of construction 2E(h) | binding t")
    for r in rows:
        print("%d | %d | %s | %s | %s | %s | %s" % r)
    for cls, v in sorted(worst.items()):
        tail = [x for (h, x) in v if h >= HMAX // 2]
        print("%s: 2E(h)/n^2 over h in [%d,%d]: min %.5f max %.5f (1/8=0.125, 5/36=%.5f, 1/6=%.5f)" % (
            cls, HMAX // 2, HMAX, min(tail), max(tail), 5 / 36, 1 / 6))
    print("Frobenius, closed-form bounds, list test and <=2 monoid entries for h=5..%d: %s" % (HMAX, "PASS" if ok else "FAIL"))
    return ok


def part_run_expansion():
    ok = True
    cnt = 0
    for t in range(2, TSET + 1):
        for pr in range(t):
            if pr % t == 0 or (pr + 1) % t == 0 or (pr + 2) % t == 0:
                continue
            A = {0, pr % t, (pr + 1) % t, (pr + 2) % t}
            for k in range(1, t):
                for S in combinations(range(t), k):
                    SA = {(x + a) % t for x in S for a in A}
                    cnt += 1
                    if len(SA) < min(t, k + 3):
                        print("RUN_FAIL t=%d p=%d S=%s" % (t, pr, S))
                        ok = False
    print("Lemma 3.2 run expansion: %d (t, p mod t, S) cases, t<=%d, all subsets: %s" % (cnt, TSET, "PASS" if ok else "FAIL"))
    return ok


def E_interval(h):
    """E(h) from the gap intervals (k(p+2), (k+1)p), k >= 0 (validated by DP above)."""
    p = h - 1
    s = (2 * h) // 3
    best = None
    for t in range(2, s + 1):
        g = None
        for k in range(p // 2, -1, -1):
            lo, hi = k * (p + 2) + 1, (k + 1) * p - 1
            if lo > hi:
                continue
            x = hi - hi % t
            if x >= lo and x > 0:
                g = x
                break
        best = g if best is None else min(best, g)
    return best


def part_asymptotic(HBIG):
    ok = True
    for h in range(5, min(HMAX, 150) + 1):
        G, _ = gaps(h - 1)
        s = (2 * h) // 3
        if E_interval(h) != min(max(g for g in G if g % t == 0) for t in range(2, s + 1)):
            print("INTERVAL_FAIL h=%d" % h)
            ok = False
    out = {}
    for h in range(HBIG - 200, HBIG + 1):
        n = 2 * h + 1
        out.setdefault(h % 2, []).append(2 * E_interval(h) / n ** 2)
    print("interval formula agrees with DP for h<=150: %s" % ("PASS" if ok else "FAIL"))
    print("h in [%d,%d]: 2E/n^2 for n=1mod4: min %.5f max %.5f; n=3mod4: min %.5f max %.5f" % (
        HBIG - 200, HBIG, min(out[0]), max(out[0]), min(out[1]), max(out[1])))
    return ok


def part_small():
    claimed = {11: 4, 13: 16, 15: 8, 17: 24, 19: 24, 21: 48, 23: 36, 25: 80}
    ok = True
    for n, c in sorted(claimed.items()):
        h = (n - 1) // 2
        p = h - 1
        G, _ = gaps(p)
        s = (2 * h) // 3
        E = min(max(g for g in G if g % t == 0) for t in range(2, s + 1))
        flag = "match" if 2 * E == c else "DIFF"
        if 2 * E != c:
            ok = False
        print("n=%d: package C_n > %d, exact best of construction C_n > %d (%s), Han C_n > %d" % (n, c, 2 * E, flag, han_bound(h)))
    return ok


if __name__ == "__main__":
    a = part_frob_and_E()
    b = part_run_expansion()
    c = part_small()
    d = part_asymptotic(int(sys.argv[2]) if len(sys.argv) > 2 else 1200)
    print("STATUS=%s" % ("PASS" if a and b and c and d else "FAIL"))
    sys.exit(0 if a and b and c and d else 1)
