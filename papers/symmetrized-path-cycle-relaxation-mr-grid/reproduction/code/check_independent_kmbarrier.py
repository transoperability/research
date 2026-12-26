#!/usr/bin/env python3
"""Independent checker for the K_m barrier of the symmetrized path/cycle system.

Source: J. Kurz, "An Unbounded Characteristic Gap for Maximally Recoverable
Grid Codes", arXiv:2612.39280v1, Section 4, equation (3) and Remark 4.2.

Method (deliberately different from a closed-form evaluator):
  A. On the complete directed graph on [m] (m <= 5: every simple directed path
     and cycle; m = 6: one representative of each), every edge subset S of
     every F is canonicalised under the full symmetric group S_m by brute force
     over all m! relabelings.  We check that S_m-orbits coincide with the
     structural types "linear forest with component lengths sigma" and
     "full directed k-cycle", and that all F of the same kind give the same
     equation.
  B. For 3 <= m <= M the linear system is built by enumerating every edge
     subset of the representative path P_k (1 <= k <= m-1) and cycle C_k
     (2 <= k <= m) as a bitmask (no counting formulas are used), with one
     unknown per S_m-orbit of size <= D, the empty set fixed to 1, and orbits
     of size > D fixed to 0.  It is solved by exact Fraction elimination for
     D = K_m - 1 and D = K_m, K_m = floor((m+3)/2).
  C. The claimed closed form is evaluated from its definition and substituted
     into every equation; integrality after multiplication by m! is tested.
  D. Uniqueness: with all shapes of j <= r-1 edges fixed to (-1)^j, the
     dimension of the remaining solution set is computed at shape level and
     at (j, c)-aggregate level.
  E. Next row m = 2r+1: D = r+1 must be inconsistent (Kurz, Theorem 2); the
     residuals of the zero extension of the m = 2r solution are computed.
  F. a_r = 1/C_r and m!-integrality for many more m via the recurrence.
Standard library only, no file writes.
"""
import itertools
import sys
import time
from fractions import Fraction
from math import comb, factorial

T0 = time.time()
FAILS = []


def check(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + info) if info else ""))
    if not cond:
        FAILS.append(name)


def K(m):
    return (m + 3) // 2


# ---------------------------------------------------------------- types ---
def structural_type(edges):
    """Type of a set of directed edges: ('F', lengths desc) for a directed
    linear forest, ('C', k) for one directed k-cycle, None otherwise."""
    edges = list(edges)
    if not edges:
        return ('F', ())
    out, inn = {}, {}
    for a, b in edges:
        if a in out or b in inn:
            return None
        out[a] = b
        inn[b] = a
    verts = set(out) | set(inn)
    starts = [v for v in verts if v not in inn]
    lengths, seen = [], set()
    for s in starts:
        L, v = 0, s
        while v in out:
            seen.add((v, out[v]))
            v = out[v]
            L += 1
        lengths.append(L)
    if len(seen) == len(edges):
        return ('F', tuple(sorted(lengths, reverse=True)))
    if not starts:  # all vertices have in = out = 1: union of cycles
        v0 = edges[0][0]
        L, v = 0, v0
        while True:
            v = out[v]
            L += 1
            if v == v0:
                break
        if L == len(edges):
            return ('C', L)
    return None


def tsize(t):
    return sum(t[1]) if t[0] == 'F' else t[1]


# ------------------------------------------------ A. brute S_m orbits -----
def all_paths(m, k):
    for seq in itertools.permutations(range(m), k + 1):
        yield frozenset((seq[i], seq[i + 1]) for i in range(k))


def all_cycles(m, k):
    seen = set()
    for seq in itertools.permutations(range(m), k):
        if seq[0] != min(seq):
            continue
        F = frozenset((seq[i], seq[(i + 1) % k]) for i in range(k))
        if F not in seen:
            seen.add(F)
            yield F


def canon(S, perms):
    return min(tuple(sorted((p[a], p[b]) for a, b in S)) for p in perms)


