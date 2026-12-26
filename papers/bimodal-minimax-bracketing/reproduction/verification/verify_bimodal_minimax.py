"""Pure-rational dual-mode verifier for bimodal scalar local minimax bracketing."""

from fractions import Fraction


def frac_abs(val):
    return -val if val < 0 else val


def frac_inv(val):
    return Fraction(val.denominator, val.numerator)


def half_val(val):
    return val * Fraction(1, 2)


def eval_bimodal(x, y, shift, mode):
    """Return (f, df_dx, df_dy) in exact Fraction arithmetic.

    mode == 'cross': f(x, y) = -(y^2 - 1)^2 + (x - shift)*y + (1/2)*(x - shift)^2
    mode == 'smooth': f(x, y) = -(y^2 - 1)^2 + (1/4)*y + (x - shift)^2
    """
    y2_m1 = y * y - 1
    base = -(y2_m1 * y2_m1)
    dx_s = x - shift
    if mode == "cross":
        f_val = base + dx_s * y + half_val(dx_s * dx_s)
        df_dx = y + dx_s
        df_dy = -4 * y * y2_m1 + dx_s
        return f_val, df_dx, df_dy
    f_val = base + Fraction(1, 4) * y + dx_s * dx_s
    df_dx = 2 * dx_s
    df_dy = -4 * y * y2_m1 + Fraction(1, 4)
    return f_val, df_dx, df_dy


def dyadic_proportion(r):
    """u_r = 1/4 + (2t + 1) / 2^(j+2) for j = floor(log2 r), t = r - 2^j."""
    j = r.bit_length() - 1
    t = r - (1 << j)
    return Fraction(1, 4) + Fraction(2 * t + 1, 1 << (j + 2))


def bisect_inner_step(x, y_lo, y_hi, shift, mode):
    u = half_val(y_lo + y_hi)
    _, _, df_dy = eval_bimodal(x, u, shift, mode)
    if df_dy > 0:
        return u, y_hi
    if df_dy < 0:
        return y_lo, u
    return u, u


def run_bimodal_bracketing(a0, b0, shift, mode, l_x, l_y, stages):
    a = a0
    b = b0
    total_queries = 0
    max_probes = 0
    j1_init = (Fraction(-2, 1), Fraction(-1, 2))
    j2_init = (Fraction(1, 2), Fraction(2, 1))

    for _ in range(stages):
        w = b - a
        probes = []
        s = 1
        next_pow2 = 1
        r_idx = 0
        certified = False
        while not certified:
            if s == next_pow2:
                r_idx += 1
                xk = a + w * dyadic_proportion(r_idx)
                probes.append([xk, j1_init[0], j1_init[1], j2_init[0], j2_init[1]])
                next_pow2 <<= 1
            if len(probes) > max_probes:
                max_probes = len(probes)

            for p in probes:
                xk, y1_lo, y1_hi, y2_lo, y2_hi = p
                y1_lo, y1_hi = bisect_inner_step(xk, y1_lo, y1_hi, shift, mode)
                y2_lo, y2_hi = bisect_inner_step(xk, y2_lo, y2_hi, shift, mode)
                total_queries += 2
                p[1], p[2], p[3], p[4] = y1_lo, y1_hi, y2_lo, y2_hi

                u1 = half_val(y1_lo + y1_hi)
                u2 = half_val(y2_lo + y2_hi)
                rho1 = half_val(y1_hi - y1_lo)
                rho2 = half_val(y2_hi - y2_lo)
                f1, dx1, _ = eval_bimodal(xk, u1, shift, mode)
                f2, dx2, _ = eval_bimodal(xk, u2, shift, mode)
                total_queries += 2

                gap = frac_abs(f1 - f2)
                if gap > l_y * (rho1 + rho2):
                    if f1 > f2:
                        dx_dom, rho_dom = dx1, rho1
                    else:
                        dx_dom, rho_dom = dx2, rho2
                    if frac_abs(dx_dom) > l_x * rho_dom:
                        if dx_dom < 0:
                            new_a, new_b = xk, b
                        else:
                            new_a, new_b = a, xk
                        if (new_b - new_a) * 4 > w * 3:
                            raise RuntimeError("Contraction exceeded 3/4")
                        a, b = new_a, new_b
                        certified = True
                        break
            s += 1
            if s > 256:
                raise RuntimeError("Stage failed to certify")
    return a, b, total_queries, max_probes


def run_verification():
    # L_x = 1 for cross, 2 for smooth; L_y = 25 on [-2, 2] for |shift| <= 1/2
    instances = [
        (Fraction(-1, 2), Fraction(1, 2), Fraction(0, 1), "cross", Fraction(1, 1), Fraction(25, 1)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(1, 5), "cross", Fraction(1, 1), Fraction(25, 1)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 7), "cross", Fraction(1, 1), Fraction(25, 1)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(1, 9), "cross", Fraction(1, 1), Fraction(25, 1)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(0, 1), "smooth", Fraction(2, 1), Fraction(25, 1)),
    ]

    total_q = 0
    worst_probes = 0
    tol = Fraction(1, 4096)

    for a0, b0, shift, mode, lx, ly in instances:
        a, b, q, mp = run_bimodal_bracketing(a0, b0, shift, mode, lx, ly, 36)
        if not (a <= shift <= b):
            raise RuntimeError("Minimizer escaped final bracket")
        if (b - a) > tol:
            raise RuntimeError("Final bracket width exceeded tolerance")
        total_q += q
        if mp > worst_probes:
            worst_probes = mp

    # Negative control 1: Naive single-bracket bisection on J = [-2, 2] at x = 1/4 (shift = 0)
    # True dominant branch at x = 1/4 is b2 > 0 (G'(1/4) > 0), but midpoint y = 0 has df_dy > 0,
    # and the first step moves to [0, 2]; whereas at x = -1/4, midpoint y = 0 has df_dy = -1/4 < 0,
    # moving to [-2, 0] (lucky), while for shift = 0, x = 0, y = 0 has df_dy = 0 (interior local min!).
    _, _, df_dy_min = eval_bimodal(Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), "cross")
    if df_dy_min != 0:
        raise RuntimeError("Negative control 1 failed: expected unstable zero at y=0")

    # Negative control 2: Gradient-only ambiguity with local constant shift phi(y)=1 on J2
    # At x = 1/10 (shift = 0), exact maximizers are in J1 and J2; adding +1 to J2 preserves
    # all partial derivatives on J1 and J2 neighborhoods while flipping dominant branch at x = -1/10.
    f1_neg, dx1_neg, _ = eval_bimodal(Fraction(-1, 10), Fraction(-1, 1), Fraction(0, 1), "cross")
    f2_neg, dx2_neg, _ = eval_bimodal(Fraction(-1, 10), Fraction(1, 1), Fraction(0, 1), "cross")
    if not (f1_neg > f2_neg and f2_neg + 1 > f1_neg and dx1_neg < 0 and dx2_neg > 0):
        raise RuntimeError("Negative control 2 failed")

    print(
        f"BIMODAL_MINIMAX_PASS instances={len(instances)} stages=36 "
        f"total_queries={total_q} max_probes={worst_probes} neg_ctrl=2"
    )


if __name__ == "__main__":
    run_verification()
