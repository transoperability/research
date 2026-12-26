#!/usr/bin/env python3
"""Reviewer-supplied exact closure of the algebraic endpoint of combined III (2026-12-06).

Field K = Q[r]/(128 r^3 - 32 r^2 - 8 r - 1), elements as (a0,a1,a2) = a0 + a1 r + a2 r^2.
Interval arithmetic on r in [4349/10000, 4350/10000] supplies the sign facts.

  E1  Gauss / Lobatto measures preserve m = (1, 1, 17/16, 19/16); Rényi envelopes are strict.
  E2  crossing table and area 5/32.
  E3  c = 1: p = (t+1/4)^2 and q = t(t+1/2) give U(1) = 1/8, L(1) = 1/16 with zero gap.
  E4  c = 5/4: the algebraic triple (t_1, t_2 = r) is feasible (w > 0, t_1 < 1/8, s < 1/4, A > 0),
      matches all four moments, and the primal objective equals the dual objective identically,
      so U(5/4) equals that algebraic number with zero duality gap.
"""
from fractions import Fraction as F


def fail(msg):
    raise RuntimeError("GF3_BOUNDS_FAIL: " + msg)


# ---------- field arithmetic ----------
def fadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def fsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def fscale(a, s):
    return tuple(x * s for x in a)


def fmul(a, b):
    c = [F(0)] * 5
    for i in range(3):
        for j in range(3):
            c[i + j] += a[i] * b[j]
    # r^3 = (1 + 8r + 32r^2)/128 ; r^4 = (1/4 + 3r + 16r^2)/128
    c3, c4 = c[3], c[4]
    out = [c[0] + c3 * F(1, 128) + c4 * F(1, 512), c[1] + c3 * F(8, 128) + c4 * F(3, 128),
           c[2] + c3 * F(32, 128) + c4 * F(16, 128)]
    return tuple(out)


def fzero(a):
    return a == (F(0), F(0), F(0))


def finv(a):
    """Inverse in K by solving the 3x3 multiplication matrix."""
    cols = [fmul(a, (F(1), F(0), F(0))), fmul(a, (F(0), F(1), F(0))), fmul(a, (F(0), F(0), F(1)))]
    M = [[cols[j][i] for j in range(3)] + [F(1) if i == 0 else F(0)] for i in range(3)]
    for c in range(3):
        p = next((rr for rr in range(c, 3) if M[rr][c] != 0), None)
        if p is None:
            raise ZeroDivisionError
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for rr in range(3):
            if rr != c and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [x - f * y for x, y in zip(M[rr], M[c])]
    return (M[0][3], M[1][3], M[2][3])


def fdiv(a, b):
    return fmul(a, finv(b))


# ---------- interval arithmetic on r ----------
LO = F(4349, 10000)
HI = F(4350, 10000)


def ival_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def ival_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def ival_mul(x, y):
    t = [x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1]]
    return (min(t), max(t))


def ival_div(x, y):
    if y[0] <= 0 <= y[1]:
        raise ZeroDivisionError("interval denominator straddles zero")
    t = [x[0] / y[0], x[0] / y[1], x[1] / y[0], x[1] / y[1]]
    return (min(t), max(t))


def ival_const(q):
    return (q, q)


def ival_eval(coeffs, bounds=None):
    """Interval enclosure of a0 + a1 r + a2 r^2 for r in bounds (default [LO,HI])."""
    r = bounds or (LO, HI); r2 = ival_mul(r, r)
    return ival_add(ival_add(ival_const(coeffs[0]), ival_mul(ival_const(coeffs[1]), r)),
                    ival_mul(ival_const(coeffs[2]), r2))


# ---------- E1 ----------
def moments_of(atoms):
    return [sum(w * (x ** j) for x, w in atoms) for j in range(4)]


