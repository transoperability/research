"""Independent checker for the saturation-regularized shear-thinning ABP note.

Model (He, arXiv:2612.31080v1, Eqs. (30)-(31)):
    s = h + A*s^b/(1+s^b),  s = v/vsat, h = v0/vsat, A = alpha*h^(1-b).
Methods are chosen to differ from the companion verifier: Sturm sequences for
root counts, Sylvester determinants for discriminants, order-by-order series
substitution, and a completed square for the b = 1 relaxation rate.
Exact checks use Fraction; items marked [float] are numerical only.
Usage: check_independent_abp.py [--mutate K]   (K = 1..8, each must exit 1)
"""
import itertools
import math
import sys
from fractions import Fraction as Q

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in "12345678":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: [--mutate 1..8]")
    sys.exit(2)

FAILS = []


def report(name, ok, note):
    print(("PASS " if ok else "FAIL ") + name + ": " + note)
    if not ok:
        FAILS.append(name)


# ---------- univariate polynomials over Q, low degree first ----------
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def rem(a, b):
    a, b = trim(a), trim(b)
    while len(a) >= len(b):
        c, k = a[-1] / b[-1], len(a) - len(b)
        a = trim([x - (c * b[i - k] if i >= k else 0) for i, x in enumerate(a)][:-1])
    return a


def ev(p, x):
    r = Q(0)
    for c in reversed(p):
        r = r * x + c
    return r


def deriv(p):
    return [i * c for i, c in enumerate(p)][1:]


def positive_roots(p):
    """Number of distinct roots in (0, infinity), by Sturm; needs p(0) != 0."""
    seq = [trim(p), trim(deriv(p))]
    while seq[-1]:
        seq.append([-c for c in rem(seq[-2], seq[-1])])
    seq.pop()

    def var(vals):
        v = [x for x in vals if x != 0]
        return sum(1 for a, b in zip(v, v[1:]) if (a > 0) != (b > 0))

    return var([q[0] for q in seq]) - var([q[-1] for q in seq])


