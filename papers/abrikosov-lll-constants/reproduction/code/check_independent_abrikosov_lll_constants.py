#!/usr/bin/env python3
"""Independent exact check of the finite constants used with
Q. Cheng, "The Abrikosov ratio in the lowest Landau level: sharp values,
rigidity, and stability", arXiv:2612.12459v1 (numbering as in the PDF).

Python 3 standard library only, exact rational arithmetic, no files written,
no network.  Exit code 0 when every check passes, 1 otherwise.
Use --mutate K (K = 1..5) to break one input on purpose; the run must fail.

Checks
 A  Node set I modulo 36 (Section 4.1): residues of m^2+mn+n^2 mod 4 and
    mod 9, combined by the Chinese remainder theorem.
 B  Proposition 4.3 (p. 13): the fifteen midpoint values L_y, the minimum
    54 and the two coefficients .006*3-.0140109 = .0039891 and
    .006*.054-.00008363 = .00024037.
 C  A sharper rational evaluation of the same midpoints (sine polynomial to
    degree 11, pi > 314159265/10^8): minimum floor(10^5 * quotient) = 5478,
    hence the coefficient 24505/10^8 = 4901/(2*10^7); the gain over
    24037/10^8 is 468/10^8 = 117/(25*10^6), relative 36/1849.  Also checks
    that every near-node table entry of Hypothesis 4.2 still exceeds the new
    coefficient, which the argument of Proposition 4.3 needs.
 D  Lemma 5.9 (p. 30) for d = p prime: the defect E_p(v) computed from the
    definition equals 1 - sum_t |v_t|^4 - sum_y |vhat_y|^4 + tr(rho_K^2)/p.
    The Fourier side is evaluated through autocorrelations, so no roots of
    unity are needed:  sum_y |vhat_y|^4 = (1/p) sum_k c_k c_{-k},
    c_k = sum_t <v_t, v_{t+k}>.
 E  The vector e_0 + (uniform vector), normalised, has
    loss / E_p = (p + sqrt p)/(p - 2) exactly in Q(sqrt p); this is a lower
    bound for any constant C with loss <= C * E_p.
 F  Large-loss bound: E_p >= 2*loss - 1, because sum_t |v_t|^4 <= max_t |v_t|^2
    and likewise on the Fourier side, and tr(rho_K^2) >= 0.
 G  Integer arithmetic of the comparison constants: 2^16 p^4, the floors of
    2^16 p^4 / C and 2^18 p^9 / C, and the hyperbolic label count
    #{(X,Y) mod p^2 : XY = 0} = 3p^2 - 2p.
"""

import sys
from fractions import Fraction as Q

MUTATE = 0


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))
    return bool(cond)


# ---------------------------------------------------------------- A
def node_set_mod36():
    r4 = {(m * m + m * n + n * n) % 4 for m in range(4) for n in range(4)}
    r9 = {(m * m + m * n + n * n) % 9 for m in range(9) for n in range(9)}
    return sorted(x for x in range(36) if x % 4 in r4 and x % 9 in r9), r4, r9


# ---------------------------------------------------------------- B, C
def sine_lower(x, degree):
    """Taylor polynomial of sin ending with a negative term (a lower bound
    for 0 <= x <= pi/2, since the terms then decrease)."""
    total, term, k, sign = Q(0), x, 1, 1
    while k <= degree:
        total += sign * term
        term = term * x * x / ((k + 1) * (k + 2))
        k += 2
        sign = -sign
    assert sign == 1, "degree must end on a subtracted term"
    return total


def midpoint_quotients(I, pi_low, degree):
    nodes = I + [36]
    out = []
    for i in range(len(I)):
        a, c = nodes[i], nodes[i + 1]
        y = Q(a + c, 2)
        prod = Q(1)
        for j in I:
            dist = abs(y - j)
            dj = min(dist, 36 - dist)
            x = pi_low * dj / 36
            # terms decrease when x^2 < 6, true since x <= pi/2
            assert x * x < 6
            val = 2 * sine_lower(x, degree)
            assert val >= 0
            prod *= val * val
        out.append(prod / ((y - a) ** 2))
    return out


def floor_q(q):
    return q.numerator // q.denominator


# ---------------------------------------------------------------- D
def cdot(u, w):  # <u, w> with complex entries given as (re, im) Fractions
    re = sum(a[0] * b[0] + a[1] * b[1] for a, b in zip(u, w))
    im = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(u, w))
    return (re, im)


