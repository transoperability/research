"""Exact rational verifier for polynomial approximation bounds and power-utility
consistency in resource-dependent weight-scaled (RDWS) congestion games.

Uses only Python standard library exact rational and integer arithmetic.
Supports standard execution and --negative control mode (exit code 2).
"""

import sys
from fractions import Fraction
from itertools import product


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def h_kernel(d, alpha, xi):
    # h_d(alpha; xi) = (1 - (1 - alpha)^(d+1)) / ((d+1)*alpha) + xi * alpha^d
    num = Fraction(1) - (Fraction(1) - alpha) ** (d + 1)
    return fdiv(num, (d + 1) * alpha) + xi * (alpha ** d)


def check1_polynomial_kernels(negative=False):
    # Quadratic (xi=2/3 -> [3/4, 1], ratio 4/3) and cubic (xi=3/4 -> [14/25, 1], ratio 25/14)
    quad_lo = Fraction(4, 5) if negative else Fraction(3, 4)
    cubic_lo = Fraction(14, 25)
    for k in range(1, 101):
        a = Fraction(k, 100)
        h2 = h_kernel(2, a, Fraction(2, 3))
        if h2 < quad_lo or h2 > Fraction(1, 1):
            return False, f"negative trap caught: h2({a})={h2} outside [{quad_lo}, 1]"
        h3 = h_kernel(3, a, Fraction(3, 4))
        if h3 < cubic_lo or h3 > Fraction(1, 1):
            return False, f"h3({a})={h3} outside [{cubic_lo}, 1]"

    # Exact integer proof of h3(alpha*) = (62 - 13*sqrt(13))/27 > 14/25:
    # 25*(62 - 13*sqrt(13)) > 378  <=>  1172 > 325*sqrt(13)  <=>  1172^2 > 325^2 * 13
    lhs_sq = 1172 * 1172
    rhs_sq = 325 * 325 * 13
    if lhs_sq != 1373584 or rhs_sq != 1373125 or lhs_sq <= rhs_sq:
        return False, f"cubic minimum integer check failed: {lhs_sq} vs {rhs_sq}"

    # Verify sharp kernel constant K3 = 27/(62 - 13*sqrt(13)) rounds to 1.78479:
    # Check 1784785/1000000 < K3 < 1784795/1000000 via exact integer squares
    # K3 > r  <=>  27 > r*(62 - 13*sqrt(13))  <=>  13*r*sqrt(13) > 62*r - 27
    lo_r = Fraction(1784785, 1000000)
    hi_r = Fraction(1784795, 1000000)
    lo_a = 13 * lo_r
    lo_b = 62 * lo_r - 27
    if lo_b <= 0 or 13 * lo_a * lo_a <= lo_b * lo_b:
        return False, "sharp cubic constant lower bracket failed"
    hi_a = 13 * hi_r
    hi_b = 62 * hi_r - 27
    if hi_b <= 0 or 13 * hi_a * hi_a >= hi_b * hi_b:
        return False, "sharp cubic constant upper bracket failed"

    # Minimax check: xi=1/2 has h2(1/2)=17/24 < 3/4, xi=5/6 has ratio h2(1)/h2(3/7) > 4/3
    if h_kernel(2, Fraction(1, 2), Fraction(1, 2)) >= Fraction(3, 4):
        return False, "minimax check failed at xi=1/2"
    r_hi = fdiv(h_kernel(2, Fraction(1, 1), Fraction(5, 6)),
                h_kernel(2, Fraction(3, 7), Fraction(5, 6)))
    if r_hi <= Fraction(4, 3):
        return False, f"minimax check failed at xi=5/6: {r_hi}"
    return True, (
        "h2(2/3) in [3/4,1] (ratio 4/3); h3(3/4) in [14/25,1] "
        "(1172^2=1373584 > 1373125=325^2*13, sharp 1.78479 < 25/14)"
    )


