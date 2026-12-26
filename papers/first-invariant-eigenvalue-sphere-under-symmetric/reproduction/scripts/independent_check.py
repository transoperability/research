"""First invariant harmonic degree for real irreducible representations of
S_d, A_d, B_d, D_d, by exact character theory (standard library only).

For a real irreducible V of dimension n >= 3, let kappa(V) be the least k > 0
such that V carries a nonzero invariant harmonic polynomial of degree k, i.e.
    dim Sym^k(V)^G - dim Sym^(k-2)(V)^G > 0.
Then lambda_1 = kappa (kappa + n - 2).

Usage: python3 check_invariant_degrees.py [max_d_SA] [max_d_BD]
Defaults 9 and 6.  Exit code 0 only if every check passes.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd

FAIL = []


def need(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


def partitions(n, m=None):
    m = n if m is None else min(m, n)
    if n == 0:
        yield ()
        return
    for a in range(m, 0, -1):
        for r in partitions(n - a, a):
            yield (a,) + r


def conj(l):
    return tuple(sum(1 for r in l if r > j) for j in range(l[0])) if l else ()


@lru_cache(None)
def strips(l, m):
    """(sign, shape) for each removal of a border strip of size m."""
    k = len(l)
    b = [l[i] + k - 1 - i for i in range(k)]
    s, out = set(b), []
    for x in b:
        y = x - m
        if y >= 0 and y not in s:
            leg = sum(1 for z in b if y < z < x)
            nb = sorted((s - {x}) | {y}, reverse=True)
            sh = tuple(v for v in (nb[i] - (k - 1 - i) for i in range(k)) if v)
            out.append((-1 if leg % 2 else 1, sh))
    return out


@lru_cache(None)
def chi(l, c):
    """Murnaghan-Nakayama."""
    if not c:
        return 1
    return sum(s * chi(t, c[1:]) for s, t in strips(l, c[0]))


@lru_cache(None)
def chi2(l, m, c):
    """Hyperoctahedral character; c = tuple of (length, sign)."""
    if not c:
        return 1
    (r, e), rest = c[0], c[1:]
    return (sum(s * chi2(t, m, rest) for s, t in strips(l, r))
            + e * sum(s * chi2(l, t, rest) for s, t in strips(m, r)))


def zee(c):
    z = 1
    for x in set(c):
        k = c.count(x)
        z *= x ** k * factorial(k)
    return z


def power(c, j):
    out = []
    for m in c:
        g = gcd(m, j)
        out += [m // g] * g
    return tuple(sorted(out, reverse=True))


def spower(c, j):
    out = []
    for m, e in c:
        g = gcd(m, j)
        out += [(m // g, e if (j // g) % 2 else 1)] * g
    return tuple(sorted(out, reverse=True))


def mulsign(m, j):
    """Sign of the permutation i -> i*j of Z/m (gcd(m, j) = 1)."""
    seen, s = set(), 1
    for a in range(m):
        if a in seen:
            continue
        x, L = a, 0
        while x not in seen:
            seen.add(x)
            x = x * j % m
            L += 1
        if L % 2 == 0:
            s = -s
    return s


# numbers a + b sqrt(D) as pairs
def mul(x, y, D):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def sym_dims(classes, D, K):
    """classes: list of (weight, [chi(g^1), ..., chi(g^K)]); weights sum to 1."""
    tot = [[F(0), F(0)] for _ in range(K + 1)]
    for w, p in classes:
        h = [(F(1), F(0))]
        for k in range(1, K + 1):
            a = b = F(0)
            for i in range(1, k + 1):
                u = mul(p[i - 1], h[k - i], D)
                a += u[0]
                b += u[1]
            h.append((a / k, b / k))
        for k in range(K + 1):
            tot[k][0] += w * h[k][0]
            tot[k][1] += w * h[k][1]
    need(all(t[1] == 0 and t[0].denominator == 1 for t in tot), "non-integral series")
    return [int(t[0]) for t in tot]


def kappa(classes, D, name):
    need(sum(w for w, _ in classes) == 1, name + " weights")
    K = 4
    while True:
        s = sym_dims([(w, [f(j) for j in range(1, K + 1)]) for w, f in classes], D, K)
        need(s[0] == 1 and s[1] == 0 and s[2] == 1, name + " is not real irreducible")
        for k in range(3, K + 1):
            if s[k] > s[k - 2]:
                return k, s
        K += 1


def rat(x):
    return (F(x), F(0))


def S_reps(d):
    cl = [(F(1, zee(c)), c) for c in partitions(d)]
    for l in partitions(d):
        n = chi(l, (1,) * d)
        if n >= 3:
            yield (str(l), n, 1,
                   [(w, lambda j, c=c, l=l: rat(chi(l, power(c, j)))) for w, c in cl])


def A_reps(d):
    cl = [(F(2, zee(c)), c) for c in partitions(d) if (d - len(c)) % 2 == 0]
    for l in partitions(d):
        m = conj(l)
        n = chi(l, (1,) * d)
        if l < m:
            continue
        hooks = tuple(2 * (l[i] - i) - 1 for i in range(len(l)) if l[i] > i)
        disc = 1
        for h in hooks:
            disc *= h
        if ((d - len(hooks)) // 2) % 2:
            disc = -disc
        if l != m or disc < 0:          # restriction is real irreducible
            if n >= 3 and l != (d,):
                cs = [(w, lambda j, c=c, l=l: rat(chi(l, power(c, j)))) for w, c in cl]
                yield (str(l), n, 1, cs)
            continue
        if n // 2 < 3:
            continue
        # two real halves V+, V- of dimension n/2
        cs = []
        for w, c in cl:
            if c != hooks:
                cs.append((w, lambda j, c=c, l=l: (F(chi(l, power(c, j)), 2), F(0))))
                need(all(power(c, j) != hooks for j in range(1, 13)), "power map")
                continue
            for e in (1, -1):
                def val(j, e=e, c=c, l=l):
                    q = power(c, j)
                    if q != c:
                        return (F(chi(l, q), 2), F(0))
                    s = e
                    for r in c:
                        s *= mulsign(r, j)
                    return (F(chi(l, c), 2), F(s, 2))
                cs.append((w / 2, val))
        yield (str(l) + " half", n // 2, disc, cs)


def signed_types(d):
    for a in range(d + 1):
        for p in partitions(a):
            for q in partitions(d - a):
                c = tuple(sorted([(x, 1) for x in p] + [(x, -1) for x in q], reverse=True))
                yield c, len(q), zee(p) * zee(q) * 2 ** (len(p) + len(q))


def B_reps(d):
    cl = [(F(1, z), c) for c, _, z in signed_types(d)]
    one = tuple((1, 1) for _ in range(d))
    for a in range(d + 1):
        for l in partitions(a):
            for m in partitions(d - a):
                n = chi2(l, m, one)
                if n >= 3:
                    yield ("%s;%s" % (l, m), n, 1,
                           [(w, lambda j, c=c, l=l, m=m: rat(chi2(l, m, spower(c, j))))
                            for w, c in cl])


def D_reps(d):
    cl = [(F(2, z), c) for c, neg, z in signed_types(d) if neg % 2 == 0]
    one = tuple((1, 1) for _ in range(d))

    def even(c):
        return all(x % 2 == 0 and e == 1 for x, e in c)

    for a in range(d + 1):
        for l in partitions(a):
            for m in partitions(d - a):
                if (a, l) < (d - a, m):
                    continue
                n = chi2(l, m, one)
                if l != m:
                    if n >= 3:
                        yield ("{%s;%s}" % (l, m), n, 1,
                               [(w, lambda j, c=c, l=l, m=m: rat(chi2(l, m, spower(c, j))))
                                for w, c in cl])
                    continue
                if n // 2 < 3:
                    continue
                cs = []
                for w, c in cl:
                    for e in ((1, -1) if even(c) else (0,)):
                        def val(j, c=c, e=e, l=l):
                            q = spower(c, j)
                            v = F(chi2(l, l, q), 2)
                            if e and even(q):
                                half = tuple(x // 2 for x, _ in q)
                                v += e * F(2 ** len(q) * chi(l, half), 2)
                            return (v, F(0))
                        cs.append((w / 2 if e else w, val))
                yield ("{%s;%s} half" % (l, l), n // 2, 1, cs)


def quartic_inequalities(top):
    """The two averaging inequalities that prove non-radiality."""
    cnt = 0
    for d in range(3, 10):
        N = comb(d, 2)
        for l in partitions(d):
            f = chi(l, (1,) * d)
            if f < 3:
                continue
            R = sum(comb(x, 2) for x in l)
            C = sum(comb(x, 2) for x in conj(l))
            t = chi(l, (2,) + (1,) * (d - 2))
            need(t * N == (R - C) * f, "transposition character")
            need(max(R, C) * f * (f + 2) > N * (2 * f + t * t), "Q1 %s" % (l,))
            cnt += 1
    print("transposition quartic, 3<=d<=9: shapes =", cnt)
    cnt = 0
    for d in range(10, top + 1):
        N2 = 3 * comb(d, 4)
        for l in partitions(d):
            if l != conj(l):
                continue
            full = chi(l, (1,) * d)
            T = chi(l, (2, 2) + (1,) * (d - 4))
            p2 = sum((j - i) ** 2 for i, r in enumerate(l) for j in range(r))
            need(2 * N2 * T == (d * (d - 1) - 3 * p2) * full, "class (2,2) formula")
            need(full >= 2 ** (d // 2), "dimension bound")
            e1 = [comb(x, 2) for x in l]
            M = sum(3 * comb(x, 4) for x in l) + (sum(e1) ** 2 - sum(x * x for x in e1)) // 2
            f, t = F(full, 2), F(T, 2)
            need(M * f * (f + 2) > N2 * (2 * f + t * t), "Q2 %s" % (l,))
            cnt += 1
    print("double transposition quartic, 10<=d<=%d: self-conjugate shapes = %d" % (top, cnt))


def main():
    sa = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    bd = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    for G, reps, top in (("S", S_reps, sa), ("A", A_reps, sa), ("B", B_reps, bd), ("D", D_reps, bd)):
        for d in range(2, top + 1):
            hist, four, big = {}, [], []
            for name, n, disc, cs in reps(d):
                k, s = kappa(cs, disc, "%s_%d %s" % (G, d, name))
                hist[k] = hist.get(k, 0) + 1
                if k == 4:
                    four.append("%s n=%d" % (name, n))
                if k > 4:
                    big.append((name, n, k, k * (k + n - 2)))
                if G == "S" and d >= 4 and name == str((2,) + (1,) * (d - 2)):
                    need(k == 4, "S_d sharpness")
                if G == "A" and d >= 6 and name == str((d - 2, 1, 1)):
                    need((k == 4) == (d != 7), "A_d exterior square")
                if G == "B" and d >= 3 and name == "%s;%s" % ((d - 1,), (1,)):
                    need(k == 4, "B_d reflection representation")
                if G == "D" and d >= 3 and name == "{%s;%s}" % ((d - 1,), (1,)):
                    need(k == (4 if d >= 4 else 3), "D_d reflection representation")
            print("%s_%d: kappa histogram %s; kappa=4 count %d%s" % (
                G, d, dict(sorted(hist.items())), len(four),
                (": " + ", ".join(four)) if len(four) <= 6 and four else ""))
            want = [("(3, 1, 1) half", 3, 6, 42)] if (G, d) == ("A", 5) else []
            need(big == want, "%s_%d exceptions %s" % (G, d, big))
            if big:
                print("   above 4(n+2):", big)
    quartic_inequalities(17)
    print("ALL CHECKS PASS" if not FAIL else "FAILED: %d" % len(FAIL))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
