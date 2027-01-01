from fractions import Fraction
import sys


def rdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def int_pow(frac, p):
    return frac ** p


def phi_pair(t, p):
    a = int_pow(t, p)
    b = int_pow(Fraction(1, 1) - t, p)
    return a - b, a + b


def bisect_gp_bounds(target_u, p, steps=50):
    lo = Fraction(0, 1)
    hi = Fraction(1, 1)
    half = Fraction(1, 2)
    for _ in range(steps):
        mid = (lo + hi) * half
        u_mid, _ = phi_pair(mid, p)
        if u_mid <= target_u:
            lo = mid
        else:
            hi = mid
    _, f_lo = phi_pair(lo, p)
    _, f_hi = phi_pair(hi, p)
    if hi <= half:
        return lo, hi, f_hi, f_lo
    if lo >= half:
        return lo, hi, f_lo, f_hi
    f_min = Fraction(1, 2 ** (p - 1))
    f_max = f_lo if f_lo >= f_hi else f_hi
    return lo, hi, f_min, f_max


def gen_nondecreasing(n, max_val, min_val=1):
    if n == 1:
        for x in range(min_val, max_val + 1):
            yield (x,)
        return
    for x in range(min_val, max_val + 1):
        for rest in gen_nondecreasing(n - 1, max_val, x):
            yield (x,) + rest


def exact_lp_bounds_frac(w, p, steps=50):
    n = len(w)
    W = sum(w, Fraction(0, 1))
    half = Fraction(1, 2)
    W_half = W * half
    scale = Fraction(1, 2 ** (p + 1))

    best_lo = None
    best_hi = None
    intersect_count = 0

    for i in range(n):
        wi = w[i]
        others = [j for j in range(n) if j != i]
        for mask in range(1 << (n - 1)):
            s = Fraction(0, 1)
            for bit, j in enumerate(others):
                if (mask >> bit) & 1:
                    s = s + w[j]
            d = W_half - s
            if Fraction(0, 1) <= d <= wi:
                intersect_count += 1
                u = rdiv(Fraction(2, 1) * d - wi, wi)
                _, _, phi_lo, phi_hi = bisect_gp_bounds(u, p, steps=steps)
                val_lo = scale * (W - wi + wi * phi_lo)
                val_hi = scale * (W - wi + wi * phi_hi)
                if best_lo is None or val_lo > best_lo:
                    best_lo = val_lo
                if best_hi is None or val_hi > best_hi:
                    best_hi = val_hi
    return W, best_lo, best_hi, intersect_count


def sharp_nondom_const(p):
    # (2^{-p} + 4^{-p}) / 3 = (2^{p} + 1) / (3 * 4^{p})
    return Fraction(2 ** p + 1, 3 * (4 ** p))


def check_sharp_nondom_lp():
    total = 0
    eq_count = 0
    strict_count = 0
    for p in (2, 3, 4, 5):
        c_p = sharp_nondom_const(p)
        for n in range(2, 6):
            for w_int in gen_nondecreasing(n, 6):
                if w_int[-1] * 2 > sum(w_int):
                    continue
                w = [Fraction(x, 1) for x in w_int]
                W, rp_lo, rp_hi, _ = exact_lp_bounds_frac(w, p, steps=50)
                target = c_p * W
                is_eq = (n == 3 and w_int[0] == w_int[1] == w_int[2])
                if is_eq:
                    if not (rp_lo <= target <= rp_hi):
                        raise RuntimeError(f"Equality witness failed at p={p}, w={w_int}")
                    eq_count += 1
                else:
                    if not (rp_lo > target):
                        raise RuntimeError(f"Strict inequality failed at p={p}, w={w_int}")
                    strict_count += 1
                total += 1
    return total, eq_count, strict_count


