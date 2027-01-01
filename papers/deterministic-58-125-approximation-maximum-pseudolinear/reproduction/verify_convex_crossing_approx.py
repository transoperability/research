#!/usr/bin/env python3
"""
Sammy Bald (arXiv:2612.47140v1)
Pure-Integer Verifier (import sys only, zero division, zero floats, zero bitwise ops).
"""

import sys


def idiv_floor_nonneg(num, den):
    q = 0
    r = num
    while r >= den:
        step = den
        mult = 1
        while step <= r - step:
            step = step + step
            mult = mult + mult
        r = r - step
        q = q + mult
    return q


def idiv_ceil_nonneg(num, den):
    if num == 0:
        return 0
    return idiv_floor_nonneg(num + den - 1, den)


def imod_nonneg(num, den):
    q = idiv_floor_nonneg(num, den)
    return num - q * den


def ipwr2(k):
    res = 1
    i = 0
    while i < k:
        res = res + res
        i = i + 1
    return res


def bit_sign(mask, idx):
    shifted = idiv_floor_nonneg(mask, ipwr2(idx))
    if imod_nonneg(shifted, 2) == 1:
        return 1
    return -1


def tri_idx(i, j, k):
    if i == 0 and j == 1 and k == 2:
        return 0
    if i == 0 and j == 1 and k == 3:
        return 1
    if i == 0 and j == 1 and k == 4:
        return 2
    if i == 0 and j == 2 and k == 3:
        return 3
    if i == 0 and j == 2 and k == 4:
        return 4
    if i == 0 and j == 3 and k == 4:
        return 5
    if i == 1 and j == 2 and k == 3:
        return 6
    if i == 1 and j == 2 and k == 4:
        return 7
    if i == 1 and j == 3 and k == 4:
        return 8
    return 9


def chi5(mask, a, b, c):
    if a < b and b < c:
        return bit_sign(mask, tri_idx(a, b, c))
    if a < c and c < b:
        return -bit_sign(mask, tri_idx(a, c, b))
    if b < a and a < c:
        return -bit_sign(mask, tri_idx(b, a, c))
    if b < c and c < a:
        return bit_sign(mask, tri_idx(b, c, a))
    if c < a and a < b:
        return bit_sign(mask, tri_idx(c, a, b))
    return -bit_sign(mask, tri_idx(c, b, a))


def gp_ok(mask, a, b, c, d, e):
    p1 = chi5(mask, a, b, c) * chi5(mask, a, d, e)
    p2 = -(chi5(mask, a, b, d) * chi5(mask, a, c, e))
    p3 = chi5(mask, a, b, e) * chi5(mask, a, c, d)
    return not (p1 == p2 and p2 == p3)


def acyc_ok(mask, a, b, c, d):
    s1 = chi5(mask, b, c, d)
    s2 = -chi5(mask, a, c, d)
    s3 = chi5(mask, a, b, d)
    s4 = -chi5(mask, a, b, c)
    return not (s1 == s2 and s2 == s3 and s3 == s4)


def is_valid_om5(mask):
    if not gp_ok(mask, 0, 1, 2, 3, 4):
        return False
    if not gp_ok(mask, 1, 0, 2, 3, 4):
        return False
    if not gp_ok(mask, 2, 0, 1, 3, 4):
        return False
    if not gp_ok(mask, 3, 0, 1, 2, 4):
        return False
    if not gp_ok(mask, 4, 0, 1, 2, 3):
        return False
    if not acyc_ok(mask, 0, 1, 2, 3):
        return False
    if not acyc_ok(mask, 0, 1, 2, 4):
        return False
    if not acyc_ok(mask, 0, 1, 3, 4):
        return False
    if not acyc_ok(mask, 0, 2, 3, 4):
        return False
    if not acyc_ok(mask, 1, 2, 3, 4):
        return False
    return True


def cross5(mask, a, b, c, d):
    c1 = chi5(mask, a, b, c) * chi5(mask, a, b, d)
    c2 = chi5(mask, c, d, a) * chi5(mask, c, d, b)
    if c1 == -1 and c2 == -1:
        return 1
    return 0