def check2_phi_c_lower_bound_family(negative=False):
    # d=2, L=2 (n=7): player 0 has (4,1), 2 A-anchors (1,5), 4 B-anchors (5,1); c_A=x^2, c_B=4x^2
    d = 2
    L = 2
    weights = [(4, 1)] + [(1, 5)] * L + [(5, 1)] * (L + 2)
    coefs = (1, 4)
    n = len(weights)

    def eval_phi(prof, xi):
        loads = [0, 0]
        sum_w = [0, 0]
        for i, r in enumerate(prof):
            w = weights[i][r]
            loads[r] += w
            sum_w[r] += w ** (d + 1)
        return (
            coefs[0] * (fdiv(loads[0] ** (d + 1), d + 1) + xi * sum_w[0])
            + coefs[1] * (fdiv(loads[1] ** (d + 1), d + 1) + xi * sum_w[1])
        )

    def worst_dev_ratio(prof):
        loads = [0, 0]
        for i, r in enumerate(prof):
            loads[r] += weights[i][r]
        worst = Fraction(1, 1)
        for i, r in enumerate(prof):
            q = 1 - r
            c_cur = weights[i][r] * coefs[r] * (loads[r] ** d)
            c_new = weights[i][q] * coefs[q] * ((loads[q] + weights[i][q]) ** d)
            ratio = fdiv(c_cur, c_new)
            if ratio > worst:
                worst = ratio
        return worst

    best0 = None
    arg0 = []
    best2 = None
    arg2 = []
    for prof in product((0, 1), repeat=n):
        v0 = eval_phi(prof, Fraction(0))
        if best0 is None or v0 < best0:
            best0 = v0
            arg0 = [prof]
        elif v0 == best0:
            arg0.append(prof)
        v2 = eval_phi(prof, Fraction(2, 3))
        if best2 is None or v2 < best2:
            best2 = v2
            arg2 = [prof]
        elif v2 == best2:
            arg2.append(prof)

    if len(arg0) != 1:
        return False, f"expected unique Phi_c minimizer, got {len(arg0)}"
    r0 = worst_dev_ratio(arg0[0])
    r2 = worst_dev_ratio(arg2[0])
    expected_r0 = Fraction(4, 3) if negative else Fraction(36, 25)
    if r0 != expected_r0:
        return False, f"negative trap caught: Phi_c minimizer ratio={r0} != {expected_r0}"
    if r2 != Fraction(1, 1):
        return False, f"Phi^(2/3) minimizer ratio={r2} != 1"

    # Verify Proposition 3 branch inequality Phi_c(L, L+3) > Phi_c(L+4, L+2)
    # at threshold L = 15*d for d = 2..6 in exact integer arithmetic:
    for deg in range(2, 7):
        ell = 15 * deg
        # (d+1) * (Phi_c(L, L+3) - Phi_c(L+4, L+2))
        diff = (
            4 * ((ell + 3) ** (deg + 1) - (ell + 2) ** (deg + 1))
            - ((ell + 4) ** (deg + 1) - ell ** (deg + 1))
        )
        if diff <= 0:
            return False, f"Prop 3 threshold check failed at d={deg}, L={ell}"

    return True, (
        f"d=2,L=2(n=7): Phi_c unique min ratio={r0} (>4/3), "
        f"Phi^(2/3) ratio={r2} (exact PNE); Prop 3 L=15d checks pass (d=2..6)"
    )


def check3_q89_nopne_and_q1_control(negative=False):
    w89 = (
        (569, 116, 66, 1),
        (45, 11, 2474, 53),
        (44, 23, 570, 1),
        (48, 30, 64, 5),
        (282, 11, 68, 2),
        (46, 11, 1430, 1),
    )

    def count_pne(pw, pl):
        cnt = 0
        for prof in product(range(4), repeat=6):
            loads = [0, 0, 0, 0]
            for i, r in enumerate(prof):
                loads[r] += w89[i][r]
            has_dev = False
            for i, r in enumerate(prof):
                wr = w89[i][r]
                lr = loads[r]
                for q in range(4):
                    if q == r:
                        continue
                    wq = w89[i][q]
                    lqn = loads[q] + wq
                    if (wq ** pw) * (lr ** pl) > (wr ** pw) * (lqn ** pl):
                        has_dev = True
                        break
                if has_dev:
                    break
            if not has_dev:
                cnt += 1
        return cnt

    p89 = count_pne(9, 8)
    pq1 = count_pne(1, 1)
    if negative:
        # Perturb: falsely require q=8/9 to have >= 1 PNE
        if p89 == 0:
            return False, "negative trap caught: q=8/9 has 0/4096 PNEs"
        return True, "unexpected"
    if p89 != 0 or pq1 != 1:
        return False, f"unexpected PNE counts q=8/9:{p89}, q=1:{pq1}"
    return True, f"W89 full-availability (4096 profiles): q=8/9 PNE={p89}, q=1 control PNE={pq1}"


