"""Independent exact checker for HZ markets with few three-valued buyers.

Written from the mathematics only (no code shared with the submitted
verifiers).  Uses exact rational arithmetic throughout.

What it checks
  C1  Bi-valued markets (k = 0): the smallest minimiser p_min(0) of the
      potential Phi(p) = sum_j p_j - sum_i g(min_{S_i} p) is an exact
      normalised HZ equilibrium (exact LP feasibility certificate).
  C2  Lemma 3.1 (3)-(5): monotonicity, additive 1-Lipschitz bound and
      multiplicative subhomogeneity of L -> p_min(L), on random floors.
  C3  k = 1: for random markets with one {0,a,1} buyer, a rational exact
      equilibrium of the form p_min(L(q1, qa)) is found by search over a
      rational candidate set and certified by exact LP.
  C4  Theorem 1 rounding step: for every C3 equilibrium, rounding its tier
      minima up to the multiplicative grid gives prices that carry an exact
      LP certificate of a normalised additive eps-equilibrium (Def. 2.2).
  C5  Full grid search (no knowledge of the equilibrium) on small k = 1
      markets returns a certified eps-equilibrium.
  C6  The k = 2, N = 5 example: cubic identity, sign bracket, no rational
      root, the rational equilibrium (2, 3/2, 3/2, 0, 0) is exact, and the
      grid-rounded prices around the irrational point certify eps-equilibria.
  C7  Rationality is about existence only: in the 4x4 witness every
      p3 in {2/3, 3/4, 5/6, 1} is an exact equilibrium (a continuum), so
      irrational equilibria also exist at k = 1 (and k = 0).

Usage: python3 -I -B check_independent_hz.py [--mutate K]   (K = 1..5)
Exit code 0 iff every check passes.
"""
import sys
import math
import itertools
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) >= 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])

Z = Fr(0)
ONE = Fr(1)


# ---------------------------------------------------------------- LP -----
def lp_feasible(A, b):
    """Exact phase-I simplex (Bland's rule). A x = b, x >= 0."""
    m = len(A)
    n = len(A[0])
    T = []
    for i in range(m):
        row = list(A[i])
        rhs = b[i]
        if rhs < 0:
            row = [-v for v in row]
            rhs = -rhs
        art = [Z] * m
        art[i] = ONE
        T.append(row + art + [rhs])
    basis = [n + i for i in range(m)]
    W = n + m
    cost = [Z] * W + [Z]
    for i in range(m):
        for c in range(W + 1):
            cost[c] -= T[i][c]
    for c in range(n, n + m):
        cost[c] += ONE
    while True:
        enter = -1
        for c in range(W):
            if cost[c] < 0:
                enter = c
                break
        if enter < 0:
            break
        best = None
        leave = -1
        for i in range(m):
            if T[i][enter] > 0:
                ratio = T[i][W] / T[i][enter]
                if best is None or ratio < best or (ratio == best and basis[i] < basis[leave]):
                    best = ratio
                    leave = i
        if leave < 0:
            return False
        piv = T[leave][enter]
        T[leave] = [v / piv for v in T[leave]]
        for i in range(m):
            if i != leave and T[i][enter] != 0:
                f = T[i][enter]
                Ti = T[i]
                Tl = T[leave]
                T[i] = [Ti[c] - f * Tl[c] for c in range(W + 1)]
        f = cost[enter]
        cost = [cost[c] - f * T[leave][c] for c in range(W + 1)]
        basis[leave] = enter
    return -cost[W] == 0


def value(u, p):
    """V_i(p): max utility of a unit bundle with cost <= 1 (vertex enumeration)."""
    N = len(p)
    best = None
    for j in range(N):
        if p[j] <= 1:
            if best is None or u[j] > best:
                best = u[j]
    for j in range(N):
        for k in range(N):
            if p[j] < 1 < p[k]:
                yk = (1 - p[j]) / (p[k] - p[j])
                v = (1 - yk) * u[j] + yk * u[k]
                if v > best:
                    best = v
    return best


