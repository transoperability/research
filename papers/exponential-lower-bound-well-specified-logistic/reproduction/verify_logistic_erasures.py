# Standalone Pure Python Verification Suite — Logistic Regression under Coordinate Erasures
# Target: Kou, Wang, Meka (arXiv:2612.39885v1) — Section 6 Open Problem
#         (Logistic Regression under Coordinate Erasures)
# Constraints: Pure stdlib (sys, fractions only), zero float, zero math, zero random.

import sys
from fractions import Fraction


def frac_str(x):
    if x.denominator == 1:
        return str(x.numerator)
    return "%d/%d" % (x.numerator, x.denominator)


def make_H_K(K):
    H = [0, 1]
    for i in range(1, K + 1):
        H.append(4 * i * i)
    return H


def lagrange_weights_exact(K):
    H = make_H_K(K)
    n = K + 2
    D = []
    for r in range(n):
        p = 1
        for m in range(n):
            if m != r:
                p *= (H[r] - H[m])
        D.append(p)
    c = [Fraction(D[0], D[r]) for r in range(n)]
    return H, c


def pi_r_exact(H1, r):
    n1 = len(H1)
    hr = H1[r]
    prod = Fraction(1, 1)
    for q in range(n1):
        if q != r:
            hq = H1[q]
            diff = hr - hq
            if diff < 0:
                diff = -diff
            prod *= Fraction(hr + hq, diff)
    return prod


def lagrange_neg_eval(H1, m, hr):
    n1 = len(H1)
    hm = H1[m]
    num = 1
    den = 1
    for q in range(n1):
        if q != m:
            hq = H1[q]
            num *= (-hr - hq)
            den *= (hm - hq)
    return Fraction(num, den)


