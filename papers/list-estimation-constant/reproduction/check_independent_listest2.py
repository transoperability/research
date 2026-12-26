#!/usr/bin/env python3
"""Independent checks for C_k = inf_g D_k(g) J(g) (one-dimensional list-estimation constant).

Method (no Gamma function, no confluent hypergeometric function, no 2-D box):
for a trial value lam the critical configuration is determined cell by cell, from
the left outer cell to the right.  In every cell the equation -u'' + s^2 u = lam u
is solved by its power series at the cell centre in integer interval arithmetic
with a proved tail bound; the decaying outer solution is enclosed by the bounds
s < w(s) < s + (1-lam)/(2s) at s = L, transported to s = 0.  The closing function
Psi_k(lam) = w_{k-1}(lam) - m(lam) is strictly increasing (SOURCE_NOTE, Theorem 2),
so opposite signs at two rational points enclose lam_k = sqrt(C_k).  A cell has width
below 2 < pi/sqrt(lam), so u > 0 at both ends excludes a zero of u inside it.

Parts marked [CERT] are rigorous interval or exact rational computations.
Parts marked [NUM] are floating-point experiments and prove nothing.
Standard library only.  Run:  python3 -I -S -B check_independent_listest2.py
"""
import math
import random
import sys
from fractions import Fraction as Fr

P = 135
ONE = 10 ** P
LBIG = 15
DEL = 10 ** (P - 75)            # half-width enclosing the first cell end; grows 40x per cell
passed = total = 0


def check(name, ok, info=""):
    global passed, total
    total += 1
    passed += bool(ok)
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))


