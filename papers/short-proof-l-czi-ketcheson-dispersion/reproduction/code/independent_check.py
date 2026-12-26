#!/usr/bin/env python3
"""Independent exact check (standard library only, rational arithmetic).

Model: periodic string -Y'' = L w Y on [0,1), w a probability measure made of
constant-density layers and point masses.  Two unrelated routes give r1, r2:
  route 1: trace of the transfer matrix = 2 cos z, inverted as L = s R(s), s = z^2;
  route 2: -v'' = w - 1, mean-zero v, A = int v'^2, B = int v^2, C = int v^2 dw,
           r1 = -A, r2 = 2A^2 - 3B - C.
Then it tests A^2 <= 5B, A^2 <= C, r2 <= (2/5) r1^2, equality for equal combs,
the bounded-density multiplier H(d,M) of Ma and Zhang, and prints g3, g4 data.
Usage: python3 -I independent_check.py [number_of_random_media]
"""
import random
import sys
from fractions import Fraction as F
from math import factorial

DEG = 5
Z, I = F(0), F(1)


def pmul(a, b, n=DEG):
    r = [Z] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(n + 1 - i):
                r[i + j] += x * b[j]
    return r


def mmul(P, Q):
    return [[[x + y for x, y in zip(pmul(P[i][0], Q[0][j]), pmul(P[i][1], Q[1][j]))]
             for j in range(2)] for i in range(2)]


def const(c):
    return [F(c)] + [Z] * DEG


def step(piece):
    """('L', length, density) or ('M', mass); state (Y, Y')."""
    if piece[0] == 'M':
        low = const(0)
        low[1] = -piece[1]
        return [[const(1), const(0)], [low, const(1)]]
    _, h, w = piece
    c = [(-1) ** k * h ** (2 * k) * w ** k / factorial(2 * k) for k in range(DEG + 1)]
    s = [(-1) ** k * h ** (2 * k + 1) * w ** k / factorial(2 * k + 1) for k in range(DEG + 1)]
    d = [Z] + [-w * s[k] for k in range(DEG)]
    return [[c, s], [d, c]]


def hill(pieces):
    """r1..r4 from trace = 2 cos z, solved order by order."""
    T = [[const(1), const(0)], [const(0), const(1)]]
    for p in pieces:
        T = mmul(step(p), T)
    tr = [a + b for a, b in zip(T[0][0], T[1][1])]
    if tr[0] != 2 or tr[1] != -1:
        raise ValueError("normalisation")
    lam = [Z, I] + [Z] * (DEG - 1)          # Lambda as a series in s
    for n in range(2, DEG + 1):
        tot, pw = Z, const(1)
        for k in range(1, DEG + 1):
            pw = pmul(pw, lam)
            tot += tr[k] * pw[n]
        target = F(2 * (-1) ** n, factorial(2 * n))
        lam[n] = tot - target               # coefficient of lam[n] in tot is -1
    return lam[2:]


def gcoef(r):
    """G = R^(-1/2): solve G^2 R = 1."""
    R = [I] + list(r)
    n = len(r)
    g = [I] + [Z] * n
    for k in range(1, n + 1):
        val = pmul(pmul(g, g, n), R, n)[k]
        g[k] = -val / 2
    return g[1:]


def pint(p, h):
    return sum(c * h ** (i + 1) / (i + 1) for i, c in enumerate(p))


