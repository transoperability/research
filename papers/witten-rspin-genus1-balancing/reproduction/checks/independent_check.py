#!/usr/bin/env python3
"""Independent checker for the genus-one claims about arXiv:2612.38730v1, Section 8.

Written from the paper's definitions (proof of Theorem 8.5, PDF eq. (8.12)-(8.17))
and the Pandharipande-Pixton-Zvonkine genus-zero primary formula, as quoted in
Section 10 of the paper. It shares no code with the bundled verifiers.

  <prod tau_{0,a_i}>_0 = (n-3)!/r^(n-3) * dim (tensor_i Sym^{r-2-a_i} C^2)^{SL2},
  when sum a_i = r(n-3) + r - 2.

Exact rational arithmetic throughout. Usage:
  python3 -I independent_check.py            # all checks
  python3 -I independent_check.py calib4     # also reproduce the paper's r=4 table (slow)
"""
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial
from collections import Counter

# ---------------- polynomials: dict exponent-tuple -> Fraction ----------------
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        w = r.get(k, 0) + c * v
        if w:
            r[k] = w
        else:
            r.pop(k, None)
    return r

def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            w = r.get(k, 0) + v1 * v2
            if w:
                r[k] = w
            else:
                r.pop(k)
    return r

def pscale(p, c):
    return {k: v * c for k, v in p.items()} if c else {}

def pdiff(p, i):
    r = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k); kk[i] -= 1
            r[tuple(kk)] = r.get(tuple(kk), 0) + v * k[i]
    return {k: v for k, v in r.items() if v}

# matrices: list of lists of polys
def mzero(n): return [[{} for _ in range(n)] for _ in range(n)]
def mmul(X, Y):
    n = len(X); Z = mzero(n)
    for i in range(n):
        for k in range(n):
            if not X[i][k]: continue
            for j in range(n):
                if Y[k][j]:
                    Z[i][j] = padd(Z[i][j], pmul(X[i][k], Y[k][j]))
    return Z
def madd(X, Y, c=1):
    return [[padd(X[i][j], Y[i][j], c) for j in range(len(X))] for i in range(len(X))]
def mscale(X, c): return [[pscale(e, c) for e in row] for row in X]
def mT(X): return [[X[j][i] for j in range(len(X))] for i in range(len(X))]
def mtrace(X):
    t = {}
    for i in range(len(X)): t = padd(t, X[i][i])
    return t
def mdiff(X, v): return [[pdiff(e, v) for e in row] for row in X]
def meye(n, nv):
    one = {tuple([0]*nv): F(1)}
    return [[dict(one) if i == j else {} for j in range(n)] for i in range(n)]

# ---------------- PPZ primary numbers ----------------
def sl2_inv(bs):
    ch = {0: 1}
    for b in bs:
        new = {}
        for w, c in ch.items():
            for s in range(-b, b + 1, 2):
                new[w + s] = new.get(w + s, 0) + c
        ch = new
    return ch.get(0, 0) - ch.get(2, 0)

def primary(r, labels):
    n = len(labels)
    if n < 3 or sum(labels) != r * (n - 3) + r - 2: return F(0)
    return F(factorial(n - 3), r ** (n - 3)) * sl2_inv([r - 2 - a for a in labels])

def S_matrix(r, nv_total):
    """S = S_1/r in variables v_1..v_N (t = r v); returned as N x N matrix of polys
    with nv_total variables, v_i at index i-1."""
    N = r - 1
    # F0 as polynomial in t_0..t_{r-2} (index = label)
    F0 = {}
    for n in range(3, r + 2):
        for lab in combinations_with_replacement(range(r - 1), n):
            c = primary(r, lab)
            if not c: continue
            cnt = Counter(lab); aut = 1
            for m in cnt.values(): aut *= factorial(m)
            e = [0] * nv_total
            for a, m in cnt.items(): e[a] = m
            F0[tuple(e)] = F0.get(tuple(e), 0) + c / aut
    S = mzero(N)
    for u in range(1, N + 1):
        for v in range(1, N + 1):
            p = pdiff(pdiff(F0, u - 1), r - v - 1)
            # substitute t_a = r v_{a+1}  (same index), divide by r
            q = {}
            for k, c in p.items():
                deg = sum(k[:N])
                q[k] = c * F(r) ** deg / r
            S[u - 1][v - 1] = q
    return S