def e1():
    target = [F(1), F(1), F(17, 16), F(19, 16)]
    nuG = [(F(3, 4), F(1, 2)), (F(5, 4), F(1, 2))]
    nuL = [(F(1, 2), F(1, 8)), (F(1), F(3, 4)), (F(3, 2), F(1, 8))]
    for name, atoms in (("nuG", nuG), ("nuL", nuL)):
        if moments_of(atoms) != target:
            fail("E1 %s moments" % name)
    # strict two-sided envelopes for fourth-convex integrands x^a and x^(1-a)
    strict = 0
    for a in (4, 5, 6, 8):
        lo = sum(w * x ** a for x, w in nuG)
        hi = sum(w * x ** a for x, w in nuL)
        if not hi > lo:
            fail("E1 forward alpha=%d" % a)
        strict += 1
    for a in (2, 3, 4, 5, 8):
        lo = sum(w * x ** (1 - a) for x, w in nuG)
        hi = sum(w * x ** (1 - a) for x, w in nuL)
        if not hi > lo:
            fail("E1 reverse alpha=%d" % a)
        strict += 1
    print("E1 nuG, nuL preserve m exactly; %d strict two-sided Rényi envelopes" % strict)


# ---------- E2 ----------
def e2():
    nuG = [(F(3, 4), F(1, 2)), (F(5, 4), F(1, 2))]
    nuL = [(F(1, 2), F(1, 8)), (F(1), F(3, 4)), (F(3, 2), F(1, 8))]

    def H(atoms, c):
        return sum(w * max(x - c, 0) for x, w in atoms)

    if not (H(nuG, F(1)) == F(1, 8) and H(nuL, F(1)) == F(1, 16)):
        fail("E2 c=1 table")
    if not (H(nuG, F(5, 4)) == 0 and H(nuL, F(5, 4)) == F(1, 32)):
        fail("E2 c=5/4 table")
    for atoms in (nuG, nuL):
        m1, m2 = moments_of(atoms)[1], moments_of(atoms)[2]
        area = (m2 - m1 + F(1, 4)) / 2   # E[(X-1/2)^2]/2
        if area != F(5, 32):
            fail("E2 area")
    print("E2 H(1): 1/8 vs 1/16; H(5/4): 0 vs 1/32; area 5/32 on both laws")


# ---------- E3 ----------
def e3():
    # t = X - 1 ; moments of t: 0, 1/16, 0
    # p(t) = (t+1/4)^2 majors t_+ ; E_mu[p] = 1/16 + 1/16 = 1/8
    # check on rational lattice and at the Gauss atoms
    for i in range(-50, 51):
        t = F(i, 100)
        p = (t + F(1, 4)) ** 2
        if p < max(t, 0):
            fail("E3 p does not majorise at t=%s" % t)
    if (F(1, 4) + F(1, 4)) ** 2 != F(1, 4):
        fail("E3 p at t=1/4")
    # q(t) = t(t+1/2) minorises t_+
    for i in range(-50, 51):
        t = F(i, 100)
        q = t * (t + F(1, 2))
        if q > max(t, 0):
            fail("E3 q does not minorise at t=%s" % t)
    # prime values: E[p] = E[t^2] + (1/2)E[t] + 1/16 = 1/8 ; E[q] = E[t^2] + (1/2)E[t] = 1/16
    Ep = F(1, 16) + F(1, 4) * 0 + F(1, 16)
    Eq = F(1, 16) + F(1, 2) * 0
    if (Ep, Eq) != (F(1, 8), F(1, 16)):
        fail("E3 expectations")
    # attained: Gauss atoms t = -1/4, 1/4 give 1/8 ; Lobatto t = -1/2,0,1/2 gives 1/16
    if F(1, 2) * max(F(1, 4), 0) != F(1, 8):
        fail("E3 Gauss attainment")
    if F(1, 8) * 0 + F(3, 4) * 0 + F(1, 8) * F(1, 2) != F(1, 16):
        fail("E3 Lobatto attainment")
    print("E3 U(1)=1/8 (p=(t+1/4)^2), L(1)=1/16 (q=t(t+1/2)), gap 0, width 1/16")


def fpoly(x):
    return 128 * x ** 3 - 32 * x ** 2 - 8 * x - 1


