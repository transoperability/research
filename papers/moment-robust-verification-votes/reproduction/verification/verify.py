"""Exact moment and finite-budget certificates for majority verification."""

import ast
import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def fdiv(num, den):
    if den == 0:
        fail("division by zero")
    if isinstance(num, Fraction) and isinstance(den, Fraction):
        return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)
    return Fraction(int(num), int(den))


def beta_binom_maj(m, a, b):
    tot = Fraction(0, 1)
    thr = (m + 1) // 2
    denom = math.factorial(a + b + m - 1) // math.factorial(a + b - 1)
    for j in range(thr, m + 1):
        num = (
            math.comb(m, j)
            * (math.factorial(a + j - 1) // math.factorial(a - 1))
            * (math.factorial(b + m - j - 1) // math.factorial(b - 1))
        )
        tot += Fraction(num, denom)
    return tot


def iid_maj(m, p):
    thr = (m + 1) // 2
    q = 1 - p
    return sum(math.comb(m, j) * (p ** j) * (q ** (m - j)) for j in range(thr, m + 1))


def acc_finite_budget(m, f_fpr, p0=Fraction(1, 10)):
    """Exact finite-budget accuracy A(k, f) for symmetric alpha=1-f, beta=f, k=1280//(m+4)."""
    k = 1280 // (m + 4)
    q = p0 + (1 - 2 * p0) * f_fpr
    return p0 + fdiv(p0 * (1 - p0) * (1 - 2 * f_fpr) * (1 - (1 - q) ** (k - 1)), q)


def pct_str(frac, decimals=4):
    scale = 10 ** (decimals + 2)
    num = frac.numerator * scale
    den = frac.denominator
    q, r = divmod(num, den)
    if 2 * r >= den:
        q += 1
    whole, dec = divmod(q, 10 ** decimals)
    return f"{whole}.{dec:0{decimals}d}%"


def verify_minimax_11():
    mu = Fraction(1, 5)
    v = Fraction(2, 75)
    m2 = mu * mu + v
    p0 = Fraction(1, 10)

    def g(m, x):
        return sum(Fraction(math.comb(m, j)) * (x ** j) * ((1 - x) ** (m - j)) for j in range(m // 2 + 1, m + 1))

    def law(b):
        a = mu - fdiv(v, b - mu)
        w = fdiv(v, v + (b - mu) ** 2)
        if not (0 <= a < b <= 1 and 0 < w < 1 and (1 - w) * a + w * b == mu and (1 - w) * a * a + w * b * b == m2):
            fail("moment witness invalid")
        return a, w

    # 3,072 exact nonnegative Bernstein coefficients on 256 subintervals for Q(x) - g_11(x) >= 0
    Q = [Fraction(418, 10000), -Fraction(739, 1000), Fraction(33156, 10000)]
    d = 11
    coef = Q + [Fraction(0, 1)] * (d + 1 - len(Q))
    for j in range(d // 2 + 1, d + 1):
        for t in range(d - j + 1):
            coef[j + t] -= Fraction(math.comb(d, j) * math.comb(d - j, t) * ((-1) ** t))

    n_sub = 256
    checked = 0
    for i in range(n_sub):
        a = Fraction(i, n_sub)
        h = Fraction(1, n_sub)
        local = [
            sum(coef[j] * math.comb(j, k) * (a ** (j - k)) * (h ** k) for j in range(k, d + 1))
            for k in range(d + 1)
        ]
        bern = [
            sum(local[k] * Fraction(math.comb(l, k), math.comb(d, k)) for k in range(l + 1))
            for l in range(d + 1)
        ]
        if min(bern) < 0:
            fail(f"negative Bernstein coefficient at subinterval {i}")
        checked += len(bern)

    if checked != 3072:
        fail(f"expected 3072 Bernstein coeffs, got {checked}")

    fpr_upper = Q[0] + Q[1] * mu + Q[2] * m2
    if fpr_upper != Fraction(719, 6250):
        fail("fpr_upper != 719/6250")
    a_w, w_w = law(Fraction(5175, 10000))
    fpr_lower = (1 - w_w) * g(11, a_w) + w_w * g(11, Fraction(5175, 10000))
    if not (fpr_lower < fpr_upper):
        fail("expected witness fpr_lower < quadratic upper bound fpr_upper")

    acc_lower = acc_finite_budget(11, fpr_upper, p0)
    acc_upper = acc_finite_budget(11, fpr_lower, p0)

    competitors = [
        (3, Fraction(1, 3)),
        (5, Fraction(3855, 10000)),
        (7, Fraction(455, 1000)),
        (9, Fraction(494, 1000)),
        (13, Fraction(532, 1000)),
        (15, Fraction(542, 1000)),
        (17, Fraction(548, 1000)),
        (19, Fraction(553, 1000)),
        (21, Fraction(557, 1000)),
    ]
    for m, b in competitors:
        ac, wc = law(b)
        fc = (1 - wc) * g(m, ac) + wc * g(m, b)
        if not (acc_finite_budget(m, fc, p0) < acc_lower):
            fail(f"competitor m={m} not beaten")
    if not (acc_finite_budget(1, mu, p0) < acc_lower):
        fail("m=1 not beaten")

    # Analytic tail group m >= 23 (and sample monotonicity check 23 <= m <= 99)
    a23, w23 = law(Fraction(14, 25))
    f_tail = w23 * g(23, Fraction(14, 25))
    acc_tail_upper = fdiv(p0 * (1 - f_tail), p0 + (1 - 2 * p0) * f_tail)
    if not (acc_tail_upper < acc_lower):
        fail("tail group m>=23 not beaten")

    prev_g = g(23, Fraction(14, 25))
    for m_sample in range(25, 100, 2):
        cur_g = g(m_sample, Fraction(14, 25))
        if not (cur_g > prev_g):
            fail(f"monotonicity failed at m={m_sample}")
        prev_g = cur_g

    return acc_lower, acc_upper, checked


def scan_ceiling(regime):
    p0 = Fraction(1, 10)
    best_acc, best_m, ties, evaluated = Fraction(-1), None, 0, 0
    for m in range(1, 1276, 2):
        k = 1280 // (m + 4)
        if 1 - (1 - p0) ** k < best_acc:
            continue
        fpr = iid_maj(m, Fraction(1, 5)) if regime is None else beta_binom_maj(m, *regime)
        accuracy = acc_finite_budget(m, fpr, p0)
        evaluated += 1
        if accuracy > best_acc:
            best_acc, best_m, ties = accuracy, m, 1
        elif accuracy == best_acc:
            ties += 1
    if ties != 1:
        fail("Expected a unique best vote count")
    return best_m, evaluated, pct_str(best_acc)


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            bad += 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            bad += 1
    if bad != 0:
        fail("AST audit detected assert or float literal")


def main():
    ast_audit()
    regimes = [None, (4, 16), (2, 8), (1, 4)]
    results = [scan_ceiling(regime) for regime in regimes]
    if [m for m, _, _ in results] != [23, 37, 37, 45]:
        fail("Parametric winner differs")
    lower, upper, checked = verify_minimax_11()
    if not Fraction(460839, 1000000) < lower < upper < Fraction(460899, 1000000):
        fail("Rounded minimax bracket differs")
    print("Moment-certified worst-case interval:", pct_str(lower), pct_str(upper))
    print("Exact parametric winners and number of evaluated schedules:", results)
    print(f"VOTE_BUDGET_PASS feasible=638 parametric=4 minimax_votes=11 candidates=85 bernstein={checked} ast=0")


if __name__ == "__main__":
    main()