def atan_bracket_scaled(num, den, terms, scale):
    # Returns (lo, hi) scaled by `scale` using alternating Taylor series.
    # Maintains strict outward rounding at every term using only integer ops.
    lo = 0
    hi = 0
    p_lo = idiv_floor_nonneg(num * scale, den)
    p_hi = idiv_ceil_nonneg(num * scale, den)
    n2 = num * num
    d2 = den * den
    k = 0
    while k < terms:
        denom = 2 * k + 1
        t_lo = idiv_floor_nonneg(p_lo, denom)
        t_hi = idiv_ceil_nonneg(p_hi, denom)
        if imod_nonneg(k, 2) == 0:
            lo = lo + t_lo
            hi = hi + t_hi
        else:
            lo = lo - t_hi
            hi = hi - t_lo
        p_lo = idiv_floor_nonneg(p_lo * n2, d2)
        p_hi = idiv_ceil_nonneg(p_hi * n2, d2)
        k = k + 1
    # Remainder bound: next term has sign (-1)**terms.
    rem_hi = idiv_ceil_nonneg(p_hi, 2 * terms + 1)
    if imod_nonneg(terms, 2) == 0:
        hi = hi + rem_hi
    else:
        lo = lo - rem_hi
    return lo, hi


# Scale S = 1000000 (10**6) for exact outward-rounded box certification.
SCALE = 1000000

# 5 certified supporting lines: L_j(rho) = (sl_j * rho_s - ic_j * 10) / 1000000
# where sl_j is scaled by 1000000 and ic_j is scaled by 1000000:
# L0: 878500 * rho_s / S - 0
# L1: 1061000 * rho_s / S - 159770
# L2: 1205000 * rho_s / S - 291260
# L3: 1353000 * rho_s / S - 429390
# L4: 1655000 * rho_s / S - 717220
LINE_SL = [878500, 1061000, 1205000, 1353000, 1655000]
LINE_IC = [0, 159770, 291260, 429390, 717220]


def h_rat_lo(rho_s):
    best = 0
    j = 0
    while j < 5:
        v = idiv_floor_nonneg(LINE_SL[j] * rho_s, SCALE) - LINE_IC[j]
        if v > best:
            best = v
        j = j + 1
    return best


def eval_R_point_lb(M_s, q_s, t0_s, s, X0_s, bn, bd):
    # Returns exact conservative lower bound on 24 * bd * S**2 * R(M, q, t0, s, X0)
    # where M = M_s/S, q = q_s/S, t0 = t0_s/S, X0 = X0_s/S, beta = bn/bd.
    u_s = SCALE - q_s
    x_s = X0_s + s * t0_s
    p1 = 0
    if X0_s > t0_s:
        p1 = X0_s * (X0_s - t0_s)
    b1_2 = p1 + 2 * s * t0_s * X0_s + s * (s - 1) * t0_s * t0_s
    ux = 0
    if u_s > x_s:
        ux = u_s - x_s
    t1 = 6 * (bd - 2 * bn) * b1_2
    t2 = 12 * (bd * q_s - 2 * bn * M_s) * x_s
    t3 = 6 * bd * SCALE * SCALE - 4 * bd * SCALE * u_s + 2 * bd * u_s * u_s
    t4 = 2 * bd * ux * ux + 12 * bn * SCALE * M_s
    return t1 + t2 + t3 - t4


