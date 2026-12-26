"""Exhaustive small-order checks for diameter-two families of permutations
under the Ulam distance.  Standard library only; no files are read or written.

usage: python3 check_small_orders.py [max_n_intersections] [max_n_families]

Distance is computed twice: by the quadratic longest-common-subsequence table
and by deletion (smallest set whose removal makes the two words equal); the two
are compared exhaustively on S_4 and S_5.  Later code uses the table.
"""
import sys
from itertools import combinations, permutations


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            old = row[j]
            row[j] = prev + 1 if x == y else max(row[j], row[j - 1])
            prev = old
    return row[-1]


def dist(a, b):
    return len(a) - lcs(a, b)


def drop(a, s):
    return tuple(x for x in a if x not in s)


def dist_by_deletion(a, b):
    for k in range(len(a) + 1):
        for s in combinations(a, k):
            if drop(a, s) == drop(b, s):
                return k
    return len(a)


def unit_ball(p):
    out = {p}
    for x in p:
        r = drop(p, (x,))
        for i in range(len(p)):
            out.add(r[:i] + (x,) + r[i:])
    return out


def ball2(p):
    out = set()
    for q in unit_ball(p):
        out |= unit_ball(q)
    return out


def cylinder(p, s):
    out = {drop(p, s)}
    for x in s:
        out = {w[:i] + (x,) + w[i:] for w in out for i in range(len(w) + 1)}
    return out


def need(ok, text):
    if not ok:
        print("FAILED:", text)
        sys.exit(1)


def prefix_family(n):
    """tail 3<4<...<n-1 in order, at least two of 0,1,2 before 3"""
    fam = []
    for w in cylinder(tuple(range(n)), (0, 1, 2)):
        if sum(w.index(x) < w.index(3) for x in (0, 1, 2)) >= 2:
            fam.append(w)
    return fam


def in_some_cylinder(fam, n):
    f0 = fam[0]
    return any(all(drop(g, s) == drop(f0, s) for g in fam)
               for s in combinations(range(n), 2))


def in_some_unit_ball(fam):
    c = unit_ball(fam[0])
    for g in fam[1:]:
        c &= unit_ball(g)
        if not c:
            return False
    return True


def is_gap_family(fam, n):
    """Is fam the set of all words in which some three letters are free, the
    other n-3 have a fixed order R, and at least two of the three lie in one
    prescribed gap of R?"""
    fs = set(fam)
    for s in combinations(range(n), 3):
        r = drop(fam[0], s)
        if any(drop(g, s) != r for g in fam):
            continue
        words = cylinder(fam[0], s)
        for gap in range(n - 2):
            t = set()
            for w in words:
                inside = 0
                seen = 0
                for x in w:
                    if x in s:
                        inside += seen == gap
                    else:
                        seen += 1
                if inside >= 2:
                    t.add(w)
            if t == fs:
                return True
    return False


