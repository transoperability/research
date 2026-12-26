#!/usr/bin/env python3
"""Independent exact checker for cumulant bounds in the linear generalized
lumped kinetic model (arXiv:2612.27746v1; equation numbers are those of the PDF).

Model (Eqs. 2, 4, 5):  S(z) = tau z + sum_j L_j t_j z/(1 - t_j z),
G - e G^2 = S,  kappa_n = n! [z^n] (G + I z^2/2),  s_n = [z^n] S.

Exact arithmetic only.  Usage: check_independent_glkm.py [--mutate 1..6]
C1-C4, C6 are proofs by polynomial expansion (all parameters);
C5 are exact witnesses; C7-C9 are exact tests at finitely many points.
"""
import itertools
import sys
from fractions import Fraction as F
from math import factorial

MUT = 0
if len(sys.argv) > 1:
    if len(sys.argv) != 3 or sys.argv[1] != "--mutate" or sys.argv[2] not in list("123456"):
        print("usage: --mutate 1..6")
        sys.exit(2)
    MUT = int(sys.argv[2])

FAILS = []


def check(name, ok, note):
    print(("PASS " if ok else "FAIL ") + name + ": " + note)
    if not ok:
        FAILS.append(name)


# ---------- sparse polynomials over Q: {exponent tuple: coefficient} ----------
class P:
    def __init__(self, d):
        self.d = {k: v for k, v in d.items() if v != 0}

    def __add__(self, o):
        o = lift(o, self)
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, F(0)) + v
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-lift(o, self))

    def __mul__(self, o):
        o = lift(o, self)
        r = {}
        for (k, v), (m, w) in itertools.product(self.d.items(), o.d.items()):
            e = tuple(a + b for a, b in zip(k, m))
            r[e] = r.get(e, F(0)) + v * w
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = lift(1, self)
        for _ in range(n):
            r = r * self
        return r

    def zero(self):
        return not self.d


NV = [0]


def lift(x, like):
    return x if isinstance(x, P) else P({(0,) * NV[0]: F(x)})


def gens(n):
    NV[0] = n
    return [P({tuple(int(i == j) for i in range(n)): F(1)}) for j in range(n)]


def series_G(s, e, top):
    """[z^n] G for n = 0..top from G = S + e G^2; s[0] = 0."""
    g = [0 * s[1]]
    for n in range(1, top + 1):
        acc = s[n]
        for k in range(1, n):
            acc = acc + e * g[k] * g[n - k]
        g.append(acc)
    return g


# C1: cumulants kappa_1..kappa_4 from the functional equation, symbolically
e, s1, s2, s3, s4 = gens(5)
g = series_G([0 * e, s1, s2, s3, s4], e, 4)
k1, k2, k3, k4 = [factorial(n) * g[n] for n in range(1, 5)]
ok = (k2 - (2 * e * s1**2 + 2 * s2)).zero()
ok &= (k3 - (12 * e**2 * s1**3 + 12 * e * s1 * s2 + 6 * s3)).zero()
ok &= (k4 - (120 * e**3 * s1**4 + 144 * e**2 * s1**2 * s2 + 48 * e * s1 * s3
             + 24 * e * s2**2 + 24 * s4)).zero()
check("C1", ok, "kappa_2, kappa_3, kappa_4 as polynomials in e, s1..s4 (all parameters)")

# C2: the three-term identity, and the sharpened remainder form
c = 143 if MUT == 1 else 144
A = s2 + e * s1**2
h = s2 * s4 - s3**2
B = s1 * s3 - s2 * A
lhs = s2 * (3 * k4 * k2 - 4 * k3**2)
ok = (lhs - c * (A * h + e * B**2 + e**2 * s1**2 * s2 * A**2)).zero()
d = 37 if MUT == 2 else 36
rem = s2 * (3 * k4 * k2 - 4 * k3**2 - d * e**2 * s1**2 * k2**2)
ok2 = (rem - 144 * (A * h + e * B**2)).zero()
check("C2", ok and ok2, "s2(3k4k2-4k3^2) = 144[A h + e B^2 + e^2 s1^2 s2 A^2]; "
      "s2(3k4k2-4k3^2-36 e^2 k1^2 k2^2) = 144[A h + e B^2]")

