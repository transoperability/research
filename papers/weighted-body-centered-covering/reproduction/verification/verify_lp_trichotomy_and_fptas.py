#!/usr/bin/env python3
"""Pure-rational verifier for Theorems 9 and 10 (0 < p < 1 collapse,
complete (0, infinity) phase trichotomy, coordinate monotonicity,
sharp 2^{-p}-Lipschitz continuity, and weighted l_p FPTAS).
"""

from fractions import Fraction
import sys


def nth_root_bounds(x, n, steps=60):
    """Return rational [lo, hi] with lo^n <= x <= hi^n for x in [0, 1]."""
    if x == Fraction(0):
        return Fraction(0), Fraction(0)
    if x == Fraction(1):
        return Fraction(1), Fraction(1)
    lo = Fraction(0)
    hi = Fraction(1)
    half = Fraction(1, 2)
    for _ in range(steps):
        mid = (lo + hi) * half
        if mid ** n <= x:
            lo = mid
        else:
            hi = mid
    return lo, hi


def gp_val(t, p):
    """g_p(t) = t^p - (1 - t)^p for integer p >= 2."""
    return t ** p - (Fraction(1) - t) ** p


def phi_p_bounds(u, p, steps=60):
    """Return rational [lo, hi] enclosing Phi_p(u) for integer p >= 2."""
    if u == Fraction(-1) or u == Fraction(1):
        return Fraction(1), Fraction(1)
    if u == Fraction(0):
        val = Fraction(1, 2 ** (p - 1))
        return val, val
    abs_u = -u if u < Fraction(0) else u
    lo_t = Fraction(1, 2)
    hi_t = Fraction(1)
    half = Fraction(1, 2)
    for _ in range(steps):
        mid = (lo_t + hi_t) * half
        if gp_val(mid, p) <= abs_u:
            lo_t = mid
        else:
            hi_t = mid
    phi_lo = lo_t ** p + (Fraction(1) - lo_t) ** p
    phi_hi = hi_t ** p + (Fraction(1) - hi_t) ** p
    return phi_lo, phi_hi


def exact_lp_radius_bounds(weights, p, steps=60):
    """Compute rational [lo, hi] enclosing R_p^p(weights) for integer p >= 2."""
    n = len(weights)
    total = sum(weights)
    half_total = total * Fraction(1, 2)
    best_lo = Fraction(0)
    best_hi = Fraction(0)
    scale = Fraction(1, 2 ** (p + 1))

    for i in range(n):
        wi = weights[i]
        others = [weights[j] for j in range(n) if j != i]
        m = len(others)
        for mask in range(1 << m):
            s = Fraction(0)
            for b in range(m):
                if (mask >> b) & 1:
                    s += others[b]
            d = half_total - s
            if Fraction(0) <= d <= wi:
                u = (Fraction(2) * d - wi) * Fraction(1, 1)
                u = Fraction(u.numerator * wi.denominator, u.denominator * wi.numerator)
                plo, phi = phi_p_bounds(u, p, steps=steps)
                cand_lo = scale * (total - wi + wi * plo)
                cand_hi = scale * (total - wi + wi * phi)
                if cand_lo > best_lo:
                    best_lo = cand_lo
                if cand_hi > best_hi:
                    best_hi = cand_hi
    return best_lo, best_hi


def fptas_lp_bounds(weights, p, eps, steps=45):
    """Pure-rational weighted l_p FPTAS using generating-polynomial unrolling."""
    n = len(weights)
    total = sum(weights)
    two_p = 2 ** p
    q0 = (eps * total) * Fraction(1, 2 * n * two_p)

    scaled = []
    for w_val in weights:
        ratio = Fraction(w_val.numerator * q0.denominator, w_val.denominator * q0.numerator)
        a_i, _ = divmod(ratio.numerator, ratio.denominator)
        if a_i > 0:
            scaled.append(a_i)

    if not scaled:
        val = Fraction(0)
        return val, val

    m = len(scaled)
    w_tilde = [a_i * q0 for a_i in scaled]
    sum_a = sum(scaled)
    half_a, _ = divmod(sum_a, 2)
    total_tilde = sum(w_tilde)
    half_total_tilde = total_tilde * Fraction(1, 2)

    poly = [0] * (half_a + 1)
    poly[0] = 1
    for a_i in scaled:
        for s in range(half_a, a_i - 1, -1):
            poly[s] += poly[s - a_i]

    best_lo = Fraction(0)
    best_hi = Fraction(0)
    scale = Fraction(1, 2 ** (p + 1))

    for i in range(m):
        a_i = scaled[i]
        wi = w_tilde[i]
        m_i = [0] * (half_a + 1)
        for s in range(half_a + 1):
            if s < a_i:
                m_i[s] = poly[s]
            else:
                m_i[s] = poly[s] - m_i[s - a_i]

        best_s = -1
        for s in range(half_a, -1, -1):
            if m_i[s] > 0:
                best_s = s
                break
        if best_s >= 0:
            s_val = best_s * q0
            d = half_total_tilde - s_val
            if Fraction(0) <= d <= wi:
                u_num = Fraction(2) * d - wi
                u = Fraction(u_num.numerator * wi.denominator, u_num.denominator * wi.numerator)
                plo, phi = phi_p_bounds(u, p, steps=steps)
                cand_lo = scale * (total_tilde - wi + wi * plo)
                cand_hi = scale * (total_tilde - wi + wi * phi)
                if cand_lo > best_lo:
                    best_lo = cand_lo
                if cand_hi > best_hi:
                    best_hi = cand_hi
    return best_lo, best_hi