def defect_direct(V):
    """Sum over X != 0 and t of ||F_X(t) - mean_t F_X||_HS^2, F_X(t) = |v_{t+X}><v_t|."""
    p, r = len(V), len(V[0])
    total = Q(0)
    for X in range(1, p):
        mats = []
        for t in range(p):
            a, b = V[(t + X) % p], V[t]
            mats.append([[(a[i][0] * b[j][0] + a[i][1] * b[j][1],
                           a[i][1] * b[j][0] - a[i][0] * b[j][1]) for j in range(r)] for i in range(r)])
        mean = [[(sum(m[i][j][0] for m in mats) / p, sum(m[i][j][1] for m in mats) / p)
                 for j in range(r)] for i in range(r)]
        for m in mats:
            for i in range(r):
                for j in range(r):
                    dr = m[i][j][0] - mean[i][j][0]
                    di = m[i][j][1] - mean[i][j][1]
                    total += dr * dr + di * di
    return total


def defect_formula(V, tr_sign=1):
    p, r = len(V), len(V[0])
    pt = [cdot(v, v)[0] for v in V]
    s_pos = sum(x * x for x in pt)
    c = [cdot_shift(V, k) for k in range(p)]
    s_four = sum(c[k][0] * c[(-k) % p][0] - c[k][1] * c[(-k) % p][1] for k in range(p)) / p
    rho = [[(sum(V[t][a][0] * V[t][b][0] + V[t][a][1] * V[t][b][1] for t in range(p)),
             sum(V[t][a][1] * V[t][b][0] - V[t][a][0] * V[t][b][1] for t in range(p)))
            for b in range(r)] for a in range(r)]
    tr2 = sum(rho[a][b][0] * rho[b][a][0] - rho[a][b][1] * rho[b][a][1] for a in range(r) for b in range(r))
    return 1 - s_pos - s_four + tr_sign * tr2 / p, pt, s_four


def cdot_shift(V, k):
    p = len(V)
    re, im = Q(0), Q(0)
    for t in range(p):
        x = cdot(V[t], V[(t + k) % p])
        re += x[0]
        im += x[1]
    return (re, im)


def normalise(raw):
    """raw: list (length p) of lists of (re, im) integers."""
    V = [[(Q(a), Q(b)) for a, b in v] for v in raw]
    n2 = sum(cdot(v, v)[0] for v in V)
    # 1/sqrt(n2) may be irrational; every quantity used is quartic in v,
    # so it is divided by n2^2 instead.
    return V, n2


def defect_pair(raw, tr_sign=1):
    """Return (definition value, closed-form value, position masses) for v = raw/|raw|."""
    V, n2 = normalise(raw)
    d = defect_direct(V) / (n2 * n2)
    f_un, pt, _ = defect_formula(V, tr_sign)
    f = 1 - (1 - f_un) / (n2 * n2)
    return d, f, [x / n2 for x in pt]


