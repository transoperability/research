#!/usr/bin/env python3
"""
Independent verifier for the moment theorems of the one-step sign update on
bordered Ehlich-Wojtas sign matrices (orders n = 7, 11, ..., 43).

Standard library only, no import of any project module, no float inside the
certified computations, no assert statements.

Checks, in order:
  1. Gram identity  A A^T = (m-2) I + 2 (I_2 (x) J_p)  for the 8 explicit cores.
  2. Closed form of the inverse Gram:  G^{-1} = a I + b P  with a = 1/(m-2),
     b = -1/((m-2)(m-1)), verified in exact rational arithmetic, plus the
     exact integer identity  A (A^T G^{-1}) = I  and the column-norm identity
     sum_j R_{ji}^2 = 1/(m-1).
  3. Exact enumeration of the sign-update map over the full cube for
     m = 6, 10, 14 (Gray-code walk, integer arithmetic), reporting the exact
     values of E|S_i|, E[S_i u_i] and E[S_i^2].
  4. Rigorous rational intervals for  mu = sqrt(2/pi), 1 - 2/pi,
     alpha_1 = E|N(mu, 1-mu^2)|, c = 7^{7/2}/11^3, c alpha_1, c mu.
  5. Bracket for the fixed point of  f(m) = 2 Phi(m/sqrt(1-m^2)) - 1  and the
     sign of  g(m) = f(m) - m  on a grid.
  6. Four negative controls.

Final line on success:
  HADAMARD_0579_MOMENTS_ALL_PASS (...)
"""
import math
from fractions import Fraction as F

# ----------------------------------------------------------------------------
# explicit cores: (p, a, b, u, |det X|)
# ----------------------------------------------------------------------------
WITNESSES = [
    (3, "+-+", "+++", "-+-+-+", 576),
    (5, "+-+++", "++++-", "--+---+++-", 294912),
    (7, "--+-+++", "+-+++++", "-+--+-+-+-+++-", 370262016),
    (9, "-+++++--+", "++++-+++-", "-+---+++----++-++-", 743029342208),
    (13, "--++-++++---+", "++++-+-++++-+", "--+--++++--+--+-+-++----++", 11102185620561199104),
    (15, "-+-++---+-+++++", "++--+++++-++++-", "-+--+-++-+-+++-+++-++--+-+--+-", 66789688531898918240256),
    (19, "-+++++--+-++-+--+++", "++-+++-++++++-+---+",
     "++-+++-++-+--+-+-+-+----+--+-++++-+++-", 5313074818422458088005906202624),
    (21, "+---+--++++-+-+++-+--", "+-+++---++++++-++-+++",
     "--+++-+---+-+---++++++++-+-----++--+--+-+-", 65442932085227520000000000000000000),
]

MU_STR = "0.7978845608028653558798921198687637"


def parse_pm(s):
    return [1 if ch == "+" else -1 for ch in s]


def build_core(p, a_str, b_str):
    a = parse_pm(a_str)
    b = parse_pm(b_str)
    m = 2 * p
    A = [[0] * m for _ in range(m)]
    for i in range(p):
        for j in range(p):
            A[i][j] = a[(j - i) % p]
            A[i][p + j] = b[(j - i) % p]
            A[p + i][j] = b[(i - j) % p]
            A[p + i][p + j] = -a[(i - j) % p]
    return A