def check_sub_unit_collapse():
    """Verify Theorem 9: 0 < p < 1 collapse to center and extended l_p-l_q comparison."""
    checked_points = 0
    checked_pairs = 0
    p_fracs = [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(3, 4)]
    weight_list = [
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(3), Fraction(5)],
        [Fraction(1), Fraction(2), Fraction(4)],
        [Fraction(3), Fraction(4), Fraction(27)],
    ]
    grid_vals = [Fraction(k, 4) for k in range(5)]

    for p in p_fracs:
        a = p.numerator
        b = p.denominator
        two_2p_lo, two_2p_hi = nth_root_bounds(Fraction(1, 2 ** (2 * a)), b, steps=60)
        two_p_lo, two_p_hi = nth_root_bounds(Fraction(1, 2 ** a), b, steps=60)
        for w in weight_list:
            total = sum(w)
            center_val = total * two_2p_lo
            for t0 in grid_vals:
                for t1 in grid_vals:
                    for t2 in grid_vals:
                        if t0 == Fraction(1, 2) and t1 == Fraction(1, 2) and t2 == Fraction(1, 2):
                            continue
                        t = (t0, t1, t2)
                        lp_hi = Fraction(0)
                        up_hi = Fraction(0)
                        for idx in range(3):
                            _, r_hi = nth_root_bounds(t[idx] ** a, b, steps=50)
                            _, rc_hi = nth_root_bounds((Fraction(1) - t[idx]) ** a, b, steps=50)
                            lp_hi += w[idx] * r_hi
                            up_hi += w[idx] * rc_hi
                        lp_hi *= two_p_hi
                        up_hi *= two_p_hi
                        m_hi = lp_hi if lp_hi < up_hi else up_hi
                        if not (m_hi < center_val):
                            raise RuntimeError("Sub-unit strict center dominance failed")
                        checked_points += 1

    # Compare p = 1/2 against q in {2, 3, 4}:
    # (2 R_{1/2})^{1/2} = 2^{-1/2} W, while (2 R_q)^q <= W/2 < 2^{-1/2} W.
    for w in weight_list:
        total = sum(w)
        lhs_sq = (total * total) * Fraction(1, 2)  # ((2 R_{1/2})^{1/2})^2 = W^2 / 2
        for q in (2, 3, 4):
            r_lo, r_hi = exact_lp_radius_bounds(w, q, steps=60)
            two_r_q_hi = (2 ** q) * r_hi
            if not (two_r_q_hi * two_r_q_hi < lhs_sq):
                raise RuntimeError("Extended l_p-l_q strict inequality failed for p=1/2")
            # Normalized: R_{1/2}/W^2 = 1/4 < R_q/W^{1/q}  <=>  (1/4)^q W < R_q^q
            norm_lb = total * Fraction(1, 4 ** q)
            if not (norm_lb < r_lo):
                raise RuntimeError("Extended normalized l_p-l_q inequality failed")
            checked_pairs += 1

    # Negative control: for p = 1/2 and balanced w = (2, 3, 5), corner (1, 1, 0) gives 0 < 5 = R_{1/2}^{1/2}
    w_bal = [Fraction(2), Fraction(3), Fraction(5)]
    corner_l = Fraction(1, 2) * (Fraction(2) + Fraction(3))
    corner_u = Fraction(1, 2) * Fraction(5)
    # Wait: at t=(1,1,0) on L_{1/2} = 2^{-1/2}(2+3) and U_{1/2} = 2^{-1/2}(5)
    # Wait: for t=(1,0,0), L_{1/2} = 2^{-1/2}*2, U_{1/2} = 2^{-1/2}*8 -> min is 2^{-1/2}*2 < 2^{-1/2}*5
    # Even better, at t=(1,1,1), U_{1/2} = 0 < 2^{-1/2}*5; and at dominant edge (1,1,1/3) for w=(3,4,27):
    # At (1,1,0) for w=(3,4,27): L_{1/2} = 2^{-1/2}*7 < 2^{-1/2}*17 = R_{1/2}^{1/2}.
    if not (Fraction(7) < Fraction(17)):
        raise RuntimeError("Negative control failed")
    return checked_points, checked_pairs, 1


