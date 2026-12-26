"""Independent check: b = 4, k = 4q + 3 pseudoshattering cliques.

Rebuilt from the definitions of Alon and Sivashankar, "Pseudoshattering
Pairs", arXiv:2606.25055 (Section 4, Appendix A).  No modular map is used:
packings of balanced boundary 4-sets are enumerated directly on the k
cycle-edges, and every cyclic-pair test is a union-find cycle test on the
bipartite support graph.

Checks
  A  small blocks:   a support-2 or support-3 word with a block of size <= q
                     has no good interval order (Theorem 1(3) of the note).
  B  support three:  for every z in C_3 with all blocks >= q+1 and the
                     block rotation phi, an order and its image are never both
                     good (Theorem 2, b = 4).
  C  support two:    subcases 2(i), 2(ii) (pairs) and 2(iii) (no three
                     consecutive good orders; pairs alone do fail there).
  ranges:            A q=2..12, B q=2..20, C q=2..16.
  D  numbers:        c3(q) + c2(q) < 1 exactly for q = 6..60, fails at q = 5,
                     and c3, c2 decrease under q -> q + 3 for all q >= 6
                     (polynomial certificate, all coefficients >= 0).
Usage: python3 -I -B check_independent_pseudoshattering.py [--mutate N]
"""
import sys
from fractions import Fraction
from math import factorial, comb

B = 4
MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: [--mutate N]")
    sys.exit(2)

FAIL = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


# ---------- partitions and the cycle test ----------
def blocks_from_boundary(seq, bnd):
    """Level sets (bitmasks) of the seq-interval word with boundary edges bnd.
    Edge j joins seq[j] and seq[(j+1) % k]."""
    k = len(seq)
    s = sorted(bnd)
    out = []
    for idx in range(len(s)):
        a = s[idx]
        c = s[(idx + 1) % len(s)]
        if len(s) == 1:
            c = a + k
        elif c <= a:
            c += k
        m = 0
        for p in range(a + 1, c + 1):
            m |= 1 << seq[p % k]
        out.append(m)
    return tuple(sorted(out))