def refine_r(bits=48):
    """Bisect [LO,HI] on the sign of the increasing cubic; returns a rational enclosure."""
    lo, hi = LO, HI
    for _ in range(bits):
        mid = (lo + hi) / 2
        if fpoly(mid) == 0:
            return (mid, mid)
        if fpoly(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo, hi)


def interval_of_element(a):
    return ival_eval(a, refine_r())


# ---------- E4 ----------
def e4():
    r = (F(0), F(1), F(0))
    r2 = (F(0), F(0), F(1))
    one = (F(1), F(0), F(0))
    t1 = fscale(fsub(fadd(one, r), fscale(r2, F(8))), F(1, 3))
    # tangency relation, as a definition check
    if not fzero(fsub(fscale(t1, F(3)), fsub(fadd(one, r), fscale(r2, F(8))))):
        fail("E4 tangency definition")
    # moment matching: 8 t1 r = t1 + r - 1/2
    lhs = fscale(fmul(t1, r), F(8))
    rhs = fsub(fadd(t1, r), fscale(one, F(1, 2)))
    if not fzero(fsub(lhs, rhs)):
        fail("E4 moment matching identity")
    nodes = [(F(-1, 2), F(0), F(0)), t1, r]
    w = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        num = fadd(fscale(one, F(1, 16)), fmul(nodes[j], nodes[k]))
        den = fmul(fsub(nodes[i], nodes[j]), fsub(nodes[i], nodes[k]))
        w.append(fdiv(num, den))
    # moments 1, 0, 1/16, 0 in the field
    m0 = fadd(fadd(w[0], w[1]), w[2])
    m1 = fadd(fadd(fmul(w[0], nodes[0]), fmul(w[1], nodes[1])), fmul(w[2], nodes[2]))
    m2 = fadd(fadd(fmul(w[0], fmul(nodes[0], nodes[0])), fmul(w[1], fmul(nodes[1], nodes[1]))),
              fmul(w[2], fmul(nodes[2], nodes[2])))
    m3 = fadd(fadd(fmul(w[0], fmul(nodes[0], fmul(nodes[0], nodes[0]))),
                   fmul(w[1], fmul(nodes[1], fmul(nodes[1], nodes[1])))),
              fmul(w[2], fmul(nodes[2], fmul(nodes[2], nodes[2]))))
    if not fzero(fsub(m0, one)):
        fail("E4 weight sum")
    if not fzero(m1):
        fail("E4 first moment")
    if not fzero(fsub(m2, fscale(one, F(1, 16)))):
        fail("E4 second moment")
    if not fzero(m3):
        fail("E4 third moment")
    A = fdiv(fsub(r, fscale(one, F(1, 4))),
             fmul(fmul(fsub(r, t1), fsub(r, t1)), fadd(r, fscale(one, F(1, 2)))))
    # dual objective E_mu[p] = A * E[(t-t1)^2 (t+1/2)]  (cubic, so moment-determined)
    # E_mu[(t-t1)^2 (t+1/2)] = (1/2 - 2 t1) E[t^2] + t1^2/2  (E[t] = E[t^3] = 0)
    moment_expr = fadd(fscale(fsub(fscale(one, F(1, 2)), fscale(t1, F(2))), F(1, 16)),
                       fscale(fmul(t1, t1), F(1, 2)))
    Ep = fmul(A, moment_expr)
    # primal objective: only the atom at r exceeds 1/4, hinge value r-1/4
    prim = fmul(w[2], fsub(r, fscale(one, F(1, 4))))
    if not fzero(fsub(Ep, prim)):
        fail("E4 primal and dual objectives differ")
    # sign facts by interval arithmetic
    iv_r = (LO, HI)
    iv_t1 = ival_eval(t1)
    if not (iv_t1[1] < F(1, 8) and iv_t1[0] > F(-1, 2)):
        fail("E4 t1 position %s" % (iv_t1,))
    if not (iv_r[0] > F(1, 4)):
        fail("E4 r must exceed 1/4")
    s = fsub(fsub(fscale(t1, F(2)), fscale(one, F(1, 2))), fscale(r, F(2)))
    iv_s = ival_eval(s)
    if not iv_s[1] < F(1, 4):
        fail("E4 s < 1/4")
    iv_A = ival_eval(A)
    if not iv_A[0] > 0:
        fail("E4 A > 0")
    for i in range(3):
        iv = ival_eval(w[i])
        if not iv[0] > 0:
            fail("E4 weight %d positive" % i)
    iv_prim = ival_eval(prim)
    print("E4 t2 = r root in (%.4f, %.4f); t1 in %s; s in %s; A in [%.4f, %.4f]"
          % (LO, HI, (float(iv_t1[0]), float(iv_t1[1])), (float(iv_s[0]), float(iv_s[1])),
             float(iv_A[0]), float(iv_A[1])))
    print("E4 weights in [%.4f, %.4f] / [%.4f, %.4f] / [%.4f, %.4f]; U(5/4) in [%.9f, %.9f]"
          % (float(ival_eval(w[0])[0]), float(ival_eval(w[0])[1]),
             float(ival_eval(w[1])[0]), float(ival_eval(w[1])[1]),
             float(ival_eval(w[2])[0]), float(ival_eval(w[2])[1]),
             float(iv_prim[0]), float(iv_prim[1])))
    if not (iv_prim[0] > F(1, 32)):
        fail("E4 does not beat Lobatto")
    print("E4 primal == dual identically: zero duality gap at c = 5/4")
    return prim, interval_of_element(prim)