def check_boundary_tuples():
    boundary_tuples = (
        (1, 1, 1),
        (2, 2, 2),
        (1, 1, 2, 2),
        (1, 2, 3, 3),
        (1, 1, 1, 2, 2),
        (2, 3, 5, 5),
        (1, 2, 4, 4),
        (1, 3, 4, 4),
        (2, 2, 5, 5),
        (1, 1, 3, 4, 4),
        (3, 4, 5, 6),
        (1, 2, 3, 6),
        (2, 3, 5, 10),
        (1, 1, 2, 4, 8),
        (1, 2, 2, 3, 6),
    )
    checked = 0
    for p in (2, 3, 4, 5):
        c_p = sharp_nondom_const(p)
        for w_int in boundary_tuples:
            w = [Fraction(x, 1) for x in w_int]
            W, rp_lo, rp_hi, _ = exact_lp_bounds_frac(w, p, steps=50)
            target = c_p * W
            is_eq = (len(w_int) == 3 and w_int[0] == w_int[1] == w_int[2])
            if is_eq:
                if not (rp_lo <= target <= rp_hi):
                    raise RuntimeError(f"Boundary equality failed at p={p}, w={w_int}")
            else:
                if not (rp_lo > target):
                    raise RuntimeError(f"Boundary strict failed at p={p}, w={w_int}")
            checked += 1
    return checked


def check_nondom_inf_lp():
    checked = 0
    eps_list = (Fraction(1, 10), Fraction(1, 20), Fraction(1, 50), Fraction(1, 100))
    for p in (2, 3, 4, 5):
        scale = Fraction(1, 2 ** (p + 1))
        c_p = sharp_nondom_const(p)
        for n in range(4, 9):
            for eps in eps_list:
                w = [eps] * (n - 3) + [Fraction(1, 1)] * 3
                W, rp_lo, rp_hi, _ = exact_lp_bounds_frac(w, p, steps=50)
                u_target = Fraction(n - 3, 1) * eps
                _, _, phi_lo, phi_hi = bisect_gp_bounds(u_target, p, steps=50)
                form_lo = scale * (Fraction(2, 1) + u_target + phi_lo)
                form_hi = scale * (Fraction(2, 1) + u_target + phi_hi)
                if rp_hi < form_lo or form_hi < rp_lo:
                    raise RuntimeError(f"Prop 2 formula mismatch at p={p}, n={n}, eps={eps}")
                if not (rp_lo > c_p * W):
                    raise RuntimeError(f"Prop 2 lower bound failed at p={p}, n={n}, eps={eps}")
                checked += 1

    # Exact rational p=3 witness: n=4, t=3/5 -> u = 19/125 = eps -> R_3^3 = 19/125
    eps_exact = Fraction(19, 125)
    w_exact = [eps_exact, Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)]
    W_ex, rp_lo_ex, rp_hi_ex, _ = exact_lp_bounds_frac(w_exact, 3, steps=50)
    exact_val = Fraction(19, 125)
    if not (rp_lo_ex <= exact_val <= rp_hi_ex):
        raise RuntimeError("Exact rational p=3 witness failed")
    if not (exact_val > sharp_nondom_const(3) * W_ex):
        raise RuntimeError("Exact rational p=3 witness below sharp bound")
    return checked, 1


def check_negative_controls():
    controls = ((1, 1, 10), (1, 2, 10))
    checked = 0
    for p in (2, 3, 4, 5):
        c_p = sharp_nondom_const(p)
        for w_int in controls:
            w = [Fraction(x, 1) for x in w_int]
            W, rp_lo, rp_hi, _ = exact_lp_bounds_frac(w, p, steps=50)
            if not (rp_hi < c_p * W):
                raise RuntimeError(f"Negative control did not drop below bound at p={p}, w={w_int}")
            checked += 1
    return checked


def main():
    total, eq_count, strict_count = check_sharp_nondom_lp()
    boundary_count = check_boundary_tuples()
    inf_count, exact_witness_count = check_nondom_inf_lp()
    neg_count = check_negative_controls()
    print(
        f"LP_SHARP_NONDOM_PASS total={total} eq_3={eq_count} strict={strict_count} "
        f"boundary={boundary_count} inf_lp={inf_count} exact_p3={exact_witness_count} "
        f"neg_controls={neg_count}"
    )


if __name__ == "__main__":
    main()