def min_R_all_real_X0_s_lb(M_s, q_s, kap_s, bn, bd):
    # Exact conservative lower bound over ALL integers s >= 0 and ALL real X0 >= 0
    # of 24 * bd * S**2 * R(M, q, kappa, beta).
    # First round t0 UP: t0_s = ceil(kap_s * S / M_s), which relaxes cap -> valid lower bound!
    t0_s = idiv_ceil_nonneg(kap_s * SCALE, M_s)
    u_s = SCALE - q_s
    # Cutoff s_max: need (bd - 2*bn)*s*t0_s >= (2*bn*M_s - bd*q_s)
    rhs = 2 * bn * M_s - bd * q_s
    if rhs <= 0:
        s_max = 1
    else:
        s_max = idiv_floor_nonneg(rhs, (bd - 2 * bn) * t0_s) + 2

    best = 0
    have_best = False
    s = 0
    while s <= s_max:
        u_rem = u_s - s * t0_s
        if u_rem < 0:
            u_rem = 0
        hi_th = t0_s
        if u_rem > hi_th:
            hi_th = u_rem
        # Endpoints 0, t0_s, u_rem cover all concave/linear pieces on [0, hi_th]
        cands = [0, t0_s, u_rem]
        ci = 0
        while ci < 3:
            val = eval_R_point_lb(M_s, q_s, t0_s, s, cands[ci], bn, bd)
            if (not have_best) or (val < best):
                best = val
                have_best = True
            ci = ci + 1
        # Exact continuous minimum over X0 >= hi_th of convex quadratic:
        # Q(X0) = A_q * X0**2 + B_q * X0 + C_q  (already scaled by 24*bd*S**2)
        # where A_q = 6*(bd - 2*bn) > 0,
        #       B_q = 6*(bd - 2*bn)*(2*s - 1)*t0_s + 12*(bd*q_s - 2*bn*M_s),
        #       C_q = eval_R_point_lb(at X0=0 without p1? Better: Q(hi_th) - Q'(hi_th)**2 / (4*A_q)!)
        # Note: Q(hi_th + d) = Q(hi_th) + Q'(hi_th)*d + A_q * d**2 for d >= 0!
        # If Q'(hi_th) < 0, exact min over d >= 0 is Q(hi_th) - (-Q'(hi_th))**2 / (4*A_q)!!
        A_q = 6 * (bd - 2 * bn)
        B_q = 6 * (bd - 2 * bn) * (2 * s - 1) * t0_s + 12 * (bd * q_s - 2 * bn * M_s)
        slope_at_hi = 2 * A_q * hi_th + B_q
        if slope_at_hi < 0:
            neg_sl = -slope_at_hi
            val_hi = eval_R_point_lb(M_s, q_s, t0_s, s, hi_th, bn, bd)
            # Subtract ceil(neg_sl**2 / (4*A_q)) — exact integer conservative lower bound!
            # Avoid int64 overflow by dividing neg_sl = q_sl * (4*A_q) + r_sl:
            den4 = 4 * A_q
            q_sl = idiv_floor_nonneg(neg_sl, den4)
            r_sl = neg_sl - q_sl * den4
            drop = q_sl * neg_sl + idiv_ceil_nonneg(r_sl * neg_sl, den4)
            val_stat = val_hi - drop
            if val_stat < best:
                best = val_stat
        s = s + 1
    return best


def certify_1d_tier1(bn, bd, min_floor):
    # Adaptive 1D bisection on [500000, 1000000] (exact continuous [1/2, 1]).
    stack = [(500000, 1000000)]
    leaves = 0
    worst = 0
    have_w = False
    while len(stack) > 0:
        rL, rR = stack.pop()
        qL = h_rat_lo(rL)
        val = min_R_all_real_X0_s_lb(rR, qL, SCALE, bn, bd)
        if val >= min_floor:
            leaves = leaves + 1
            if (not have_w) or (val < worst):
                worst = val
                have_w = True
        else:
            if rR - rL <= 1:
                return False, leaves, val
            mid = idiv_floor_nonneg(rL + rR, 2)
            stack.append((mid, rR))
            stack.append((rL, mid))
    return True, leaves, worst


def certify_2d_tier2(bn, bd, min_floor):
    # Adaptive 2D bisection on p0 in [0, 1000000], r1 in [500000, 1000000].
    stack = [(0, 1000000, 500000, 1000000)]
    leaves = 0
    worst = 0
    have_w = False
    while len(stack) > 0:
        pL, pR, rL, rR = stack.pop()
        # M_ub = ceil(pR + (S - pR)*rR / S)
        M_ub = pR + idiv_ceil_nonneg((SCALE - pR) * rR, SCALE)
        if M_ub > SCALE:
            M_ub = SCALE
        hL = h_rat_lo(rL)
        q_lb = pL + idiv_floor_nonneg((SCALE - pL) * hL, SCALE)
        kap_ub = 500000 + idiv_ceil_nonneg(pR * M_ub, SCALE)
        if kap_ub > SCALE:
            kap_ub = SCALE
        val = min_R_all_real_X0_s_lb(M_ub, q_lb, kap_ub, bn, bd)
        if val >= min_floor:
            leaves = leaves + 1
            if (not have_w) or (val < worst):
                worst = val
                have_w = True
        else:
            dp = pR - pL
            dr = rR - rL
            if dp <= 2 and dr <= 2:
                return False, leaves, val
            if dp >= dr:
                pm = idiv_floor_nonneg(pL + pR, 2)
                stack.append((pm, pR, rL, rR))
                stack.append((pL, pm, rL, rR))
            else:
                rm = idiv_floor_nonneg(rL + rR, 2)
                stack.append((pL, pR, rm, rR))
                stack.append((pL, pR, rL, rm))
    return True, leaves, worst


