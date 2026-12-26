"""Exact rational verifier for SELF-24961794-H106 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def p_sym(x, t):
    ax = x if x >= 0 else -x
    return ax * (ax - t) ** 2 * (ax + 2 * t)


def p_sym_expanded(x, t):
    ax = x if x >= 0 else -x
    return x ** 4 - 3 * t * t * x * x + 2 * (t ** 3) * ax


def p_asym(x, L, b3):
    if x >= 0:
        return x * (x - b3) ** 2 * (x + 2 * b3)
    y = -x
    return y * (L - y) * (3 * b3 * b3 - L * L - L * y - y * y)


def p_asym_expanded(x, L, b3):
    if x >= 0:
        return x ** 4 - 3 * b3 * b3 * x * x + 2 * (b3 ** 3) * x
    c_m = 3 * b3 * b3 * L - L ** 3
    return x ** 4 - 3 * b3 * b3 * x * x - c_m * x


def fourth_moment(pts, probs):
    total = Fraction(0)
    for x, p in zip(pts, probs):
        total += p * (x ** 4)
    return total


def check_all(negative=False):
    # Balanced regime cases: d^2 <= v <= L*d, 0 < d < L < M
    bal_cases = [
        (Fraction(1, 2), Fraction(3, 8), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1), Fraction(2)),  # transition v = L*d
        (Fraction(1), Fraction(3, 2), Fraction(2), Fraction(4)),
        (Fraction(1), Fraction(2), Fraction(2), Fraction(4)),        # transition v = L*d
    ]

    # Lower-saturated regime cases: L*d < v <= v_hi = (L+M)*d/2, 0 < d < L < M
    sat_cases = [
        (Fraction(1, 2), Fraction(5, 8), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(5, 2), Fraction(2), Fraction(4)),
        (Fraction(1), Fraction(3), Fraction(2), Fraction(4)),
        (Fraction(1), Fraction(3), Fraction(2), Fraction(5)),
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),
    ]

    bal_ok = 0
    for d, v, L, M in bal_cases:
        t = v / d
        p_pm = d / (2 * t)
        p_0 = 1 - 2 * p_pm
        k4_dir = fourth_moment((-t, Fraction(0), t), (p_pm, p_0, p_pm))
        k4_thm = (v ** 3) / (d ** 2)
        grid_ok = True
        for k in range(-8, 9):
            xk = L * Fraction(k, 8)
            pv = p_sym(xk, t)
            if pv != p_sym_expanded(xk, t) or pv < 0:
                grid_ok = False
        zero_ok = (p_sym(-t, t) == 0 and p_sym(Fraction(0), t) == 0 and p_sym(t, t) == 0)
        if grid_ok and zero_ok and p_0 >= 0 and k4_dir == k4_thm and t <= L:
            bal_ok += 1

    sat_poly_ok = 0
    sat_zero_ok = 0
    sat_bound_ok = 0
    witness_ok = 0
    for d, v, L, M in sat_cases:
        b3 = 2 * v / d - L
        pL = d / (2 * L)
        pb3 = d / (2 * b3)
        p0 = 1 - pL - pb3
        c_m = 3 * b3 * b3 * L - L ** 3

        # 1. Sign & expansion identity on 17 grid points spanning [-L, M]
        grid_ok = True
        for k in range(9):
            xk = -L * Fraction(k, 8)
            if p_asym(xk, L, b3) != p_asym_expanded(xk, L, b3) or p_asym(xk, L, b3) < 0:
                grid_ok = False
        for k in range(9):
            xk = M * Fraction(k, 8)
            if p_asym(xk, L, b3) != p_asym_expanded(xk, L, b3) or p_asym(xk, L, b3) < 0:
                grid_ok = False
        if grid_ok:
            sat_poly_ok += 1

        # 2. Zero set {-L, 0, b3} and strict positivity at -L/2
        if (
            p_asym(-L, L, b3) == 0
            and p_asym(Fraction(0), L, b3) == 0
            and p_asym(b3, L, b3) == 0
            and p_asym(-L / 2, L, b3) > 0
        ):
            sat_zero_ok += 1

        # 3. Exact dual bound == E_{mu_3^L}[X^4] == v^3/d^2 + 3v(v-Ld)^2/d^2 > v^3/d^2
        k4_dir = fourth_moment((-L, Fraction(0), b3), (pL, p0, pb3))
        k4_dual = 3 * b3 * b3 * v - (d / 2) * (2 * (b3 ** 3) + c_m)
        k4_pen = (v ** 3) / (d ** 2) + 3 * v * ((v - L * d) ** 2) / (d ** 2)
        if p0 >= 0 and b3 > L and k4_dir == k4_dual == k4_pen and k4_dir > (v ** 3) / (d ** 2):
            sat_bound_ok += 1

        # 4. Strict dominance over mu_+ (when v < v_hi) or exact equality (when v == v_hi)
        vh = (L + M) * d / 2
        D = 2 * L * M - d * (L + M)
        if D > 0 and v <= vh:
            b = 2 * L * (vh - v) / D
            pM = (d / 2 - (1 - pL) * b) / (M - b)
            pb = 1 - pL - pM
            k4_plus = fourth_moment((-L, b, M), (pL, pb, pM))
            if (v < vh and k4_dir < k4_plus) or (v == vh and k4_dir == k4_plus):
                witness_ok += 1
        else:
            witness_ok += 1

    # C^1 smoothness & second-derivative jump at v = L*d
    c1_ok = 0
    for d, L in [(Fraction(1, 2), Fraction(1)), (Fraction(1), Fraction(2)), (Fraction(3, 2), Fraction(2))]:
        v0 = L * d
        val_l = (v0 ** 3) / (d ** 2)
        val_r = val_l + 3 * v0 * ((v0 - L * d) ** 2) / (d ** 2)
        der_l = 3 * v0 * v0 / (d ** 2)
        der_r = der_l + 3 * ((v0 - L * d) ** 2 + 2 * v0 * (v0 - L * d)) / (d ** 2)
        d2_l = 6 * v0 / (d ** 2)
        d2_r = d2_l + 6 * (2 * v0 - L * d) / (d ** 2)
        if val_l == val_r == (L ** 3) * d and der_l == der_r == 3 * L * L and d2_r == 2 * d2_l:
            c1_ok += 1

    if negative:
        # Negative control: evaluate P_asym(x) to the LEFT of -L (x = -L - 1/2)
        L, b3 = Fraction(1), Fraction(3, 2)
        x_out = -L - Fraction(1, 2)
        val = p_asym(x_out, L, b3)
        print(f"NEGATIVE_TEST_PASYM_OUTSIDE P_asym({x_out})={val} >= 0? {val >= 0}")
        return 1 if not (val >= 0) else 0

    print(f"BALANCED_REGIME_CHECKS={bal_ok}/{len(bal_cases)}")
    print(f"SAT_DUAL_SIGN_CHECKS={sat_poly_ok}/{len(sat_cases)}")
    print(f"SAT_ZERO_SET_CHECKS={sat_zero_ok}/{len(sat_cases)}")
    print(f"SAT_EXACT_BOUND_CHECKS={sat_bound_ok}/{len(sat_cases)}")
    print(f"SAT_WITNESS_CHECKS={witness_ok}/{len(sat_cases)}")
    print(f"C1_TRANSITION_CHECKS={c1_ok}/3")
    total = (
        int(bal_ok == len(bal_cases))
        + int(sat_poly_ok == len(sat_cases))
        + int(sat_zero_ok == len(sat_cases))
        + int(sat_bound_ok == len(sat_cases))
        + int(witness_ok == len(sat_cases))
        + int(c1_ok == 3)
    )
    print(f"SUMMARY={total}/6")
    return 0 if total == 6 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