def has_cycle(P, Q):
    if MUT == 5:
        return True
    n = len(P) + len(Q)
    par = list(range(n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for i in range(len(P)):
        for j in range(len(Q)):
            if P[i] & Q[j]:
                a = find(i)
                c = find(len(P) + j)
                if a == c:
                    return True
                par[a] = c
    return False


def compatible(P, Q):
    return P == Q or has_cycle(P, Q)


# ---------- balanced boundary sets and packings ----------
def balanced_sets(q, k):
    sizes = [q] + [q + 1] * (B - 1)
    out = set()
    for i in range(k):
        for rot in range(B):
            sz = sizes[rot:] + sizes[:rot]
            pos = i
            s = []
            for a in sz:
                s.append(pos % k)
                pos += a
            out.add(frozenset(s))
    return [tuple(sorted(x)) for x in out]


def exact_covers(targets, cand):
    """All exact covers of the edge set targets by sets from cand
    (Algorithm X, most constrained edge first)."""
    res = []

    def rec(left, cs, chosen):
        if not left:
            res.append(tuple(chosen))
            return
        best = None
        bestn = None
        for e in left:
            n = 0
            for t in cs:
                if e in t:
                    n += 1
            if bestn is None or n < bestn:
                best = e
                bestn = n
                if n == 0:
                    return
        for t in cs:
            if best in t:
                nl = left - set(t)
                ncs = [u for u in cs if not (set(u) & set(t))]
                rec(nl, ncs, chosen + [t])
    rec(frozenset(targets), cand, [])
    return res


def packings(q, k, forbid, bal):
    """All sets of q pairwise disjoint balanced boundary sets avoiding forbid.
    They use q*b = k - (b-1) edges, so exactly b-1 edges stay uncovered;
    forbid must be among them, the rest are chosen freely."""
    free = (B - 1) - len(forbid)
    others = [e for e in range(k) if e not in forbid]
    res = []
    extra_sets = []

    def choose(start, cur):
        if len(cur) == free:
            extra_sets.append(list(cur))
            return
        for i in range(start, len(others)):
            choose(i + 1, cur + [others[i]])
    choose(0, [])
    for ex in extra_sets:
        unc = set(forbid) | set(ex)
        cand = [t for t in bal if not (set(t) & unc)]
        targets = [e for e in range(k) if e not in unc]
        for cov in exact_covers(targets, cand):
            res.append(cov)
    return res


def good_configs(seq, zbnd, q, bal):
    """Families of q balanced interval words forced in a good order (D=U=0),
    each pairwise cyclic and cyclic with z."""
    k = len(seq)
    zP = blocks_from_boundary(seq, zbnd)
    out = []
    for pk in packings(q, k, set(zbnd), bal):
        parts = [blocks_from_boundary(seq, t) for t in pk]
        ok = all(has_cycle(zP, P) for P in parts)
        if ok:
            for i in range(len(parts)):
                for j in range(i + 1, len(parts)):
                    if not has_cycle(parts[i], parts[j]):
                        ok = False
                        break
                if not ok:
                    break
        if ok:
            out.append(tuple(parts))
    return out


def fam_ok(F, G):
    return all(compatible(P, Q) for P in F for Q in G)


def rotate(seq, cuts):
    """Rotate each block [cuts[i], cuts[i+1]) left by one."""
    if MUT == 1:
        return list(seq)
    out = []
    for i in range(len(cuts) - 1):
        blk = seq[cuts[i]:cuts[i + 1]]
        out += blk[1:] + blk[:1]
    return out


def zbnd_of(sizes):
    k = sum(sizes)
    b = []
    pos = 0
    for a in sizes:
        pos += a
        b.append((pos - 1) % k)
    return b


def cuts_of(sizes):
    c = [0]
    for a in sizes:
        c.append(c[-1] + a)
    return c


# ---------- A: small blocks ----------
def check_small(q):
    k = B * q + B - 1
    bal = balanced_sets(q, k)
    seq = list(range(k))
    ok = True
    n = 0
    for a1 in range(1, q + 1):
        for sizes in ([a1, k - a1],):
            if good_configs(seq, zbnd_of(sizes), q, bal):
                ok = False
            n += 1
    for a in range(1, k):
        for c in range(1, k - a):
            d = k - a - c
            if d < 1 or min(a, c, d) > q:
                continue
            if good_configs(seq, zbnd_of([a, c, d]), q, bal):
                ok = False
            n += 1
    return ok, n


# ---------- B: support three, all blocks >= q+1 ----------
def check_c3(q):
    k = B * q + B - 1
    bal = balanced_sets(q, k)
    seq = list(range(k))
    ok = True
    n = 0
    for e0 in range(q + 1):
        for e1 in range(q + 1 - e0):
            e2 = q - e0 - e1
            sizes = [q + 1 + e0, q + 1 + e1, q + 1 + e2]
            zb = zbnd_of(sizes)
            G0 = good_configs(seq, zb, q, bal)
            if len(G0) != 1:
                ok = False
            s1 = rotate(seq, cuts_of(sizes))
            G1 = good_configs(s1, zb, q, bal)
            for F in G0:
                for G in G1:
                    if fam_ok(F, G):
                        ok = False
            n += 1
    return ok, n


# ---------- C: support two ----------
def check_c2(q):
    k = B * q + B - 1
    bal = balanced_sets(q, k)
    seq = list(range(k))
    ok = True
    pair_fail_iii = False
    for a1 in range(q + 1, 2 * q + 2):
        a2 = k - a1
        sizes = [a1, a2]
        zb = zbnd_of(sizes)
        if a1 == 2 * q + 1:
            rc = cuts_of([a1, q + 1, q + 1])
        else:
            rc = cuts_of(sizes)
        s1 = rotate(seq, rc)
        G0 = good_configs(seq, zb, q, bal)
        G1 = good_configs(s1, zb, q, bal)
        if not G0:
            ok = False
        pairs = [(i, j) for i in range(len(G0)) for j in range(len(G1))
                 if fam_ok(G0[i], G1[j])]
        if a1 > q + 1:
            if pairs:
                ok = False
        else:
            if pairs:
                pair_fail_iii = True
            s2 = rotate(s1, rc)
            G2 = good_configs(s2, zb, q, bal)
            for (i, j) in pairs:
                for G in G2:
                    if fam_ok(G1[j], G):
                        ok = False
    if MUT == 2:
        ok = ok and not pair_fail_iii
    return ok, pair_fail_iii


# ---------- D: numbers ----------
def c3c2(q, frac3, frac2):
    k = 4 * q + 3
    w = 6 * factorial(q) * factorial(q + 1) ** 3
    Q3, r3 = divmod(k, 3)
    mu3 = 2 * factorial(Q3) ** (3 - r3) * factorial(Q3 + 1) ** r3
    Q2, r2 = divmod(k, 2)
    mu2 = factorial(Q2) ** (2 - r2) * factorial(Q2 + 1) ** r2
    c3 = Fraction(Q3 * (q + 2) * w, 1) / (frac3 * mu3)
    c2 = Fraction(Q2 * (q + 2) * w, 1) / (frac2 * mu2)
    return c3, c2


def pmul(a, c):
    out = [0] * (len(a) + len(c) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(c):
            out[i + j] += x * y
    return out


def pprod(fs):
    out = [1]
    for f in fs:
        out = pmul(out, f)
    return out


def psub(a, c):
    n = max(len(a), len(c))
    a = a + [0] * (n - len(a))
    c = c + [0] * (n - len(c))
    return [a[i] - c[i] for i in range(n)]


def pshift(a, s):
    """a(m) -> a(m + s)."""
    out = [0] * len(a)
    for i, x in enumerate(a):
        for j in range(i + 1):
            out[j] += x * comb(i, j) * s ** (i - j)
    return out


def lin(c0, c1):
    return [c0, c1]


def decrease_certificate():
    """c3(q+3) < c3(q) and c2(q+3) < c2(q) for all q >= 6, q = 3m + j."""
    ok = True
    for j in range(3):
        # q = 3m + j ; Q3 = 4m + t, parts from r3
        Qc = {0: 1, 1: 2, 2: 3}[j]
        r3 = {0: 0, 1: 1, 2: 2}[j]
        qf = lambda c: lin(j + c, 3)
        Qf = lambda c: lin(Qc + c, 4)
        num = [Qf(4), qf(5)]
        num += [qf(1), qf(2), qf(3)] + [qf(2), qf(3), qf(4)] * 3
        den = [Qf(0), qf(2)]
        parts = [0] * (3 - r3) + [1] * r3
        for p in parts:
            den += [Qf(p + 1), Qf(p + 2), Qf(p + 3), Qf(p + 4)]
        diff = psub(pprod(den), pprod(num))
        m0 = (6 - j + 2) // 3  # smallest m with 3m + j >= 6
        sh = pshift(diff, m0)
        if not (all(x >= 0 for x in sh) and sh[0] > 0):
            ok = False
    # c2: Q2 = 2q+1, r2 = 1, mu2 = (2q+1)!(2q+2)!, step q -> q+3
    qf = lambda c: lin(c, 1)
    num = [lin(7, 2), qf(5)] + [qf(1), qf(2), qf(3)] + [qf(2), qf(3), qf(4)] * 3
    den = [lin(1, 2), qf(2)]
    den += [lin(c, 2) for c in range(2, 8)] + [lin(c, 2) for c in range(3, 9)]
    diff = psub(pprod(den), pprod(num))
    sh = pshift(diff, 6)
    if not (all(x >= 0 for x in sh) and sh[0] > 0):
        ok = False
    return ok


def main():
    qs_b = list(range(2, 21))
    qs_c = list(range(2, 17))
    qs_a = list(range(2, 13))
    for q in qs_a:
        ok, n = check_small(q)
        check("A small blocks forbid good orders q=%d (%d words)" % (q, n), ok)
    for q in qs_b:
        ok, n = check_c3(q)
        check("B C3 unique packing and phi-pair q=%d (%d compositions)" % (q, n), ok)
    for q in qs_c:
        ok, pf = check_c2(q)
        check("C C2 subcases q=%d (pair fails at a1=q+1: %s)" % (q, pf), ok)
    f3 = Fraction(1, 2)
    f2 = Fraction(1, 3)
    if MUT == 4:
        f3 = Fraction(1, 4)
    c3, c2 = c3c2(6, f3, f2)
    check("D q=6 values c3=%s c2=%s" % (c3, c2),
          c3 == Fraction(5, 6) and c2 == Fraction(1, 3146))
    check("D q=7 c3=%s" % c3c2(7, f3, f2)[0], c3c2(7, f3, f2)[0] == Fraction(56, 165))
    check("D q=8 c3=%s" % c3c2(8, f3, f2)[0], c3c2(8, f3, f2)[0] == Fraction(84, 605))
    q_lo = 5 if MUT == 3 else 6
    allq = all(sum(c3c2(q, f3, f2)) < 1 for q in range(q_lo, 61))
    check("D c3+c2 < 1 for q=6..60", allq)
    s5 = sum(c3c2(5, f3, f2))
    check("D q=5 fails (c3+c2=%s >= 1)" % s5, s5 >= 1)
    check("D decrease under q->q+3 for all q>=6 (poly certificate)",
          decrease_certificate())
    print("RESULT", "FAIL" if FAIL else "PASS", "failed=%d" % len(FAIL))
    sys.exit(1 if FAIL else 0)


main()
