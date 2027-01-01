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


def bisect_gp_bounds(target_u, p, steps=60):
    # g_p(t) = t^p - (1-t)^p is strictly increasing on [0, 1] -> [-1, 1]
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
    # Since Phi_p(u) is even and convex, its min on [lo, hi] depends on sign of 1/2
    _, f_lo = phi_pair(lo, p)
    _, f_hi = phi_pair(hi, p)
    if hi <= half:
        # Phi_p(g_p(t)) is strictly decreasing on [0, 1/2]
        return lo, hi, f_hi, f_lo
    if lo >= half:
        # Phi_p(g_p(t)) is strictly increasing on [1/2, 1]
        return lo, hi, f_lo, f_hi
    # Interval straddles 1/2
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


def exact_lp_bounds(w_int, p, steps=60):
    n = len(w_int)
    w = [Fraction(x, 1) for x in w_int]
    W = sum(w, Fraction(0, 1))
    half = Fraction(1, 2)
    W_half = W * half
    scale = Fraction(1, 2 ** (p + 1))

    best_lo = None
    best_hi = None
    best_edges = []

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
                u = rdiv(Fraction(2, 1) * d - wi, wi)
                _, _, phi_lo, phi_hi = bisect_gp_bounds(u, p, steps=steps)
                val_lo = scale * (W - wi + wi * phi_lo)
                val_hi = scale * (W - wi + wi * phi_hi)
                if best_lo is None or val_lo > best_lo:
                    best_lo = val_lo
                if best_hi is None or val_hi > best_hi:
                    best_hi = val_hi
                best_edges.append((i, mask, d, val_lo, val_hi))
    return W, best_lo, best_hi, best_edges


def check_lp_strict_lb_and_dominant():
    strict_checked = 0
    dom_checked = 0
    dom_unique_checked = 0
    for p in (2, 3, 4, 5):
        scale = Fraction(1, 2 ** (p + 1))
        one_minus = Fraction(1, 1) - Fraction(1, 2 ** (p - 1))
        abs_lb_coeff = Fraction(1, 2 ** (2 * p))
        for n in range(2, 6):
            for w_int in gen_nondecreasing(n, 6):
                W, rp_lo, rp_hi, edges = exact_lp_bounds(w_int, p, steps=50)
                w_max = Fraction(max(w_int), 1)
                lb = scale * (W - one_minus * w_max)
                if not (rp_lo >= lb and lb > abs_lb_coeff * W):
                    raise RuntimeError(f"Theorem 7(1) failed at p={p}, w={w_int}")
                strict_checked += 1

                if w_int[-1] * 2 >= sum(w_int):
                    wn = Fraction(w_int[-1], 1)
                    u_dom = Fraction(1, 1) - rdiv(W, wn)
                    _, _, phi_lo, phi_hi = bisect_gp_bounds(u_dom, p, steps=50)
                    dom_lo = scale * (W - wn + wn * phi_lo)
                    dom_hi = scale * (W - wn + wn * phi_hi)
                    # Intervals [rp_lo, rp_hi] and [dom_lo, dom_hi] must overlap
                    if rp_hi < dom_lo or dom_hi < rp_lo:
                        raise RuntimeError(f"Theorem 7(2) collapse mismatch at p={p}, w={w_int}")
                    dom_checked += 1
                    if w_int[-1] * 2 > sum(w_int):
                        # Unique folded deep holes on i = n-1 with mask=all-1s or mask=0
                        full_mask = (1 << (n - 1)) - 1
                        strict_sup = None
                        for (idx, mask, d, vlo, vhi) in edges:
                            if not (idx == n - 1 and mask in (0, full_mask)):
                                if strict_sup is None or vhi > strict_sup:
                                    strict_sup = vhi
                        if strict_sup is not None and not (dom_lo > strict_sup):
                            raise RuntimeError(f"Theorem 7(2) uniqueness failed at p={p}, w={w_int}")
                        dom_unique_checked += 1

    # Boundary n=1 equality
    for p in (2, 3, 4, 5):
        W1, r1_lo, r1_hi, _ = exact_lp_bounds((5,), p, steps=40)
        exact_n1 = Fraction(5, 2 ** (2 * p))
        if not (r1_lo <= exact_n1 <= r1_hi):
            raise RuntimeError(f"n=1 equality failed at p={p}")

    return strict_checked, dom_checked, dom_unique_checked


