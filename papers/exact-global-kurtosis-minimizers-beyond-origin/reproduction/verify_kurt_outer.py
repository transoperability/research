import sys
from fractions import Fraction


def eval_phi(a0, a1, beta, a2, a3, t):
    at = t if t >= 0 else -t
    return a0 + a1 * t + beta * at + a2 * t * t + a3 * t * t * t


def run_all(neg_mode=False):
    passed = 0
    total = 0

    def check(name, cond, detail=""):
        nonlocal passed, total
        total += 1
        if cond:
            passed += 1
        else:
            print(f"FAIL {name}: {detail}")

    # Exact rational witnesses (a, b, t_weight) with 0 < a < b < 3a, x = a(3a+b)/(b-a)
    # Weights: p2 = t_weight * a/(a+b), p3 = (1 - t_weight) * a/(a+x), p1 = 1 - p2 - p3
    cases = (
        ("W1", Fraction(1), Fraction(3, 2), Fraction(1, 2)),
        ("W2", Fraction(1), Fraction(2), Fraction(1, 2)),
        ("W3", Fraction(1), Fraction(5, 2), Fraction(1, 2)),
        ("W4", Fraction(2), Fraction(3), Fraction(1, 2)),
        ("W5", Fraction(1), Fraction(2), Fraction(1, 4)),
        ("W6", Fraction(1), Fraction(2), Fraction(3, 4)),
    )

    dual_ok = True
    out_ok = True
    beat_count = 0
    evals = 0
    table_rows = []

    for label, a, b, tw in cases:
        x = a * (Fraction(3) * a + b) / (b - a)
        if not (x > b > a > 0):
            dual_ok = False
        s1 = b + x
        s2 = b * x
        if s2 != a * (s1 + Fraction(3) * a):
            dual_ok = False

        # Exact simplified closed-form dual coefficients
        a0 = -s2 * s2
        a1 = -Fraction(2) * a * a * (s1 + Fraction(4) * a)
        beta = Fraction(2) * a * ((s1 + Fraction(2) * a) ** 2)
        a2 = -(s1 * s1 + Fraction(2) * s2)
        a3 = Fraction(2) * s1

        if not (beta > 0 and a1 < 0 and a0 < 0 and a2 < 0 and a3 > 0):
            dual_ok = False

        # Check exact piecewise-quartic slack across [-3x, 3x]
        M_test = Fraction(3) * x
        for k in range(0, 41):
            u = M_test * Fraction(k, 40)
            sp = u ** 4 - eval_phi(a0, a1, beta, a2, a3, u)
            sn = u ** 4 - eval_phi(a0, a1, beta, a2, a3, -u)
            fp = ((u - b) ** 2) * ((u - x) ** 2)
            fn = ((u - a) ** 2) * ((u + s1 + a) ** 2 + Fraction(4) * a * (s1 + Fraction(2) * a))
            if sp != fp or sn != fn or sp < 0 or sn < 0:
                dual_ok = False
            if (sp == 0) != (u == b or u == x):
                dual_ok = False
            if (sn == 0) != (u == a):
                dual_ok = False
            evals += 1

        # Exact moments and strong duality
        p2 = tw * a / (a + b)
        p3 = (Fraction(1) - tw) * a / (a + x)
        p1 = Fraction(1) - p2 - p3
        if not (p1 > 0 and p2 > 0 and p3 > 0 and p1 + p2 + p3 == 1):
            dual_ok = False
        if (-a) * p1 + b * p2 + x * p3 != 0:
            dual_ok = False

        d = a * p1 + b * p2 + x * p3
        v = a * a * p1 + b * b * p2 + x * x * p3
        gam = ((-a) ** 3) * p1 + (b ** 3) * p2 + (x ** 3) * p3
        k4 = (a ** 4) * p1 + (b ** 4) * p2 + (x ** 4) * p3
        k4_dual = a0 + beta * d + a2 * v + a3 * gam
        if k4 != k4_dual:
            dual_ok = False

        # Out-of-H93 regime check: S^2 > 4(v - d^2)/d^2
        s_sq = (gam * gam) / (v ** 3)
        s_max_sq = (Fraction(4) * (v - d * d)) / (d * d)
        kurt = k4 / (v * v)
        pearson = Fraction(1) + s_sq
        if not (s_sq > s_max_sq):
            out_ok = False
        if kurt > pearson:
            beat_count += 1
        table_rows.append((label, a, b, x, tw, d, v, gam, s_sq, s_max_sq, kurt, pearson))

    check("EXACT_OUTER_DUAL_AND_SLACK", dual_ok, f"evals={evals}")
    check("OUT_OF_H93_AND_BEATS_PEARSON", out_ok and beat_count == len(cases), f"beats={beat_count}/{len(cases)}")

    # Boundary limit check: b = 3a gives x = 3a (2-point law {-a, 3a} on S^2 = 4(v - d^2)/d^2)
    a_bd = Fraction(1)
    b_bd = Fraction(3)
    p1_bd = Fraction(3, 4)
    p2_bd = Fraction(1, 4)
    d_bd = a_bd * p1_bd + b_bd * p2_bd
    v_bd = a_bd * a_bd * p1_bd + b_bd * b_bd * p2_bd
    gam_bd = ((-a_bd) ** 3) * p1_bd + (b_bd ** 3) * p2_bd
    k4_bd = (a_bd ** 4) * p1_bd + (b_bd ** 4) * p2_bd
    s_sq_bd = (gam_bd * gam_bd) / (v_bd ** 3)
    s_max_sq_bd = (Fraction(4) * (v_bd - d_bd * d_bd)) / (d_bd * d_bd)
    kurt_bd = k4_bd / (v_bd * v_bd)
    check(
        "BOUNDARY_MERGE_2PT",
        s_sq_bd == s_max_sq_bd and kurt_bd == Fraction(1) + s_sq_bd and kurt_bd == v_bd / (d_bd * d_bd) + Fraction(3, 4) * s_sq_bd,
        f"s2={s_sq_bd}, smax2={s_max_sq_bd}, kurt={kurt_bd}",
    )

    if neg_mode:
        # Deliberately test the false claim that Pearson bound 1 + S^2 >= Kurt_min on W1
        w1 = table_rows[0]
        ok_neg = w1[11] >= w1[10]
        print(f"NEG_CONTROL_EXPECTED_FAIL={not ok_neg} pearson={w1[11]} kurt={w1[10]}")
        return 0 if ok_neg else 1

    print(f"DUAL_EVALS={evals}")
    print(f"OUT_OF_H93_BEATS={beat_count}/{len(cases)}")
    print(f"BOUNDARY_2PT=S2:{s_sq_bd}_KURT:{kurt_bd}")
    print(f"SUMMARY={passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_all(neg_mode=neg))