# C3: h >= 0 for M mechanisms (Lagrange identity), symbolic for M = 1..4
ok = True
for M in range(1, 5):
    v = gens(2 * M)
    L, t = v[:M], v[M:]
    m = [sum((L[j] * t[j]**n for j in range(M)), 0 * v[0]) for n in range(5)]
    sq = sum((L[i] * L[j] * t[i]**2 * t[j]**2 * (t[i] - t[j])**2
              for i, j in itertools.combinations(range(M), 2)), 0 * v[0])
    ok &= (m[2] * m[4] - m[3]**2 - sq).zero()
check("C3", ok, "s2 s4 - s3^2 = sum_{i<j} L_i L_j t_i^2 t_j^2 (t_i-t_j)^2, symbolic for M=1..4")

# C4: equality cases of 3k4k2 - 4k3^2 >= 36 e^2 k1^2 k2^2 at I = 0, symbolically
tau, L, t, e = gens(4)


def homog(tau, L, t, e):
    S = [0 * tau, tau + L * t, L * t**2, L * t**3, L * t**4]
    q = series_G(S, e, 4)
    return [factorial(n) * q[n] for n in range(5)]


def gap(k, e, inj=0):
    return 3 * k[4] * (k[2] + inj) - 4 * k[3]**2 - 36 * e**2 * k[1]**2 * k[2]**2


ok = gap(homog(tau, 0 * L, t, e), e).zero()                    # M = 0, any e
ok &= gap(homog(tau, L, t, 0 * e), 0 * e).zero()               # e = 0, one t
s = tau + L * t                                                # e s1^2 = t tau
B1 = L * t**2 * (t * tau - e * s**2)
ok &= (L * t**2 * gap(homog(tau, L, t, e), e) - 144 * e * B1**2).zero()
check("C4", ok, "equality for M=0; for e=0 with one time constant; one time constant, e>0: "
      "L t^2 * gap = 144 e B^2 with B = 0 iff e s1^2 = t tau")


# numeric cumulants
def cums(tau, e, ms, top=4):
    S = [F(0), tau + sum((l * x for l, x in ms), F(0))]
    S += [sum((l * x**n for l, x in ms), F(0)) for n in range(2, top + 1)]
    q = series_G(S, e, top)
    return [factorial(n) * q[n] for n in range(top + 1)]


def ratio(k):
    return k[4] * k[2] / k[3]**2


# C5: exact witnesses
w = cums(F(1), F(1, 4), [(F(1), F(1))])
ok = w[2:] == [4, 18, 120] and gap(w, F(1, 4)) == 0 and 3 * w[4] * w[2] - 4 * w[3]**2 == 144
check("C5a", ok, "e=1/4, tau=L=t=1: k2,k3,k4 = 4,18,120; sharpened bound is an equality with e>0")
w = cums(F(1), F(1, 100), [(F(2), F(1, 2))])
check("C5b", F(4, 3) < ratio(w) < F(5, 3), "e=1/100, tau=1, L=2, t=1/2: ratio " + str(ratio(w)) + " < 5/3 with e>0")
w = cums(F(1), F(0), [(F(1), F(1)), (F(1, 9), F(2 if MUT == 3 else 3))])
x = cums(F(31), F(1, 324), [(F(5), F(1))])
check("C5c", ratio(w) == F(5, 3) and ratio(x) == F(5, 3),
      "ratio is exactly 5/3 also with retention: (e=0; L=1,1/9; t=1,3) and (e=1/324, tau=31, L=5, t=1)")
r = [ratio(cums(F(1), F(1, 10**n), [(F(2), F(1, 2))])) - F(4, 3) for n in range(1, 9)]
check("C5d", all(a > b > 0 for a, b in zip(r, r[1:])) and r[-1] < F(1, 10**7),
      "one mechanism, e = 10^-1..10^-8: ratio - 4/3 is positive and decreases below 10^-7")

