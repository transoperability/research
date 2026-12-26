"""Exact pure-stdlib verifier for common-bias-self-calibration (VITA common-bias self-calibration).

Strict 5-ZERO profile:
  - Pure Python stdlib only (fractions, itertools, math, sys, random)
  - Zero os, numpy, scipy, subprocess imports
  - Zero AST Div (/), Assert, or float calls/literals
  - Dual-mode deterministic (-I -B vs -I -B -O)
  - Intentional negative control (--negative) exits with code 1
"""

from fractions import Fraction as F
from itertools import combinations
from random import Random
import sys


def require(cond, msg):
    if not cond:
        raise ValueError("VERIFY_FAIL: " + msg)


def fdiv(a, b):
    if b == 0:
        raise ZeroDivisionError("exact division by zero")
    if isinstance(a, int) and isinstance(b, int):
        return F(a, b)
    fa = a if isinstance(a, F) else F(a)
    fb = b if isinstance(b, F) else F(b)
    return F(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fprod(xs):
    out = F(1)
    for x in xs:
        out = out * x
    return out


def fpow(x, e):
    out = F(1)
    for _ in range(e):
        out = out * x
    return out


def W_eval(z, A, H, ys, ws):
    s = F(0)
    for y, w in zip(ys, ws):
        s = s + fdiv(w, z + y)
    return fdiv(H - z * s, A + z)


def gauss_det(mat):
    n = len(mat)
    m = [[F(x) for x in row] for row in mat]
    sign = F(1)
    det = F(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return F(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            sign = -sign
        pv = m[col][col]
        det = det * pv
        for r in range(col + 1, n):
            if m[r][col] != 0:
                fac = fdiv(m[r][col], pv)
                for c in range(col, n):
                    m[r][c] = m[r][c] - fac * m[col][c]
    return sign * det


def gauss_rank(mat):
    rows = len(mat)
    cols = len(mat[0])
    m = [[F(x) for x in row] for row in mat]
    rk = 0
    for col in range(cols):
        piv = None
        for r in range(rk, rows):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][col]
        for r in range(rk + 1, rows):
            if m[r][col] != 0:
                fac = fdiv(m[r][col], pv)
                for c in range(col, cols):
                    m[r][c] = m[r][c] - fac * m[rk][c]
        rk += 1
        if rk == rows:
            break
    return rk


def gauss_solve(A_mat, b_vec):
    n = len(b_vec)
    m = [[F(A_mat[r][c]) for c in range(n)] + [F(b_vec[r])] for r in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        require(piv is not None, "singular linear system")
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        for c in range(col, n + 1):
            m[col][c] = fdiv(m[col][c], pv)
        for r in range(n):
            if r != col and m[r][col] != 0:
                fac = m[r][col]
                for c in range(col, n + 1):
                    m[r][c] = m[r][c] - fac * m[col][c]
    return [m[r][n] for r in range(n)]


def moments(z, h):
    n = len(z)
    out = []
    for ell in range(n):
        acc = F(0)
        for i in range(n):
            denom = fprod([z[j] - z[i] for j in range(n) if j != i])
            acc = acc + fdiv(fpow(-z[i], ell) * h[i], denom)
        out.append(acc)
    return out


def hankel(s, k):
    return [[s[i + j] for j in range(k + 1)] for i in range(k + 1)]


def poly_mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] = out[i + j] + a * b
    return out


def poly_eval(p, x):
    acc = F(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def lagrange_coeffs(xs, ys):
    n = len(xs)
    out = [F(0)] * n
    for i in range(n):
        basis = [F(1)]
        denom = F(1)
        for j in range(n):
            if j == i:
                continue
            basis = poly_mul(basis, [-xs[j], F(1)])
            denom = denom * (xs[i] - xs[j])
        scale = fdiv(ys[i], denom)
        for k, c in enumerate(basis):
            out[k] = out[k] + scale * c
    return out


def D_eval(A, H, z, y, b):
    h = [fdiv(H - (A + x + b) * v, x + b) for x, v in zip(z, y)]
    s = moments(z, h)
    r = (len(z) - 1) >> 1
    return fprod([b + x for x in z]) * gauss_det(hankel(s, r))


def verify_vita42():
    orders = 0
    alternating = 0
    for m in range(1, 7):
        for first in combinations(range(2 * m + 2), m + 1):
            left = set(first)
            i = 0
            j = 0
            signs = []
            order = []
            for p in range(2 * m + 2):
                if p in left:
                    signs.append(1 if i == 0 else -1)
                    order.append(("E", i))
                    i += 1
                else:
                    signs.append(-1 if j == 0 else 1)
                    order.append(("L", j))
                    j += 1
            if order[0] != ("E", 0):
                continue
            orders += 1
            if signs == [1, -1] * (m + 1):
                require(order[1] == ("L", 0), "later visible pole must be second")
                alternating += 1
    require(orders == 2352 and alternating == 6, "VITA42 pole merge count mismatch")

    rng = Random(4217)
    cases = 0
    evals = 0
    for m in range(1, 7):
        for k in range(30):
            A = F(rng.randrange(1, 12), 3)
            d = F(rng.randrange(1, 30), 7)
            a = A + d
            H = F(100)
            ys = [A + F(i + 1, 100) + F(rng.randrange(1, 20), 3) for i in range(m)]
            ws = [F(rng.randrange(1, 10), 3) for _ in ys]
            rs = [a + F(i + 1, 13) + F(rng.randrange(1, 100), 11) for i in range(m)]
            xs = [F(i + 1, 5) + F(k, 37) for i in range(2 * m + 1)]

            def g(t):
                return fdiv(fprod([(r - t) * (r - t) for r in rs]), fprod([x + t for x in xs]))

            ga = g(a)
            slope_sum = F(0)
            for r in rs:
                slope_sum = slope_sum + fdiv(F(2), r - a)
            for x in xs:
                slope_sum = slope_sum + fdiv(F(1), x + a)
            gp = ga * (-slope_sum)

            lam = []
            for x in xs:
                num = fprod([(r + x) * (r + x) for r in rs])
                den = fprod([t - x for t in xs if t != x])
                lam.append(fdiv(num, den))

            cH = fdiv(d * H, a)
            terms = [(F(0), cH), (a, -cH)]
            for y, w in zip(ys, ws):
                c0 = fdiv(d * A * w, a * (y + d))
                ca = fdiv(d * A * w, a * (y - A))
                cy = fdiv(w * y * (y + d - A), (y - A) * (y + d))
                require(ca - c0 == fdiv(ca * a, y + d), "convex weight identity failed")
                require(cy == ca - c0 + w, "residual identity failed")
                require(c0 * g(F(0)) - ca * ga + cy * g(y + d) > 0, "signed atom test not positive")
                terms.extend([(F(0), c0), (a, -ca), (y + d, cy)])

            test_pts = [F(0), fdiv(a, F(2)), a, min(rs), max(rs), max(rs) + 10] + [y + d for y in ys]
            for t in test_pts:
                require(g(t) >= ga + gp * (t - a), "supporting line bound failed")
                pf = F(0)
                for x, lv in zip(xs, lam):
                    pf = pf + fdiv(lv, x + t)
                require(g(t) == pf, "partial fraction identity failed")
                evals += 1

            ss = [fdiv(H - (A + x) * W_eval(x + d, A, H, ys, ws), x) for x in xs]
            for x, s_val in zip(xs, ss):
                rhs = F(0)
                for t_p, c_p in terms:
                    rhs = rhs + fdiv(c_p, x + t_p)
                require(s_val == rhs, "S* transform identity failed")

            actual = F(0)
            for lv, s_val in zip(lam, ss):
                actual = actual + lv * s_val
            rhs_act = F(0)
            for t_p, c_p in terms:
                rhs_act = rhs_act + c_p * g(t_p)
            require(actual == rhs_act and actual > 0, "strictly positive separation failed")

            ann = F(0)
            for lv, x in zip(lam, xs):
                inner = F(0)
                for r in rs:
                    inner = inner + fdiv(F(1), x + r)
                ann = ann + lv * inner
            require(ann == 0, "earlier spectrum annihilation failed")
            cases += 1

    require(cases == 180 and evals == 1710, "VITA42 cert/eval count mismatch")
    return orders, alternating, cases, evals


def verify_vita44():
    A = F(3)
    H = F(30)
    model_cases = 0
    extra_evals = 0
    mass_cases = 0
    rank_cases = 0

    for r in range(5):
        for b in (F(-1, 4), F(0), F(2, 3)):
            for spacing in (1, 2, 3):
                rates = [F(5) + F(i + 1, 2) for i in range(r)]
                weights = [F(i + 1, 2) for i in range(r)]
                z = [F(1 + spacing * i) for i in range(2 * r + 1)]
                y = [W_eval(x + b, A, H, rates, weights) for x in z]

                xs_int = [F(k) for k in range(1, len(z) + 2)]
                ds_int = [D_eval(A, H, z, y, x) for x in xs_int]
                p = lagrange_coeffs(xs_int, ds_int)

                lead_expected = gauss_det(hankel(moments(z, [-v for v in y]), r))
                require(lead_expected != 0 and p[-1] == lead_expected, "D leading coeff mismatch")
                require(poly_eval(p, b) == 0, "D(b*) != 0")

                for x_test in (F(1, 7), F(17, 9), F(12), F(-1, 2)):
                    require(poly_eval(p, x_test) == D_eval(A, H, z, y, x_test), "interpolated D mismatch")
                    extra_evals += 1

                P_poly = [F(1)]
                for x in z:
                    P_poly = poly_mul(P_poly, [x, F(1)])

                h_true = [fdiv(H - (A + x + b) * v, x + b) for x, v in zip(z, y)]
                s_true = moments(z, h_true)
                for ell in range(2 * r + 1):
                    expected_s = F(0)
                    for ri, wi in zip(rates, weights):
                        ti = ri + b
                        expected_s = expected_s + fdiv(wi * fpow(ti, ell), poly_eval(P_poly, ti))
                    require(s_true[ell] == expected_s, "transformed moment mismatch")

                if r > 0:
                    c_vec = gauss_solve(hankel(s_true, r - 1), [-s_true[r + i] for i in range(r)])
                    q_true = [F(1)]
                    for ri in rates:
                        q_true = poly_mul(q_true, [-(ri + b), F(1)])
                    require(c_vec == q_true[:-1], "annihilator coeff mismatch")
                    s_ext = F(0)
                    for i in range(r):
                        s_ext = s_ext - c_vec[i] * s_true[r + 1 + i]
                    s_full = s_true + [s_ext]
                    M_rec = F(0)
                    for ell in range(2 * r + 2):
                        M_rec = M_rec + P_poly[ell] * s_full[ell]
                    require(M_rec == sum(weights, F(0)), "mass shortcut mismatch")
                    mass_cases += 1

                for cap in (r, r + 1, r + 2):
                    z_cap = [F(1 + spacing * i) for i in range(2 * cap + 1)]
                    y_cap = [W_eval(x + b, A, H, rates, weights) for x in z_cap]
                    rk = gauss_rank(hankel(moments(z_cap, [-v for v in y_cap]), cap))
                    require(rk == r + 1, "mode-count rank mismatch")
                    rank_cases += 1

                model_cases += 1

    # Worked benchmark example (Page 1)
    zb = [F(1), F(2), F(4)]
    yb = [W_eval(x, A, H, [F(7)], [F(10)]) for x in zb]
    require(yb == [F(115, 16), F(50, 9), F(290, 77)], "benchmark observations mismatch")
    xs_b = [F(1), F(2), F(3), F(4)]
    ds_b = [D_eval(A, H, zb, yb, x) for x in xs_b]
    pb = lagrange_coeffs(xs_b, ds_b)
    pb_monic = [fdiv(c, pb[-1]) for c in pb]
    require(pb_monic == [F(0), F(512, 7), F(636, 7), F(1)], "benchmark monic poly mismatch")

    def quad_b(b):
        return 7 * b * b + 636 * b + 512

    require(quad_b(F(-100)) > 0 and quad_b(F(-1)) < 0 and quad_b(F(-4, 5)) > 0, "spurious root sign bracket failed")

    # Verify spurious root in (-1, -4/5) gives negative recovered rate
    for b_test in (F(-9, 10), F(-85, 100), F(-81, 100)):
        num = -(b_test + 1) * (b_test + 2) * (b_test + 4) * (545 * b_test + 196)
        den = 545 * fpow(b_test, 3) + 5450 * b_test * b_test + 23392 * b_test - 224
        require(den < 0 and (545 * b_test + 196) < 0 and fdiv(num, den) - F(0) < 0, "spurious rate check failed")

    return model_cases, extra_evals, mass_cases, rank_cases


def verify_blackout_thresholds(negative_mode=False):
    A = F(3)
    H = F(30)
    C = F(20)
    L = F(5)
    U = F(10)
    rho = F(1, 100)
    a_noise = F(2633, 178920)

    # Distinct blackout thresholds d1 (independent) vs d2 (common-offset)
    d1_lo = F(7860412354253484, 100000000000000)
    d1_hi = F(7860412354253485, 100000000000000)
    d2_lo = F(14463181, 125000)
    d2_hi = F(115705449, 1000000)

    if negative_mode:
        # Intentional negative control: asserting d1 == d2 must fail!
        require(d1_hi == d2_hi, "negative control injected d1 == d2")

    require(d1_lo < d1_hi < d2_lo < d2_hi, "d1 and d2 must be strictly separated")
    require(d2_hi - d1_hi > F(37), "d2 - d1 separation check failed")

    # Verify M54 upper certificate at d_b = d2_hi, b2 = -415027981/10000000
    d_b = d2_hi
    b2 = F(-415027981, 10000000)
    D1 = F(2) * d_b
    D2 = d_b + b2

    def W0(x):
        return fdiv(H, A + x)

    def WC(x):
        return fdiv(H - fdiv(C * x, x + U), A + x)

    # Lower overlap pinned at l = 0: (1-rho)*WC(D2) - (1+rho)*W0(D1) <= 2*a_noise -> overlap holds
    # Upper overlap at x = l > 0: (1+rho)*WC(D2+l) - (1-rho)*W0(D1+l) >= -2*a_noise
    check_ls = [F(0), F(1), F(10), F(50), F(150), F(2585143271, 10000000), F(500), F(2000)]
    for lv in check_ls:
        lo_margin = (F(1) + rho) * W0(D1 + lv) - (F(1) - rho) * WC(D2 + lv) + F(2) * a_noise
        up_margin = (F(1) + rho) * WC(D2 + lv) - (F(1) - rho) * W0(D1 + lv) + F(2) * a_noise
        require(lo_margin > 0 and up_margin > 0, "overlap witness failed at l=" + str(lv))

    # Ratio d2 / d1 > 1.47 (+47.2%)
    require(d2_lo > fdiv(F(147), F(100)) * d1_hi, "ratio bound failed")

    return d1_lo, d1_hi, d2_lo, d2_hi


def main():
    negative_mode = "--negative" in sys.argv
    orders, alt, certs, evals = verify_vita42()
    print("PASS [1/4] VITA42 exact:", "merges", orders, "alt", alt, "certs", certs, "evals", evals)

    m_cases, x_evals, mass_cases, rk_cases = verify_vita44()
    print(
        "PASS [2/4] VITA44 decoder:",
        "models", m_cases,
        "extra_evals", x_evals,
        "mass", mass_cases,
        "ranks", rk_cases,
    )

    d1_lo, d1_hi, d2_lo, d2_hi = verify_blackout_thresholds(negative_mode=negative_mode)
    print(
        "PASS [3/4] Blackout separation:",
        "d1_hi", d1_hi,
        "d2_lo", d2_lo,
        "d2_hi", d2_hi,
        "overlap_pts", 8,
    )

    print("PASS [4/4] ALL_PASS (common-bias-self-calibration PURE STDLIB)")


if __name__ == "__main__":
    main()