def check_lp_lq_comparisons():
    sample_tuples = [
        (5,),             # n=1 equality in normalized ratio
        (2, 3, 5),        # partition equality in unnormalized power
        (1, 1, 1),        # non-partition, non-dominant
        (3, 4, 27),       # dominant
        (5, 6, 6, 10, 10) # non-partition, odd total
    ]
    pq_pairs = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
    checked = 0

    for w_int in sample_tuples:
        W = Fraction(sum(w_int), 1)
        is_partition = False
        n = len(w_int)
        for mask in range(1 << n):
            s = sum(w_int[j] for j in range(n) if (mask >> j) & 1)
            if s * 2 == sum(w_int):
                is_partition = True
                break

        bounds = {1: (W * Fraction(1, 4), W * Fraction(1, 4))}
        for p in (2, 3, 4):
            _, lo, hi, _ = exact_lp_bounds(w_int, p, steps=60)
            bounds[p] = (lo, hi)

        for p, q in pq_pairs:
            rp_lo, rp_hi = bounds[p]
            rq_lo, rq_hi = bounds[q]
            # (1) R_p/W^{1/p} <= R_q/W^{1/q}  <=>  (R_p^p / W)^q <= (R_q^q / W)^p
            lhs_norm_lo = int_pow(rdiv(rp_lo, W), q)
            rhs_norm_hi = int_pow(rdiv(rq_hi, W), p)
            if lhs_norm_lo > rhs_norm_hi:
                raise RuntimeError(f"Normalized ratio failed at w={w_int}, p={p}, q={q}")
            if n == 1:
                # Exact equality at n=1: R_p/W^{1/p} == 1/4
                if not (rdiv(rp_lo, W) <= Fraction(1, 4 ** p) <= rdiv(rp_hi, W)):
                    raise RuntimeError("n=1 normalized constant mismatch")
            else:
                # Strict inequality for n >= 2 (unless partition? Wait: for partition, 2^{-1-1/p} < 2^{-1-1/q} strictly!)
                lhs_norm_hi = int_pow(rdiv(rp_hi, W), q)
                rhs_norm_lo = int_pow(rdiv(rq_lo, W), p)
                if not (lhs_norm_hi < rhs_norm_lo):
                    raise RuntimeError(f"Strict normalized ratio failed at w={w_int}, p={p}, q={q}")

            # (2) (2 R_q)^q <= (2 R_p)^p  <=>  2^q R_q^q <= 2^p R_p^p
            un_q_lo = Fraction(2 ** q, 1) * rq_lo
            un_q_hi = Fraction(2 ** q, 1) * rq_hi
            un_p_lo = Fraction(2 ** p, 1) * rp_lo
            un_p_hi = Fraction(2 ** p, 1) * rp_hi
            if is_partition:
                half_W = W * Fraction(1, 2)
                if not (un_q_lo <= half_W <= un_q_hi and un_p_lo <= half_W <= un_p_hi):
                    raise RuntimeError(f"Partition equality failed at w={w_int}, p={p}, q={q}")
            else:
                if not (un_q_hi < un_p_lo):
                    raise RuntimeError(f"Strict unnormalized inequality failed at w={w_int}, p={p}, q={q}")
            checked += 1

    # Negative control: reversed p > q fails (2 R_q)^q <= (2 R_p)^p on (1,1,1)
    _, r2_lo, _, _ = exact_lp_bounds((1, 1, 1), 2, steps=50)
    _, _, r3_hi, _ = exact_lp_bounds((1, 1, 1), 3, steps=50)
    if not (Fraction(4, 1) * r2_lo > Fraction(8, 1) * r3_hi):
        raise RuntimeError("Negative control reversed p>q failed")

    return checked


def check_nondom_infimum():
    checked = 0
    for n in (4, 5, 6, 7, 8):
        prev_ratio = None
        for denom in (10, 20, 100, 1000):
            eps = Fraction(1, denom)
            # Ensure eps < 1/(n-1)
            if not (eps * (n - 1) < Fraction(1, 1)):
                continue
            w = [eps] * (n - 3) + [Fraction(1, 1)] * 3
            W = sum(w, Fraction(0, 1))
            W_half = W * Fraction(1, 2)

            # Exhaustive edge check
            eps_edges_hit = 0
            best_r2 = None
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
                        if i < n - 3:
                            eps_edges_hit += 1
                        pen = rdiv(d * (wi - d), Fraction(4, 1) * wi)
                        val = W * Fraction(1, 8) - pen
                        if best_r2 is None or val > best_r2:
                            best_r2 = val

            if eps_edges_hit != 0:
                raise RuntimeError(f"Epsilon edge hit H at n={n}, eps={eps}")
            closed_r2 = (
                Fraction(5, 1)
                + Fraction(2 * (n - 3), 1) * eps
                + Fraction((n - 3) * (n - 3), 1) * eps * eps
            ) * Fraction(1, 16)
            if best_r2 != closed_r2:
                raise RuntimeError(f"Closed form mismatch at n={n}, eps={eps}")
            ratio = rdiv(best_r2, W)
            if not (ratio > Fraction(5, 48)):
                raise RuntimeError(f"Ratio fell below 5/48 at n={n}, eps={eps}")
            if prev_ratio is not None and not (ratio < prev_ratio):
                raise RuntimeError(f"Ratio did not decrease at n={n}, eps={eps}")
            prev_ratio = ratio
            checked += 1

    # Negative control: at n=6, eps = 1/(n-3) = 1/3 activates an epsilon-edge
    n_neg = 6
    eps_neg = Fraction(1, 3)
    w_neg = [eps_neg] * 3 + [Fraction(1, 1)] * 3
    W_neg_half = sum(w_neg, Fraction(0, 1)) * Fraction(1, 2)  # 2
    # S = {3, 4} (two 1s) along i=0 gives s=2, d=0 <= eps_neg
    d_neg = W_neg_half - Fraction(2, 1)
    if not (Fraction(0, 1) <= d_neg <= eps_neg):
        raise RuntimeError("Negative control eps=1/(n-3) failed to hit H")

    return checked


def main():
    strict_c, dom_c, dom_u = check_lp_strict_lb_and_dominant()
    comp_c = check_lp_lq_comparisons()
    inf_c = check_nondom_infimum()
    print(
        f"LP_COMPARISON_AND_NONDOM_INF_PASS lp_strict_lb={strict_c} "
        f"lp_dominant={dom_c} lp_dom_unique={dom_u} "
        f"lp_lq_pairs={comp_c} nondom_inf_instances={inf_c} neg_controls=2"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