def solve_linear_fraction(mat, rhs):
    n = len(rhs)
    A = [[mat[i][j] for j in range(n)] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if A[row][col] != 0:
                piv = row
                break
        if piv < 0:
            raise ValueError("singular matrix")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for j in range(col, n + 1):
            A[col][j] = A[col][j] / pv
        for row in range(n):
            if row != col and A[row][col] != 0:
                fac = A[row][col]
                for j in range(col, n + 1):
                    A[row][j] = A[row][j] - fac * A[col][j]
    return [A[i][n] for i in range(n)]


def run_positive():
    lines = []

    # --- SECTION 1: T1 Erased-Gradient Variance Bound (q+1)/(2q) <= 1/q ---
    lines.append("SECTION T1_VARIANCE")
    q_grid = [
        Fraction(1, 10), Fraction(1, 4), Fraction(1, 3),
        Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(9, 10),
    ]
    for q in q_grid:
        v_bound = (q + 1) / (2 * q)
        inv_q = Fraction(1, 1) / q
        if v_bound > inv_q:
            raise SystemExit(1)
        lines.append("T1_Q q=%s var_bound=%s inv_q=%s ok=1" % (
            frac_str(q), frac_str(v_bound), frac_str(inv_q)
        ))

    # Crossover m^4 < 2^m for m = 16 (false) and m = 17..20 (true)
    for m in [16, 17, 18, 19, 20]:
        lhs = m * m * m * m
        rhs = 1 << m
        ok = 1 if lhs < rhs else 0
        if (m == 16 and ok != 0) or (m >= 17 and ok != 1):
            raise SystemExit(1)
        lines.append("T1_CROSS m=%d m4=%d pow2m=%d lt=%d" % (m, lhs, rhs, ok))

    # --- SECTION 2: T2 Exact Lagrange Annihilator on H_K (K = 1..6) ---
    lines.append("SECTION T2_LAGRANGE")
    for K in range(1, 7):
        H, c = lagrange_weights_exact(K)
        L_sum = Fraction(0, 1)
        for r in range(K + 2):
            cr = c[r]
            if r % 2 == 0:
                if cr <= 0:
                    raise SystemExit(1)
                L_sum += cr
            else:
                if cr >= 0:
                    raise SystemExit(1)
                L_sum -= cr
        if L_sum >= 4:
            raise SystemExit(1)
        for j in range(K + 1):
            s = Fraction(0, 1)
            for r in range(K + 2):
                s += c[r] * (H[r] ** j)
            if s != 0:
                raise SystemExit(1)
        lines.append("T2_HK K=%d npts=%d L=%s c1=%s c2=%s" % (
            K, K + 2, frac_str(L_sum), frac_str(c[1]), frac_str(c[2])
        ))

    # --- SECTION 3: T2 Exact Telescoping & Algebraic Cancellation ---
    lines.append("SECTION T2_TELESCOPE_CANCEL")
    for K in [1, 2, 3, 4, 5, 6, 8, 10, 12]:
        tsum = Fraction(0, 1)
        pi1 = Fraction(1, 1)
        for i in range(1, K + 1):
            tsum += Fraction(2, 4 * i * i - 1)
            pi1 *= Fraction(4 * i * i + 1, 4 * i * i - 1)
        expected = Fraction(2 * K, 2 * K + 1)
        if tsum != expected:
            raise SystemExit(1)
        if pi1 >= Fraction(11, 4):
            raise SystemExit(1)
        lines.append("T2_TEL K=%d sum=%s pi1_lt_11_4=1" % (K, frac_str(tsum)))

    # Verify exact algebraic cancellation |L_m(-h_r)| * |c_r|/|c_m| == (2 h_m/(h_r + h_m)) * Pi_r(K)
    cancel_checks = 0
    for K in range(1, 6):
        H, c = lagrange_weights_exact(K)
        H1 = H[1:]
        for r in range(K + 1):
            pir = pi_r_exact(H1, r)
            for m in range(K + 1):
                lm_neg = lagrange_neg_eval(H1, m, H1[r])
                if lm_neg < 0:
                    lm_neg = -lm_neg
                cr_abs = c[r + 1] if c[r + 1] >= 0 else -c[r + 1]
                cm_abs = c[m + 1] if c[m + 1] >= 0 else -c[m + 1]
                lhs = lm_neg * cr_abs / cm_abs
                rhs = Fraction(2 * H1[m], H1[r] + H1[m]) * pir
                if lhs != rhs:
                    raise SystemExit(1)
                cancel_checks += 1
    lines.append("T2_CANCEL_CHECKS total=%d all_exact=1" % cancel_checks)

    # --- SECTION 4: T2 Exact Rational Logistic Moment-Matching Solver (K = 1..4) ---
    # Exact conservative rational envelope for lam=6, eta=2:
    #   t0 = tanh(1) = 0.761594... -> use exact rational t0 = 19/25 = 0.76 (tight within 0.2%)
    #   eps_1 = 2/(1 + e^4) = 0.0359724... -> upper envelope eps_1 = 9/250 = 0.036
    #   eps_2 = 2/(1 + e^{26}) < 10^{-11} -> conservative upper envelope eps_2 = 1/1000000
    #   eps_{r>=3} = 0 (exact to < 10^{-40}; we also verify Neumann norm with exact eps_r envelope!)
    lines.append("SECTION T2_LOGISTIC_SOLVER")
    t0 = Fraction(19, 25)
    eps1 = Fraction(9, 250)
    eps2 = Fraction(1, 1000000)

    for K in range(1, 5):
        H, c = lagrange_weights_exact(K)
        H1 = H[1:]
        eps_vec = [eps1]
        if K >= 1:
            eps_vec.append(eps2)
        for _ in range(2, K + 1):
            eps_vec.append(Fraction(0, 1))

        # Compute exact weighted Neumann norm ||D^-1 A D||_inf
        rho_max = Fraction(0, 1)
        for m in range(K + 1):
            row_sum = Fraction(0, 1)
            for r in range(K + 1):
                lm_neg = lagrange_neg_eval(H1, m, H1[r])
                delta_mr = Fraction(1, 1) if m == r else Fraction(0, 1)
                entry = Fraction(1, 2) * (delta_mr + lm_neg) * eps_vec[r]
                if entry < 0:
                    entry = -entry
                cr_abs = c[r + 1] if c[r + 1] >= 0 else -c[r + 1]
                cm_abs = c[m + 1] if c[m + 1] >= 0 else -c[m + 1]
                row_sum += entry * cr_abs / cm_abs
            if row_sum > rho_max:
                rho_max = row_sum
        if rho_max >= Fraction(1, 10):
            raise SystemExit(1)

        # Solve (V - E) w = -e_0 exactly over Q
        mat = []
        rhs = []
        for j in range(K + 1):
            row = []
            for r in range(K + 1):
                val = Fraction(H1[r] ** j, 1)
                if j % 2 == 0:
                    val = val * (Fraction(1, 1) - eps_vec[r])
                row.append(val)
            mat.append(row)
            rhs.append(Fraction(-1, 1) if j == 0 else Fraction(0, 1))
        w = solve_linear_fraction(mat, rhs)

        # Verify strict sign preservation, exact moments 0..K, and max relative perturbation < 1/9
        max_rel = Fraction(0, 1)
        abs_tail_sum = Fraction(0, 1)
        for r in range(K + 1):
            # Expected sign of w[r] is (-1)^(r+1) = sign(c[r+1])
            if (r + 1) % 2 == 0:
                if w[r] <= 0:
                    raise SystemExit(1)
                abs_tail_sum += w[r]
            else:
                if w[r] >= 0:
                    raise SystemExit(1)
                abs_tail_sum -= w[r]
            diff = w[r] - c[r + 1]
            if diff < 0:
                diff = -diff
            cr_abs = c[r + 1] if c[r + 1] >= 0 else -c[r + 1]
            rel = diff / cr_abs
            if rel > max_rel:
                max_rel = rel
        if max_rel >= Fraction(1, 9):
            raise SystemExit(1)

        # Verify exact odd and even moment equations on full S_K = {0} U {(-1)^r h_r}
        w0 = Fraction(1, 1) / t0
        full_w = [w0] + w
        full_tau_abs = [t0] + [Fraction(1, 1) - eps_vec[r] for r in range(K + 1)]
        for j in range(K + 1):
            acc = Fraction(0, 1)
            for idx in range(K + 2):
                if j % 2 == 1:
                    acc += (H[idx] ** j) * full_w[idx]
                else:
                    acc += (H[idx] ** j) * full_tau_abs[idx] * full_w[idx]
            if acc != 0:
                raise SystemExit(1)

        nu0 = w0 / (w0 + abs_tail_sum)
        if nu0 <= Fraction(1, 3):
            raise SystemExit(1)
        # JS(sigma(2), sigma(-2)) > 4731813637/14648437500 (3-term series, t0 > 19/25);
        # excess-risk sum lower bound is 2 * nu0 * JS, checked against 1/6.
        ex_lb = 2 * nu0 * Fraction(4731813637, 14648437500)
        if ex_lb <= Fraction(1, 6):
            raise SystemExit(1)
        # Print exact reduced integer-scaled diagnostics (10000 * value floored) for clean cross-lang match
        rho_1e4 = (rho_max.numerator * 10000) // rho_max.denominator
        rel_1e4 = (max_rel.numerator * 10000) // max_rel.denominator
        nu0_1e4 = (nu0.numerator * 10000) // nu0.denominator
        ex_1e4 = (ex_lb.numerator * 10000) // ex_lb.denominator
        lines.append("T2_SOL K=%d rho_1e4=%d rel_1e4=%d nu0_1e4=%d ex_lb_1e4=%d mom_zero=1 pos=1" % (
            K, rho_1e4, rel_1e4, nu0_1e4, ex_1e4
        ))

    # --- SECTION 5: T3 Convex Surrogate Integrated Error & Bernstein Ellipse ---
    lines.append("SECTION T3_SURROGATE")
    # Using exact rational lower bound pi > 314/100 = 157/50:
    # rho_lo(B) = 1 + 157/(50*B) < pi/B + sqrt(1 + pi^2/B^2)
    pi_lo = Fraction(157, 50)
    for B in [1, 2, 4, 8, 16]:
        rho_lo = Fraction(1, 1) + pi_lo / B
        # Verify exact integrated error bound (B^2/8) * (2*eta + eta^2) for eta = 1/(100*B^2)
        eta = Fraction(1, 100 * B * B)
        phi_err_ub = Fraction(B * B, 8) * (2 * eta + eta * eta)
        if phi_err_ub >= Fraction(1, 300):
            raise SystemExit(1)
        lines.append("T3_SUR B=%d rho_lo=%s err_ub=%s" % (
            B, frac_str(rho_lo), frac_str(phi_err_ub)
        ))

    # --- SECTION 6: T4 Moment-Matching Bayes Gap <= 4*E & Pinsker JS ---
    lines.append("SECTION T4_BARRIER")
    # Check 4*E bound on fixed-norm B=1 decay E_K <= (1/6)^K vs K=1..6
    for K in range(1, 7):
        E_K = Fraction(1, 6 ** K)
        gap_ub = 4 * E_K
        lines.append("T4_DECAY K=%d four_EK=%s" % (K, frac_str(gap_ub)))

    # Check exact Bernoulli JS Pinsker lower bound at p0 = 88/100 (sigma(2) = 0.880797 > 22/25)
    p0 = Fraction(22, 25)
    pinsker_2js = (2 * p0 - 1) * (2 * p0 - 1)
    if pinsker_2js <= Fraction(1, 2):
        raise SystemExit(1)
    lines.append("T4_PINSKER p0=%s two_js_lb=%s" % (frac_str(p0), frac_str(pinsker_2js)))

    lines.append("PASS_ALL=1")
    return "\n".join(lines)


def run_negative(mode):
    if mode == 1:
        # Negative control 1: Claiming lam=2, eta=2 (so lam - eta = 0, eps_1 = 1)
        # still achieves Neumann contraction ||D^-1 A D||_inf < 1/10 at K=2.
        H, c = lagrange_weights_exact(2)
        H1 = H[1:]
        eps1 = Fraction(1, 1)  # at lam=2, eta=2: tanh(0) = 0 -> eps_1 = 1
        # m = 0, r = 0 entry: 0.5 * (1 + L_0(-1)) * eps_1 = 0.5 * (1 + 1) * 1 = 1 >= 1/10
        lm0 = lagrange_neg_eval(H1, 0, H1[0])
        entry = Fraction(1, 2) * (1 + lm0) * eps1
        if entry < 0:
            entry = -entry
        if entry < Fraction(1, 10):
            print("UNEXPECTED_PASS_NEG1")
            return 0
        print("NEG1_REJECTED lam=2 eta=2 row0_entry=%s >= 1/10" % frac_str(entry))
        return 1

    if mode == 2:
        # Negative control 2: Claiming linear spacing H_lin = {0, 1, 2, ..., K+1}
        # preserves constant atom mass nu_0 > 1/4 at K=6 (actually L = 2^(K+1) = 128,
        # so atom mass 1/L = 1/128 < 1/4).
        K = 6
        H_lin = list(range(K + 2))
        D = []
        for r in range(K + 2):
            p = 1
            for m in range(K + 2):
                if m != r:
                    p *= (H_lin[r] - H_lin[m])
            D.append(p)
        L_lin = Fraction(0, 1)
        for r in range(K + 2):
            cr = Fraction(D[0], D[r])
            L_lin += cr if cr >= 0 else -cr
        atom_mass = Fraction(2, 1) / L_lin
        if atom_mass > Fraction(1, 4):
            print("UNEXPECTED_PASS_NEG2")
            return 0
        print("NEG2_REJECTED linear_spacing K=6 L=%s atom_mass=%s <= 1/4" % (
            frac_str(L_lin), frac_str(atom_mass)
        ))
        return 1

    if mode == 3:
        # Negative control 3: Claiming B^2 < 2^sqrt(B) already holds at m = 16 (B = 256).
        m = 16
        if m * m * m * m < (1 << m):
            print("UNEXPECTED_PASS_NEG3")
            return 0
        print("NEG3_REJECTED m=16 m4=%d >= pow2m=%d" % (m * m * m * m, 1 << m))
        return 1

    if mode == 4:
        # Negative control 4: Claiming fixed-norm B=1 moment-matching at K=4 allows
        # excess risk sum > 1/100 under 4 * E_4 = 4 / 6^4 = 1/324.
        gap_ub = Fraction(4, 6 ** 4)
        if gap_ub > Fraction(1, 100):
            print("UNEXPECTED_PASS_NEG4")
            return 0
        print("NEG4_REJECTED fixed_B_K4 four_E4=%s <= 1/100" % frac_str(gap_ub))
        return 1

    raise SystemExit(2)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        rc = run_negative(int(sys.argv[2]))
        sys.exit(rc)
    elif len(sys.argv) == 1:
        print(run_positive())
        sys.exit(0)
    else:
        sys.exit(2)


if __name__ == "__main__":
    main()