def part_A():
    for m in (3, 4, 5, 6):
        perms = list(itertools.permutations(range(m)))
        cmemo, orbit_of_type, type_of_orbit = {}, {}, {}
        ok = True
        eqs = {}
        fams = [('P', k, all_paths if m <= 5 else None) for k in range(1, m)]
        fams += [('C', k, all_cycles if m <= 5 else None) for k in range(2, m + 1)]
        nF = 0
        for kind, k, gen in fams:
            if gen is None:
                Fs = [frozenset((i, i + 1) for i in range(k))] if kind == 'P' else \
                     [frozenset((i, (i + 1) % k) for i in range(k))]
            else:
                Fs = gen(m, k)
            rows = set()
            for F in Fs:
                nF += 1
                Fl = sorted(F)
                row = {}
                for bits in range(1 << len(Fl)):
                    S = frozenset(Fl[i] for i in range(len(Fl)) if bits >> i & 1)
                    if S not in cmemo:
                        cmemo[S] = canon(S, perms)
                    c = cmemo[S]
                    t = structural_type(S)
                    if t is None:
                        ok = False
                    if orbit_of_type.setdefault(t, c) != c or type_of_orbit.setdefault(c, t) != t:
                        ok = False
                    row[c] = row.get(c, 0) + 1
                rows.add(tuple(sorted(row.items())))
            if len(rows) != 1:
                ok = False
            eqs[(kind, k)] = rows
        check("A m=%d orbit=structural type, one equation per kind" % m, ok,
              "%d F's, %d distinct subsets, %d orbits" % (nF, len(cmemo), len(type_of_orbit)))


# ---------------------------------------- B. system from bitmask subsets ---
def runs_path(mask, k):
    L, out = 0, []
    for i in range(k):
        if mask >> i & 1:
            L += 1
        elif L:
            out.append(L)
            L = 0
    if L:
        out.append(L)
    return out


def subset_type_path(mask, k):
    return ('F', tuple(sorted(runs_path(mask, k), reverse=True)))


def subset_type_cycle(mask, k):
    full = (1 << k) - 1
    if mask == full:
        return ('C', k)
    # rotate so that bit 0 is unused, then runs are linear
    z = next(i for i in range(k) if not mask >> i & 1)
    rot = 0
    for i in range(k):
        if mask >> ((z + i) % k) & 1:
            rot |= 1 << i
    return ('F', tuple(sorted(runs_path(rot, k), reverse=True)))


EQ_CACHE = {}


def equation(kind, k):
    key = (kind, k)
    if key not in EQ_CACHE:
        row = {}
        f = subset_type_path if kind == 'P' else subset_type_cycle
        for mask in range(1 << k):
            t = f(mask, k)
            row[t] = row.get(t, 0) + 1
        EQ_CACHE[key] = row
    return EQ_CACHE[key]


def system(m, D):
    eqs = [('P', k) for k in range(1, m)] + [('C', k) for k in range(2, m + 1)]
    unknowns = set()
    rows = []
    for e in eqs:
        row = equation(*e)
        rows.append((e, row))
        for t in row:
            if t != ('F', ()) and tsize(t) <= D:
                unknowns.add(t)
    return rows, sorted(unknowns, key=lambda t: (tsize(t), t[0], t[1]))


def solve(rows, unknowns, fixed):
    """Exact elimination. fixed: dict type -> value (always includes empty).
    Types of size > D are 0 (absent from unknowns and fixed).
    Returns (consistent, rank, free_count, one_solution or None)."""
    idx = {t: i for i, t in enumerate(u for u in unknowns if u not in fixed)}
    n = len(idx)
    A = []
    for e, row in rows:
        vec = [Fraction(0)] * (n + 1)
        rhs = Fraction(0)
        for t, cnt in row.items():
            if t in fixed:
                rhs -= cnt * fixed[t]
            elif t in idx:
                vec[idx[t]] += cnt
        vec[n] = rhs
        A.append(vec)
    rank, piv = 0, []
    for col in range(n):
        p = next((i for i in range(rank, len(A)) if A[i][col] != 0), None)
        if p is None:
            continue
        A[rank], A[p] = A[p], A[rank]
        pv = A[rank][col]
        A[rank] = [x / pv for x in A[rank]]
        for i in range(len(A)):
            if i != rank and A[i][col] != 0:
                f = A[i][col]
                A[i] = [a - f * b for a, b in zip(A[i], A[rank])]
        piv.append(col)
        rank += 1
    consistent = all(A[i][n] == 0 for i in range(rank, len(A)))
    sol = None
    if consistent:
        x = [Fraction(0)] * n
        for i, col in enumerate(piv):
            x[col] = A[i][n]
        inv = {i: t for t, i in idx.items()}
        sol = {inv[i]: x[i] for i in range(n)}
    return consistent, rank, n - rank, sol


# ------------------------------------------------- C. claimed closed form ---
def a_seq(r):
    a = [None, Fraction(1)]
    for c in range(1, r):
        a.append(comb(r - 1, c) - Fraction(c + 1, r + c + 1) * a[c])
    return a


