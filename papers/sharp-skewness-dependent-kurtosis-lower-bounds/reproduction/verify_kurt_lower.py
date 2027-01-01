import sys
from fractions import Fraction


def eval_psi(a1, b, a2, a3, t):
    at = t if t >= 0 else -t
    return a1 * t + b * at + a2 * t * t + a3 * t * t * t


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

    # 1. Exact global lower-bound dual certificate across positive and negative skewness, plus unbounded domain checks
    witnesses = (
        (Fraction(1, 2), Fraction(1), Fraction(1, 3)),       # p0 = 1/2, gamma > 0
        (Fraction(2, 5), Fraction(4, 5), Fraction(1, 2)),    # p0 = 1/4, gamma > 0
        (Fraction(3, 4), Fraction(3, 2), Fraction(1, 3)),    # p0 = 1/2, gamma > 0
        (Fraction(1, 2), Fraction(3, 4), Fraction(2, 5)),    # p0 = 1/3, gamma > 0
        (Fraction(1), Fraction(1, 2), Fraction(1, 6)),       # p0 = 1/2, gamma < 0
        (Fraction(3, 5), Fraction(3, 5), Fraction(2, 5)),    # symmetric gamma = 0
        (Fraction(1, 2), Fraction(1), Fraction(2, 3)),       # Pearson boundary p0 = 0
    )

    dual_ok = True
    dual_evals = 0
    for a, x, p1 in witnesses:
        p2 = (a * p1) / x
        p0 = Fraction(1) - p1 - p2
        if p1 <= 0 or p2 <= 0 or p0 < 0 or p1 + p0 + p2 != 1:
            dual_ok = False
        if (-a) * p1 + x * p2 != 0:
            dual_ok = False
        d = a * p1 + x * p2
        v = a * a * p1 + x * x * p2
        gam = ((-a) ** 3) * p1 + (x ** 3) * p2
        k4 = (a ** 4) * p1 + (x ** 4) * p2

        # Closed-form inverse map (d, v, gam) -> (a, x)
        a_inv = v / d - gam / (Fraction(2) * v)
        x_inv = v / d + gam / (Fraction(2) * v)
        if a_inv != a or x_inv != x:
            dual_ok = False

        # Exact dual coefficients
        a1 = ((a - x) * (a * a + Fraction(4) * a * x + x * x)) / Fraction(4)
        beta = -((a + x) ** 3) / Fraction(4)
        a2 = Fraction(3) * a * x
        a3 = (Fraction(3) * (x - a)) / Fraction(2)

        # Moment-form identities
        if beta * d != -(Fraction(2) * (v ** 3)) / (d ** 3) * d:
            dual_ok = False
        if a2 * v != (Fraction(3) * (v ** 3)) / (d * d) - (Fraction(3) * gam * gam) / (Fraction(4) * v):
            dual_ok = False
        if a3 * gam != (Fraction(3) * gam * gam) / (Fraction(2) * v):
            dual_ok = False

        k4_formula = (v ** 3) / (d * d) + (Fraction(3) * gam * gam) / (Fraction(4) * v)
        k4_dual = beta * d + a2 * v + a3 * gam
        if k4 != k4_formula or k4_dual != k4_formula:
            dual_ok = False

        # Exact feasibility inequality gam^2 <= 4 v^3 (v - d^2) / d^2
        s_sq = (gam * gam) / (v ** 3)
        s_max_sq = (Fraction(4) * (v - d * d)) / (d * d)
        if s_sq > s_max_sq:
            dual_ok = False
        if (p0 == 0) != (s_sq == s_max_sq):
            dual_ok = False

        # Exact slack check across [-3 max(a,x), 3 max(a,x)]
        s = (Fraction(3) * a + x) / Fraction(2)
        st = (a + Fraction(3) * x) / Fraction(2)
        M_test = Fraction(3) * (a if a >= x else x)
        for k in range(0, 41):
            u = M_test * Fraction(k, 40)
            sp = u ** 4 - eval_psi(a1, beta, a2, a3, u)
            sn = u ** 4 - eval_psi(a1, beta, a2, a3, -u)
            fp = u * ((u - x) ** 2) * (u + s)
            fn = u * ((u - a) ** 2) * (u + st)
            if sp != fp or sn != fn or sp < 0 or sn < 0:
                dual_ok = False
            if (sp == 0) != (u == 0 or u == x):
                dual_ok = False
            if (sn == 0) != (u == 0 or u == a):
                dual_ok = False
            dual_evals += 1
    check("UNBOUNDED_DUAL_AND_INVERSE", dual_ok, f"evals={dual_evals}")

    # 2. Pearson comparison: strictly beats 1 + S^2 iff v/d^2 - 1 > S^2/4, equals 1 + S^2 at p0 = 0
    pearson_ok = True
    pearson_checks = 0
    beat_count = 0
    for a, x, p1 in witnesses:
        p2 = (a * p1) / x
        p0 = Fraction(1) - p1 - p2
        d = a * p1 + x * p2
        v = a * a * p1 + x * x * p2
        gam = ((-a) ** 3) * p1 + (x ** 3) * p2
        s_sq = (gam * gam) / (v ** 3)
        our_bound = v / (d * d) + Fraction(3, 4) * s_sq
        pearson = Fraction(1) + s_sq
        diff = our_bound - pearson
        if diff != (v / (d * d) - Fraction(1)) - s_sq / Fraction(4):
            pearson_ok = False
        if (p0 > 0) != (diff > 0):
            pearson_ok = False
        if (p0 == 0) != (diff == 0):
            pearson_ok = False
        if diff > 0:
            beat_count += 1
        pearson_checks += 1
    check("PEARSON_COMPARISON", pearson_ok and beat_count == 6, f"checks={pearson_checks}, beats={beat_count}")

    # 3. Concrete strict-improvement witness over Pearson (a, x, p1) = (1/2, 1, 1/3)
    d_w, v_w, gam_w = Fraction(1, 3), Fraction(1, 4), Fraction(1, 8)
    s_sq_w = (gam_w * gam_w) / (v_w ** 3)
    our_w = v_w / (d_w * d_w) + Fraction(3, 4) * s_sq_w
    pear_w = Fraction(1) + s_sq_w
    # Also check a concrete 4-point perturbation preserving (1, 0, d, v, gam) has strictly larger E[X^4]
    # Add small mass at M = 2? Or check direct value at a different feasible law:
    # Take (M, d, v, gam) = (3, 1, 9/4, 27/8) from H87? There v/d^2 = 9/4, S^2 = (27/8)^2 / (9/4)^3 = 1
    h87_law = (
        (Fraction(-1), Fraction(27, 40)),
        (Fraction(3, 2), Fraction(1, 5)),
        (Fraction(3), Fraction(1, 8)),
    )
    mass_87 = sum(w for _, w in h87_law)
    mean_87 = sum(t * w for t, w in h87_law)
    d_87 = sum((t if t >= 0 else -t) * w for t, w in h87_law)
    v_87 = sum(t * t * w for t, w in h87_law)
    gam_87 = sum((t ** 3) * w for t, w in h87_law)
    s_sq_87 = (gam_87 * gam_87) / (v_87 ** 3)
    our_87 = v_87 / (d_87 * d_87) + Fraction(3, 4) * s_sq_87
    pear_87 = Fraction(1) + s_sq_87
    k4_87_law = sum((t ** 4) * w for t, w in h87_law)
    kurt_87_law = k4_87_law / (v_87 * v_87)
    check(
        "CONCRETE_WITNESS_AND_H87_CHECK",
        mass_87 == Fraction(1)
        and mean_87 == Fraction(0)
        and d_87 == Fraction(27, 20)
        and v_87 == Fraction(9, 4)
        and gam_87 == Fraction(27, 8)
        and k4_87_law == Fraction(189, 16)
        and our_w == Fraction(3)
        and pear_w == Fraction(2)
        and s_sq_w == Fraction(1)
        and s_sq_87 == Fraction(1)
        and our_87 == Fraction(643, 324)
        and kurt_87_law == Fraction(7, 3)
        and kurt_87_law > our_87,
        f"our_w={our_w}, pear_w={pear_w}, our_87={our_87}, kurt_87={kurt_87_law}",
    )

    if neg_mode:
        # Deliberately claim Pearson bound 1 + S^2 >= our bound at p0 > 0 (false!)
        ok_neg = pear_w >= our_w
        print(f"NEG_CONTROL_EXPECTED_FAIL={not ok_neg} pear_w={pear_w} our_w={our_w} SUMMARY={passed}/{total}")
        return 0 if ok_neg else 1 if passed == total else 3

    print(f"DUAL_EVALS={dual_evals}")
    print(f"PEARSON_CHECKS={pearson_checks} BEATS={beat_count}")
    print(f"WITNESS_W=S2:{s_sq_w}_OUR:{our_w}_PEARSON:{pear_w}")
    print(f"WITNESS_H87=S2:{s_sq_87}_OUR:{our_87}_PEARSON:{pear_87}_ACTUAL:{kurt_87_law}")
    print(f"SUMMARY={passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        sys.exit(run_all(neg_mode=False))
    elif args == ["--negative"]:
        sys.exit(run_all(neg_mode=True))
    else:
        print(f"ERROR: unknown argument(s): {' '.join(args)}", file=sys.stderr)
        sys.exit(2)