# ---------------------------------------------------------------- intervals
def ex(fr):
    fr = Fr(fr)
    n = fr.numerator * ONE
    return (n // fr.denominator, -((-n) // fr.denominator))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p) // ONE, -((-max(p)) // ONE))


def div(a, b):
    if b[0] <= 0 <= b[1]:
        raise ZeroDivisionError("interval contains 0")
    q = []
    for x in a:
        for y in b:
            q.append((x * ONE) // y)
            q.append(-((-x * ONE) // y))
    return (min(q), max(q))


def divint(a, n):
    return (a[0] // n, -((-a[1]) // n))


def mag(a):
    return max(abs(a[0]), abs(a[1]))


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


def basis(lam, s):
    """Enclosures of E, E', O, O' at s > 0 (E(0)=O'(0)=1, E'(0)=O(0)=0).

    With t_n = |a_n| s^n one has t_{n+2} <= (s^4 t_{n-2} + lam s^2 t_n)/((n+2)(n+1)).
    Once (N+2)(N+1) >= 4(s^4+s^2) and T >= t_{N-2}, t_N, the remaining terms of that
    parity sum to < T, and the remaining terms of sum n t_n to < T (N+4)."""
    s2 = mul(s, s)
    s4 = mul(s2, s2)
    ls2 = mul(lam, s2)
    need = 4 * (s4[1] + s2[1])
    out = []
    for start in (0, 1):
        prev, cur, n = (0, 0), ((ONE, ONE) if start == 0 else s), start
        val = cur
        dval = (cur[0] * n, cur[1] * n)
        while True:
            nxt = divint(sub(mul(s4, prev), mul(ls2, cur)), (n + 2) * (n + 1))
            prev, cur, n = cur, nxt, n + 2
            val = add(val, cur)
            dval = add(dval, (cur[0] * n, cur[1] * n))
            T = max(mag(prev), mag(cur))
            if (n + 2) * (n + 1) * ONE >= need and T <= 100:
                break
        val = (val[0] - T, val[1] + T)
        dval = (dval[0] - T * (n + 4), dval[1] + T * (n + 4))
        out += [val, div(dval, s)]
    return out


def riccati(a, b, lam, s, side):
    """u = a E + b O at x = side*s; returns (u, w, w') there."""
    E, Ep, O, Op = basis(lam, s)
    if side > 0:
        u, up = add(mul(a, E), mul(b, O)), add(mul(a, Ep), mul(b, Op))
    else:
        u, up = sub(mul(a, E), mul(b, O)), sub(mul(b, Op), mul(a, Ep))
    if u[0] <= 0:
        return u, None, None
    w = div((-up[1], -up[0]), u)
    return u, w, sub(add(mul(w, w), lam), mul(s, s))


def mid(a):
    return (a[0] + a[1]) // 2


def find_end(a, b, lam, side, DEL):
    """Zero h in (0,1) of w' at x = side*h (w' > 0 on the centre side)."""
    lo, hi = ONE // 100, ONE
    u, w, d = riccati(a, b, lam, (hi, hi), side)
    if w is None or mid(d) >= 0:
        raise ValueError("no cell end below 1")
    for _ in range(12):
        m = (lo + hi) // 2
        u, w, d = riccati(a, b, lam, (m, m), side)
        if w is not None and mid(d) > 0:
            lo = m
        else:
            hi = m
    x = (lo + hi) // 2
    for _ in range(9):
        u, w, d = riccati(a, b, lam, (x, x), side)
        # derivative of w'(side*x) in x: side*(2 w w' - 2 side x)
        slope = side * (2 * mid(w) * mid(d) // ONE) - 2 * x
        step = mid(d) * ONE // slope
        x -= step
        if abs(step) < DEL // 10 ** 6:
            break
    x1, x2 = x - DEL, x + DEL
    u1, w1, d1 = riccati(a, b, lam, (x1, x1), side)
    u2, w2, d2 = riccati(a, b, lam, (x2, x2), side)
    if not (d1[0] > 0 > d2[1] and x2 < ONE and mag(w1) < 3 * ONE // 2 and u1[0] > 0):
        raise ValueError("cell end not certified")
    # |w| < 3/2 near the end, so 0 <= w' <= w^2 + lam < 4 between x1 and h
    if side > 0:
        wh = (w1[0], w1[1] + 4 * DEL)
    else:
        wh = (w1[0] - 4 * DEL, w1[1])
    return (x1, x2), wh


def outer(lam_fr):
    """(h_out, m): location -h_out and value m of the minimum of w_lam on R."""
    lam = ex(lam_fr)
    L = ex(LBIG)
    E, Ep, O, Op = basis(lam, L)
    ks = []
    for W in (Fr(LBIG), LBIG + (1 - lam_fr) / (2 * LBIG)):
        W = ex(W)
        ks.append(div(add(Ep, mul(W, E)), add(Op, mul(W, O))))
    kap = hull(*ks)
    return find_end((ONE, ONE), (-kap[1], -kap[0]), lam, -1, DEL)


def shoot(k, lam_fr):
    """Interval for Psi_k(lam); also the lists h_j, w_j (j = 1..k-1)."""
    lam = ex(lam_fr)
    h0, m = outer(lam_fr)
    h, w = h0, (-m[1], -m[0])
    hs, ws = [h], [w]
    for i in range(k - 2):
        E, Ep, O, Op = basis(lam, h)
        a = sub(Op, mul(w, O))
        b = sub(Ep, mul(w, E))
        h, w = find_end(a, b, lam, +1, DEL * 40 ** (i + 1))
        hs.append(h)
        ws.append(w)
    return sub(w, m), hs, ws


def solve(k, guess):
    """Certified bracket lam_k in (r - e, r + e), e = 1e-30."""
    x0, x1 = Fr(guess), Fr(guess) * (1 + Fr(1, 10 ** 6))
    f0 = mid(shoot(k, x0)[0])
    for _ in range(12):
        f1 = mid(shoot(k, x1)[0])
        if f1 == f0:
            break
        x2 = x1 - (x1 - x0) * Fr(f1, f1 - f0)
        x2 = Fr(round(x2 * 10 ** 45), 10 ** 45)
        x0, f0, done = x1, f1, abs(x2 - x1) < Fr(1, 10 ** 38)
        x1 = x2
        if done:
            break
    e = Fr(1, 10 ** 30)
    lo, hi = x1 - e, x1 + e
    s_lo, s_hi = shoot(k, lo)[0], shoot(k, hi)[0]
    if not (s_lo[1] < 0 < s_hi[0]):
        raise ValueError("sign change not certified")
    return lo, hi


def dec(fr, n, up=False):
    v = fr * 10 ** n
    q = -((-v.numerator) // v.denominator) if up else v.numerator // v.denominator
    s = str(q).rjust(n + 1, "0")
    return s[:-n] + "." + s[-n:]


# ---------------------------------------------------------------- floating model
def ground(c, n=1500, lloyd=0):
    """[NUM] Finite-difference ground state for centres c; optional Lloyd steps."""
    c = sorted(c)
    lam = None
    for it in range(lloyd + 1):
        a, b = c[0] - 5.0, c[-1] + 5.0
        d = (b - a) / n
        xs = [a + (i + 0.5) * d for i in range(n)]
        V, own, j = [], [], 0
        for x in xs:
            while j + 1 < len(c) and abs(x - c[j + 1]) < abs(x - c[j]):
                j += 1
            V.append((x - c[j]) ** 2)
            own.append(j)
        off = -1.0 / d / d
        diag = [2.0 / d / d + v for v in V]
        piv = [diag[0]]
        for i in range(1, n):
            piv.append(diag[i] - off * off / piv[-1])
        u = [1.0] * n
        lam = 0.0
        for _ in range(400):
            y = [u[0]]
            for i in range(1, n):
                y.append(u[i] - off / piv[i - 1] * y[-1])
            y[-1] /= piv[-1]
            for i in range(n - 2, -1, -1):
                y[i] = (y[i] - off * y[i + 1]) / piv[i]
            nn = math.sqrt(sum(t * t for t in y))
            new = sum(p * q for p, q in zip(u, y))
            u0 = math.sqrt(sum(t * t for t in u))
            new = u0 * u0 / new
            u = [t / nn for t in y]
            if abs(new - lam) < 1e-11:
                lam = new
                break
            lam = new
        if it < lloyd:
            m0, m1 = [0.0] * len(c), [0.0] * len(c)
            for x, t, j in zip(xs, u, own):
                m0[j] += t * t
                m1[j] += t * t * x
            c = [(q / p if p > 1e-280 else z) for p, q, z in zip(m0, m1, c)]
    return lam, c


def main():
    print("== 1 [CERT] shooting enclosures of lam_k and C_k = lam_k^2, half-width 1e-30 in lam")
    guess = {2: .5901061, 3: .4211867}
    lam, prevr = {1: (Fr(1), Fr(1))}, None
    for k in range(2, 13):
        if k not in guess:
            r = 2 / (2 / float(lam[k - 1][0]) + 1.345)
            guess[k] = r
        lam[k] = solve(k, Fr(guess[k]).limit_denominator(10 ** 9))
        lo, hi = lam[k]
        print("  k=%2d lam_k=%s  C_k in (%s, %s)  k^2 C_k=%s" % (
            k, dec(lo, 22), dec(lo * lo, 25), dec(hi * hi, 25, True), dec(k * k * lo * lo, 15)))
    check("k=2..12 sign changes certified", len(lam) == 12)
    c2, c3 = [x * x for x in lam[2]], [x * x for x in lam[3]]
    check("C_2 in (0.348225238703780, 0.348225238703783)",
          Fr(348225238703780, 10 ** 15) < c2[0] and c2[1] < Fr(348225238703783, 10 ** 15))
    check("C_3 in (0.177398208749, 0.177398208751)",
          Fr(177398208749, 10 ** 12) < c3[0] and c3[1] < Fr(177398208751, 10 ** 12))
    check("k^2 C_k strictly increasing for k = 1..12",
          all((k * lam[k][1]) < ((k + 1) * lam[k + 1][0]) for k in range(1, 12)))
    check("k^2 C_k < 9/4 for k = 1..12", all(k * lam[k][1] < Fr(3, 2) for k in lam))
    print("  2/lam_k - 4k/3: " + ", ".join("%.5f" % (2 / float(lam[k][0]) - 4 * k / 3)
                                            for k in range(2, 13)) + "  [NUM]")
    print("== 2 [CERT] structure at the certified values")
    ok_sym = ok_inc = ok_h = True
    for k in range(3, 13):
        _, hs, ws = shoot(k, (lam[k][0] + lam[k][1]) / 2)
        tol = ONE // 10 ** 24
        n = k - 1
        ok_sym &= all(abs(mid(hs[j]) - mid(hs[n - 1 - j])) < tol and
                      abs(mid(ws[j]) + mid(ws[n - 1 - j])) < tol for j in range(n))
        ok_inc &= all(ws[j][1] < ws[j + 1][0] for j in range(n - 1))
        l_ = ex((lam[k][0] + lam[k][1]) / 2)
        ok_h &= all(mag(sub(sub(mul(h, h), l_), mul(w, w))) < tol for h, w in zip(hs, ws))
    check("half-gaps symmetric, w_j antisymmetric (to 1e-24), k=3..12", ok_sym)
    check("w_j strictly increasing", ok_inc)
    check("w_j^2 = h_j^2 - lam (to 1e-24)", ok_h)

    print("== 3 [CERT] outer cell: 1 < Delta_out < 2 - lam/5, S = h(h+m)")
    ok = True
    for i in range(1, 12):
        lf = Fr(i, 20) if i < 12 else lam[2][0]
        h, m = outer(lf)
        S = mul(h, add(h, m))
        ok &= m[0] > 0 and S[1] < ONE and Fr(ONE, S[0]) < 2 - lf / 5
    check("11 values of lam in (0, 0.55]", ok)

    def det3(a):
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
                - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    # rescaled moments N_r = 2^{r/2} M_r are polynomials in h,u:
    # N_0=1, N_1=h+u, N_{r+2} = 2(a+r) N_r + 2h N_{r+1}; H02 = det/2^3, H13 = det/2^{9/2}
    ok = True
    for h in range(1, 13):
        for v in range(0, 13):
            h_, u_ = Fr(h, 7), Fr(v, 7)
            a2 = 1 - h_ * h_ + u_ * u_
            N = [Fr(1), h_ + u_]
            for r in range(4):
                N.append((a2 + 2 * r) * N[r] + 2 * h_ * N[r + 1])
            d0 = det3([[N[i + j] for j in range(3)] for i in range(3)])
            d1 = det3([[N[i + j + 1] for j in range(3)] for i in range(3)])
            S, t, l_ = h_ * (h_ + u_), (h_ + u_) ** 2, h_ * h_ - u_ * u_
            # H13 = d1/(16 sqrt2); 8(h+u)/sqrt2 * H13 = (h+u) d1/4
            ok &= d0 / 8 == (1 - S) / 2
            ok &= (h_ + u_) * d1 / 4 == (2 * S - 1) * (S + 4 * t) - S * t * l_
    check("both Hankel identities, exact on a 12 x 13 grid (degrees in h and u at most 11)", ok)

    print("== 4 [CERT] uniform lower bounds (rational arithmetic, log by series)")

    def ln_up(x):                       # upper bound of ln x, x >= 1 rational
        z = (x - 1) / (x + 1)
        z = Fr(-((-z.numerator * 10 ** 12) // z.denominator), 10 ** 12)
        s = sum(2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(40))
        return s + 2 * z ** 81 / (81 * (1 - z * z))
    r3lo, r3hi = Fr(1732050807568877, 10 ** 15), Fr(1732050807568878, 10 ** 15)
    check("sqrt(3) bracket", r3lo ** 2 < 3 < r3hi ** 2)
    K0, cl = (16 + 6 * ln_up(Fr(3))) / (9 * r3lo), 2 / (3 * r3lo)
    check("K_0 < 1.4493, c < 0.385", K0 < Fr(14493, 10000) and cl < Fr(385, 1000))
    K0, cl = Fr(14493, 10000), Fr(385, 1000)

    def F(k, l_):
        return 2 / l_ - 2 * (2 - l_ / 5) - (k - 2) * K0 - cl * ln_up(1 / ((2 - l_) * l_))
    b_hi = Fr(105573, 100000)           # > 2(5 - 2 sqrt5)
    check("1.05573 > 2(5-2 sqrt 5)", (10 - b_hi) ** 2 < 80)
    check("F_k(1.05573/k) > 0 for k = 3..60", all(F(k, b_hi / k) > 0 for k in range(3, 61)))
    check("slope bound for k >= 3", 2 / b_hi - K0 - Fr(4, 10) * b_hi / 9 - cl / 3 > 0)
    g_hi = 2 * lam[2][1]                # upper bound of 2 lam_2
    check("F_k(2 lam_2/k) > 0 for k = 6..60", all(F(k, g_hi / k) > 0 for k in range(6, 61)))
    check("slope bound for k >= 6", 2 / g_hi - K0 - Fr(4, 10) * g_hi / 36 - cl / 6 > 0)
    check("k^2 C_k > 4 C_2 for k = 3, 4, 5", all(k * lam[k][0] > 2 * lam[2][1] for k in (3, 4, 5)))
    print("  hence k^2 C_k >= 4 C_2 = %s... for every k >= 2" % dec(4 * c2[0], 24))
    ok = True
    for k in range(2, 13):
        l_ = lam[k][0]
        ok &= 2 / l_ <= Fr(4, 3) * k + Fr(4, 3) + (2 + cl) * ln_up(1 / l_)
    check("2/lam_k <= 4k/3 + 4/3 + (2+c) ln(1/lam_k), k = 2..12", ok)

    print("== 5 [NUM] interior cells: Delta_j against both envelopes, k = 3..12")
    ok = True
    for k in range(3, 13):
        lf = (lam[k][0] + lam[k][1]) / 2
        _, hs, ws = shoot(k, lf)
        l_ = float(lf)
        h = [mid(x) / ONE for x in hs]
        w = [mid(x) / ONE for x in ws]
        tot = 2 * (1 - w[-1] / h[-1]) / l_
        for j in range(1, k - 1):
            D = (w[j] / h[j] - w[j - 1] / h[j - 1]) / l_
            tot += D
            A, B = h[j - 1] / math.sqrt(l_), h[j] / math.sqrt(l_)
            g = abs(math.log(B / A)) if w[j - 1] * w[j] > 0 else math.log(A * B)
            ok &= D <= 1.4492566 + .3849002 * g + 1e-12 and D <= 4 / 3 + 2.3849002 * g + 1e-12
        ok &= abs(tot - 2 / l_) < 1e-9
    check("envelopes and the partition of 2/lam_k", ok)

    print("== 6 [NUM] search for counterexamples with asymmetric centres")
    rng = random.Random(20261225)
    worst, cnt = 9.0, 0
    fl = {k: float(lam[k][0]) for k in lam}
    for k in range(2, 13):
        for _ in range(14):
            gap = 2 * math.sqrt(fl[k]) * 1.12
            c = [0.0]
            for _ in range(k - 1):
                c.append(c[-1] + gap * math.exp(rng.gauss(0, rng.choice((.03, .15, .5)))))
            v, _ = ground(c, 700)
            cnt += 1
            worst = min(worst, v - fl[k])
    check("%d random configurations, none below lam_k" % cnt, worst > -2e-4,
          "smallest excess %.2e (grid error about 1e-4)" % worst)
    bad, info = 0, []
    for k, steps in ((2, 60), (3, 90), (4, 120), (5, 150)):
        for _ in range(2):
            c = [0.0]
            for _ in range(k - 1):
                c.append(c[-1] + rng.uniform(.5, 2.4))
            v, c = ground(c, 500, steps)
            asym = max(abs((c[i] + c[-1 - i]) - (c[0] + c[-1])) for i in range(k))
            info.append("k=%d excess %.1e asym %.1e" % (k, v - fl[k], asym))
            bad += abs(v - fl[k]) > 1e-3
    for t in info:
        print("  " + t)
    check("centroid iteration from asymmetric starts returns to lam_k", bad == 0)

    print("== 7 [NUM] upper bound: cell inequality for cos^3 and D_k(g*) J(g*) < 9/(4k^2)")

    def cell(a, b):
        # moments of cos^3 x = (3 cos x + cos 3x)/4
        def M(x):
            s, c, s3, c3 = math.sin(x), math.cos(x), math.sin(3 * x), math.cos(3 * x)
            return ((3 * s + s3 / 3) / 4,
                    (3 * (x * s + c) + x * s3 / 3 + c3 / 9) / 4,
                    (3 * ((x * x - 2) * s + 2 * x * c)
                     + x * x * s3 / 3 + 2 * x * c3 / 9 - 2 * s3 / 27) / 4)
        p, q = M(a), M(b)
        m0, m1, m2 = (q[i] - p[i] for i in range(3))
        return m2 - m1 * m1 / m0
    N, ok = 120, True
    for i in range(N):
        for j in range(i + 4, N + 1):
            a, b = -math.pi / 2 + math.pi * i / N, -math.pi / 2 + math.pi * j / N
            ok &= cell(a, b) < (math.sin(b) - math.sin(a)) ** 3 / 12 + 1e-13
    check("cell inequality on a grid of intervals", ok)
    vals = []
    for k in range(1, 41):
        t = [math.asin(max(-1.0, min(1.0, -1 + 2 * j / k))) for j in range(k + 1)]
        vals.append(k * k * 4.5 * .75 * sum(cell(t[j], t[j + 1]) for j in range(k)))
    check("k^2 D J < 9/4 for the companding partition, k = 1..40",
          max(vals) < 2.25, "k=1: %.6f, k=2: %.6f, k=40: %.6f" % (vals[0], vals[1], vals[-1]))
    print("SUMMARY pass=%d total=%d" % (passed, total))
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