# C6: injection variance shifts the gap by 3 k4 I
e, s1, s2, s3, s4, J = gens(6)
g = series_G([0 * e, s1, s2, s3, s4], e, 4)
k = [factorial(n) * g[n] for n in range(5)]
check("C6", (gap(k, e, J) - gap(k, e) - 3 * k[4] * J).zero(), "Gaussian injection: gap(I) = gap(0) + 3 k4 I")


# C7: Hankel determinants of g_n = kappa_n/n!
def det(m):
    m = [row[:] for row in m]
    n, out = len(m), F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if m[r][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            m[i], m[p], out = m[p], m[i], -out
        out *= m[i][i]
        for r in range(i + 1, n):
            f = m[r][i] / m[i][i]
            m[r] = [a - f * b for a, b in zip(m[r], m[i])]
    return out


taus = [F(0), F(1, 3), F(1), F(5)]
eps = [F(0), F(1, 1000), F(1, 20), F(1, 3), F(2)]
mech = [[], [(F(1), F(1))], [(F(1, 4), F(3))], [(F(1), F(1)), (F(1, 9), F(3))],
        [(F(20), F(1, 10)), (F(1, 50), F(7))], [(F(1), F(1, 2)), (F(2), F(2)), (F(1, 7), F(5))]]
n7, ok7, ok8, ok9 = 0, True, True, True
for a, b, ms in itertools.product(taus, eps, mech):
    if a == 0 and not ms:
        continue
    k = cums(a, b, ms, 9)
    q = [k[n] / factorial(max(n - 1, 0) if MUT == 5 else n) for n in range(10)]
    for sh, n in itertools.product((1, 2), (2, 3, 4)):
        ok7 &= det([[q[i + j + sh] for j in range(n)] for i in range(n)]) >= 0
    ok8 &= gap(k, b) >= 0 and gap(k, b, F(3, 7)) >= 0
    ok9 &= 2 * k[1] * k[3] >= 3 * k[2]**2
    n7 += 1
check("C7", ok7, "Hankel determinants (sizes 2,3,4; shifts 1,2) of kappa_n/n!, n<=9, >= 0 at %d points" % n7)
# Confirm undiluted Gaussian bound fails at eps=1/4, tau=L=t=1, I=100 (diluted bound holds)
wc = cums(F(1), F(1, 4), [(F(1), F(1))])
Kc = wc[2] + F(100)
g1p_sq = wc[3]**2 / Kc**3
g2p = wc[4] / Kc**2
Np = wc[1]**2 / Kc
ok_cex = (g2p == F(15, 1352)) and (g2p < F(4, 3) * g1p_sq + 12 * F(1, 4)**2 * Np)
ok_dil = g2p >= F(4, 3) * g1p_sq + 12 * F(1, 4)**2 * Np * (wc[2] / Kc)**2
check("C8", ok8 and ok9 and ok_cex and ok_dil, "impulse bound (I=0), diluted Gaussian bound (I=3/7), 2 k1 k3 >= 3 k2^2 (I=0), and I=100 undiluted counterexample")


# C9: recurrence Eq. (25) against Eqs. (14)-(17), with R0 a general quadratic surd
class Q:
    """x + y sqrt(D)"""
    D = F(2)

    def __init__(self, x, y=0):
        self.x, self.y = F(x), F(y)

    def __add__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.x + o.x, self.y + o.y)

    __radd__ = __add__

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.x * o.x + self.y * o.y * Q.D, self.x * o.y + self.y * o.x)

    __rmul__ = __mul__

    def inv(self):
        n = self.x**2 - self.y**2 * Q.D
        return Q(self.x / n, -self.y / n)

    def __eq__(self, o):
        return self.x == o.x and self.y == o.y