def is_eq(U, p, eps):
    """Exact certificate: normalised p and a doubly stochastic x with
    p.x_i <= 1 + eps and u_i.x_i >= V_i(p) - eps for every buyer i."""
    N = len(p)
    if min(p) != 0 or any(v < 0 for v in p):
        return False
    nx = N * N
    nv = nx + 2 * N
    A = []
    b = []
    for i in range(N):
        r = [Z] * nv
        for j in range(N):
            r[i * N + j] = ONE
        A.append(r)
        b.append(ONE)
    for j in range(N):
        r = [Z] * nv
        for i in range(N):
            r[i * N + j] = ONE
        A.append(r)
        b.append(ONE)
    for i in range(N):
        r = [Z] * nv
        for j in range(N):
            r[i * N + j] = p[j]
        r[nx + i] = ONE
        A.append(r)
        b.append(1 + eps)
    for i in range(N):
        r = [Z] * nv
        for j in range(N):
            r[i * N + j] = U[i][j]
        r[nx + N + i] = -ONE
        A.append(r)
        b.append(value(U[i], p) - eps)
    return lp_feasible(A, b)


# ------------------------------------------------------- p_min(L) --------
def pmin(N, S, L):
    """Smallest minimiser of Phi over p >= L, by the level-set (coarea)
    characterisation with brute force over subsets of goods."""
    M = len(S)
    masks = [sum(1 << j for j in s) for s in S]
    B = set([Z, ONE])
    for v in L:
        B.add(Fr(v))
    for r in range(1, M + 1):
        for s in range(1, N + 1):
            if Fr(r, s) >= 1:
                B.add(Fr(r, s))
    B = sorted(B)
    top = B[-1] + 1
    B.append(top)
    p = [Z] * N
    full = (1 << N) - 1
    for t in range(len(B) - 1):
        lam = (B[t] + B[t + 1]) / 2
        c = ONE if lam <= 1 else 1 / lam
        if MUT == 2:
            c = ONE
        F = 0
        for j in range(N):
            if L[j] > lam:
                F |= 1 << j
        bestv = None
        inter = full
        for A in range(full + 1):
            if A & F != F:
                continue
            cnt = 0
            for mk in masks:
                if mk & A == mk:
                    cnt += 1
            v = bin(A).count("1") - c * cnt
            if bestv is None or v < bestv:
                bestv = v
                inter = A
            elif v == bestv:
                inter &= A
        for j in range(N):
            if (inter >> j) & 1 and B[t + 1] > p[j]:
                p[j] = B[t + 1]
    return p


def norm(p):
    m = min(p)
    return [v - m for v in p]


# ---------------------------------------------------------- markets ------
class LCG:
    def __init__(self, s):
        self.s = s

    def nxt(self, m):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % m


def bivalued_rows(rng, N, n_buyers, a):
    """Random bi-valued buyers; returns (utility rows, active preferred sets)."""
    vals = [Z, a, ONE]
    rows = []
    S = []
    for _ in range(n_buyers):
        lo = rng.nxt(2)
        hi = lo + 1 + rng.nxt(2 - lo)
        size = 1 + rng.nxt(2)
        s = sorted(set(rng.nxt(N) for _ in range(size)))
        rows.append([vals[hi] if j in s else vals[lo] for j in range(N)])
        if 0 < len(s) < N:
            S.append(s)
    return rows, S


def floor_k1(N, G1, Ga, q1, qa):
    L = [Z] * N
    for j in G1:
        L[j] = max(L[j], q1)
    for j in Ga:
        L[j] = max(L[j], qa)
    return L


def tiers(u, a):
    G1 = [j for j in range(len(u)) if u[j] == 1]
    Ga = [j for j in range(len(u)) if u[j] == a]
    return G1, Ga


def search_k1(N, U, S, a, cands):
    G1, Ga = tiers(U[0], a)
    seen = set()
    for q1 in cands:
        qas = [Z] + ([a * q1] if Ga else []) + (list(cands) if Ga else [])
        for qa in qas:
            L = floor_k1(N, G1, Ga, q1, qa)
            key = tuple(L)
            if key in seen:
                continue
            seen.add(key)
            p = pmin(N, S, L)
            if min(p) != 0:
                continue
            if G1 and min(p[j] for j in G1) != q1:
                continue
            if Ga and min(p[j] for j in Ga) != qa:
                continue
            if is_eq(U, p, Z):
                return p, q1, qa
    return None


def grid(delta, N):
    g = [Z]
    v = delta
    while True:
        g.append(v)
        if v >= N:
            break
        v = v * (1 + delta)
    return g


def round_up(g, q):
    if q == 0:
        return Z
    for v in g:
        if v >= q:
            return v
    return g[-1]