def psq(p):
    r = [Z] * (2 * len(p) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(p):
            r[i + j] += x * y
    return r


def potential(pieces):
    def sweep(p0, v0):
        p, v, segs, atoms = p0, v0, [], []
        for q in pieces:
            if q[0] == 'M':
                atoms.append((q[1], v))
                p -= q[1]
            else:
                _, h, w = q
                segs.append((h, w, [v, p, (1 - w) / 2]))
                v, p = v + p * h + (1 - w) / 2 * h * h, p + (1 - w) * h
        return p, v, segs, atoms
    p, v, _, _ = sweep(Z, Z)
    if p != 0:
        raise ValueError("mass")
    slope = -v                              # makes v periodic
    _, v, segs, _ = sweep(slope, Z)
    if v != 0:
        raise ValueError("period")
    mean = sum(pint(c, h) for h, w, c in segs)
    _, _, segs, atoms = sweep(slope, -mean)
    A = sum(pint(psq([c[1], 2 * c[2]]), h) for h, w, c in segs)
    sq = [(w, pint(psq(c), h)) for h, w, c in segs]
    B = sum(x for _, x in sq)
    C = sum(w * x for w, x in sq) + sum(m * u * u for m, u in atoms)
    return A, B, C


def normalise(raw):
    """scale lengths to total 1 and masses to total 1."""
    ell = sum(p[1] for p in raw if p[0] == 'L')
    mass = sum(p[1] * p[2] / ell if p[0] == 'L' else p[1] for p in raw)
    return [('L', p[1] / ell, p[2] / mass) if p[0] == 'L' else ('M', p[1] / mass) for p in raw]


def comb(m, d=Z):
    """density d plus m equal point masses of total 1 - d."""
    return [('L', F(1, m), F(d)), ('M', (1 - F(d)) / m)] * m


def H(d, M):
    al, be = (1 + d) / (2 * (1 - d)), (M + 1) / (2 * (M - 1))
    return F(8, 5) - F(4, 5) * (al * al + 4 * al * be + be * be)


def Hinf(d):
    return 2 - 1 / (1 - d) - (3 + d) / (5 * (1 - d) ** 2)


fails = []


def check(name, ok):
    if not ok:
        fails.append(name)
    return ok


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    # 1. equal combs: equality; Bloch data equal the mass-spring chain
    for m in range(1, 7):
        A, B, C = potential(comb(m))
        r = hill(comb(m))
        check("comb", A == F(1, 12 * m * m) and A * A == 5 * B == C and
              r[0] == -A and r[1] == F(2, 5) * A * A)
    print("equal combs m=1..6: A^2 = 5B = C and r2 = (2/5) r1^2")
    # 2. known values (Loczi-Ketcheson formula (79))
    for mu2, x in ((F(9), F(1)), (F(4), F(2)), (F(400), F(1, 3)), (F(10 ** 6), F(1))):
        # impedance ratio k with k^2 = density ratio; travel time ratio x
        k = {F(9): 3, F(4): 2, F(400): 20, F(10 ** 6): 1000}[mu2]
        mu = (F(k) + F(1, k)) / 2
        med = normalise([('L', I, I), ('L', x / k, mu2)])
        r = hill(med)
        val = F(2, 5) - (x ** 4 + 10 * x * x + 1 + 6 * mu * x * (1 + x * x)) / (5 * x * x * (mu * mu - 1))
        check("two-layer", r[1] == val * r[0] ** 2)
    print("two-layer formula (79): 4 exact agreements")
    # 3. random media, including zero density and point masses, large contrasts
    rng = random.Random(20261226)
    best = best_noatom = F(-10 ** 9)
    weak = 0
    lo3 = lo4 = None
    done = 0
    while done < n:
        k = rng.randint(2, 7)
        raw, atoms = [], rng.random() < 0.4
        for _ in range(k):
            scale = rng.choice((1, 10, 1000, 10 ** 5))
            raw.append(('L', F(rng.randint(1, 60)) / rng.choice((1, 40, 1000)),
                        F(rng.randint(0 if atoms else 1, 30)) * scale))
            if atoms and rng.random() < 0.7:
                raw.append(('M', F(rng.randint(1, 50)) * rng.choice((1, 1000))))
        if all(p[0] == 'M' or p[2] == 0 for p in raw) and not any(p[0] == 'M' for p in raw):
            continue
        med = normalise(raw)
        done += 1
        A, B, C = potential(med)
        r = hill(med)
        check("identity", r[0] == -A and r[1] == 2 * A * A - 3 * B - C)
        if A == 0:
            continue
        ratio = r[1] / (A * A)
        check("A^2<=5B", A * A <= 5 * B)
        check("A^2<=C", A * A <= C)
        check("r2", ratio <= F(2, 5))
        has_atom = any(p[0] == 'M' for p in med)
        best = max(best, ratio)
        dens = [p[2] for p in med if p[0] == 'L']
        d = min(dens)
        if d < 1:
            check("H(d,inf)", ratio <= Hinf(d))
        if not has_atom:
            check("strict", ratio < F(2, 5) and A * A < 5 * B)
            best_noatom = max(best_noatom, ratio)
            if d < 1 < max(dens):
                check("H(d,M)", ratio <= H(d, max(dens)))
            if A < F(1, 48):
                weak += 1
        g = gcoef(r)
        check("g2", g[1] >= F(7, 40) * A * A)
        q3, q4 = g[2] / A ** 3, g[3] / A ** 4
        lo3 = q3 if lo3 is None else min(lo3, q3)
        lo4 = q4 if lo4 is None else min(lo4, q4)
    print("random media:", n, " layered ones with r1 > -1/48:", weak)
    print("largest r2/r1^2: %.9f (all), %.9f (layers only)" % (best, best_noatom))
    print("smallest g3/|r1|^3 = %.6f, smallest g4/r1^4 = %.6f" % (lo3, lo4))
    # 4. density floor d: extremal value and the sharp zero of H(d,inf)
    for d in (F(0), F(1, 10), F(1, 5), F(1, 2), F(9, 10)):
        A, B, C = potential(comb(1, d))
        check("floor", (2 * A * A - 3 * B - C) / (A * A) == Hinf(d))
    print("d + (1-d) comb attains H(d,inf) for five values of d")
    print("sign: H(1/8,inf) = %.6f, H(9/64,inf) = %.6f" % (Hinf(F(1, 8)), Hinf(F(9, 64))))
    # 5. chain values of g3, g4
    g = gcoef(hill(comb(1)))
    print("chain: g1..g4 =", ", ".join(str(x) for x in g),
          " g3/|r1|^3 =", g[2] * 12 ** 3, " g4/r1^4 =", g[3] * 12 ** 4)
    # 6. two equal-travel-time layers with impedance ratio k: g3, g4
    for k in (F(11, 10), F(2), F(5), F(20), F(100), F(1000)):
        r = hill(normalise([('L', I, I), ('L', 1 / k, k * k)]))
        g = gcoef(r)
        a = -r[0]
        print("two layers ratio %s: g3/|r1|^3 = %.6f, g4/r1^4 = %.6f" % (k, g[2] / a ** 3, g[3] / a ** 4))
    # 7. negative control: a constant smaller than 5 must fail on the comb
    A, B, C = potential(comb(1))
    check("negative control", not A * A <= F(4999, 1000) * B)
    print("FAILURES:", sorted(set(fails)) if fails else "none")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