def recur(alpha, tau, e, ms, N, sign):
    """a_n/a_0 and d_n/a_0 by Eq. (25), using plain O(n) sums for P and Q."""
    beta = [alpha * x / 2 for _, x in ms]
    rr = [F(1)] + [(1 - b) / (1 + b) * (-1 if MUT == 4 else 1) for b in beta]
    C = [-alpha * tau] + [-alpha * l * x / (1 + b)**2 for (l, x), b in zip(ms, beta)]
    s0 = -alpha * tau / 2 - sum((l * b / (1 + b) for (l, _), b in zip(ms, beta)), F(0))
    Q.D = 1 - 4 * e * s0
    R0 = Q(0, sign)
    a, d, y = [Q(1)], [R0.inv()], []
    for n in range(N):
        qd = sum((C[j] * (n - i + 1) * rr[j]**(n - i) * d[i] for j in range(len(C)) for i in range(n + 1)), Q(0))
        qa = sum((C[j] * (n - i + 1) * rr[j]**(n - i) * (a[i] + 2 * e * d[i])
                  for j in range(len(C)) for i in range(n + 1)), Q(0))
        py = sum((C[j] * rr[j]**(n - 1 - i) * y[i] for j in range(len(C)) for i in range(n)), Q(0))
        a.append(F(1, n + 1) * (sum(a, Q(0)) + qd))
        y.append(1 / Q.D * (qa + 4 * e * py))
        d.append(F(1, n + 1) * (sum(d, Q(0)) + y[n]))
    return s0, a, d


def direct(alpha, tau, e, ms, N):
    """a_n/a_0 from A = alpha exp(G(z(w)))/(1-w): sqrt and exp of power series."""
    inv = [F(1)] * (N + 1)                                     # 1/(1-w)
    zed = [-alpha / 2] + [-alpha] * N                          # z(w), Eq. (9)
    S = [tau * v for v in zed]
    for l, x in ms:                                            # solve (1-xz) q = x z
        q = []
        for n in range(N + 1):
            acc = x * zed[n] + sum((x * zed[i] * q[n - i] for i in range(1, n + 1)), F(0))
            q.append(acc / (1 - x * zed[0]))
        S = [u + l * v for u, v in zip(S, q)]
    Q.D = 1 - 4 * e * S[0]
    R = [Q(0, 1)]
    for n in range(1, N + 1):                                  # R^2 = 1 - 4 e S
        acc = Q(-4 * e * S[n]) + -1 * sum((R[i] * R[n - i] for i in range(1, n)), Q(0))
        R.append(acc * (2 * R[0]).inv())
    G = [Q(0)] + [-1 / (2 * e) * v for v in R[1:]]
    E = [Q(1)]
    for n in range(1, N + 1):
        E.append(F(1, n) * sum((i * G[i] * E[n - i] for i in range(1, n + 1)), Q(0)))
    return [sum((inv[n - i] * E[i] for i in range(n + 1)), Q(0)) for n in range(N + 1)], S, R


ok = okw = True
pts = [(F(2), F(3, 2), F(1, 7), []), (F(1), F(1), F(1, 10), [(F(3), F(1, 2))]),
       (F(3, 2), F(2), F(1, 50), [(F(1), F(1, 3)), (F(2), F(4))]),
       (F(5), F(1, 2), F(2), [(F(1), F(1, 5)), (F(1, 2), F(1)), (F(3), F(1, 7))])]
N = 8
for alpha, tau, e, ms in pts:
    s0, a, d = recur(alpha, tau, e, ms, N, 1)
    b, S, R = direct(alpha, tau, e, ms, N)
    ok &= s0 == S[0] and all(u == v for u, v in zip(a, b))
    _, am, dm = recur(alpha, tau, e, ms, N, -1)
    W = [sum((a[i] * dm[n - i] + -1 * am[i] * d[n - i] for i in range(n + 1)), Q(0)) for n in range(N + 1)]
    for _ in range(2):                                         # times (1-w)^2
        W = [W[0]] + [W[n] + -1 * W[n - 1] for n in range(1, N + 1)]
    U = [sum((W[i] * R[n - i] for i in range(n + 1)), Q(0)) for n in range(N + 1)]
    okw &= U[0] == Q(3 if MUT == 6 else -2) and all(v == Q(0) for v in U[1:])
check("C9a", ok, "Eq. (25) = direct expansion of alpha exp(G)/(1-w), n<=8, 4 points, R0 irrational allowed")
check("C9b", okw, "(1-w)^2 R (A+ H- - A- H+) = -2 (normalized a_0 = 1), to w^8 at the same points")

print("RESULT: " + ("ALL PASS" if not FAILS else "FAILED " + ",".join(FAILS)))
sys.exit(1 if FAILS else 0)