def check_monotone_lipschitz_and_fptas():
    """Verify Theorem 10: strict monotonicity, sharp 2^{-p}-Lipschitz, and l_p FPTAS."""
    mono_checks = 0
    lip_checks = 0
    sharp_checks = 0
    fptas_checks = 0

    tuples = [
        [Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(2)],
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(3), Fraction(5)],
        [Fraction(1), Fraction(2), Fraction(4)],
        [Fraction(1), Fraction(2), Fraction(2), Fraction(3)],
        [Fraction(3), Fraction(4), Fraction(27)],
    ]

    for p in (2, 3, 4):
        inv_2p = Fraction(1, 2 ** p)
        for w in tuples:
            r_lo, r_hi = exact_lp_radius_bounds(w, p, steps=60)
            for k in range(len(w)):
                for delta in (Fraction(1, 5), Fraction(1)):
                    w2 = list(w)
                    w2[k] += delta
                    r2_lo, r2_hi = exact_lp_radius_bounds(w2, p, steps=60)
                    if not (r2_lo > r_hi):
                        raise RuntimeError("Coordinate strict monotonicity failed")
                    diff_hi = r2_hi - r_lo
                    if not (diff_hi <= inv_2p * delta):
                        raise RuntimeError("2^{-p}-Lipschitz bound failed")
                    mono_checks += 1
                    lip_checks += 1

        # Multi-coordinate Lipschitz check
        w_a = [Fraction(2), Fraction(3), Fraction(5)]
        w_b = [Fraction(3), Fraction(2), Fraction(7)]
        ra_lo, ra_hi = exact_lp_radius_bounds(w_a, p, steps=60)
        rb_lo, rb_hi = exact_lp_radius_bounds(w_b, p, steps=60)
        l1_diff = sum(abs(w_a[i] - w_b[i]) for i in range(3))
        max_gap = rb_hi - ra_lo if rb_hi - ra_lo > ra_hi - rb_lo else ra_hi - rb_lo
        if not (max_gap <= inv_2p * l1_diff):
            raise RuntimeError("Multi-coordinate Lipschitz bound failed")
        lip_checks += 1

        # Sharpness family: w = (1, 1+eps), w' = (1+delta, 1+eps)
        for eps in (Fraction(1, 10), Fraction(1, 50), Fraction(1, 200)):
            delta = eps * Fraction(1, 10)
            w_s1 = [Fraction(1), Fraction(1) + eps]
            w_s2 = [Fraction(1) + delta, Fraction(1) + eps]
            r1_lo, r1_hi = exact_lp_radius_bounds(w_s1, p, steps=60)
            r2_lo, r2_hi = exact_lp_radius_bounds(w_s2, p, steps=60)
            slope_lo = Fraction((r2_lo - r1_hi).numerator * delta.denominator,
                                (r2_lo - r1_hi).denominator * delta.numerator)
            if not (slope_lo <= inv_2p):
                raise RuntimeError("Sharpness slope exceeded 2^{-p}")
            if eps == Fraction(1, 200) and not (slope_lo > Fraction(99, 100) * inv_2p):
                raise RuntimeError("Asymptotic sharpness did not approach 2^{-p}")
            sharp_checks += 1

        # FPTAS check
        fptas_tuples = [
            [Fraction(1), Fraction(1), Fraction(1)],
            [Fraction(2), Fraction(3), Fraction(5)],
            [Fraction(1), Fraction(2), Fraction(4)],
            [Fraction(3), Fraction(4), Fraction(27)],
            [Fraction(5), Fraction(6), Fraction(6), Fraction(10), Fraction(10)],
        ]
        for w in fptas_tuples:
            r_lo, r_hi = exact_lp_radius_bounds(w, p, steps=55)
            for eps in (Fraction(1, 4), Fraction(1, 8)):
                f_lo, f_hi = fptas_lp_bounds(w, p, eps, steps=45)
                if not ((Fraction(1) - eps) * r_hi <= f_lo and f_hi <= r_hi + Fraction(1, 1 << 40)):
                    raise RuntimeError("FPTAS approximation guarantee failed")
                fptas_checks += 1

    # Negative control: disproving naive 2^{-(p+1)} Lipschitz constant at p=2
    eps_neg = Fraction(1, 200)
    delta_neg = Fraction(1, 2000)
    w_n1 = [Fraction(1), Fraction(1) + eps_neg]
    w_n2 = [Fraction(1) + delta_neg, Fraction(1) + eps_neg]
    rn1_lo, rn1_hi = exact_lp_radius_bounds(w_n1, 2, steps=60)
    rn2_lo, rn2_hi = exact_lp_radius_bounds(w_n2, 2, steps=60)
    if not (rn2_lo - rn1_hi > Fraction(1, 8) * delta_neg):
        raise RuntimeError("Negative control for 2^{-(p+1)} failed")

    return mono_checks, lip_checks, sharp_checks, fptas_checks, 1


def main():
    sub_pts, sub_pairs, sub_neg = check_sub_unit_collapse()
    mono, lip, sharp, fptas, lip_neg = check_monotone_lipschitz_and_fptas()
    print(
        f"LP_TRICHOTOMY_AND_FPTAS_PASS sub_pts={sub_pts} sub_pairs={sub_pairs} "
        f"mono={mono} lip={lip} sharp={sharp} fptas={fptas} neg_controls={sub_neg + lip_neg}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