# ---------------------------------------------------------------- E (Q(sqrt p) arithmetic: a + b*s, s^2 = p)
def qs_mul(p, u, v):
    return (u[0] * v[0] + p * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def qs_inv(p, u):
    n = u[0] * u[0] - p * u[1] * u[1]
    return (u[0] / n, -u[1] / n)


def self_dual_ratio(p):
    one, s = (Q(1), Q(0)), (Q(0), Q(1))
    inv_s = qs_inv(p, s)
    # v = e_0 + u with u_t = 1/s for all t; |v|^2 = 2 + 2/s
    n2 = (Q(2) + 2 * inv_s[0], 2 * inv_s[1])
    inv_n2 = qs_inv(p, n2)
    a0 = (Q(1) + inv_s[0], inv_s[1])                   # amplitude at t = 0
    p0 = qs_mul(p, qs_mul(p, a0, a0), inv_n2)
    p1 = qs_mul(p, (Q(1, p), Q(0)), inv_n2)             # amplitude 1/s elsewhere
    sum_sq = qs_mul(p, p0, p0)
    p1sq = qs_mul(p, p1, p1)
    sum_sq = (sum_sq[0] + (p - 1) * p1sq[0], sum_sq[1] + (p - 1) * p1sq[1])
    # self-dual: the Fourier side has the same distribution; dim K = 1, tr rho^2 = 1
    E = (1 - 2 * sum_sq[0] + Q(1, p), -2 * sum_sq[1])
    loss = (1 - p0[0], -p0[1])
    return qs_mul(p, loss, qs_inv(p, E)), p0


def main(argv):
    global MUTATE
    if "--mutate" in argv:
        MUTATE = int(argv[argv.index("--mutate") + 1])
    ok = True

    # A
    I, r4, r9 = node_set_mod36()
    expect_I = [0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31]
    ok &= check("A node set mod 36", I == expect_I and r4 == {0, 1, 3} and r9 == {0, 1, 3, 4, 7},
                "I=%s" % I)

    # B
    printed = [165, 120, 54, 481, 656, 1118, 337, 3129, 9256, 8189, 19078, 2346, 706, 6804, 14109]
    if MUTATE == 1:
        printed[2] = 55
    quo7 = midpoint_quotients(I, Q(314159, 100000), 7)
    L = [floor_q(1000 * q) for q in quo7]
    ok &= check("B Prop 4.3 midpoint vector equals printed vector", L == printed, "min=%d" % min(L))
    c_far = Q(6, 1000) * Q(min(L), 1000) - Q(8363, 100000000)
    c_mid = Q(6, 1000) * 3 - Q(140109, 10000000)
    four_big = [L[I.index(a)] for a in (13, 16, 19, 21)]  # midpoints 29/2, 35/2, 20, 23
    ok &= check("B coefficients .00024037 and .0039891",
                c_far == Q(24037, 10 ** 8) and c_mid == Q(39891, 10 ** 7) and min(four_big) > 3000,
                "far=%s mid=%s midpoints>3000:%s" % (c_far, c_mid, four_big))

    # C
    pi_low = Q(314159265, 10 ** 8)
    quo11 = midpoint_quotients(I, pi_low, 11)
    L5 = [floor_q(10 ** 5 * q) for q in quo11]
    m5 = min(L5)
    c_new = Q(6, 1000) * Q(m5, 10 ** 5) - Q(8363, 10 ** 8)
    if MUTATE == 2:
        c_new += Q(1, 10 ** 8)
    gain = c_new - Q(24037, 10 ** 8)
    ok &= check("C sharper midpoint minimum 5478 and coefficient 4901/20000000",
                m5 == 5478 and c_new == Q(4901, 20000000) and gain == Q(117, 25000000)
                and gain / Q(24037, 10 ** 8) == Q(36, 1849),
                "min=%d coeff=%s gain=%s rel=%s" % (m5, c_new, gain, gain / Q(24037, 10 ** 8)))
    table = [Q(32, 1000), Q(32, 1000), Q(53652, 10 ** 8), Q(7, 1000), Q(39, 10 ** 5), Q(81, 10 ** 5),
             Q(31, 10 ** 5), Q(81, 10 ** 5), Q(264, 10 ** 5), Q(264, 10 ** 5), Q(374, 10 ** 5),
             Q(374, 10 ** 5), Q(184, 10 ** 5), Q(184, 10 ** 5), Q(184, 10 ** 5), Q(184, 10 ** 5)]
    ok &= check("C every Hypothesis 4.2 table entry exceeds the new coefficient",
                min(table) > c_new, "smallest entry %s" % min(table))
    # upper limit of this route: true sine (pi itself) cannot beat the exact quotient
    ok &= check("C rational midpoint quotients increase with the sharper evaluation",
                all(b >= a for a, b in zip(quo7, quo11)))

    # D
    samples = [
        [[(2, 0), (1, 0)], [(1, 0), (-1, 0)], [(1, 0), (-1, 0)]],                       # p=3
        [[(3, 0), (1, 0)]] + [[(1, 0), (-2, 0)]] * 6,                                     # p=7
        [[(4, 0), (0, 0)]] + [[(1, 0), (1, 0)]] * 6,                                      # p=7
        [[(2, 0), (1, 0)], [(0, 0), (-1, 0)], [(1, 0), (3, 0)]],                        # p=3
        [[(3, 0), (0, 0)], [(1, 0), (2, 0)], [(0, 0), (-1, 0)], [(2, 0), (1, 0)],
         [(-1, 0), (0, 0)], [(0, 0), (1, 0)], [(1, 0), (-2, 0)]],                       # p=7
        [[(1, 2), (0, -1)], [(3, -1), (2, 2)], [(0, 1), (1, 0)], [(-2, 0), (1, 1)],
         [(1, 1), (0, 0)]],                                                              # p=5 complex
        [[(1, -1), (2, 0), (0, 1)], [(0, 2), (1, 1), (-1, 0)], [(2, 1), (0, 0), (1, -2)],
         [(1, 0), (-1, 1), (0, 0)], [(0, 0), (1, 0), (2, 1)], [(1, 1), (0, -1), (1, 0)],
         [(-1, 0), (2, 2), (0, 1)]],                                                     # p=7 complex, dim K=3
    ]
    vals = []
    all_eq = True
    for raw in samples:
        d, f, _ = defect_pair(raw, -1 if MUTATE == 3 else 1)
        all_eq &= (d == f)
        vals.append(d)
    ok &= check("D defect identity on 7 exact vectors (real and complex, dim K = 2, 3)", all_eq,
                "values " + ", ".join(str(v) for v in vals[:3]))
    ok &= check("D the reported values 76/243 and 561/1400 are defects E_p(v), not ratios",
                vals[0] == Q(76, 243) and vals[1] == Q(561, 1400))
    ok &= check("D the reported values 41/96 and 3592/5103 are defects of two other vectors",
                vals[3] == Q(41, 96) and vals[4] == Q(3592, 5103))
    # a character (comb with r = 0) has zero defect
    p = 7
    char_raw = [[(1, 0)] for _ in range(p)]
    d0, _, _ = defect_pair(char_raw)
    ok &= check("D a character comb has defect 0", d0 == 0)

    # stress vectors used for the ratio 84/73 (prime 7, not d = 49)
    stress = [
        [[4, 0], [1, 1], [0, 1], [1, 0], [0, 1], [1, -1], [0, 0]],
        [[1, 1], [1, -1], [1, 1], [0, 1], [1, 0], [0, 0], [0, 0]],
        [[5, 1], [0, 2], [1, 0], [0, 0], [0, 0], [0, 0], [0, 0]],
    ]
    best = Q(0)
    for vec in stress:
        raw = [[(a, 0) for a in v] for v in vec]
        d, f, ptn = defect_pair(raw)
        best = max(best, (1 - max(ptn)) / d)
    ok &= check("D the ratio 84/73 comes from three d = 7 vectors (position-only loss bound)",
                best == Q(84, 73), "max=%s" % best)

    # E
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    good = True
    for p in primes:
        ratio, p0 = self_dual_ratio(p)
        target = (Q(p, p - 2), Q(1, p - 2))
        if MUTATE == 4 and p == 7:
            target = (Q(7, 5), Q(0))
        good &= (ratio == target)
    ok &= check("E self-dual ratio (p + sqrt p)/(p - 2) for 13 primes", good)
    r3 = qs_mul(3, *(2 * [self_dual_ratio(3)[0]]))
    r7 = qs_mul(7, *(2 * [self_dual_ratio(7)[0]]))
    ok &= check("E squares 12 + 6 sqrt3 and (56 + 14 sqrt7)/25",
                r3 == (Q(12), Q(6)) and r7 == (Q(56, 25), Q(14, 25)))
    # (7 + sqrt 7)/5 > 19/10  <=>  sqrt 7 > 5/2  <=>  28 > 25
    ok &= check("E any valid constant at p = 7 is above 19/10 (so C_7 = 1 is false)", 4 * 7 > 25)

    # F
    good = True
    for raw in samples:
        V, n2 = normalise(raw)
        d, f, ptn = defect_pair(raw)
        p = len(V)
        c = [cdot_shift(V, k) for k in range(p)]
        sq4 = sum(c[k][0] * c[(-k) % p][0] - c[k][1] * c[(-k) % p][1] for k in range(p)) / p / (n2 * n2)
        good &= (d >= 1 - sum(x * x for x in ptn) - sq4) and (sum(x * x for x in ptn) <= max(ptn))
    ok &= check("F E_p >= 1 - sum p_t^2 - sum q_y^2 and sum p_t^2 <= max p_t (gives E_p >= 2 loss - 1)", good)

    # G
    g = {}
    for p, C in ((7, 29), (7, 7), (13, 10), (13, 5)):
        g[(p, C)] = ((1 << 16) * p ** 4 // C, (1 << 18) * p ** 9 // C)
    exp_ok = ((1 << 16) * 7 ** 4 == 157351936 and (1 << 16) * 13 ** 4 == 1871773696
              and g[(7, 29)] == (5425928, 364774343220) and g[(7, 7)] == (22478848, 1511207993344)
              and g[(13, 10)] == (187177369, 277990588363571) and g[(13, 5)] == (374354739, 555981176727142))
    if MUTATE == 5:
        exp_ok = exp_ok and g[(7, 29)][1] == 364774343221
    ok &= check("G floors of 2^16 p^4 / C and 2^18 p^9 / C", exp_ok, str(g))
    counts = {}
    for p in (3, 5, 7, 11):
        d = p * p
        counts[p] = sum(1 for X in range(d) for Y in range(d) if (X * Y) % d == 0)
    ok &= check("G #{XY = 0 mod p^2} = 3p^2 - 2p (p = 3, 5, 7, 11); d = 49: 133 + 2268 = 2401",
                all(counts[p] == 3 * p * p - 2 * p for p in counts) and counts[7] == 133
                and 49 * 49 - 133 == 2268, str(counts))

    print("RESULT: " + ("ALL PASS" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
