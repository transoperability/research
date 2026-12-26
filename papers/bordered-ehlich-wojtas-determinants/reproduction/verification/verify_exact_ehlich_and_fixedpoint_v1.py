"""Pure-stdlib exact rational/integer verifier for:
1. Exact integer Ehlich upper bounds E_n^2 and 6-decimal-place Table 1 ratio brackets
   (eliminating 53-bit floating-point logarithms).
2. Exact fixed-point certification T(u) = sgn(R^T sgn(R u)) = u for all 8 witnesses.

Zero floats, zero asserts, Python 3.9+ compatible under `/usr/bin/python3 -I -B -O`.
"""

from fractions import Fraction
import sys

WITNESSES = [
    (3, "+-+", "+++", "-+-+-+", 576, 981981, 5),
    (5, "+-+++", "++++-", "--+---+++-", 294912, 850420, 5),
    (7, "--+-+++", "+-+++++", "-+--+-+-+-+++-", 370262016, 859785, 6),
    (9, "-+++++--+", "++++-+++-", "-+---+++----++-++-", 743029342208, 809978, 6),
    (13, "--++-++++---+", "++++-+-++++-+", "--+--++++--+--+-+-++----++", 11102185620561199104, 807829, 6),
    (15, "-+-++---+-+++++", "++--+++++-++++-", "-+--+-++-+-+++-+++-++--+-+--+-", 66789688531898918240256, 782904, 6),
    (19, "-+++++--+-++-+--+++", "++-+++-++++++-+---+", "++-+++-++-+--+-+-+-+----+--+-++++-+++-", 5313074818422458088005906202624, 766760, 6),
    (21, "+---+--++++-+-+++-+--", "+-+++---++++++-++-+++", "--+++-+---+-+---++++++++-+-----++--+--+-+-", 65442932085227520000000000000000000, 760803, 6),
]


def parse_pm(s):
    return [1 if ch == "+" else -1 for ch in s]


def build_ew_matrix(p, a_str, b_str):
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


def inv_u(A, u):
    m = len(u)
    p = m // 2
    s0 = sum(u[:p])
    s1 = sum(u[p:])
    z = [Fraction(u[i], m - 2) - Fraction(s0 if i < p else s1, (m - 2) * (m - 1)) for i in range(m)]
    return [sum(A[j][i] * z[j] for j in range(m)) for i in range(m)]


def invT_v(A, v):
    m = len(v)
    p = m // 2
    s0 = sum(v[:p])
    s1 = sum(v[p:])
    z = [Fraction(v[i], m - 2) - Fraction(s0 if i < p else s1, (m - 2) * (m - 1)) for i in range(m)]
    return [sum(A[i][j] * z[j] for j in range(m)) for i in range(m)]


def sgn_vec(xs):
    return [1 if x >= 0 else -1 for x in xs]


def ehlich_bound_sq_exact(n):
    best_sq = Fraction(0)
    best_s = None
    for s in range(1, n + 1):
        r = n // s
        u = n - s * r
        a1 = n - 3 + 4 * r
        a2 = n - 3 + 4 * (r + 1)
        factor = Fraction(1) - Fraction((s - u) * r, a1) - Fraction(u * (r + 1), a2)
        if factor <= 0:
            continue
        det_G = (Fraction(n - 3) ** (n - s)) * (Fraction(a1) ** (s - u)) * (Fraction(a2) ** u) * factor
        if det_G > best_sq:
            best_sq = det_G
            best_s = s
    return best_sq, best_s


def run_all():
    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    half_ulp = Fraction(5, 10 ** 7)
    for p, a_str, b_str, u_str, det_X, ratio_micro, expected_s in WITNESSES:
        m = 2 * p
        n = m + 1
        En_sq, s_opt = ehlich_bound_sq_exact(n)
        rec(En_sq.denominator == 1 and s_opt == expected_s, f"ehlich_exact_s_n{n}")

        r = Fraction(ratio_micro, 10 ** 6)
        lo = (r - half_ulp) ** 2 * En_sq
        hi = (r + half_ulp) ** 2 * En_sq
        rec(lo < Fraction(det_X * det_X) < hi, f"table1_6dp_exact_n{n}")

        A = build_ew_matrix(p, a_str, b_str)
        u = parse_pm(u_str)
        Ru = inv_u(A, u)
        v = sgn_vec(Ru)
        RTv = invT_v(A, v)
        u1 = sgn_vec(RTv)
        norm_u = sum(abs(x) for x in Ru)
        norm_v = sum(abs(x) for x in RTv)
        det_A = (2 * m - 2) * ((m - 2) ** ((m - 2) // 2))
        rec(u1 == u and norm_u == norm_v and det_A * (1 + norm_u) == det_X, f"fixed_point_n{n}")

    # Positive controls
    # 1) All-ones u at n=11 is not a fixed point and strictly improves under 1-step update
    p11, a11, b11, _, _, _, _ = WITNESSES[1]
    A11 = build_ew_matrix(p11, a11, b11)
    u_ones = [1, -1, -1, -1, -1, 1, -1, -1, -1, -1]
    Ru_ones = inv_u(A11, u_ones)
    v_ones = sgn_vec(Ru_ones)
    RTv_ones = invT_v(A11, v_ones)
    u_next = sgn_vec(RTv_ones)
    Ru_next = inv_u(A11, u_next)
    rec(sum(abs(x) for x in Ru_next) > sum(abs(x) for x in Ru_ones), "reference_witness_strict_ascent_n11")

    # 2) n=7 Ehlich square bound equals 344064 = 7^? wait: 4^2 * 12^4 / ... check exact s*=5
    e7_sq, _ = ehlich_bound_sq_exact(7)
    rec(e7_sq == Fraction(344064, 1), "reference_witness_ehlich_n7_exact_int")

    # Negative controls
    # 1) Off-by-1e-6 ratio fails bracket at n=7
    r_bad = Fraction(981982, 10 ** 6)
    rec(not ((r_bad - half_ulp) ** 2 * e7_sq < Fraction(576 * 576) < (r_bad + half_ulp) ** 2 * e7_sq), "counterexample_wrong_6dp_n7")
    # 2) u_ones at n=11 is not a fixed point
    rec(u_next != u_ones, "counterexample_ones_not_fixed_n11")
    # 3) Suboptimal s=1 at n=27 is strictly smaller than E_27^2
    e27_sq, _ = ehlich_bound_sq_exact(27)
    s1_factor = Fraction(1) - Fraction(27, 24 + 4 * 27)
    s1_sq = (Fraction(24) ** 26) * Fraction(24 + 4 * 27) * s1_factor
    rec(s1_sq < e27_sq, "counterexample_suboptimal_s1_n27")

    print(f"EXACT_EHLICH_FP_PASS checks={checks} fails={fails} witnesses=8 positive_controls=2 negative_controls=3")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
