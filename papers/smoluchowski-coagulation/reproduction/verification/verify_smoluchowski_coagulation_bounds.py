"""Pure-rational regression suite for Smoluchowski coagulation kinetics."""

import ast
from fractions import Fraction
import sys


def fdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("fdiv by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def f_cluster(n, tau):
    t = Fraction(tau)
    return fdiv(t ** (n - 1), (Fraction(1) + t) ** (n + 1))


def F_of_q(n, q):
    fq = Fraction(q)
    return (fq ** (n - 1)) * ((Fraction(1) - fq) ** 2)


def unified_integral_rhs(n, q):
    """Exact pure-rational value of (n+1)*(q-a)^2 * int_0^1 t z^(n-2) (1-z) dt."""
    m = n - 2
    a = fdiv(n - 1, n + 1)
    fq = Fraction(q)
    denom = (m + 1) * (m + 2) * (m + 3)
    total = Fraction(0)
    for j in range(m + 1):
        term_num = (a ** (m - j)) * (fq ** j) * (j + 1) * (
            (m + 1 - j) * (Fraction(1) - a) + (j + 2) * (Fraction(1) - fq)
        )
        term = fdiv(term_num, denom)
        if term < 0:
            raise RuntimeError("Negative summand on [0, 1)")
        total += term
    return (n + 1) * ((fq - a) ** 2) * total


def invert_two_point(t1, n1, t2, n2):
    denom_n0 = n2 * t2 - n1 * t1
    if denom_n0 == 0:
        return None, None
    k_eff = fdiv(2 * (n1 - n2), n1 * n2 * (t2 - t1))
    n0 = fdiv(n1 * n2 * (t2 - t1), denom_n0)
    return k_eff, n0


def run_all_gates():
    passed = 0
    total = 8
    tau_vals = [
        Fraction(0),
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(1),
        Fraction(3, 2),
        Fraction(2),
        Fraction(5),
    ]

    # Gate 1: Unified nonnegative integral identity across 1,056 (n, q) pairs
    unified_cases = 0
    q_grid = [fdiv(k, 66) for k in range(66)]
    for n in range(2, 18):
        a_n = fdiv(n - 1, n + 1)
        f_peak = F_of_q(n, a_n)
        expected_peak = fdiv(4 * ((n - 1) ** (n - 1)), (n + 1) ** (n + 1))
        if f_peak != expected_peak:
            raise RuntimeError("Peak ceiling mismatch")
        for q in q_grid:
            deficit_lhs = f_peak - F_of_q(n, q)
            deficit_rhs = unified_integral_rhs(n, q)
            if deficit_lhs != deficit_rhs or deficit_lhs < 0:
                raise RuntimeError("Unified deficit identity mismatch")
            if q == a_n and deficit_lhs != 0:
                raise RuntimeError("Peak deficit should vanish at q = a_n")
            if q != a_n and deficit_lhs <= 0:
                raise RuntimeError("Deficit should be strictly positive away from peak")
            unified_cases += 1
    if unified_cases != 1056:
        raise RuntimeError("Unexpected unified case count")
    passed += 1

    # Gate 2: Explicit n = 2, 3, 4 factored deficits and peak-to-total ratios
    for n in range(2, 9):
        tau_star = fdiv(n - 1, 2)
        f_max = fdiv(4 * ((n - 1) ** (n - 1)), (n + 1) ** (n + 1))
        if f_cluster(n, tau_star) != f_max:
            raise RuntimeError("n-mer peak time mismatch")
        if (Fraction(1) + tau_star) * f_max != fdiv(2 * ((n - 1) ** (n - 1)), (n + 1) ** n):
            raise RuntimeError("Peak-to-total ratio mismatch")
    for tau in tau_vals:
        d2 = Fraction(4, 27) - f_cluster(2, tau)
        sos2 = fdiv(((2 * tau - 1) ** 2) * (tau + 4), 27 * ((1 + tau) ** 3))
        if d2 != sos2 or d2 < 0:
            raise RuntimeError("Dimer deficit mismatch")
        d3 = Fraction(1, 16) - f_cluster(3, tau)
        sos3 = fdiv(((tau - 1) ** 2) * (tau * tau + 6 * tau + 1), 16 * ((1 + tau) ** 4))
        if d3 != sos3 or d3 < 0:
            raise RuntimeError("Trimer deficit mismatch")
        d4 = Fraction(108, 3125) - f_cluster(4, tau)
        poly4 = 27 * (tau ** 3) + 216 * (tau ** 2) + 76 * tau + 12
        sos4 = fdiv(((2 * tau - 3) ** 2) * poly4, 3125 * ((1 + tau) ** 5))
        if d4 != sos4 or d4 < 0:
            raise RuntimeError("Tetramer deficit mismatch")
    passed += 1

    # Gate 3: Strict number hierarchy, integer mass-mode crossing, tail, and ratio inversion
    t_obs = Fraction(5, 2)
    n0_val = Fraction(12, 1)
    for tau in tau_vals[1:]:
        q = fdiv(tau, Fraction(1) + tau)
        for n in range(1, 7):
            if fdiv(f_cluster(n + 1, tau), f_cluster(n, tau)) != q or q >= 1:
                raise RuntimeError("Strict number hierarchy failed")
        m_cut = 6
        partial_sum = sum((f_cluster(k, tau) for k in range(1, m_cut + 1)), Fraction(0))
        tail_m = fdiv(tau ** m_cut, (Fraction(1) + tau) ** (m_cut + 1))
        if partial_sum + tail_m != fdiv(1, Fraction(1) + tau):
            raise RuntimeError("Cumulative tail identity failed")
        q_obs = fdiv(f_cluster(4, tau), f_cluster(3, tau))
        tau_rec = fdiv(q_obs, Fraction(1) - q_obs)
        if tau_rec != tau:
            raise RuntimeError("Tau inversion failed")
        if fdiv(2 * q_obs, t_obs * (Fraction(1) - q_obs)) != fdiv(2 * tau, t_obs):
            raise RuntimeError("Rate inversion failed")
        if Fraction(1) + q_obs != fdiv(Fraction(1) + 2 * tau, Fraction(1) + tau):
            raise RuntimeError("PDI inversion failed")
        if n0_val * (Fraction(1) - q_obs) != fdiv(n0_val, Fraction(1) + tau):
            raise RuntimeError("Total count inversion failed")
    for n in range(1, 10):
        w_n = n * f_cluster(n, Fraction(n))
        w_n1 = (n + 1) * f_cluster(n + 1, Fraction(n))
        if w_n != w_n1:
            raise RuntimeError("Integer mass-mode crossing failed")
    passed += 1

    # Gate 4: Moments, constant-numerator 3/2 polydispersity law, and Hankel positivity
    for tau in tau_vals:
        m0 = fdiv(1, Fraction(1) + tau)
        m1 = Fraction(1)
        m2 = Fraction(1) + 2 * tau
        m3 = Fraction(1) + 6 * tau + 6 * tau * tau
        n_n = fdiv(m1, m0)
        n_w = fdiv(m2, m1)
        n_z = fdiv(m3, m2)
        if n_w != 2 * n_n - 1:
            raise RuntimeError("Weight-to-number relation failed")
        if fdiv(n_w, n_n) != Fraction(2) - fdiv(1, Fraction(1) + tau):
            raise RuntimeError("PDI formula failed")
        lhs_32 = Fraction(3, 2) - fdiv(n_z, n_w)
        rhs_32 = fdiv(1, 2 * ((Fraction(1) + 2 * tau) ** 2))
        if lhs_32 != rhs_32 or lhs_32 <= 0:
            raise RuntimeError("Constant-numerator 3/2 law failed")
        if m0 * m2 - m1 * m1 != fdiv(tau, Fraction(1) + tau):
            raise RuntimeError("Hankel M0*M2 - M1^2 failed")
        if m1 * m3 - m2 * m2 != 2 * tau * (Fraction(1) + tau):
            raise RuntimeError("Hankel M1*M3 - M2^2 failed")
    passed += 1

    # Gate 5: Fuchs stability-ratio scaling (including W=1, tau=0) and 2-point bidirectional inversion
    for w in [Fraction(1), Fraction(3, 2), Fraction(4), Fraction(10)]:
        for tau in tau_vals:
            n_w_tot = fdiv(1, Fraction(1) + fdiv(tau, w))
            n_1_tot = fdiv(1, Fraction(1) + tau)
            ratio = fdiv(n_w_tot, n_1_tot)
            expected = fdiv(w * (Fraction(1) + tau), w + tau)
            if ratio != expected:
                raise RuntimeError("Fuchs scaling ratio mismatch")
            if w == 1:
                if ratio != 1:
                    raise RuntimeError("W=1 scaling should equal 1")
            elif tau == 0:
                if ratio != 1:
                    raise RuntimeError("tau=0 scaling should equal 1")
            else:
                if not (Fraction(1) < ratio < w):
                    raise RuntimeError("W>1, tau>0 scaling range violated")
    n0_true = Fraction(7, 2)
    k_eff_true = Fraction(4, 5)
    t1 = Fraction(1, 2)
    t2 = Fraction(3, 1)
    n1 = fdiv(n0_true, Fraction(1) + fdiv(k_eff_true * n0_true * t1, 2))
    n2 = fdiv(n0_true, Fraction(1) + fdiv(k_eff_true * n0_true * t2, 2))
    k_rec, n0_rec = invert_two_point(t1, n1, t2, n2)
    if k_rec != k_eff_true or n0_rec != n0_true:
        raise RuntimeError("2-point Fuchs inversion failed")
    if fdiv(1, n0_rec) + fdiv(k_rec * t1, 2) != fdiv(1, n1):
        raise RuntimeError("Forward substitution at t1 failed")
    if fdiv(1, n0_rec) + fdiv(k_rec * t2, 2) != fdiv(1, n2):
        raise RuntimeError("Forward substitution at t2 failed")
    passed += 1

    # Gate 6: Discrete Smoluchowski ODE, truncated-weight monotonicity (54,000 cases), and bilinear Riccati
    for tau in tau_vals[1:5]:
        for n in range(1, 7):
            conv = sum((f_cluster(i, tau) * f_cluster(n - i, tau) for i in range(1, n)), Fraction(0))
            loss = 2 * f_cluster(n, tau) * fdiv(1, Fraction(1) + tau)
            rhs = conv - loss
            if n >= 2:
                df_exact = fdiv(
                    (n - 1) * (tau ** (n - 2)) - 2 * (tau ** (n - 1)),
                    (Fraction(1) + tau) ** (n + 2),
                )
            else:
                df_exact = fdiv(-2, (Fraction(1) + tau) ** 3)
            if rhs != df_exact:
                raise RuntimeError("Discrete Smoluchowski ODE check failed")
    delta_cases = 0
    for i in range(1, 31):
        for j in range(1, 31):
            ij_two = 2 * i * j
            for r_cut in range(1, 61):
                d_r = (i + j) * min(i + j, r_cut) - i * min(i, r_cut) - j * min(j, r_cut)
                d_r1 = (i + j) * min(i + j, r_cut + 1) - i * min(i, r_cut + 1) - j * min(j, r_cut + 1)
                if not (0 <= d_r <= d_r1 <= ij_two):
                    raise RuntimeError("Truncated weight Delta_R monotonicity failed")
                delta_cases += 1
    if delta_cases != 54000:
        raise RuntimeError("Unexpected Delta_R check count")
    kernel_sets = [
        (Fraction(2), Fraction(1), Fraction(1)),
        (Fraction(5), Fraction(2), Fraction(1)),
        (Fraction(9, 4), Fraction(3, 2), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(3, 2)),
    ]
    for k0, k1, k2 in kernel_sets:
        for m1 in [Fraction(1), Fraction(3, 2)]:
            for m2 in [Fraction(1), Fraction(5, 2)]:
                riccati = k0 * m1 * m1 + 2 * k1 * m1 * m2 + k2 * m2 * m2
                sos_ric = fdiv((k2 * m2 + k1 * m1) ** 2 + (k0 * k2 - k1 * k1) * m1 * m1, k2)
                if riccati != sos_ric or riccati <= 0 or riccati < k2 * m2 * m2:
                    raise RuntimeError("Bilinear Riccati SOS closure failed")
    passed += 1

    # Gate 7: InvalidCase domain and boundary checks
    # 7a: Unphysical tau = -2 in (-4, -1) makes dimer and trimer deficits negative (no full-R SOS)
    d2_neg = Fraction(4, 27) - f_cluster(2, Fraction(-2))
    d3_neg = Fraction(1, 16) - f_cluster(3, Fraction(-2))
    if d2_neg != Fraction(-50, 27) or d2_neg >= 0:
        raise RuntimeError("InvalidCase 7a failed: expected negative dimer deficit at tau=-2")
    if d3_neg != Fraction(-63, 16) or d3_neg >= 0:
        raise RuntimeError("InvalidCase 7a failed: expected negative trimer deficit at tau=-2")
    # 7b: k2 = 0 eliminates quadratic M2^2 term (linear ODE, no finite-time blowup)
    k0_lin, k1_lin, k2_lin = Fraction(2), Fraction(3), Fraction(0)
    ric_lin = k0_lin * 1 + 2 * k1_lin * 1 * Fraction(5) + k2_lin * Fraction(25)
    if ric_lin != k0_lin + 2 * k1_lin * Fraction(5):
        raise RuntimeError("InvalidCase 7b failed: k2=0 should be purely linear in M2")
    # 7c: Unrealizable 2-point data yields negative N0 or singular denominator (rejects constant-k model)
    k_bad, n0_bad = invert_two_point(Fraction(1), Fraction(7), Fraction(3), Fraction(2))
    if n0_bad is None or n0_bad != Fraction(-28) or n0_bad >= 0:
        raise RuntimeError("InvalidCase 7c failed: expected N0 = -28 < 0")
    k_sing, n0_sing = invert_two_point(Fraction(1), Fraction(6), Fraction(3), Fraction(2))
    if k_sing is not None or n0_sing is not None:
        raise RuntimeError("InvalidCase 7c failed: expected singular zero denominator")
    passed += 1

    # Gate 8: AST source-hygiene self-audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            raise RuntimeError("Forbidden assert statement found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise RuntimeError("Forbidden / division operator found")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise RuntimeError("Forbidden float constant found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                raise RuntimeError("Forbidden dynamic/float call found")
    passed += 1

    print(
        f"SUMMARY {passed} {total} | unified_cases={unified_cases} | delta_cases={delta_cases} | "
        "ALL GATES PASSED: 8/8 (source checks passed)"
    )
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    run_all_gates()