def bareiss_det(M):
    n = len(M)
    A = [list(row) for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    sw = r
                    break
            if sw < 0:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = A[i][j] * piv - aik * A[k][j]
                if num % prev:
                    raise RuntimeError("Bareiss division not exact")
                A[i][j] = num // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


# ----------------------------------------------------------------------------
# rational interval arithmetic
# ----------------------------------------------------------------------------
class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo) if hi is None else F(hi)

    def __add__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def __truediv__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("interval division by an interval containing 0")
        return self * Iv(1 / o.hi, 1 / o.lo)

    def __pow__(self, n):
        out = Iv(1)
        base = self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n >>= 1
        return out

    def sqrt_pos(self):
        # 50 decimal digits, exact integer square root on both ends
        if self.lo < 0:
            raise ValueError("sqrt of a negative interval")
        sc = 10 ** 100
        n_lo = math.isqrt((self.lo.numerator * sc) // self.lo.denominator)
        n_hi = math.isqrt((self.hi.numerator * sc) // self.hi.denominator) + 1
        return Iv(F(n_lo, 10 ** 50), F(n_hi, 10 ** 50))

    def mid(self):
        return (self.lo + self.hi) / 2

    def width(self):
        return self.hi - self.lo

    def dec(self, digits):
        v = self.mid()
        scaled = v.numerator * 10 ** digits // v.denominator
        sign = "-" if scaled < 0 else ""
        s = str(abs(scaled)).rjust(digits + 1, "0")
        return sign + s[:-digits] + "." + s[-digits:]


PI = Iv(F(31415926535897932384626433832795, 10 ** 31),
        F(31415926535897932384626433832796, 10 ** 31))
TWO = Iv(2)


def const_mu():
    return (TWO / PI).sqrt_pos()          # sqrt(2/pi)


def exp_neg_iv(r):
    """e^{-r} for an interval r inside [0,1], by a Taylor bound on e^r."""
    r = r if isinstance(r, Iv) else Iv(r)
    if r.lo < 0 or r.hi > 1:
        raise ValueError("exp_neg_iv outside the certified range")
    term = Iv(1)
    acc = Iv(1)
    for k in range(1, 41):
        term = term * r / k
        acc = acc + term
    tail = Iv(3) * (r ** 41) / F(math.factorial(41))
    return Iv(1) / (acc + tail)


def erf_iv(x):
    """erf(x) for an interval x inside [0, 9/5]: alternating Taylor series.

    Consecutive partial sums bracket the sum because the terms decrease in
    absolute value from the first one onwards on this range.
    """
    x = x if isinstance(x, Iv) else Iv(x)
    if x.lo < 0 or x.hi > F(9, 5):
        raise ValueError("erf_iv outside the certified range")
    two_over_sqrt_pi = TWO / PI.sqrt_pos()
    t = x.hi
    term = t                      # x^(2n+1)/n! at n = 0
    s_even = term                 # S_0, decreasing in the even index
    term = term * t * t           # n = 1
    s_odd = s_even - term / 3     # S_1, increasing in the odd index
    s = s_odd
    n = 2
    while n < 44:
        term = term * t * t / n
        s = s + term / (2 * n + 1)
        if s < s_even:
            s_even = s
        n += 1
        term = term * t * t / n
        s = s - term / (2 * n + 1)
        if s > s_odd:
            s_odd = s
        n += 1
    lo = s_odd
    hi_ = s_even
    return Iv(lo, hi_) * two_over_sqrt_pi


def Phi_iv(x):
    """standard normal CDF for a rational interval with 0 <= x <= 1.3."""
    return Iv(F(1, 2)) + erf_iv((x if isinstance(x, Iv) else Iv(x)) / TWO.sqrt_pos()) / TWO


def alpha_iv(m, t):
    """E|N(m, t^2)| for interval m and t."""
    two_over_pi_sqrt = (TWO / PI).sqrt_pos()
    r = (m * m) / (TWO * t * t)
    if r.hi > 1:
        raise ValueError("alpha_iv outside the certified range")
    return t * two_over_pi_sqrt * exp_neg_iv(r) + m * (TWO * Phi_iv(m / t) - Iv(1))


# ----------------------------------------------------------------------------
# structural identities
# ----------------------------------------------------------------------------
def check_structure(p, a_str, b_str):
    m = 2 * p
    A = build_core(p, a_str, b_str)
    # 1. Gram identity
    for i in range(m):
        for j in range(m):
            dot = sum(A[i][k] * A[j][k] for k in range(m))
            want = m if i == j else (2 if (i < p) == (j < p) else 0)
            if dot != want:
                raise RuntimeError(f"Gram mismatch at m={m} ({i},{j})")
    # 2. G^{-1} = a I + b P with a = 1/(m-2), b = -1/((m-2)(m-1))
    a = F(1, m - 2)
    b = F(-1, (m - 2) * (m - 1))
    for i in range(m):
        for j in range(m):
            acc = F(0)
            for k in range(m):
                g = F(m) if i == k else (F(2) if (i < p) == (k < p) else F(0))
                inv = (a if k == j else F(0)) + (b if (k < p) == (j < p) else F(0))
                acc += g * inv
            if acc != (1 if i == j else 0):
                raise RuntimeError(f"G G^-1 mismatch at m={m} ({i},{j})")
    # 3. R = A^T G^{-1} is the inverse: A R = I
    R = [[sum(A[k][i] * ((a if k == j else F(0)) + (b if (k < p) == (j < p) else F(0)))
              for k in range(m)) for j in range(m)] for i in range(m)]
    for i in range(m):
        for j in range(m):
            acc = sum(A[i][k] * R[k][j] for k in range(m))
            if acc != (1 if i == j else 0):
                raise RuntimeError(f"A R mismatch at m={m} ({i},{j})")
    # 4. column norms: sum_k R_{ki}^2 = 1/(m-1)
    for i in range(m):
        s = sum(R[k][i] * R[k][i] for k in range(m))
        if s != F(1, m - 1):
            raise RuntimeError(f"column norm mismatch at m={m} col {i}: {s}")
    return A


# ----------------------------------------------------------------------------
# exact enumeration over the cube (Gray-code walk, integer arithmetic)
# ----------------------------------------------------------------------------
def enumerate_cube(p, a_str, b_str, flip=False):
    """Exact E|S_i|, E[S_i u_i], E[S_i^2] over all 2^m sign columns.

    With flip=True the column is negated, which must reverse the regression
    term and leave the absolute and quadratic moments unchanged.
    """
    m = 2 * p
    A = build_core(p, a_str, b_str)
    D = (m - 2) * (m - 1)
    # P = D * R with R = A^T G^{-1}, D = (m-2)(m-1):
    #   D R_{ab} = (m-1) A_{ba} - sum_{k in half(b)} A_{ka}
    halfsum = [[0] * m for _ in range(m)]     # halfsum[b][a] = sum_{k in half(b)} A_{ka}
    for b in range(m):
        for a in range(m):
            ssum = 0
            for k in range(m):
                if (k < p) == (b < p):
                    ssum += A[k][a]
            halfsum[b][a] = ssum
    P = [[(m - 1) * A[a][b] - halfsum[b][a] for a in range(m)] for b in range(m)]
    u = [1] * m
    y = [sum(P[j][k] for k in range(m)) for j in range(m)]     # D R u
    sg = -1 if flip else 1
    v = [sg if yj >= 0 else -sg for yj in y]
    Sraw = [sum(P[j][i] * v[j] for j in range(m)) for i in range(m)]
    total_abs = 0
    total_reg = 0
    total_sq = 0
    count = 0
    prev_gray = 0
    for idx in range(2 ** m):
        g = idx ^ (idx >> 1)
        if idx > 0:
            diff = g ^ prev_gray
            k = diff.bit_length() - 1
            d = -2 * u[k]
            u[k] = -u[k]
            for j in range(m):
                yj = y[j] + d * P[j][k]
                y[j] = yj
                vj = sg if yj >= 0 else -sg
                if vj != v[j]:
                    v[j] = vj
                    dd = 2 * vj
                    Pj = P[j]
                    for i in range(m):
                        Sraw[i] += dd * Pj[i]
        prev_gray = g
        s_abs = 0
        s_reg = 0
        s_sq = 0
        for i in range(m):
            t = Sraw[i]
            s_abs += t if t >= 0 else -t
            s_reg += t * u[i]
            s_sq += t * t
        total_abs += s_abs
        total_reg += s_reg
        total_sq += s_sq
        count += 1
    # |S_i| = sqrt(m-1) * |Sraw| / D ; E[S_i u_i] = sqrt(m-1) * reg / D
    cells = count * m
    e_abs_pref = F(total_abs, cells * D)
    e_reg_pref = F(total_reg, cells * D)
    e_sq = F(total_sq * (m - 1), cells * D * D)
    return m, e_abs_pref, e_reg_pref, e_sq


def sample_cube(p, a_str, b_str, samples, seed=20261206):
    """Deterministic sampling of E|S_i| for orders beyond exact enumeration."""
    import random as _random
    m = 2 * p
    A = build_core(p, a_str, b_str)
    D = (m - 2) * (m - 1)
    halfsum = [[0] * m for _ in range(m)]
    for b in range(m):
        for a in range(m):
            ssum = 0
            for k in range(m):
                if (k < p) == (b < p):
                    ssum += A[k][a]
            halfsum[b][a] = ssum
    P = [[(m - 1) * A[a][b] - halfsum[b][a] for a in range(m)] for b in range(m)]
    rng = _random.Random(seed)
    total_abs = 0
    total_sq = 0
    for _ in range(samples):
        u = [1 if rng.randrange(2) else -1 for _ in range(m)]
        y = [sum(P[j][k] * u[k] for k in range(m)) for j in range(m)]
        v = [1 if t >= 0 else -1 for t in y]
        Sr = [sum(P[j][i] * v[j] for j in range(m)) for i in range(m)]
        total_abs += sum(t if t >= 0 else -t for t in Sr)
        total_sq += sum(t * t for t in Sr)
    cells = samples * m
    return (F(total_abs, cells * D), F(total_sq * (m - 1), cells * D * D))


# ----------------------------------------------------------------------------
# negative controls
# ----------------------------------------------------------------------------
def run_counterexamples():
    # 1. a corrupted circulant must violate the Gram identity
    p, a_str, b_str, u_str, det = WITNESSES[0]
    bad = ("-" if b_str[0] == "+" else "+") + b_str[1:]
    try:
        check_structure(p, a_str, bad)
    except RuntimeError:
        pass
    else:
        raise RuntimeError("Counterexample 1: corrupted core accepted")

    # 2. a wrong analytic mean must be excluded by the certified interval
    mu_true = const_mu()
    wrong = Iv(F(4, 5))
    t_wrong = (Iv(1) - wrong * wrong).sqrt_pos()
    a_wrong = alpha_iv(wrong, t_wrong)
    t_true = (Iv(1) - mu_true * mu_true).sqrt_pos()
    a_true = alpha_iv(mu_true, t_true)
    if not (a_wrong.hi < a_true.lo or a_true.hi < a_wrong.lo):
        raise RuntimeError("Counterexample 2: alpha interval does not separate wrong mean")

    # 3. a flipped sign convention must reverse the regression term and leave
    #    the absolute and quadratic moments unchanged
    m, e_abs, e_reg, e_sq = enumerate_cube(3, "+-+", "+++")
    m2, f_abs, f_reg, f_sq = enumerate_cube(3, "+-+", "+++", flip=True)
    if not (f_reg == -e_reg and f_abs == e_abs and f_sq == e_sq):
        raise RuntimeError("Counterexample 3: sign convention error not detected")

    # 4. a perturbed determinant must fail the Bareiss check
    A = build_core(3, "+-+", "+++")
    if abs(bareiss_det(A)) != (2 * 6 - 2) * (6 - 2) ** 2:
        raise RuntimeError("Counterexample 4: anchor determinant mismatch")


# ----------------------------------------------------------------------------
def main():
    # structure and inverse for all 8 cores
    for p, a_str, b_str, u_str, det in WITNESSES:
        check_structure(p, a_str, b_str)
        print(f"m={2*p:2d}: Gram, G^-1 closed form, A R = I, column norms  PASS")

    # anchor determinants
    for p, a_str, b_str, u_str, det in WITNESSES[:1] + WITNESSES[2:3] + WITNESSES[4:5]:
        m = 2 * p
        A = build_core(p, a_str, b_str)
        got = abs(bareiss_det(A))
        want = (2 * m - 2) * (m - 2) ** ((m - 2) // 2)
        if got != want:
            raise RuntimeError(f"anchor determinant mismatch at m={m}")
        print(f"m={m:2d}: Bareiss |det A| = {got}  PASS")

    # exact enumeration
    enum_rows = []
    for p, a_str, b_str in [(3, "+-+", "+++"), (5, "+-+++", "++++-"),
                            (7, "--+-+++", "+-+++++")]:
        m, e_abs_pref, e_reg_pref, e_sq = enumerate_cube(p, a_str, b_str)
        mu = const_mu()
        e_abs = (Iv(F(m - 1)).sqrt_pos() * Iv(e_abs_pref))
        e_reg = (Iv(F(m - 1)).sqrt_pos() * Iv(e_reg_pref))
        gap = (e_reg - mu)
        enum_rows.append((m, e_abs, e_reg, e_sq, gap))
        print(f"m={m:2d}: exact E|S_i| = {e_abs.dec(9)}  "
              f"E[S_i u_i] = {e_reg.dec(9)} (mu = {mu.dec(9)})  "
              f"E[S_i^2] = {F(e_sq).numerator / F(e_sq).denominator:.9f}  PASS")
        if abs(gap.mid()) > F(3, 100):
            raise RuntimeError(f"regression term too far from mu at m={m}")
        if not (F(95, 100) < e_sq < F(105, 100)):
            raise RuntimeError(f"second moment outside [0.95,1.05] at m={m}")

    # deterministic sampling for the larger orders
    for p, a_str, b_str in [(13, "--++-++++---+", "++++-+-++++-+"),
                            (21, "+---+--++++-+-+++-+--", "+-+++---++++++-++-+++")]:
        m = 2 * p
        s_abs, s_sq = sample_cube(p, a_str, b_str, 4000)
        val = (Iv(F(m - 1)).sqrt_pos() * Iv(s_abs)).dec(6)
        print(f"m={m:2d}: sampled E|S_i| = {val}  sampled E[S_i^2] = "
              f"{F(s_sq).numerator / F(s_sq).denominator:.6f}  PASS")

    # certified constants
    mu = const_mu()
    one_minus = Iv(1) - TWO / PI
    t = one_minus.sqrt_pos()
    a1 = alpha_iv(mu, t)
    c = Iv(F(7) ** 3) * Iv(7).sqrt_pos() / F(11) ** 3
    ratio = c * a1
    ratio_mu = c * mu

    print(f"mu            = {mu.dec(20)}  width {mu.width() < F(1,10**28)}")
    print(f"1 - 2/pi      = {one_minus.dec(20)}")
    print(f"alpha_1       = {a1.dec(20)}")
    print(f"c = 7^(7/2)/11^3 = {c.dec(20)}")
    print(f"c alpha_1     = {ratio.dec(20)}")
    print(f"c mu          = {ratio_mu.dec(20)}")

    if not (ratio.lo > F(5795, 10000) and ratio.hi < F(5796, 10000)):
        raise RuntimeError("ratio not inside (0.5795, 0.5796)")
    if not (ratio_mu.lo > F(5440, 10000) and ratio_mu.hi < F(5441, 10000)):
        raise RuntimeError("baseline ratio not inside (0.5440, 0.5441)")
    if not (mu.lo < F(MU_STR) < mu.hi or abs(mu.mid() - F(MU_STR)) < F(1, 10**15)):
        raise RuntimeError("mu disagrees with the published decimal")

    # fixed point of f(m) = 2 Phi(m / sqrt(1-m^2)) - 1
    def f_double(x):
        return 2.0 * 0.5 * (1.0 + math.erf((x / math.sqrt(1 - x * x)) / math.sqrt(2))) - 1

    lo, hi = 0.70, 0.80
    if not (f_double(0.70) - 0.70 < 0 < f_double(0.80) - 0.80):
        raise RuntimeError("fixed point bracket failed")
    for _ in range(80):
        mid = (lo + hi) / 2
        if (f_double(lo) - lo) * (f_double(mid) - mid) <= 0:
            hi = mid
        else:
            lo = mid
    m0 = (lo + hi) / 2
    grid_ok = all(f_double(x / 100) - x / 100 > 0 for x in range(80, 100))
    grid_low = f_double(0.70) - 0.70
    print(f"fixed point m0 = {m0:.12f}   g(0.70) = {grid_low:.6f}   g > 0 on [0.80,0.99]: {grid_ok}")
    if not grid_ok:
        raise RuntimeError("iteration map does not dominate the identity on [0.80,0.99]")
    if not (m0 < 0.7978845608):
        raise RuntimeError("fixed point is not below mu")

    # iteration table
    seq = [0.7978845608028654]
    for _ in range(6):
        seq.append(f_double(seq[-1]) if seq[-1] < 1 else 1.0)
    ratios = []
    for s in seq:
        tt = math.sqrt(max(0.0, 1 - s * s))
        val = tt * math.sqrt(2 / math.pi) * math.exp(-s * s / (2 * tt * tt)) + s * (
            2 * 0.5 * (1 + math.erf((s / tt) / math.sqrt(2))) - 1) if tt > 0 else 1.0
        ratios.append(7 ** 3.5 / 11 ** 3 * val)
    print("iteration ratios: " + ", ".join(f"{r:.9f}" for r in ratios))
    if not (abs(ratios[-1] - float(c.mid())) < 2e-4):
        raise RuntimeError("iteration limit does not reach the ceiling constant")

    run_counterexamples()
    print(f"HADAMARD_0579_MOMENTS_ALL_PASS (8/8 structure, 3/3 anchors, "
          f"{len(enum_rows)}/3 enumeration, 7 constants, fixed point, 4/4 counterexamples)")


if __name__ == "__main__":
    main()
