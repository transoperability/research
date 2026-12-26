"""Independent exact / interval re-check of beam formulas in
Bowen, Arora, Bawden, Carey, Meng, "Absolute thermodynamic limit to force
sensing", arXiv:2612.34069v1, Supplemental Material Sections S4, S6, S8.

Written from the paper's own formulas, not from any earlier script.
Standard library only: fractions, itertools, sys.
All numbers are exact Fractions; transcendental values are enclosed with
rigorous Taylor remainders (alternating bound for sin/cos, geometric bound
for sinh/cosh) and interval arithmetic.

Usage: python3 -I -B check_independent_beam_closures.py [--mutate N]
  N = 1 eccentricity e = h/3 instead of h/2      (T2 must fail)
  N = 2 wrong cubic term in sin(shift) expansion (T3 must fail)
  N = 3 shifted beta_1 bracket, no sign change   (T4 must fail)
  N = 4 clamped-clamped equation with +1 sign    (T6 must fail)
  N = 5 two-mode weights swapped (1/4, 3/4)      (T7 must fail)
Exit code 0 only if every test passes.
"""

from fractions import Fraction as Fr
import itertools
import sys

MUT = 0


# ---------------------------------------------------------------- intervals
def iv(a, b=None):
    return (a, a) if b is None else (a, b)


def iadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def ineg(x):
    return (-x[1], -x[0])


def isub(x, y):
    return iadd(x, ineg(y))


def imul(x, y):
    p = [a * b for a, b in itertools.product(x, y)]
    return (min(p), max(p))


def iinv(x):
    if x[0] <= 0 <= x[1]:
        raise ValueError("division by interval containing 0")
    return (1 / x[1], 1 / x[0])


def idiv(x, y):
    return imul(x, iinv(y))


def ipow(x, n):
    r = iv(Fr(1))
    for _ in range(n):
        r = imul(r, x)
    return r


def inside(x, lo, hi):
    return lo < x[0] and x[1] < hi


# ------------------------------------------- point enclosures, x exact >= 0
def _terms(x, start, n):
    """terms x^k/k! for k = start, start+2, ..., n terms."""
    t = Fr(1)
    for k in range(1, start + 1):
        t = t * x / k
    out = []
    k = start
    for _ in range(n):
        out.append(t)
        t = t * x * x / ((k + 1) * (k + 2))
        k += 2
    return out, t, k


def cos_sin_pt(x, start, n=60):
    ts, nxt, k = _terms(x, start, n)
    if not x * x < (k + 1) * (k + 2):
        raise ValueError("series not yet decreasing")
    s = sum(t if i % 2 == 0 else -t for i, t in enumerate(ts))
    return (s - nxt, s + nxt)


def cosh_sinh_pt(x, start, n=60):
    ts, nxt, k = _terms(x, start, n)
    r = x * x / ((k + 1) * (k + 2))
    if not r < 1:
        raise ValueError("tail ratio >= 1")
    s = sum(ts)
    return (s, s + nxt / (1 - r))


def cos_pt(x):
    return cos_sin_pt(x, 0)


def sin_pt(x):
    return cos_sin_pt(x, 1)


def cosh_pt(x):
    return cosh_sinh_pt(x, 0)


def sinh_pt(x):
    return cosh_sinh_pt(x, 1)


# ------------------------------------- interval functions on X=[a,b], a > 0
def i_cosh(X):
    return (cosh_pt(X[0])[0], cosh_pt(X[1])[1])


def i_sinh(X):
    return (sinh_pt(X[0])[0], sinh_pt(X[1])[1])


def _lip1(f, X):
    v = f(X[0])
    w = X[1] - X[0]
    return (v[0] - w, v[1] + w)


def i_cos(X):
    return _lip1(cos_pt, X)


def i_sin(X):
    return _lip1(sin_pt, X)