def closed_form_value(t, m):
    """Value of the claimed solution on type t for m >= 3 (D = K_m = r+1)."""
    r = (m + 1) // 2
    a = a_seq(r)
    if t == ('F', ()):
        return Fraction(1)
    if t[0] == 'C':
        return Fraction((-1) ** t[1]) if t[1] <= r + 1 else Fraction(0)
    j, c = sum(t[1]), len(t[1])
    if j <= r - 1:
        return Fraction((-1) ** j)
    if j == r and 1 <= c <= m - r:
        return (-1) ** r * a[c] / comb(r - 1, c - 1)
    if j == r + 1 and 1 <= c <= m - r - 1:
        return (-1) ** (r + 1) * r * a[c] / ((r + c + 1) * comb(r, c - 1))
    return Fraction(0)


def residuals(m, value):
    out = {}
    for kind, k in [('P', k) for k in range(1, m)] + [('C', k) for k in range(2, m + 1)]:
        out[(kind, k)] = sum(cnt * value(t) for t, cnt in equation(kind, k).items())
    return out


def catalan(r):
    return comb(2 * r, r) // (r + 1)


# -------------------------------------------------------------- main ------
def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    print("Independent K_m-barrier checker, systems for 3 <= m <= %d" % M)
    part_A()
    print("-- B/C/D: exact systems")
    for m in range(3, M + 1):
        r = (m + 1) // 2
        Km = K(m)
        rows, unk = system(m, Km - 1)
        cons, rk, fr, _ = solve(rows, unk, {('F', ()): Fraction(1)})
        check("B m=%d D=K_m-1=%d inconsistent over Q" % (m, Km - 1), not cons,
              "%d unknowns, rank %d" % (len(unk), rk))
        rows, unk = system(m, Km)
        cons, rk, fr, _ = solve(rows, unk, {('F', ()): Fraction(1)})
        check("B m=%d D=K_m=%d consistent over Q" % (m, Km), cons,
              "%d unknowns, rank %d, solution dimension %d" % (len(unk), rk, fr))
        # C: closed form
        val = lambda t, m=m: closed_form_value(t, m) if tsize(t) <= Km else Fraction(0)
        res = residuals(m, val)
        bad = [e for e, v in res.items() if v != 0]
        integral = all((factorial(m) * val(t)).denominator == 1 for t in unk)
        den = 1
        for t in unk:
            d = val(t).denominator
            den = den * d // __gcd(den, d)
        check("C m=%d closed form solves all %d equations; m!*b integral" % (m, len(res)),
              not bad and integral, "lcm of denominators %d, m!/lcm=%d" % (den, factorial(m) // den))
        # D: uniqueness with j <= r-1 fixed to (-1)^j
        fixed = {('F', ()): Fraction(1)}
        for t in unk:
            if t[0] == 'F' and sum(t[1]) <= r - 1:
                fixed[t] = Fraction((-1) ** sum(t[1]))
        cons, rk, fr, sol = solve(rows, unk, fixed)
        classes = {}
        for t in unk:
            if t[0] == 'F' and sum(t[1]) in (r, r + 1):
                classes.setdefault((sum(t[1]), len(t[1])), []).append(t)
        expected_free = sum(len(v) - 1 for v in classes.values())
        # aggregate uniqueness: x_{j,c} = sum over shapes of a_sigma * b(sigma);
        # test by solving in aggregate variables: replace each class by one
        # representative variable (all shapes of a class have equal counts up
        # to the factor a_sigma, so setting the others to 0 is a section).
        agg_fixed = dict(fixed)
        for (j, c), ts in classes.items():
            rep = max(ts, key=lambda t: multiplicity(t))
            for t in ts:
                if t != rep:
                    agg_fixed[t] = Fraction(0)
        cons2, rk2, fr2, sol2 = solve(rows, unk, agg_fixed)
        agg_ok = cons2 and fr2 == 0
        if agg_ok:
            for (j, c), ts in classes.items():
                rep = max(ts, key=lambda t: multiplicity(t))
                x = multiplicity(rep) * sol2[rep]
                if x != comb(j - 1, c - 1) * closed_form_value(('F', rep[1]), m):
                    agg_ok = False
        check("D m=%d shape-level solution dimension = sum(#shapes-1) = %d; aggregate unique & equal to closed form"
              % (m, expected_free), cons and fr == expected_free and agg_ok,
              "shape-level free %d; classes with >1 shape: %s" % (
                  fr, sorted(k for k, v in classes.items() if len(v) > 1)))
    print("-- E: next row m = 2r+1")
    for r in range(2, (M - 1) // 2 + 1):
        m = 2 * r + 1
        rows, unk = system(m, r + 1)
        cons, rk, fr, _ = solve(rows, unk, {('F', ()): Fraction(1)})
        val = lambda t, r=r: closed_form_value(t, 2 * r) if tsize(t) <= r + 1 else Fraction(0)
        res = residuals(m, val)
        bad = {e: v for e, v in res.items() if v != 0}
        Cr = catalan(r)
        want = {('P', 2 * r): Fraction((-1) ** r, Cr), ('C', 2 * r + 1): Fraction(2 * (-1) ** r, Cr)}
        check("E r=%d m=%d: D=r+1 inconsistent; zero extension fails exactly at P_%d, C_%d"
              % (r, m, 2 * r, 2 * r + 1), (not cons) and bad == want,
              "residuals %s" % {"%s%d" % e: str(v) for e, v in bad.items()})
    print("-- P(k), C(k) closed polynomials by enumeration (zero extension)")
    ok = True
    for r in range(2, 7):
        val = lambda t, r=r: closed_form_value(t, 2 * r) if tsize(t) <= r + 1 else Fraction(0)
        Cr = catalan(r)
        for k in range(r, 17):
            Pk = sum(cnt * val(t) for t, cnt in equation('P', k).items())
            if Pk != Fraction((-1) ** r * comb(k - r, r), Cr):
                ok = False
        for k in range(r + 2, 17):
            Ck = sum(cnt * val(t) for t, cnt in equation('C', k).items())
            if Ck != Fraction((-1) ** r * (k - 1) * comb(k - r - 2, r - 1), r * Cr):
                ok = False
    check("P(k)=(-1)^r C(k-r,r)/C_r (r<=k<=16), C(k)=(-1)^r (k-1)/r C(k-r-2,r-1)/C_r (r+2<=k<=16), r=2..6", ok)
    print("-- Kurz Remark 4.2 values at m = 5, 6")
    kurz = {(1, 1): -1, (2, 1): 1, (2, 2): 1, (3, 1): -1, (3, 2): Fraction(-4, 5),
            (3, 3): Fraction(-1, 5), (4, 1): Fraction(3, 5), (4, 2): Fraction(4, 15)}
    ok = True
    for m in (5, 6):
        for (j, c), v in kurz.items():
            if j + c <= m and closed_form_value(('F', (j,) if c == 1 else tuple([j - c + 1] + [1] * (c - 1))), m) != v:
                ok = False
        kv = lambda t: (Fraction(1) if t == ('F', ()) else
                        Fraction((-1) ** t[1]) if t[0] == 'C' and t[1] <= 4 else
                        Fraction(kurz.get((sum(t[1]), len(t[1])), 0)) if t[0] == 'F' and sum(t[1]) <= 4 else Fraction(0))
        if any(v != 0 for v in residuals(m, kv).values()):
            ok = False
    check("Kurz's printed m=5,6 witness solves the system and equals the closed form at r=3", ok)
    print("-- F: recurrence-level checks for large parameters")
    ok = all(a_seq(r)[r] == Fraction(1, catalan(r)) for r in range(1, 301))
    check("a_r = 1/C_r for 1 <= r <= 300", ok)
    ok = True
    for m in range(3, 161):
        r = (m + 1) // 2
        a = a_seq(r)
        f = factorial(m)
        for c in range(1, m - r + 1):
            if (f * a[c] / comb(r - 1, c - 1)).denominator != 1:
                ok = False
        for c in range(1, m - r):
            if (f * r * a[c] / ((r + c + 1) * comb(r, c - 1))).denominator != 1:
                ok = False
    check("m!-integrality of all (r,c),(r+1,c) entries for 3 <= m <= 160", ok)
    ok = True
    for r in range(1, 61):
        a = a_seq(r)
        for c in range(1, r + 1):
            A = sum((-1) ** (i + 1) * comb(r + i + 1, i + 1) * comb(r - 1, i) for i in range(c))
            if a[c] != Fraction((-1) ** c * A, comb(r + c, c)):
                ok = False
    check("closed sum formula for a_c, 1 <= c <= r <= 60", ok)
    print("-- primes dividing denominators of the closed form (m = 2r)")
    for r in range(2, 9):
        m = 2 * r
        primes = set()
        for t in system(m, K(m))[1]:
            d = closed_form_value(t, m).denominator
            q = 2
            while d > 1:
                while d % q == 0:
                    primes.add(q)
                    d //= q
                q += 1
        print("INFO m=%d: primes dividing denominators %s" % (m, sorted(primes)))
    dt = time.time() - T0
    print("SUMMARY %s | failures %d | %.1f s" % ("ALL PASS" if not FAILS else "FAIL", len(FAILS), dt))
    return 0 if not FAILS else 1


def multiplicity(t):
    """a_sigma = number of orderings of the component lengths."""
    lengths = t[1]
    n = factorial(len(lengths))
    for L in set(lengths):
        n //= factorial(lengths.count(L))
    return n


def __gcd(a, b):
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    sys.exit(main())