def poly_bounds_3core(p0L, p0R, p2L, p2R, rL, rR):
    # Exact corner bounds of M and q on polygon ([p0L,p0R] x [p2L,p2R]) intersect (p0 + p2 <= S).
    if p0L + p2L > SCALE:
        return False, 0, 0
    vs = []
    a_arr = [p0L, p0R]
    b_arr = [p2L, p2R]
    ia = 0
    while ia < 2:
        ib = 0
        while ib < 2:
            if a_arr[ia] + b_arr[ib] <= SCALE:
                vs.append((a_arr[ia], b_arr[ib]))
            ib = ib + 1
        ia = ia + 1
    ia = 0
    while ia < 2:
        b_c = SCALE - a_arr[ia]
        if p2L < b_c and b_c < p2R:
            vs.append((a_arr[ia], b_c))
        ia = ia + 1
    ib = 0
    while ib < 2:
        a_c = SCALE - b_arr[ib]
        if p0L < a_c and a_c < p0R:
            vs.append((a_c, b_arr[ib]))
        ib = ib + 1
    if len(vs) == 0:
        return False, 0, 0
    hL = h_rat_lo(rL)
    M_ub = 0
    q_lb = SCALE
    vi = 0
    while vi < len(vs):
        a, b = vs[vi]
        p3 = SCALE - a - b
        m_v = a + idiv_ceil_nonneg(2 * b, 3) + idiv_ceil_nonneg(p3 * rR, SCALE)
        if m_v > M_ub:
            M_ub = m_v
        q_v = a + idiv_floor_nonneg(2 * b, 3) + idiv_floor_nonneg(p3 * hL, SCALE)
        if q_v < q_lb:
            q_lb = q_v
        vi = vi + 1
    if M_ub > SCALE:
        M_ub = SCALE
    return True, M_ub, q_lb


def certify_3d_tier3(bn, bd, min_floor):
    stack = [(0, 1000000, 0, 1000000, 500000, 1000000)]
    leaves = 0
    worst = 0
    have_w = False
    while len(stack) > 0:
        p0L, p0R, p2L, p2R, rL, rR = stack.pop()
        nonempty, M_ub, q_lb = poly_bounds_3core(p0L, p0R, p2L, p2R, rL, rR)
        if not nonempty:
            continue
        kap_ub = idiv_ceil_nonneg(SCALE + idiv_ceil_nonneg((4 * p0R + p2R) * M_ub, SCALE), 3)
        if kap_ub > SCALE:
            kap_ub = SCALE
        val = min_R_all_real_X0_s_lb(M_ub, q_lb, kap_ub, bn, bd)
        if val >= min_floor:
            leaves = leaves + 1
            if (not have_w) or (val < worst):
                worst = val
                have_w = True
        else:
            d0 = p0R - p0L
            d2 = p2R - p2L
            dr = rR - rL
            if d0 <= 4 and d2 <= 4 and dr <= 4:
                return False, leaves, val
            if dr >= d0 and dr >= d2:
                rm = idiv_floor_nonneg(rL + rR, 2)
                stack.append((p0L, p0R, p2L, p2R, rm, rR))
                stack.append((p0L, p0R, p2L, p2R, rL, rm))
            elif d0 >= d2:
                m0 = idiv_floor_nonneg(p0L + p0R, 2)
                stack.append((m0, p0R, p2L, p2R, rL, rR))
                stack.append((p0L, m0, p2L, p2R, rL, rR))
            else:
                m2 = idiv_floor_nonneg(p2L + p2R, 2)
                stack.append((p0L, p0R, m2, p2R, rL, rR))
                stack.append((p0L, p0R, p2L, m2, rL, rR))
    return True, leaves, worst