# ---------------- Section 8 objects ----------------
class Setup:
    def __init__(self, r):
        self.r = r; N = self.N = r - 1
        self.nv = N + N  # v_1..v_N then x_1..x_N (x_1 kept 0)
        self.S = S_matrix(r, self.nv)
        self.P = [mdiff(self.S, i) for i in range(N)]       # P[i-1] = d S / d v_i
        self.S0 = [[{k: c for k, c in self.S[i][j].items() if k[0] == 0} for j in range(N)] for i in range(N)]
        self.rho = [[mtrace(mmul(self.P[i], self.P[j])) for j in range(N)] for i in range(N)]
        self.b = [[mtrace(mdiff(self.P[j], i)) for j in range(N)] for i in range(N)]
        def xv(i):
            e = [0] * self.nv; e[N + i] = 1; return {tuple(e): F(1)}
        self.A = mzero(N)
        for i in range(1, N):  # x_2..x_N
            self.A = madd(self.A, [[pmul(xv(i), e) for e in row] for row in self.P[i]])
        self.L = [[mtrace(mmul(mdiff(self.A, i), self.P[j])) for j in range(N)] for i in range(N)]
        self.I = meye(N, self.nv)
        self._Apow = [self.I]
    def Apow(self, k):
        while len(self._Apow) <= k: self._Apow.append(mmul(self._Apow[-1], self.A))
        return self._Apow[k]
    def H(self, t):
        r, N = self.r, self.N
        return [[pscale(self.b[i][j], r + (i + 1) - (j + 1) - t) for j in range(N)] for i in range(N)]
    def series(self, t, kmax):
        """D'_k, Z_k, J_k for k=0..kmax."""
        r = self.r; H = self.H(t); LT = mT(self.L)
        J = [mzero(self.N)]; D = [H]; Z = [H]
        for k in range(1, kmax + 1):
            J.append(madd(mmul(self.A, J[-1]), mmul(self.L, mT(self.Apow(k - 1)))))
            Dk = madd(mmul(self.Apow(k), H), mscale(J[k], 2 * r - t))
            Dk = madd(Dk, mscale(mmul(self.Apow(k - 1), LT), -t * k))
            D.append(Dk)
            Z.append(madd(Dk, mmul(Z[-1], mT(self.A))))
        return D, Z, J
    def Q(self, t, m, Jm, V):
        LT = mT(self.L)
        return madd(mscale(mmul(Jm, mT(V)), 2 * self.r - t),
                    mscale(mmul(mmul(V, self.Apow(m - 1)), LT), -t * m))

def count(M, entries=None):
    pos = neg = 0; where = Counter()
    N = len(M)
    for i in range(N):
        for j in range(N):
            if entries is not None and (i, j) not in entries: continue
            for c in M[i][j].values():
                if c > 0: pos += 1
                elif c < 0: neg += 1; where[(i + 1, j + 1)] += 1
    return pos, neg, where

def diag_entries(N, t): return {(i, j) for i in range(N) for j in range(N) if i - j == t}