# ---------- polynomials in (u, a) as dicts ----------
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def mul(p, q):
    r = {}
    for (k, v), (m, w) in itertools.product(p.items(), q.items()):
        e = (k[0] + m[0], k[1] + m[1])
        r[e] = r.get(e, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


def pw(p, n):
    r = {(0, 0): 1}
    for _ in range(n):
        r = mul(r, p)
    return r


def det(m):
    n, tot = len(m), {}
    for perm in itertools.permutations(range(n)):
        t = {(0, 0): 1}
        for i in range(n):
            t = mul(t, m[i][perm[i]])
            if not t:
                break
        inv = sum(1 for i in range(n) for j in range(i) if perm[j] > perm[i])
        tot = add(tot, t, -1 if inv % 2 else 1)
    return tot


def sylvester_cubic(c3, c2, c1, c0):
    """Resultant of the cubic and its derivative = -c3 * Disc."""
    z = {}
    f = [c3, c2, c1, c0]
    g = [mul({(0, 0): 3}, c3), mul({(0, 0): 2}, c2), c1]
    return det([f + [z], [z] + f, g + [z, z], [z] + g + [z], [z, z] + g])


K = lambda c: {(0, 0): c} if c else {}
U, A = {(1, 0): 1}, {(0, 1): 1}
c20 = 21 if MUT == 1 else 20
PHI = {(0, 3): 4, (1, 2): 12, (0, 2): -1, (2, 1): 12, (1, 1): -c20,
       (3, 0): 4, (2, 0): 8, (1, 0): 4}


def phi(u, a):
    return sum(c * u ** i * a ** j for (i, j), c in PHI.items())


# ---------- 1. general b: folds, cusp, number of steady states ----------
def folds(b, w):
    return (Q(1 + w) ** 2 * (b - 1 - w) ** (b - 1) / Q(b) ** b,
            Q(w) * (b - 1 - w) ** b / Q(b) ** b)


ok, n = True, 0
for b in range(2, 7):
    for j in range(1, 24):
        # rational fold point: s^b = w with s rational; h = s(b-1-w)/b
        s = Q(j, 12) if b < 4 else Q(j, 20)
        w = s ** b
        if not 0 < w < b - 1:
            continue
        h = s * (b - 1 - w) / b
        a_star = s * (1 + w) ** 2 / (b * w)
        al = a_star * h ** (b - 1)
        p = [-h, Q(1)] + [Q(0)] * (b - 2) + [-(h + a_star), Q(1)]
        ok &= ev(p, s) == 0 and ev(deriv(p), s) == 0
        ok &= folds(b, w) == (al, h ** b)
        second = ev(deriv(deriv(p)), s)
        wc = Q(b - 1, b + (2 if MUT == 2 else 1))
        ok &= (second < 0) == (w < wc) and (second > 0) == (w > wc)
        n += 1
report("1a fold parametrization, all sign changes at w=(b-1)/(b+1)", ok,
       "%d exact fold points, b=2..6" % n)

ok, n, seen = True, 0, set()
for b in range(2, 6):
    hc_b = Q(b - 1, b + 1) ** (b + 1)
    for hn, an in itertools.product(range(1, 16), range(1, 24)):
        h, al = Q(hn, 24), Q(an, 64)
        a_star = al / h ** (b - 1)
        p = [-h, Q(1)] + [Q(0)] * (b - 2) + [-(h + a_star), Q(1)]
        cnt = positive_roots(p)
        # predicted: 3 iff h<h_cusp and al lies between the two fold values
        pred = 1
        if h ** b < hc_b:
            wc = Q(b - 1, b + 1)
            br = []
            for lo, hi, up in ((Q(0), wc, True), (wc, Q(b - 1), False)):
                for _ in range(40):
                    mid = (lo + hi) / 2
                    if (folds(b, mid)[1] < h ** b) == up:
                        lo = mid
                    else:
                        hi = mid
                br.append((folds(b, lo)[0], folds(b, hi)[0]))
            jump, coll = br
            lo_ok = al > max(coll)
            hi_ok = al < min(jump)
            pred = 3 if lo_ok and hi_ok else 1
            if (min(coll) <= al <= max(coll)) or (min(jump) <= al <= max(jump)):
                pred = 2  # alpha sits on a fold (b=4, h=1/2, alpha=1/8)
        if MUT == 3 and pred == 3 and b == 3:
            pred = 2
        ok &= cnt == pred
        seen.add((b, cnt))
        n += 1
ok &= all((b, c) in seen for b in range(2, 6) for c in (1, 3)) and (4, 2) in seen
report("1b three steady states iff h<h_cusp(b) and alpha between folds", ok,
       "%d exact Sturm counts, b=2..5" % n)

ok = True
for b in range(2, 41):
    ac, hb = folds(b, Q(b - 1, b + 1))
    bare = Q((b - 1) ** (b - 1), b ** b)
    ok &= ac / bare == 4 * Q(b, b + 1) ** (b + (2 if MUT == 4 else 1))
    ok &= hb == Q(b - 1, b + 1) ** (b + 1) and ac == Q(4 * b * (b - 1) ** (b - 1), (b + 1) ** (b + 1))
report("1c cusp values and ratio R(b)=4(b/(b+1))^(b+1)", ok, "exact, b=2..40")

ok, prev = True, 1.0
for k in range(1, 4000):
    b = 1 + k / 40
    r = 4 * math.exp((b + 1) * math.log(b / (b + 1)))
    ok &= prev < r < 4 / math.e and 1 / b > math.log1p(1 / b)
    prev = r
report("1d [float] R increasing on real b>1, 1<R<4/e", ok,
       "d(ln R)/db = 1/b - ln(1+1/b) > 0; R(100.975)=%.6f, 4/e=%.6f" % (prev, 4 / math.e))

ok = True
for b in range(2, 8):
    wc = Q(b - 1, b + 1)
    for w in (wc / 3, wc / 2, (wc + b - 1) / 2, wc + Q(9, 10) * (b - 1 - wc)):
        e = Q(1, 10 ** 9)
        x, y = folds(b, w + e), folds(b, w - e)
        num = (x[0] - y[0]) / (x[1] - y[1])
        s = (1 + w) / (b - 1 - w)
        ok &= abs(num / s - 1) < Q(1, 10 ** 6) and num > 0
report("1e fold slope (1+w)/(b-1-w) is positive on BOTH fold branches", ok,
       "central differences in exact arithmetic, b=2..7")

ok = True
for b in (1.2, 1.5, 2.5, math.pi, 7.3):
    hc = ((b - 1) / (b + 1)) ** ((b + 1) / b)
    for f, want in ((0.9, 2), (0.99, 2), (1.01, 0), (1.3, 0)):
        h, prev, turns = hc * f, None, 0
        last = None
        for i in range(1, 60000):
            s = h * (1 + 10 ** (-4 + 9 * i / 60000))
            a = math.log(s / h - 1) + math.log1p(s ** b) - b * math.log(s) + b * math.log(h)
            if last is not None:
                d = a > last
                if prev is not None and d != prev:
                    turns += 1
                prev = d
            last = a
        ok &= turns == want
report("1f [float] non-integer b: turning points of alpha(s) at fixed h", ok,
       "2 for h<h_cusp, 0 for h>h_cusp; b=1.2,1.5,2.5,pi,7.3")

# ---------- 2. b = 2 discriminant surface and series ----------
# with t = s/h = v/v0 the steady-state cubic is u t^3-(u+a)t^2+t-1
res = sylvester_cubic(U, add(mul(K(-1), U), A, -1), K(1), K(-1))
# res = -u*Disc_t; for the cubic in s, Disc_s = Disc_t/u = -Phi/u
disc_t = {(i - 1, j): -c for (i, j), c in res.items()}
report("2a discriminant of the steady-state cubic equals -Phi (variable t=v/v0)",
       disc_t == {k: -c for k, c in PHI.items()}, "full polynomial identity in (u,alpha)")

c3 = K(4)
c2 = add(mul(K(12), U), K(1), -1)
c1 = add(mul(K(12), pw(U, 2)), mul(K(20), U), -1)
c0 = mul(K(4), mul(U, pw(add(U, K(1)), 2)))
res2 = sylvester_cubic(c3, c2, c1, c0)
target = mul(mul(K(64), U), pw(add(mul(K(26 if MUT == 5 else 27), U), K(1), -1), 3))
report("2b Disc_alpha(Phi) = -16u(27u-1)^3", res2 == target,
       "full polynomial identity from the 5x5 Sylvester determinant")

ok, n = True, 0
for un, an in itertools.product(range(1, 30), range(1, 24)):
    h, al = Q(un, 90), Q(an, 60)
    u = h * h
    cnt = positive_roots([-h, Q(1), -(h + al / h), Q(1)])
    f = phi(u, al)
    ok &= cnt == (3 if f < 0 else 1 if f > 0 else 2)
    n += 1
report("2c three steady states iff Phi<0", ok, "%d exact Sturm counts" % n)

N = 25
ser = [Q(1, 4), Q(1)] + [Q(2 * 4 ** (n - 1) * math.factorial(3 * n - 3),
                           math.factorial(n) * math.factorial(2 * n - 1)) for n in range(2, N)]
if MUT == 6:
    ser[7] += 1


def smul(p, q):
    r = [Q(0)] * N
    for i, x in enumerate(p):
        for j in range(N - i):
            r[i + j] += x * q[j]
    return r


pows = [[Q(1)] + [Q(0)] * (N - 1)]
for _ in range(3):
    pows.append(smul(pows[-1], ser))
tot = [Q(0)] * N
for (i, j), c in PHI.items():
    for k in range(N - i):
        tot[k + i] += c * pows[j][k]
report("2d closed form for every series coefficient of alpha_c(u)",
       all(x == 0 for x in tot) and ser[:6] == [Q(1, 4), 1, 4, 32, 384, 5632],
       "Phi(u,series)=O(u^%d); a_n = 2*4^(n-1)(3n-3)!/(n!(2n-1)!), n>=2" % N)

# ---------- 3. Catalan remainders; b = 1/2 ----------
ok, s1, s2 = True, Q(0), Q(0)
cat = lambda n: math.comb(2 * n, n) // (n + 1)
for n in range(0, 200):
    s1 += Q(cat(n), 4 ** n)
    s2 += Q(cat(n + 1), 4 ** n)
    k = 2 * n + (3 if MUT == 7 else 1)
    ok &= 2 - s1 == Q(k * cat(n), 4 ** n) and 4 - s2 == Q((2 * n + 3) * cat(n + 1), 4 ** n)
report("3a Catalan partial-sum remainders at alpha=1/4", ok, "exact, N=0..199")

ok = True
for p, q in itertools.product(range(1, 15), range(1, 8)):
    al, d = Q(p, q), Q(p, q) ** 2 + 4
    # x(+-al) = ((d + al^2) +- 2 al sqrt(d))/4 as elements of Q(sqrt d)
    a, b = (d + al * al) / 4, al / 2
    ok &= a * a - b * b * d == 1 and 2 * a == al * al + 2
report("3b b=1/2 roots satisfy x(al)x(-al)=1", ok, "exact in Q(sqrt(al^2+4))")

# ---------- 4. b = 1 relaxation peak ----------
ok = True
for p, q in itertools.product(range(1, 12), range(1, 12)):
    m = Q(p, q)
    h, lam = m * m / (2 * m + 1), 2 * m / (2 * m + 1)
    peak = (m - h) * (1 + m) / m
    ok &= peak == 1 + h * (2 if MUT == 8 else 1) and m > h
    ok &= lam * lam + 4 * h * lam - 4 * h == 0 and lam * lam < 4 * h
    for j in range(1, 25):
        s = Q(j, 7)
        ok &= (h + s * s) / (s * (1 + s)) - lam == (1 - lam) * (s - m) ** 2 / (s * (1 + s))
report("4a completed square: lambda(s)-lambda_min=(1-lambda_min)(s-s_p)^2/(s(1+s))", ok,
       "alpha_peak=1+h; global minimum over s>0")

ok = True
for k in range(-60, 40):
    h = 10 ** (k / 10)
    sp = h + math.sqrt(h * h + h)
    tau = sp * (1 + sp) / (h + sp * sp)
    ok &= abs(tau / (0.5 * (1 + math.sqrt(1 + 1 / h))) - 1) < 1e-12
    ok &= 0.5 / math.sqrt(h) < tau < 0.5 / math.sqrt(h) + 0.5 + 0.25 * math.sqrt(h)
report("4b [float] tau_max/tau_rh=(1+sqrt(1+vsat/v0))/2", ok, "h from 1e-6 to 1e4")

print("SUMMARY: %d failed; mutate=%d" % (len(FAILS), MUT))
sys.exit(1 if FAILS else 0)