# ------------------------------------------------------------ main -------
def main():
    passed = 0
    total = 0
    log = []

    def rec(name, ok):
        nonlocal passed, total
        total += 1
        if ok:
            passed += 1
        log.append(("PASS " if ok else "FAIL ") + name)

    rng = LCG(116)
    apool = [Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(1, 4)]

    # C1: k = 0 markets
    ok = True
    for t in range(12):
        N = 3 + rng.nxt(3)
        a = apool[rng.nxt(4)]
        U, S = bivalued_rows(rng, N, N, a)
        p = pmin(N, S, [Z] * N)
        if not is_eq(U, p, Z):
            ok = False
    rec("C1 k=0: p_min(0) is an exact HZ equilibrium on 12 bi-valued markets", ok)

    # C2: Lemma 3.1 (3)-(5)
    ok = True
    for t in range(12):
        N = 3 + rng.nxt(3)
        U, S = bivalued_rows(rng, N, N - 1, Fr(1, 2))
        L = [Fr(rng.nxt(13), 4) for _ in range(N)]
        L2 = [v + Fr(rng.nxt(5), 4) for v in L]
        d = Fr(1, 3)
        al = Fr(3, 2)
        p = pmin(N, S, L)
        p2 = pmin(N, S, L2)
        pd = pmin(N, S, [v + d for v in L])
        pa = pmin(N, S, [al * v for v in L])
        dd = Z if MUT == 3 else d
        for j in range(N):
            if p[j] < L[j] or p[j] > p2[j] or pd[j] > p[j] + dd or pa[j] > al * p[j]:
                ok = False
    rec("C2 Lemma 3.1 monotone / additive / multiplicative bounds on 12 floors", ok)

    # C3 + C4: k = 1 rational equilibria by search, then grid rounding
    cands = sorted(set(Fr(r, s) for s in range(1, 7) for r in range(0, 3 * s + 1)))
    found = 0
    n_k1 = 40
    eq_list = []
    for t in range(n_k1):
        N = 3 + rng.nxt(3)
        a = apool[rng.nxt(4)]
        u1 = [ONE] + [[Z, a, ONE][rng.nxt(3)] for _ in range(N - 1)]
        if a not in u1:
            u1[1] = a
        rows, S = bivalued_rows(rng, N, N - 1, a)
        U = [u1] + rows
        r = search_k1(N, U, S, a, cands)
        if r is not None:
            found += 1
            eq_list.append((N, U, S, a, r))
    kinds = {}
    for (N, U, S, a, (p0, q1, qa)) in eq_list:
        kd = "q1<=1" if q1 <= 1 else ("q1>1,qa=0" if qa == 0 else ("q1>1,0<qa<1" if qa < 1 else "q1>1,qa>=1"))
        kinds[kd] = kinds.get(kd, 0) + 1
    log.append("INFO C3 case tally " + str(sorted(kinds.items())))
    rec("C3 k=1: rational exact equilibrium p_min(L(q)) found on %d/%d markets" % (found, n_k1),
        found == n_k1)

    ok = True
    for eps in [Fr(1, 2), Fr(1, 5)]:
        delta = eps / 2
        for (N, U, S, a, (p0, q1, qa)) in eq_list:
            g = grid(delta, N)
            G1, Ga = tiers(U[0], a)
            r1 = round_up(g, q1)
            ra = round_up(g, qa)
            if MUT == 4:
                r1 = max([v for v in g if v <= q1] + [Z])
                ra = max([v for v in g if v <= qa] + [Z])
            if not (q1 <= r1 <= (1 + delta) * q1 + delta and qa <= ra <= (1 + delta) * qa + delta) and MUT != 4:
                ok = False
            pb = norm(pmin(N, S, floor_k1(N, G1, Ga, r1, ra)))
            if MUT == 4:
                pb = norm(pmin(N, S, floor_k1(N, G1, Ga, r1 / 2, ra / 2)))
            if not is_eq(U, pb, eps):
                ok = False
    rec("C4 Thm 1 rounding: grid-rounded floors certify eps-equilibria (eps=1/2,1/5)", ok)

    # C5: full grid search, no knowledge of the equilibrium (eps = 1/2)
    ok = True
    for (N, U, S, a, _) in eq_list[:3]:
        eps = Fr(1, 2)
        g = grid(eps / 2, N)
        G1, Ga = tiers(U[0], a)
        hit = False
        for r1, ra in itertools.product(g, g if Ga else [Z]):
            pb = norm(pmin(N, S, floor_k1(N, G1, Ga, r1, ra)))
            if is_eq(U, pb, eps):
                hit = True
                break
        if not hit:
            ok = False
    rec("C5 full grid search finds a certified 1/2-equilibrium on 3 k=1 markets", ok)

    # C6: k = 2, N = 5 example
    a = Fr(1, 2)
    U5 = [[ONE, Z, Z, a, Z], [Z, ONE, ONE, a, Z],
          [ONE, Z, Z, Z, Z], [Z, ONE, ONE, Z, Z], [Z, ONE, ONE, Z, Z]]
    S5 = [[0], [1, 2], [1, 2]]
    c = [5, -9, 7, -2]
    if MUT == 1:
        c = [5, -9, 7, -3]

    def P(t):
        return c[0] * t ** 3 + c[1] * t ** 2 + c[2] * t + c[3]

    ident = all((2 * t - 1) * (2 - t) * (1 - t) - t * t * (2 - 3 * t) == P(t)
                for t in [Fr(1, 3), Fr(2, 5), Fr(3, 7), Fr(5, 9), Fr(7, 11)])
    rec("C6a cubic identity (2t-1)(2-t)(1-t) - t^2(2-3t) = 5t^3-9t^2+7t-2", ident)
    rec("C6b sign bracket P(575/1000) < 0 < P(576/1000)", P(Fr(575, 1000)) < 0 < P(Fr(576, 1000)))
    roots = [Fr(s * n, d) for n in [1, 2] for d in [1, 5] for s in [1, -1]]
    rec("C6c no rational root among the 8 candidates", all(P(r) != 0 for r in roots))
    prat = [Fr(2), Fr(3, 2), Fr(3, 2), Z, Z]
    if MUT == 5:
        prat = [Fr(2), Fr(3, 2), Fr(4, 3), Z, Z]
    rec("C6d (2, 3/2, 3/2, 0, 0) is an exact equilibrium of the k=2 market", is_eq(U5, prat, Z))
    lo, hi = Fr(575, 1000), Fr(576, 1000)
    for _ in range(40):
        mid = (lo + hi) / 2
        if P(mid) < 0:
            lo = mid
        else:
            hi = mid
    ok = True
    for eps in [Fr(1, 2), Fr(1, 5), Fr(1, 10)]:
        delta = eps / 2
        g = grid(delta, 5)
        # tier minima as functions of t; take the worst case over [lo, hi]
        qlo = [1 / hi, (2 * lo - 1) / (hi * hi), 2 / (2 - lo), (2 * lo - 1) / (hi * hi)]
        qhi = [1 / lo, (2 * hi - 1) / (lo * lo), 2 / (2 - hi), (2 * hi - 1) / (lo * lo)]
        r = [round_up(g, v) for v in qhi]
        for i in range(4):
            if not (qhi[i] <= r[i] <= (1 + delta) * qlo[i] + delta):
                ok = False
        L = [r[0], r[2], r[2], max(r[1], r[3]), Z]
        pb = norm(pmin(5, S5, L))
        if not is_eq(U5, pb, eps):
            ok = False
    rec("C6e k=2 irrational point: grid-rounded floors certify eps-equilibria (1/2,1/5,1/10)", ok)

    # C7: continuum of equilibria in the 4x4 witness (a = 1/3)
    a = Fr(1, 3)
    U4 = [[Z, Z, ONE, a], [Z, Z, ONE, Z], [Z, Z, Z, ONE], [Z, ONE, Z, Z]]
    ok = all(is_eq(U4, [Z, Z, Fr(2), s], Z) for s in [Fr(2, 3), Fr(3, 4), Fr(5, 6), ONE])
    ok = ok and not is_eq(U4, [Z, Z, Fr(2), Fr(1, 2)], Z)
    rec("C7 4x4 witness: p3 in {2/3,3/4,5/6,1} all exact, p3=1/2 not (continuum)", ok)

    for line in log:
        print(line)
    print("CHECKS_PASSED=%d/%d" % (passed, total))
    if passed != total:
        print("STATUS=FAIL")
        sys.exit(1)
    print("STATUS=PASS")
    sys.exit(0)


main()