def paper_tests(su, t, m, e3max=None):
    """The paper's (8.14)-(8.17), with S (v_1 included)."""
    N = su.N; Ent = diag_entries(N, t)
    kmax = max(m, (3 * m - 2) if e3max is None else e3max)
    D, Z, J = su.series(t, kmax)
    e1 = [count(D[k]) for k in range(m)]
    Qs = [su.Q(t, m, J[m], su.P[u]) for u in range(N)]
    e2 = [count(q) for q in Qs]
    e3 = [count(madd(mmul(Z[k], mT(su.S)), mscale(mmul(su.Apow(k), su.rho), -t * (k + 1))), Ent)
          for k in range(kmax if e3max else 3 * m - 1)]
    Am_rho = mmul(su.Apow(m), su.rho)
    e4 = []
    for u in range(N):
        for v in range(N):
            lhs = mmul(mmul(Qs[u], mT(su.P[v])), mT(su.S))
            rhs = mmul(mmul(su.P[u], Am_rho), mT(su.P[v]))
            e4.append(count(madd(lhs, rhs, F(-3, 2) * t), Ent))
    tot = lambda L: (sum(x[0] for x in L), sum(x[1] for x in L))
    return tot(e1), tot(e2), tot(e3), tot(e4)

def anchored_tests(su, t, m):
    """The package's five tests (E1, E2, E3_base, E3_ind, E4_1), with S_0 = S - v_1 I."""
    N = su.N; Ent = diag_entries(N, t); S0T = mT(su.S0)
    D, Z, J = su.series(t, m)
    e1 = [count(D[k]) for k in range(m)]
    Qs = [su.Q(t, m, J[m], su.P[u]) for u in range(N)]
    e2 = [count(q) for q in Qs]
    e3b = [count(madd(mmul(Z[k], S0T), mscale(mmul(su.Apow(k), su.rho), -t * (k + 1))), Ent) for k in range(m)]
    Am1rho = mmul(su.Apow(m - 1), su.rho)
    e3i = [count(madd(mmul(mmul(Z[m - 1], mT(su.P[v])), S0T), mscale(mmul(Am1rho, mT(su.P[v])), -m * t)), Ent)
           for v in range(N)]
    Amrho = mmul(su.Apow(m), su.rho)
    e4 = []
    for u in range(N):
        QP = Qs[u]
        for v in range(N):
            lhs = mmul(mmul(QP, mT(su.P[v])), S0T)
            rhs = mmul(mmul(su.P[u], Amrho), mT(su.P[v]))
            e4.append(count(madd(lhs, rhs, -t), Ent))
    tot = lambda L: (sum(x[0] for x in L), sum(x[1] for x in L))
    return [tot(e1), tot(e2), tot(e3b), tot(e3i), tot(e4)]

def at_v0(p, N):
    return {k: c for k, c in p.items() if sum(k[:N]) == 0}