def maximal_families(n):
    """Pivoted clique enumeration on the ball of radius two about the identity.
    Every maximal diameter-two family is a relabelling of one listed here."""
    e = tuple(range(n))
    V = sorted(ball2(e) - {e})
    N = [0] * len(V)
    for i in range(len(V)):
        for j in range(i):
            if dist(V[i], V[j]) <= 2:
                N[i] |= 1 << j
                N[j] |= 1 << i

    def bits(m):
        while m:
            low = m & -m
            yield low.bit_length() - 1
            m ^= low

    stack = [([], (1 << len(V)) - 1, 0)]
    while stack:
        R, P, X = stack.pop()
        if not P:
            if not X:
                yield [e] + [V[i] for i in R]
            continue
        best = max(bits(P | X), key=lambda u: bin(P & N[u]).count("1"))
        for v in bits(P & ~N[best]):
            stack.append((R + [v], P & N[v], X & N[v]))
            P &= ~(1 << v)
            X |= 1 << v


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    fam_top = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    for n in (4, 5):
        e = tuple(range(n))
        for p in permutations(e):
            need(dist(e, p) == dist_by_deletion(e, p), "two distances agree")
    print("distance: table and deletion definitions agree on S_4, S_5")

    for n in range(5, top + 1):
        e = tuple(range(n))
        C = cylinder(e, (0, 1))
        B = unit_ball(e)
        need(len(C) == n * (n - 1) and len(B) == (n - 1) ** 2 + 1, "sizes")
        cyl = ball = 0
        by_d = {}
        for r in permutations(e):
            if r not in C:
                t = dist(tuple(range(2, n)), drop(r, (0, 1)))
                c = sum(dist(r, s) <= 2 for s in C) if t <= 2 else 0
                by_d[t] = max(by_d.get(t, 0), c)
                cyl = max(cyl, c)
            if r not in B:
                d = dist(e, r)
                if d <= 3:
                    ball = max(ball, sum(dist(r, s) <= 2 for s in B))
        h0 = h1 = exc = 0
        B2 = ball2(e)
        for b in B2 - B:
            covers = [s for s in combinations(e, 2) if drop(e, s) == drop(b, s)]
            mids = B & unit_ball(b)
            h0, h1 = max(h0, len(covers)), max(h1, len(mids))
            both = [g for g in B2 if dist(g, b) <= 2]
            rest = [g for g in both
                    if not any(drop(g, s) == drop(e, s) for s in covers)
                    and not any(dist(g, m) <= 1 for m in mids)]
            exc = max(exc, len(rest))
        print("n=%d cylinder/outsider max=%d (4n-3=%d; by residual distance %s)"
              " ball/outsider max=%d (4n-4=%d) cylinders<=%d midpoints<=%d"
              " exceptional max=%d" % (n, cyl, 4 * n - 3, sorted(by_d.items()),
                                       ball, 4 * n - 4, h0, h1, exc))
        need(cyl <= 4 * n - 3 and h0 <= 4 and h1 <= 4, "stated bounds")
        need(ball <= 4 * n - 4, "ball")

    # beyond the exhaustive range: outsiders at residual distance one, and
    # outsiders at distance two from the centre of the unit ball
    for n in range(top + 1, 11):
        e = tuple(range(n))
        C, B = cylinder(e, (0, 1)), unit_ball(e)
        rest = tuple(range(2, n))
        cyl = max(sum(dist(r, s) <= 2 for s in C)
                  for w in unit_ball(rest) - {rest}
                  for r in cylinder((0, 1) + w, (0, 1)))
        ball = max(sum(dist(r, s) <= 2 for s in B) for r in ball2(e) - B)
        print("n=%d (targeted) cylinder/outsider max=%d (4n-3=%d) ball/outsider"
              " max=%d (4n-4=%d)" % (n, cyl, 4 * n - 3, ball, 4 * n - 4))
        need(cyl == 4 * n - 3 and ball == 4 * n - 4, "sharp values")

    for n in range(5, 10):
        F = prefix_family(n)
        dm = max(dist(a, b) for a, b in combinations(F, 2))
        need(len(F) == 6 * (n - 2) and dm == 2, "prefix family size, diameter")
        need(not in_some_cylinder(F, n) and not in_some_unit_ball(F), "lifted")
        print("n=%d prefix family: size %d diameter %d, in no cylinder, in no"
              " unit ball" % (n, len(F), dm))

    for n in range(4, fam_top + 1):
        best = 0
        other = 0
        count = 0
        nbest = nbest_cyl = 0
        largest_other = []
        for F in maximal_families(n):
            count += 1
            cyl = in_some_cylinder(F, n)
            if len(F) > best:
                best, nbest, nbest_cyl = len(F), 0, 0
            if len(F) == best:
                nbest += 1
                nbest_cyl += cyl
            if len(F) >= other and not cyl and not in_some_unit_ball(F):
                if len(F) > other:
                    largest_other = []
                other = len(F)
                largest_other.append(F)
        print("n=%d maximal families through the identity: %d; largest %d"
              " (n(n-1)=%d) attained %d times, %d of them cylinders; largest in"
              " no cylinder and no unit ball: %d (6(n-2)=%d), %d times, %d of them"
              " gap families"
              % (n, count, best, n * (n - 1), nbest, nbest_cyl, other,
                 6 * (n - 2), len(largest_other),
                 sum(is_gap_family(F, n) for F in largest_other)))
        need(best == n * (n - 1) and other == 6 * (n - 2), "largest families")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