def check4_qhalf_cycle_and_q2_nopne(negative=False):
    # q=1/2: 6-step strict improvement cycle (n=4, m=3)
    w_half = (
        (422, 444, 1),
        (1, 30600, 42736),
        (2573, 1, 16784),
        (96, 2132, 1216),
    )
    cyc = (
        ((0, 1, 2, 0), 1, 1, 2),
        ((0, 2, 2, 0), 3, 0, 2),
        ((0, 2, 2, 2), 0, 0, 1),
        ((1, 2, 2, 2), 1, 2, 1),
        ((1, 1, 2, 2), 3, 2, 0),
        ((1, 1, 2, 0), 0, 1, 0),
    )
    for idx, (prof, pl, r1, r2) in enumerate(cyc):
        # Check cycle chaining
        nxt = list(prof)
        nxt[pl] = r2
        if tuple(nxt) != cyc[(idx + 1) % 6][0]:
            return False, f"cycle chaining mismatch at step {idx}"
        loads = [0, 0, 0]
        for i in range(4):
            loads[prof[i]] += w_half[i][prof[i]]
        w1 = w_half[pl][r1]
        w2 = w_half[pl][r2]
        l1 = loads[r1]
        l2n = loads[r2] + w2
        lhs = w2 * w2 * l1
        rhs = w1 * w1 * l2n
        if negative and idx == 2:
            lhs, rhs = rhs, lhs
        if lhs <= rhs:
            return False, f"negative trap caught: q=1/2 cycle step {idx} failed strict improvement"

    # q=2: 0/16 PNEs on restricted strategies S_prop5
    w_q2 = (
        (25, 15, 0, 0),
        (0, 0, 25, 2),
        (0, 10, 15, 0),
        (0, 4, 0, 70),
    )
    s_prop5 = ((0, 1), (2, 3), (1, 2), (1, 3))
    pne_q2 = 0
    for bits in product((0, 1), repeat=4):
        prof = tuple(s_prop5[i][bits[i]] for i in range(4))
        loads = [0, 0, 0, 0]
        for i in range(4):
            loads[prof[i]] += w_q2[i][prof[i]]
        has_dev = False
        for i in range(4):
            ri = prof[i]
            wr = w_q2[i][ri]
            lr = loads[ri]
            for t in s_prop5[i]:
                if t == ri:
                    continue
                wt = w_q2[i][t]
                ltn = loads[t] + wt
                if wt * lr * lr > wr * ltn * ltn:
                    has_dev = True
                    break
            if has_dev:
                break
        if not has_dev:
            pne_q2 += 1
    if pne_q2 != 0:
        return False, f"q=2 PNE count={pne_q2} != 0"
    return True, "q=1/2 6-step improvement cycle verified; q=2 restricted PNE=0/16"


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        negative = True
    elif args == []:
        negative = False
    else:
        print("USAGE: verify_rdws_bounds.py [--negative]")
        return 2

    checks = [
        ("CHECK1_POLY_KERNELS", check1_polynomial_kernels),
        ("CHECK2_PHI_C_LOWER_BOUND", check2_phi_c_lower_bound_family),
        ("CHECK3_Q89_AND_Q1_CONTROL", check3_q89_nopne_and_q1_control),
        ("CHECK4_QHALF_AND_Q2", check4_qhalf_cycle_and_q2_nopne),
    ]

    if not negative:
        passed = 0
        for name, fn in checks:
            ok, msg = fn(negative=False)
            status = "PASS" if ok else "FAIL"
            print(f"{name}: {status} | {msg}")
            if ok:
                passed += 1
        if passed == len(checks):
            print(f"OVERALL: PASS ({passed}/{len(checks)} exact rational checks)")
            return 0
        print(f"OVERALL: FAIL ({passed}/{len(checks)})")
        return 1

    caught = 0
    for name, fn in checks:
        ok, msg = fn(negative=True)
        if not ok:
            print(f"NEGATIVE_{name}: CAUGHT | {msg}")
            caught += 1
        else:
            print(f"NEGATIVE_{name}: MISSED | {msg}")
    if caught == len(checks):
        print(f"NEGATIVE_OVERALL: CAUGHT ({caught}/{len(checks)} traps rejected)")
        return 2
    print(f"NEGATIVE_OVERALL: FAILED ({caught}/{len(checks)} traps rejected)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