def main():
    out = []
    pr = lambda *a: (print(*a), out.append(" ".join(map(str, a))))
    # --- sanity: 4-point formula and associativity (WDVV) ---
    for r in range(3, 9):
        ok = True
        for lab in combinations_with_replacement(range(r - 1), 4):
            if sum(lab) == 2 * r - 2:
                if primary(r, lab) != F(min(min(a, r - 1 - a) for a in lab), r): ok = False
        pr(f"CHK four_point_min_formula r={r}: {ok}")
    for r in (3, 4, 5, 6):
        su = Setup(r); N = su.N
        comm = all(mmul(su.P[i], su.P[j]) == mmul(su.P[j], su.P[i]) for i in range(N) for j in range(N))
        inv = all(mmul(su.P[i], su.rho) == mmul(su.rho, mT(su.P[i])) for i in range(N))
        unit = su.P[0] == meye(N, su.nv)
        pr(f"CHK r={r}: P1=I {unit}, P_i commute (WDVV) {comm}, P_i rho = rho P_i^T {inv}")
        if r in (3, 4):
            pr(f"CHK r={r}: S =", [[{k[:N]: str(c) for k, c in e.items()} for e in row] for row in su.S])
    # --- Theorem 2 identity b_{3,r-1}(0) = r-3 and [x3] Z_1 entry (1,r-1) at v=0 ---
    for r in range(4, 10):
        su = Setup(r); N = su.N
        b0 = at_v0(su.b[2][N - 1], N)
        val = sum(b0.values()) if b0 else 0
        line = f"THM2 r={r}: b_(3,r-1)(0) = {val} (r-3 = {r-3})"
        for t in range(1, r - 1):
            D, Z, J = su.series(t, 1)
            e = [0] * su.nv; e[N + 2] = 1
            c = at_v0(Z[1][0][N - 1], N).get(tuple(e), 0)
            line += f"; t={t}: [x3]Z1(1,r-1)={c} vs -2(t-2)(r-3)={-2*(t-2)*(r-3)}"
            assert c == -2 * (t - 2) * (r - 3)
        pr(line)
    # --- Theorem 1 R-term identity and threshold ---
    bad = 0; nchk = 0
    for r in range(2, 40):
        for t in range(1, r - 1):
            for b in range(0, r - 1 - t):
                for p in range(1, 6):
                    a = b + t; P0 = r * p + a + 1; Q0 = r * (p + 1) + b + 1
                    lhs = (2 * r - t) * (P0 - (r - 1)) - t * (Q0 - 1)
                    rhs = 2 * (r - t) * (r * (p - 1) + b) + 4 * r - t * t - 2 * t
                    assert lhs == rhs; nchk += 1
                    if t <= 4 and lhs < 0: bad += 1
    pr(f"THM1 R-term identity checked on {nchk} tuples; negatives with t<=4: {bad}; "
       f"t=5,r=7,p=1,b=0 value = {(2*7-5)*(7*1+5+1-6)-5*(7*2+0)}")
    # --- calibration against the paper's own table, r = 3 ---
    su3 = Setup(3)
    tab = [0, 0, 0, 0]
    for t in (1,):
        res = paper_tests(su3, t, 3)
        for i in range(4): tab[i] += res[i][0]
        pr(f"CALIB paper r=3 m=3 t={t}: (pos,neg) per test {res}")
    pr(f"CALIB paper r=3 positive counts {tab} (paper table: 3 4 6 4)")
    if len(sys.argv) > 1 and sys.argv[1] == "calib4":
        su4 = Setup(4); tab = [0, 0, 0, 0]; negs = 0
        for t in (1, 2):
            res = paper_tests(su4, t, 17)
            pr(f"CALIB paper r=4 m=17 t={t}: {res}")
            for i in range(4): tab[i] += res[i][0]; negs += res[i][1]
        pr(f"CALIB paper r=4 positive counts {tab} (paper table: 7576 4374 65642 4860), negatives {negs}")
    # --- r = 5 ---
    su5 = Setup(5); N = 4
    S12 = [[{k[:N]: int(c * 12) for k, c in e.items()} for e in row] for row in su5.S0]
    pr("R5 12*S0 =", S12)
    for t, m in ((1, 6), (2, 16)):
        res = anchored_tests(su5, t, m)
        pr(f"THM3 r=5 t={t} m={m} (pos,neg) E1,E2,E3_base,E3_ind,E4_1 = {res}")
    # r=5 t=3: negatives of Z_k, k=1..7, and E3 entry (4,1) with S0
    D, Z, J = su5.series(3, 7)
    negs = []; where = Counter()
    for k in range(1, 8):
        p, n, w = count(Z[k]); negs.append(n); where.update(w)
    e41 = sum(count(madd(mmul(Z[k], mT(su5.S0)), mscale(mmul(su5.Apow(k), su5.rho), -3 * (k + 1))), {(3, 0)})[1]
              for k in range(0, 8))
    pr(f"THM2 r=5 t=3: negatives of Z_1..Z_7 = {negs}, entries {dict(where)}, E3(4,1) negatives k=0..7 = {e41}")
    # can the paper's original (8.14)-(8.17) scheme itself certify r=5 ?  (small m probe)
    for t, m in ((1, 6),):
        res = paper_tests(su5, t, m)
        pr(f"PROBE paper scheme r=5 t={t} m={m}: (pos,neg) E1..E4 = {res}")

if __name__ == "__main__":
    main()
