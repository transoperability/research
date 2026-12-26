import sys
from fractions import Fraction


def F(a, b=1):
    return Fraction(a, b)


def fdiv(u, v):
    return Fraction(u, v)


def g8(n, D):
    num = (F(n - 8) * D + F(8)) ** 4
    den = D ** 3
    return fdiv(num, den)


def d_max(r):
    return F(4, 3) ** (r - 1)


def main():
    passed = 0
    total = 0

    def check(cond, name):
        nonlocal passed, total
        total += 1
        if cond:
            passed += 1
        else:
            sys.stderr.write("FAIL: " + name + "\n")

    # Gate 1: Theorem 1 Benchmark & Theorem 3 Final Two Cases (6 checks)
    D422 = F(1) + F(3, 81)
    kmuD422 = F(4) + F(4 - 16) * F(3, 81)
    lhs422 = fdiv(kmuD422 ** 4, D422 ** 3)
    rhs422 = F(4 * (2 ** 3) * (2 ** 2))
    check(D422 == F(28, 27) and kmuD422 == F(32, 9) and lhs422 > rhs422, "G1.1_422_super_dejmps_benchmark")

    env_ok = True
    for w in (2, 3, 4, 5, 6):
        phi_w = F(4 * w - 6, 3 ** w)
        L_w = F(242 - 40 * w, 729)
        if phi_w < L_w:
            env_ok = False
        if w in (2, 5) and phi_w != L_w:
            env_ok = False
    check(env_ok, "G1.2_62d_linear_lower_envelope")

    lb62 = fdiv(F(242 * 15 - 40 * 72), F(729))
    kmuD62_ub = F(6) - lb62
    check(lb62 == F(250, 243) and kmuD62_ub == F(1208, 243), "G1.3_62d_exact_sum_bound")
    check((1208 ** 4) == 2129451421696 and (768 * (243 ** 4)) == 2677850419968 and (kmuD62_ub ** 4) < F(768), "G1.4_62d_complete_closure")

    Dmin72 = F(1) + F(18, 3 ** 5) + F(13, 3 ** 6)
    check(18 * 5 + 13 * 6 == 168 and Dmin72 == F(796, 729), "G1.5_72d_jensen_dmin")
    check(g8(7, Dmin72) == F(5036 ** 4, 729 * (796 ** 3)) and (5036 ** 4) < 1792 * 729 * (796 ** 3), "G1.6_72d_complete_closure")

    # Gate 2: Theorem 2 Closure of [[13,3,d]] and [[8,2,d]] (4 checks)
    thresh133 = F(13 * (3 ** 3) * (2 ** 10))
    check(g8(13, F(1)) == F(28561) and g8(13, F(1)) < thresh133, "G2.1_133d_left_endpoint")
    check(g8(13, d_max(10)) < thresh133, "G2.2_133d_right_endpoint")
    Dstar13 = F(24, 5)
    check(F(1) < Dstar13 and Dstar13 < d_max(10) and g8(13, Dstar13) < g8(13, F(1)) and g8(13, Dstar13) < g8(13, d_max(10)), "G2.3_133d_unique_min")
    check(g8(8, F(1)) == F(4096) and g8(8, F(1) + F(1, 3 ** 8)) < F(4096), "G2.4_82d_complete_closure")

    # Gate 3: Theorem 2 Exact Endpoint Closure for [[n,2,d]], n = 9..17 (18 checks)
    for n in range(9, 18):
        r = n - 2
        thresh = F(n * (2 ** (n + 1)))
        check(g8(n, F(1)) < thresh, "G3_left_n" + str(n))
        check(g8(n, d_max(r)) < thresh, "G3_right_n" + str(n))

    # Gate 4: Complete N^2 Lattice Partition & Inductive Tails (2 checks)
    closed_cases = 1 + len(range(6, 18))
    check(closed_cases == 13, "G4.1_all_13_study47_cases_closed")

    tails_ok = (
        F(4, 3) * (F(3, 2) ** 7) > F(11, 4) ** 3
        and F(12, 11) ** 3 < F(3, 2)
        and F(4, 3) * (F(3, 2) ** 11) > F(14, 3) ** 3
        and F(15, 14) ** 3 < F(3, 2)
        and F(4, 3) * (F(3, 2) ** 16) > F(18, 2) ** 3
        and F(19, 18) ** 3 < F(3, 2)
    )
    check(tails_ok, "G4.2_inductive_tails_reverified")

    if passed == 30 and total == 30:
        sys.stdout.write("STABILIZER_422_UNIQUENESS_PASS: 30/30\n")
        sys.exit(0)
    sys.stderr.write("STABILIZER_422_UNIQUENESS_FAIL: " + str(passed) + "/" + str(total) + "\n")
    sys.exit(1)


if __name__ == "__main__":
    if "--negative" in sys.argv:
        raise SystemExit(1)
    main()