# ------------------------------------------------ certified roots by bisection
def sign_of(I):
    if I[0] > 0:
        return 1
    if I[1] < 0:
        return -1
    return 0


def certify_root(f, lo, hi, steps=40):
    """f maps an exact Fraction to an enclosing interval. Returns a bracket
    [lo, hi] with certified opposite signs (IVT: contains a root)."""
    slo, shi = sign_of(f(lo)), sign_of(f(hi))
    if slo == 0 or shi == 0 or slo == shi:
        return None
    for _ in range(steps):
        mid = (lo + hi) / 2
        sm = sign_of(f(mid))
        if sm == 0:
            break
        if sm == slo:
            lo = mid
        else:
            hi = mid
    return (lo, hi)


def f_cantilever(b):           # cos b cosh b + 1
    return iadd(imul(cos_pt(b), cosh_pt(b)), iv(Fr(1)))


def f_clamped(b):              # cos b cosh b - 1   (mutation 4 flips sign)
    one = Fr(-1) if MUT == 4 else Fr(1)
    return isub(imul(cos_pt(b), cosh_pt(b)), iv(one))


# ------------------------------------------- truncated series in eps with
# coefficients that are polynomials in X (X = n*pi), dict power -> Fraction
ORDER = 4   # keep eps^0 .. eps^3


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Fr(0)) + v
    return {k: v for k, v in r.items() if v != 0}


def pmul(p, q):
    r = {}
    for (a, u), (b, v) in itertools.product(p.items(), q.items()):
        r[a + b] = r.get(a + b, Fr(0)) + u * v
    return {k: v for k, v in r.items() if v != 0}


def pscale(p, c, xpow=0):
    return {k + xpow: v * c for k, v in p.items() if v * c != 0}


def sadd(s, t):
    return [padd(a, b) for a, b in zip(s, t)]


def smul(s, t):
    r = [{} for _ in range(ORDER)]
    for i in range(ORDER):
        for j in range(ORDER - i):
            r[i + j] = padd(r[i + j], pmul(s[i], t[j]))
    return r


def sscale(s, c, xpow=0):
    return [pscale(a, c, xpow) for a in s]


def P(*pairs):  # P((power, coeff), ...)
    return {k: Fr(v) for k, v in pairs if v != 0}


# ===================================================================== tests
RESULTS = []