# ---------- E5: the rational witness of the note, primal and dual taken separately ----------
def e5(u, iv_u):
    t2 = F(87, 200)
    t1p = (t2 - F(1, 2)) / (8 * t2 - 1)          # primal node: moment condition
    if t1p != F(-13, 496):
        fail("E5 primal node")
    nodes = [F(-1, 2), t1p, t2]
    w = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        w.append((F(1, 16) + nodes[j] * nodes[k]) / ((nodes[i] - nodes[j]) * (nodes[i] - nodes[k])))
    moms = [sum(wi * ri ** j for wi, ri in zip(w, nodes)) for j in range(4)]
    if moms != [F(1), F(0), F(1, 16), F(0)]:
        fail("E5 rational primal is not in the moment class: %s" % moms)
    H = w[2] * (t2 - F(1, 4))
    d1 = (1 + t2 - 8 * t2 * t2) / 3             # dual node: tangency condition
    A = (t2 - F(1, 4)) / ((t2 - d1) ** 2 * (t2 + F(1, 2)))
    sc = 2 * d1 - F(1, 2) - 2 * t2
    # coefficient match: p_d(t) - (t-1/4) = A (t-t2)^2 (t-sc)
    if sc >= F(1, 4):
        fail("E5 dual s")
    lhs2 = A * (F(1, 2) - 2 * d1); rhs2 = -A * (2 * t2 + sc)
    lhs0 = A * d1 * d1 / 2 + F(1, 4); rhs0 = -A * t2 * t2 * sc
    if (lhs2, lhs0) != (rhs2, rhs0):
        fail("E5 dual majorant identity")
    Epd = A * ((F(1, 2) - 2 * d1) / 16 + d1 * d1 / 2)
    if not (H > F(1, 32) and H < iv_u[0] and iv_u[1] < Epd):
        fail("E5 bracket: H=%s u_lo=%s u_hi=%s Epd=%s" % (H, iv_u[0], iv_u[1], Epd))
    print("E5 rational primal in M (H=%.13f); dual majorant E[p_d]=%.13f; 1/32 < H < U < E[p_d], width %.2e"
          % (float(H), float(Epd), float(Epd - H)))


def main():
    e1(); e2(); e3()
    u, iv_u = e4()
    e5(u, iv_u)
    print("GF3_BOUNDS_PASS E1_envelope E2_reversal_area E3_c1_gap0 E4_c54_algebraic_gap0_above_1over32 E5_rational_bracket")


if __name__ == "__main__":
    main()