def run_all(neg_mode):
    # 1. Exhaustive 5-point uniform acyclic rank-3 oriented matroids
    valid_om5 = 0
    max_disj = 0
    max_adj = 0
    max_c4 = 0
    max_k3 = 0
    mask = 0
    while mask < 1024:
        if is_valid_om5(mask):
            valid_om5 = valid_om5 + 1
            sd = (cross5(mask, 0, 1, 3, 4) + cross5(mask, 0, 2, 3, 4) +
                  cross5(mask, 0, 3, 1, 2) + cross5(mask, 0, 4, 1, 2))
            if sd > max_disj:
                max_disj = sd
            sa = cross5(mask, 0, 1, 2, 3) + cross5(mask, 0, 3, 1, 2)
            if sa > max_adj:
                max_adj = sa
            # C_4 on (1,2,3,4): edges (1,2),(2,3),(3,4),(4,1)
            sc4 = (cross5(mask, 0, 1, 2, 3) + cross5(mask, 0, 1, 3, 4) +
                   cross5(mask, 0, 2, 3, 4) + cross5(mask, 0, 2, 4, 1) +
                   cross5(mask, 0, 3, 4, 1) + cross5(mask, 0, 3, 1, 2) +
                   cross5(mask, 0, 4, 1, 2) + cross5(mask, 0, 4, 2, 3))
            if sc4 > max_c4:
                max_c4 = sc4
            sk3 = (cross5(mask, 0, 1, 2, 3) + cross5(mask, 0, 2, 1, 3) +
                   cross5(mask, 0, 3, 1, 2))
            if sk3 > max_k3:
                max_k3 = sk3
        mask = mask + 1

    if neg_mode == 1:
        if max_disj <= 1:
            print("NEG1_BAD_PASS")
            return 0
        print("NEG1_REJECTED_FALSE_BOUND_1: OBSERVED_MAX=" + str(max_disj))
        return 1

    assert valid_om5 == 264
    assert max_disj == 2
    assert max_adj == 1
    assert max_c4 == 4
    assert max_k3 == 1
    print("OM5_EXHAUSTIVE: VALID=" + str(valid_om5) + " MAX_DISJ=" + str(max_disj) +
          " MAX_ADJ=" + str(max_adj) + " MAX_C4=" + str(max_c4) + " MAX_K3=" + str(max_k3))

    # 2. Exact integer alternating-series certification of pi and the 4 Pythagorean tangents
    S8 = 100000000
    S10 = 10000000000
    a5_lo, a5_hi = atan_bracket_scaled(1, 5, 10, S10)
    a239_lo, a239_hi = atan_bracket_scaled(1, 239, 4, S10)
    pi_lo = idiv_floor_nonneg(16 * a5_lo - 4 * a239_hi, 100)
    pi_hi = idiv_ceil_nonneg(16 * a5_hi - 4 * a239_lo, 100)
    assert pi_lo > 314159260 and pi_hi < 314159270
    print("PI_BRACKET_1E8: LO=" + str(pi_lo) + " HI=" + str(pi_hi))

    # Check all 4 Pythagorean triples and certify L_1..L_4 <= g(rho) on [0, 1]
    pyth = [
        (3, 4, 5, 1061000, 159770, 26),
        (28, 45, 53, 1205000, 291260, 22),
        (8, 15, 17, 1353000, 429390, 20),
        (5, 12, 13, 1655000, 717220, 16),
    ]
    idx_p = 0
    while idx_p < 4:
        pa, pb, pc, sl_s, ic_s, nterms = pyth[idx_p]
        assert pa * pa + pb * pb == pc * pc
        at_lo10, at_hi10 = atan_bracket_scaled(pa, pb, nterms, S10)
        at_hi = idiv_ceil_nonneg(at_hi10, 100)
        # g(rho0) >= 1 - at_hi / pi_lo, scaled by S8:
        g_lo_8 = S8 - idiv_ceil_nonneg(at_hi * S8, pi_lo)
        # g'(rho0) = 2*pc / (pa * pi) in [gp_lo_8, gp_hi_8] scaled by S8:
        gp_lo_8 = idiv_floor_nonneg(2 * pc * S8 * S8, pa * pi_hi)
        gp_hi_8 = idiv_ceil_nonneg(2 * pc * S8 * S8, pa * pi_lo)
        # rho0 = (pc + pb) / (2*pc)
        rho0_num = pc + pb
        rho0_den = 2 * pc
        lhs0 = -ic_s * 100
        rhs0 = g_lo_8 - idiv_ceil_nonneg(gp_hi_8 * rho0_num, rho0_den)
        assert lhs0 <= rhs0
        lhs1 = (sl_s - ic_s) * 100
        rhs1 = g_lo_8 + idiv_floor_nonneg(gp_lo_8 * (rho0_den - rho0_num), rho0_den)
        assert lhs1 <= rhs1
        print("PYTH_TANGENT_" + str(idx_p + 1) + ": TRIPLE=" + str(pa) + "_" + str(pb) + "_" + str(pc) +
              " G_LO8=" + str(g_lo_8) + " MARGIN0=" + str(rhs0 - lhs0) + " MARGIN1=" + str(rhs1 - lhs1))
        idx_p = idx_p + 1

    # 3. Negative controls 2, 3, 4 (sharpness boundaries)
    if neg_mode == 2:
        val = min_R_all_real_X0_s_lb(896000, h_rat_lo(896000), SCALE, 23, 50)
        if val >= 0:
            print("NEG2_BAD_PASS")
            return 0
        print("NEG2_REJECTED_TIER1_AT_23_50: R_SCALED=" + str(val))
        return 1

    if neg_mode == 3:
        val = min_R_all_real_X0_s_lb(911000, h_rat_lo(911000), 500000, 465, 1000)
        if val >= 0:
            print("NEG3_BAD_PASS")
            return 0
        print("NEG3_REJECTED_TIER2_AT_465_1000: R_SCALED=" + str(val))
        return 1

    if neg_mode == 4:
        val = min_R_all_real_X0_s_lb(914000, h_rat_lo(914000), 333334, 465, 1000)
        if val >= 0:
            print("NEG4_BAD_PASS")
            return 0
        print("NEG4_REJECTED_TIER3_AT_465_1000: R_SCALED=" + str(val))
        return 1

    # 4. Zero-gap continuous box certification across ALL 3 TIERS!
    # Floor thresholds in units of 24 * bd * S**2 * R (where 10**-4 of R is 2400 * bd * 10**6)
    ok1a, lv1a, w1a = certify_1d_tier1(5, 11, 24 * 11 * 100 * 1000000)
    assert ok1a
    ok1b, lv1b, w1b = certify_1d_tier1(91, 200, 24 * 200 * 100 * 1000000)
    assert ok1b
    print("TIER1_1D_CERT: 5_11_LEAVES=" + str(lv1a) + " MIN_R=" + str(w1a) +
          " ; 91_200_LEAVES=" + str(lv1b) + " MIN_R=" + str(w1b))

    ok2a, lv2a, w2a = certify_2d_tier2(23, 50, 24 * 50 * 100 * 1000000)
    assert ok2a
    ok2b, lv2b, w2b = certify_2d_tier2(6, 13, 24 * 13 * 100 * 1000000)
    assert ok2b
    print("TIER2_2D_CERT: 23_50_LEAVES=" + str(lv2a) + " MIN_R=" + str(w2a) +
          " ; 6_13_LEAVES=" + str(lv2b) + " MIN_R=" + str(w2b))

    ok3a, lv3a, w3a = certify_3d_tier3(463, 1000, 24 * 1000 * 100 * 1000000)
    assert ok3a
    ok3b, lv3b, w3b = certify_3d_tier3(58, 125, 24 * 125 * 10 * 1000000)
    assert ok3b
    print("TIER3_3D_CERT: 463_1000_LEAVES=" + str(lv3a) + " MIN_R=" + str(w3a) +
          " ; 58_125_LEAVES=" + str(lv3b) + " MIN_R=" + str(w3b))

    print("ALL_CHECKS_PASSED")
    return 0


def main():
    neg_mode = 0
    argc = len(sys.argv)
    if argc == 1:
        neg_mode = 0
    elif argc == 3 and sys.argv[1] == "--negative":
        raw = sys.argv[2]
        if raw == "1" or raw == "2" or raw == "3" or raw == "4":
            neg_mode = int(raw)
        else:
            sys.stderr.write("Usage: verify_convex_crossing_approx.py [--negative 1|2|3|4]\n")
            sys.exit(2)
    else:
        sys.stderr.write("Usage: verify_convex_crossing_approx.py [--negative 1|2|3|4]\n")
        sys.exit(2)
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