def rec(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    sys.stdout.write("%s [%s] %s\n" % (name, "PASS" if ok else "FAIL", detail))


def poly_integral_0_to(coeffs, L):
    """coeffs: polynomial in x, index = power. Exact integral 0..L."""
    return sum(c * L ** (k + 1) / (k + 1) for k, c in enumerate(coeffs))


def t1_cantilever():
    ok = True
    for L, Dpp in [(Fr(1), Fr(1)), (Fr(3, 2), Fr(7, 5)), (Fr(13, 7), Fr(2, 9))]:
        integ = poly_integral_0_to([L * L, -2 * L, Fr(1)], L)  # (L-x)^2
        k_opt = Dpp / integ                                    # (S52), phi=1
        ok = ok and integ == L ** 3 / 3 and k_opt == 3 * Dpp / L ** 3
    rec("T1", ok, "S50-S54/S73: int_0^L (L-x)^2 dx = L^3/3, k''_min = 3D''/L^3")


def t2_rectangular():
    ok = True
    for Epp, A, h, L in [(Fr(2), Fr(3), Fr(5), Fr(7)),
                         (Fr(11, 3), Fr(1, 5), Fr(2, 7), Fr(13, 4)),
                         (Fr(17, 7), Fr(4, 9), Fr(6, 5), Fr(2, 3))]:
        e = h / 3 if MUT == 1 else h / 2
        I = A * h * h / 12
        Dpp = Epp * I
        c_ax = L / (Epp * A)
        c_bd = e * e * L / Dpp
        k = 1 / (c_ax + c_bd)                           # (S87)
        k_perp = Dpp / (e * e * L)                      # (S96)
        ok = ok and (e * e * A / I == 3
                     and k == Epp * A / (4 * L)         # (S88)
                     and c_ax / (c_ax + c_bd) == Fr(1, 4)
                     and c_bd / (c_ax + c_bd) == Fr(3, 4)
                     and (Epp * A / L) / k == 4
                     and k_perp == Epp * A / (3 * L)
                     and k_perp / k == Fr(4, 3))
    rec("T2", ok, "S84-S88,S96: e^2A/I=3, k''=E''A/(4L), split 1/4|3/4, "
        "k_perp=E''A/(3L)=4/3 k''")


def t3_series():
    # (S127): shift/X = 2e + 4e^2 + (8 - 5/3 X^2) e^3
    d = [P(), P((0, 2)), P((0, 4)), P((0, 8), (2, Fr(-5, 3)))]
    d2 = smul(d, d)
    d3 = smul(d2, d)
    c6 = Fr(1, 3) if MUT == 2 else Fr(1, 6)
    # sin K = -sin(shift) = -(shift - shift^3/6 + ...) ; in units of X:
    sinK_over_X = sadd(sscale(d, Fr(-1)), sscale(d3, c6, 2))
    want128 = [P(), P((0, -2)), P((0, -4)), P((0, -8), (2, 3))]
    ok128 = sinK_over_X == want128                                # (S128)
    one_plus_d = sadd([P((0, 1)), P(), P(), P()], d)              # K/X
    # -eps^-2 K sinK = (X^2/eps) * [ -(K/X)(sinK/X) ] * eps^-1 ; keep the
    # bracket series B with -eps^-2 K sinK = (X^2/eps^2) * B, B = 2e + ...
    B = sscale(smul(one_plus_d, sinK_over_X), Fr(-1))
    # shift by eps^-1: (X^2/eps^2)*B = (2 X^2/eps) * [B/(2 eps)]
    Bs = [pscale(B[i + 1], Fr(1, 2)) for i in range(ORDER - 1)]
    ok129a = Bs == [P((0, 1)), P((0, 4)), P((0, 12), (2, Fr(-3, 2)))]  # (S129)
    K4 = smul(smul(one_plus_d, one_plus_d), smul(one_plus_d, one_plus_d))
    ok129b = K4[0] == P((0, 1)) and K4[1] == P((0, 8))                 # (S129)
    # (S124) with c_n -> 0:  k L^3/D'' = [K^4 - eps^-2 K sinK] / 2
    # in units X^2/eps:  (1/2)[2*Bs + X^2 * eps * K4/X^4]
    tot = [padd(pscale(Bs[0], Fr(1)), {}),
           padd(Bs[1], pscale(K4[0], Fr(1, 2), 2)),
           padd(Bs[2], pscale(K4[1], Fr(1, 2), 2))]
    want130 = [P((0, 1)), P((0, 4), (2, Fr(1, 2))), P((0, 12), (2, Fr(5, 2)))]
    ok130 = tot == want130            # 1 + (X^2+8)/2 e + (5X^2+24)/2 e^2
    # paper's printed split in (S130): clamp [1+4e+(12-X^2/2)e^2] + X^2/2 e[1+6e]
    split = [P((0, 1)), padd(P((0, 4)), P((2, Fr(1, 2)))),
             padd(P((0, 12), (2, Fr(-1, 2))), P((2, 3)))]
    ok_split = split == want130
    # (S131) = (S130)/192 ; leading coefficient X^2/(192 eps)
    ok131 = all(pscale(a, Fr(1, 192)) == pscale(b, Fr(1, 192))
                for a, b in zip(tot, want130))
    ok = ok128 and ok129a and ok129b and ok130 and ok_split and ok131
    rec("T3", ok, "S127->S128 cubic 8-3X^2, S129 (12-3X^2/2), K^4 1+8e, "
        "S130 total (X^2+8)/2,(5X^2+24)/2 and its clamp/interior split agree")


def t4_cantilever_roots():
    lo1, hi1 = Fr(187510406, 10 ** 8), Fr(187510407, 10 ** 8)
    if MUT == 3:
        lo1, hi1 = Fr(187510407, 10 ** 8), Fr(187510408, 10 ** 8)
    r1 = certify_root(f_cantilever, lo1, hi1)
    r2 = certify_root(f_cantilever, Fr(46940911, 10 ** 7), Fr(46940912, 10 ** 7))
    ok = r1 is not None and r2 is not None
    det = "beta1,beta2 brackets"
    if ok:
        b1 = iv(*r1)
        q4 = idiv(ipow(b1, 4), iv(Fr(4)))
        q12 = idiv(ipow(b1, 4), iv(Fr(12)))
        q2 = idiv(ipow(iv(*r2), 4), iv(Fr(12)))
        ok = (inside(b1, Fr(1875104, 10 ** 6), Fr(1875105, 10 ** 6))   # S76
              and inside(q4, Fr(3090590, 10 ** 6), Fr(3090591, 10 ** 6))  # S78
              and inside(q12, Fr(1030196, 10 ** 6), Fr(1030197, 10 ** 6))
              and inside(q2, Fr(404599, 10 ** 4), Fr(404600, 10 ** 4)))
        det = ("beta1 in [1.87510406,1.87510407] (S76 1.875104..), "
               "beta1^4/4 in (3.090590,3.090591) (S78), beta1^4/12 in "
               "(1.030196,1.030197): S80 prints rounded 1.03020; "
               "beta2^4/12 in (40.4599,40.4600) (textbook, not in paper)")
    rec("T4", ok, det)
    return r1


def t5_tip_rotation(r1):
    ok = r1 is not None
    if ok:
        b = iv(*r1)
        ch, sh, c, s = i_cosh(b), i_sinh(b), i_cos(b), i_sin(b)
        sigma = idiv(iadd(ch, c), iadd(sh, s))                       # (S76)
        N = isub(isub(ch, c), imul(sigma, isub(sh, s)))              # u1(L)
        M = isub(iadd(sh, s), imul(sigma, isub(ch, c)))              # L u1'(L)/b
        rho = ipow(idiv(N, imul(b, M)), 2)        # |u1(L)/(L u1'(L))|^2
        k = imul(idiv(ipow(b, 4), iv(Fr(4))), rho)                   # (S93)
        ratio = imul(k, iv(Fr(4, 3)))                                # (S95)
        ok = (inside(rho, Fr(527769, 10 ** 6), Fr(527770, 10 ** 6))   # S92
              and inside(k, Fr(1631118, 10 ** 6), Fr(1631119, 10 ** 6))
              and inside(ratio, Fr(2174825, 10 ** 6), Fr(2174826, 10 ** 6)))
    rec("T5", ok, "S92 rho in (0.527769,0.527770); S93 k in (1.631118,1.631119) "
        "and S95 ratio in (2.174825,2.174826): paper's 1.63112.., 2.17483.. "
        "are rounded, not truncated")


def cc_plateau(lo, hi):
    r = certify_root(f_clamped, lo, hi)
    if r is None:
        return None
    b = iv(*r)
    half = idiv(b, iv(Fr(2)))
    c = idiv(i_cos(half), i_cosh(half))                              # c_n
    t_plus = iadd(idiv(i_sin(half), i_cos(half)),
                  idiv(i_sinh(half), i_cosh(half)))   # tan(b/2)+tanh(b/2)
    k = imul(idiv(ipow(b, 4), iv(Fr(2))),
             idiv(iadd(iv(Fr(1)), imul(c, c)),
                  ipow(isub(iv(Fr(1)), c), 2)))                     # (S132)
    R = idiv(k, iv(Fr(192)))
    return b, c, k, R, t_plus


def t6_clamped():
    p1 = cc_plateau(Fr(473004, 10 ** 5), Fr(473005, 10 ** 5))
    p3 = cc_plateau(Fr(1099560, 10 ** 5), Fr(1099561, 10 ** 5))
    ok = p1 is not None and p3 is not None
    if ok:
        b1, c1, k1, R1, tp1 = p1
        b3, c3, k3, R3, tp3 = p3
        ok = (inside(c1, Fr(-13287, 10 ** 5), Fr(-13285, 10 ** 5))
              and inside(c3, Fr(5791, 10 ** 6), Fr(5793, 10 ** 6))
              and inside(k1, Fr(1984625, 10 ** 4), Fr(1984626, 10 ** 4))
              and inside(R1, Fr(1033659, 10 ** 6), Fr(1033660, 10 ** 6))
              and inside(k3, Fr(739447, 10 ** 2), Fr(739448, 10 ** 2))
              and inside(R3, Fr(3851288, 10 ** 5), Fr(3851289, 10 ** 5))
              and inside(tp1, Fr(-1, 10 ** 6), Fr(1, 10 ** 6))
              and inside(tp3, Fr(-1, 10 ** 6), Fr(1, 10 ** 6)))
    rec("T6", ok, "S132 clamped-clamped: beta1 4.73004.., beta3 10.99561.., "
        "tan(b/2)=-tanh(b/2), c1 -0.13286, c3 5.792e-3, k 198.4625/7394.47, "
        "R 1.033659/38.51288 recomputed from certified roots")
    return (R1, R3) if ok else None


def t7_two_mode(Rs):
    ok = Rs is not None
    if ok:
        R1, R3 = Rs
        w1, w3 = (Fr(1, 4), Fr(3, 4)) if MUT == 5 else (Fr(3, 4), Fr(1, 4))
        Q = iadd(imul(iv(w1 * w1), R1), imul(iv(w3 * w3), R3))
        aopt = idiv(R3, iadd(R1, R3))
        Ropt = iinv(iadd(iinv(R1), iinv(R3)))
        # exact identity a^2 r1 + (1-a)^2 r3 - r1 r3/(r1+r3) = (r1+r3)(a-a*)^2
        sos = all(a * a * r1 + (1 - a) ** 2 * r3 - r1 * r3 / (r1 + r3)
                  == (r1 + r3) * (a - r3 / (r1 + r3)) ** 2
                  for a, r1, r3 in itertools.product(
                      [Fr(0), Fr(3, 4), Fr(7, 3)], [Fr(1), Fr(5, 4)], [Fr(38), Fr(2, 7)]))
        ok = (sos and inside(Q, Fr(2985, 1000), Fr(2995, 1000))
              and inside(aopt, Fr(9735, 10 ** 4), Fr(9745, 10 ** 4))
              and inside(Ropt, Fr(10065, 10 ** 4), Fr(10075, 10 ** 4))
              and Ropt[1] < R1[0])
    rec("T7", ok, "S132 two-mode: (3/4)^2R1+(1/4)^2R3 ~2.99, a_opt ~0.974, "
        "harmonic plateau ~1.007 < R1 (from certified R, not printed digits)")


def main(argv):
    global MUT
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in "12345":
        MUT = int(argv[2])
    elif len(argv) != 1:
        sys.stdout.write("usage: [--mutate 1..5]\n")
        return 2
    t1_cantilever()
    t2_rectangular()
    t3_series()
    r1 = t4_cantilever_roots()
    t5_tip_rotation(r1)
    t7_two_mode(t6_clamped())
    n = sum(1 for _, ok in RESULTS if ok)
    sys.stdout.write("MODE=%s %d/%d PASS VERDICT=%s\n" % (
        "MUTATE_%d" % MUT if MUT else "NORMAL", n, len(RESULTS),
        "PASS" if n == len(RESULTS) else "FAIL"))
    return 0 if n == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
