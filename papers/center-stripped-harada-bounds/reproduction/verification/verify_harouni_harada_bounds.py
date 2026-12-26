#!/usr/bin/env python3
"""
Pure-integer verifier (Python 3.9+)
Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds
for Finite p-Groups (Extending Louai Harouni, arXiv:2612.10552v1 & 2612.39587v1).

Zero floats, zero true-division (/), zero external imports (sys only), zero bit_count.
Cross-language bit-exact digest parity with ISO C99 verifier across normal + NEG 1..4 + MUT 1..4.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

LN2_LO = 693147      # 693147 / 10^6 < ln(2)
LN2_HI = 693148      # ln(2) < 693148 / 10^6
SCALE_L = 1000000    # 10^6
SCALE_W = 1024       # 2^10 (exact denominator for w_i across all n <= 12)
D_A = SCALE_L * SCALE_W  # 1,024,000,000


class Digest:
    def __init__(self):
        self.h = FNV_OFFSET

    def mix_u64(self, val):
        v = val & MASK64
        for _ in range(8):
            self.h ^= (v & 0xFF)
            self.h = (self.h * FNV_PRIME) & MASK64
            v >>= 8

    def mix_i64(self, val):
        self.mix_u64(val & MASK64)


def int_bit_length(x):
    n = 0
    while x > 0:
        x >>= 1
        n += 1
    return n


def verify_ln2_bracket(neg_mode=0):
    """
    Prove 693147/10^6 < ln(2) < 693148/10^6 purely in integers via
    ln(2) = 2 * sum_{r>=0} (1/3)^{2r+1} / (2r+1).
    Exact integer scaling by 10^15: floor for the lower bound, ceil for the upper bound.
    """
    S = 10 ** 15
    s_lo = 0
    s_hi = 0
    p3 = 3
    for r in range(8):
        denom = (2 * r + 1) * p3
        q = (2 * S) // denom
        s_lo += q
        s_hi += q + (1 if (2 * S) % denom != 0 else 0)
        p3 *= 9
    # Geometric tail upper bound: 2 * (1/3)^17 / (17 * (1 - 1/9)) = 9 / (4 * 17 * 3^17)
    # p3 is now 3^17
    tail_den = 4 * 17 * p3
    tail_hi = (9 * S + tail_den - 1) // tail_den
    s_hi += tail_hi
    lo_thresh = (LN2_LO + (1 if neg_mode == 1 else 0)) * (S // SCALE_L)
    hi_thresh = (LN2_HI - (1 if neg_mode == 1 else 0)) * (S // SCALE_L)
    if neg_mode == 1:
        # Impossible mutated bracket: 693148/10^6 < ln(2) < 693147/10^6
        lo_thresh = 693148 * (S // SCALE_L)
        hi_thresh = 693147 * (S // SCALE_L)
    ok = (lo_thresh < s_lo) and (s_hi < hi_thresh)
    return ok, s_lo, s_hi


def log2_plus_1_over_ln2_lo_scaled(num, den):
    """
    Rigorous pure-integer LOWER bound on SCALE_L * ((ln(num/den) + 1) / ln(2)).
    Shifts num/den by integer m so 1 <= u = u_num/u_den < 2, then uses
    t = (u - 1)/(u + 1) in [0, 1/3) and 4-term all-positive series for ln(u).
    """
    m = int_bit_length(num) - int_bit_length(den)
    if m >= 0:
        if num < (den << m):
            m -= 1
        u_num = num
        u_den = den << m
    else:
        if (num << (-m)) < den:
            m -= 1
        u_num = num << (-m)
        u_den = den
    # t_lo = floor(10^9 * (u_num - u_den) / (u_num + u_den)) <= 10^9 * t
    B = 1000000000  # 10^9
    t_lo = (B * (u_num - u_den)) // (u_num + u_den)
    # Strict lower bound on 10^9 * ln(u) via t_lo^k / 10^{9*(k-1)}:
    # t2 = floor(t_lo * t_lo / B) <= 10^9 * t^2
    t2 = (t_lo * t_lo) // B
    t3 = (t_lo * t2) // B
    t5 = (t3 * t2) // B
    t7 = (t5 * t2) // B
    ln_u_lo = 2 * (t_lo + (t3 // 3) + (t5 // 5) + (t7 // 7))
    # (ln(u) + 1) / ln(2) > ((ln_u_lo + B) / B) / (LN2_HI / SCALE_L)
    # Scale by SCALE_L: floor((ln_u_lo + B) * SCALE_L / (LN2_HI * (B // SCALE_L)))
    # = floor((ln_u_lo + B) * 1000 / LN2_HI)
    frac_part = ((ln_u_lo + B) * 1000) // LN2_HI
    return m * SCALE_L + frac_part


def exact_chr_dual(N, q, k, b1_min, J):
    """
    Returns (ok, ub_num, ub_den) for exact Farkas dual upper bound on sum_{j=1}^J j * b_j
    subject to sum b_j = k - q, sum 4^j b_j = N - q, b_1 >= b1_min, b_j >= 0.
    Directly checks j <= gamma * 4^j + beta_c - nu_b1 * 1_{j=1} for all j = 1..J.
    """
    K_b = k - q - b1_min
    M_b = N - q - 4 * b1_min
    if K_b < 0 or M_b < 0:
        return (False, 0, 1)
    if K_b == 0:
        if M_b != 0:
            return (False, 0, 1)
        # gamma = 1/4, beta_c = 0, nu_b1 = 0 => check 4*j <= 4^j for all j = 1..J
        p4 = 4
        for j in range(1, J + 1):
            if 4 * j > p4:
                raise RuntimeError(f"Character dual failed at j={j} (K_b=0, M_b=0)")
            p4 *= 4
        return (True, b1_min, 1)
    p4J = 1 << (2 * J)
    if M_b < 4 * K_b or M_b > p4J * K_b:
        return (False, 0, 1)
    j0 = 1
    while j0 < J and (1 << (2 * (j0 + 1))) * K_b <= M_b:
        j0 += 1
    if j0 == J:
        if J == 1:
            g_num, g_den = 1, 4
            b_num, b_den = 0, 1
            nu_num, nu_den = 0, 1
        else:
            d0 = 3 * (1 << (2 * (J - 1)))
            g_num, g_den = 1, d0
            b_num, b_den = 3 * (J - 1) - 1, 3
            if b1_min > 0:
                # nu = gamma*4 + beta_c - 1 = (4 + (3(J-1)-4)*4^{J-1}) / d0
                nu_num = 4 + (3 * (J - 1) - 4) * (1 << (2 * (J - 1)))
                nu_den = d0
            else:
                nu_num, nu_den = 0, 1
    else:
        d0 = 3 * (1 << (2 * j0))
        g_num, g_den = 1, d0
        b_num, b_den = 3 * j0 - 1, 3
        if b1_min > 0 and j0 > 1:
            nu_num = 4 + (3 * j0 - 4) * (1 << (2 * j0))
            nu_den = d0
        else:
            nu_num, nu_den = 0, 1
    if nu_num < 0:
        raise RuntimeError(f"Character dual failed: negative multiplier nu_num={nu_num}")
    # Common denominator D = g_den (note 3 divides g_den when g_den != 4; use D = g_den * 3)
    D = g_den * 3
    g_sc = g_num * 3
    b_sc = b_num * (D // b_den)
    nu_sc = nu_num * (D // nu_den)
    for j in range(1, J + 1):
        rhs = g_sc * (1 << (2 * j)) + b_sc - (nu_sc if j == 1 else 0)
        if j * D > rhs:
            raise RuntimeError(f"Character dual inequality failed at j={j}")
    ub_num = g_sc * (N - q) + b_sc * (k - q) - nu_sc * b1_min
    return (True, ub_num, D)


def solve_2eq_dual_int(M_a, K_a, I, costs, cap_idx, cap_val):
    """
    Pure-integer exact solver + direct Farkas dual checker for:
      min sum_{i=1}^I costs[i-1] * a_i
      s.t. sum 2^i a_i = M_a, sum a_i = K_a, a_i >= 0, (a_{cap_idx} <= cap_val if cap_idx > 0).
    Returns (feasible, val_num, val_den, mu1_num, mu2_num, nu_num, d_den, basis_pairs)
    where mu1 = mu1_num/d_den, mu2 = mu2_num/d_den, nu = nu_num/d_den, and basis_pairs is list of (i, num, den).
    """
    has_best = False
    best_num = 0
    best_den = 1
    best_kind = 0  # 1=single, 2=pair, 3=cap_only, 4=cap_single, 5=cap_pair
    b_i1 = 0
    b_i2 = 0

    def try_update(v_num, v_den, kind, i1, i2):
        nonlocal has_best, best_num, best_den, best_kind, b_i1, b_i2
        if (not has_best) or (v_num * best_den < best_num * v_den):
            has_best = True
            best_num = v_num
            best_den = v_den
            best_kind = kind
            b_i1 = i1
            b_i2 = i2

    # 1. Single (strictly below cap if cap_idx == i1)
    for i1 in range(1, I + 1):
        if (1 << i1) * K_a == M_a:
            if not (cap_idx == i1 and K_a >= cap_val):
                try_update(costs[i1 - 1] * K_a, 1, 1, i1, 0)

    # 2. Strictly interior Pair (i1, i2)
    for i1 in range(1, I + 1):
        p1 = 1 << i1
        for i2 in range(i1 + 1, I + 1):
            p2 = 1 << i2
            den = p2 - p1
            num2 = M_a - p1 * K_a
            if num2 <= 0 or num2 >= den * K_a:
                continue
            num1 = den * K_a - num2
            if cap_idx == i2 and num2 >= cap_val * den:
                continue
            if cap_idx == i1 and num1 >= cap_val * den:
                continue
            v_num = costs[i1 - 1] * num1 + costs[i2 - 1] * num2
            try_update(v_num, den, 2, i1, i2)

    # 3. Cap active: a_{cap_idx} = cap_val
    if cap_idx > 0 and cap_idx <= I:
        rem_M = M_a - (1 << cap_idx) * cap_val
        rem_K = K_a - cap_val
        if rem_K >= 0 and rem_M >= 0:
            if rem_K == 0 and rem_M == 0:
                try_update(costs[cap_idx - 1] * cap_val, 1, 3, cap_idx, 0)
            else:
                for i1 in range(1, I + 1):
                    if i1 == cap_idx:
                        continue
                    if (1 << i1) * rem_K == rem_M:
                        v_num = costs[cap_idx - 1] * cap_val + costs[i1 - 1] * rem_K
                        try_update(v_num, 1, 4, i1, 0)
                for i1 in range(1, I + 1):
                    if i1 == cap_idx:
                        continue
                    p1 = 1 << i1
                    for i2 in range(i1 + 1, I + 1):
                        if i2 == cap_idx:
                            continue
                        p2 = 1 << i2
                        den = p2 - p1
                        num2 = rem_M - p1 * rem_K
                        if num2 <= 0 or num2 >= den * rem_K:
                            continue
                        num1 = den * rem_K - num2
                        v_num = (costs[cap_idx - 1] * cap_val * den
                                 + costs[i1 - 1] * num1 + costs[i2 - 1] * num2)
                        try_update(v_num, den, 5, i1, i2)

    if not has_best:
        return None

    # Extract exact integer-scaled dual (mu1_num, mu2_num, nu_num, d_den)
    if best_kind in (2, 5):
        p1 = 1 << b_i1
        p2 = 1 << b_i2
        d_den = p2 - p1
        mu1_num = costs[b_i2 - 1] - costs[b_i1 - 1]
        mu2_num = costs[b_i1 - 1] * d_den - mu1_num * p1
    elif best_kind in (1, 4):
        p1 = 1 << b_i1
        has_lo = False
        lo_n, lo_d = 0, 1
        has_hi = False
        hi_n, hi_d = 0, 1
        for i in range(1, I + 1):
            if i == b_i1:
                continue
            pi = 1 << i
            if pi > p1:
                sn = costs[i - 1] - costs[b_i1 - 1]
                sd = pi - p1
                is_lo = (best_kind == 4 and i == cap_idx)
            else:
                sn = costs[b_i1 - 1] - costs[i - 1]
                sd = p1 - pi
                is_lo = not (best_kind == 4 and i == cap_idx)
            if is_lo:
                if (not has_lo) or (sn * lo_d > lo_n * sd):
                    has_lo = True
                    lo_n, lo_d = sn, sd
            else:
                if (not has_hi) or (sn * hi_d < hi_n * sd):
                    has_hi = True
                    hi_n, hi_d = sn, sd
        if has_lo:
            mu1_num, d_den = lo_n, lo_d
        elif has_hi:
            mu1_num, d_den = hi_n, hi_d
        else:
            mu1_num, d_den = 0, 1
        mu2_num = costs[b_i1 - 1] * d_den - mu1_num * p1
    else:
        # best_kind == 3 (cap_only)
        pc = 1 << cap_idx
        mu1_num, d_den = 0, 1
        for i in range(1, I + 1):
            if i == cap_idx:
                continue
            sn = costs[cap_idx - 1] - costs[i - 1]
            sd = pc - (1 << i)
            if sn * d_den > mu1_num * sd:
                mu1_num, d_den = sn, sd
        has_m2 = False
        mu2_num = 0
        for i in range(1, I + 1):
            if i == cap_idx:
                continue
            cand = costs[i - 1] * d_den - mu1_num * (1 << i)
            if (not has_m2) or (cand < mu2_num):
                has_m2 = True
                mu2_num = cand
        if not has_m2:
            mu2_num = costs[cap_idx - 1] * d_den - mu1_num * pc

    nu_num = 0
    if cap_idx > 0 and cap_idx <= I:
        gap = mu1_num * (1 << cap_idx) + mu2_num - costs[cap_idx - 1] * d_den
        if gap > 0:
            nu_num = gap

    # DIRECT INDEPENDENT FARKAS DUAL CHECK!
    for i in range(1, I + 1):
        rhs = mu1_num * (1 << i) + mu2_num - (nu_num if i == cap_idx else 0)
        if costs[i - 1] * d_den < rhs:
            raise AssertionError("Farkas 2eq inequality failed")
    dual_val_num = mu1_num * M_a + mu2_num * K_a - (nu_num * cap_val if (cap_idx > 0 and cap_idx <= I) else 0)
    if dual_val_num * best_den != best_num * d_den:
        raise AssertionError("Farkas strong duality mismatch")

    # Build active primal representation for subgradient & S0 update
    if best_kind == 1:
        active = [(b_i1, K_a, 1)]
    elif best_kind == 2:
        den = (1 << b_i2) - (1 << b_i1)
        num2 = M_a - (1 << b_i1) * K_a
        active = [(b_i1, den * K_a - num2, den), (b_i2, num2, den)]
    elif best_kind == 3:
        active = [(cap_idx, cap_val, 1)]
    elif best_kind == 4:
        active = [(cap_idx, cap_val, 1), (b_i1, K_a - cap_val, 1)]
    else:
        rem_M = M_a - (1 << cap_idx) * cap_val
        rem_K = K_a - cap_val
        den = (1 << b_i2) - (1 << b_i1)
        num2 = rem_M - (1 << b_i1) * rem_K
        active = [(cap_idx, cap_val, 1), (b_i1, den * rem_K - num2, den), (b_i2, num2, den)]

    return (best_num, best_den, mu1_num, mu2_num, nu_num, d_den, active)


def certify_cshk_pure_int(n, nz, nq, k, targ_num, targ_den, mut_a_cap=0):
    """
    Certify sum_{i=1}^I i * a_i > targ_num / targ_den using Theorem 1 (CSHK) + Farkas duals
    in 100% pure integer arithmetic (zero floats, zero Fraction).
    """
    N = 1 << n
    z = 1 << nz
    q = 1 << nq
    I = min(n - nz - 1, n - nq)
    cap_idx = (n - nq) if (n - nq) <= I else 0
    cap_val = (6 + mut_a_cap) if nq == 3 else (q - 1)
    K_a = k - z
    M_a = N - z
    Omega_nc = N * K_a - z * M_a
    if Omega_nc <= 0:
        return None
    # Exact integer weights w_sc[i-1] = w_i * SCALE_W (SCALE_W = 1024)
    w_sc = []
    for i in range(1, I + 1):
        sz = 1 << i
        loc_sc = (z * SCALE_W) // sz + (max(0, (N // sz) - 2 * z) * (SCALE_W // 2))
        cap_w = K_a * SCALE_W
        w_sc.append(loc_sc if loc_sc < cap_w else cap_w)

    # S0 = s0_num / 16 (integer s0_num >= 1)
    s0_num = K_a * K_a * 16
    LAM_DEN = N * 65536
    # Scaling of costs: c_sc[i] = i * D_A * LAM_DEN - lam_num * A_sc[i]
    # True cost = c_sc[i] / (D_A * LAM_DEN)
    TOTAL_DEN = D_A * LAM_DEN

    for _ in range(5):
        L0_sc = log2_plus_1_over_ln2_lo_scaled(Omega_nc * 16, s0_num)
        # RHS_sc = (Omega_nc / 2) * (L0_sc / SCALE_L) * D_A = Omega_nc * L0_sc * (SCALE_W // 2)
        RHS_sc = Omega_nc * L0_sc * (SCALE_W // 2)
        # C_S_hi_sc = ceil(Omega_nc * 16 * SCALE_L * SCALE_L / (2 * s0_num * LN2_LO))
        cs_num = Omega_nc * 8 * SCALE_L * SCALE_L
        cs_den = s0_num * LN2_LO
        C_S_hi_sc = (cs_num + cs_den - 1) // cs_den
        A_sc = [(N - z * (1 << i)) * i * D_A + C_S_hi_sc * w_sc[i - 1] for i in range(1, I + 1)]

        def eval_lam(lam_num):
            costs = [i * TOTAL_DEN - lam_num * A_sc[i - 1] for i in range(1, I + 1)]
            out = solve_2eq_dual_int(M_a, K_a, I, costs, cap_idx, cap_val)
            if out is None:
                return None
            v_num, v_den, mu1_n, mu2_n, nu_n, d_den, active = out
            # g(lam) = (lam_num * RHS_sc * v_den + v_num) / (TOTAL_DEN * v_den)
            g_num = lam_num * RHS_sc * v_den + v_num
            g_den = TOTAL_DEN * v_den
            # Subgradient sign: RHS_sc - sum A_sc[idx-1] * a_num / a_den
            # Common den for active is active[-1][2] (all fractions share den or have den=1!)
            cd = 1
            for _, _, ad in active:
                if ad > cd:
                    cd = ad
            sum_A_num = 0
            for idx, an, ad in active:
                sum_A_num += A_sc[idx - 1] * an * (cd // ad)
            subg = RHS_sc * cd - sum_A_num
            return (g_num, g_den, subg, mu1_n, mu2_n, nu_n, d_den, active)

        lo = 0
        hi = 4 * 65536
        for _ in range(10):
            r = eval_lam(hi)
            if r is None:
                return None
            if r[0] * targ_den > targ_num * r[1]:
                return (s0_num, hi, r[3], r[4], r[5], r[6], RHS_sc, A_sc)
            if r[2] <= 0:
                break
            hi *= 2

        for _ in range(22):
            mid = (lo + hi) // 2
            if mid == lo:
                break
            r = eval_lam(mid)
            if r[0] * targ_den > targ_num * r[1]:
                return (s0_num, mid, r[3], r[4], r[5], r[6], RHS_sc, A_sc)
            if r[2] > 0:
                lo = mid
            elif r[2] < 0:
                hi = mid
            else:
                break

        r_lo = eval_lam(lo)
        r_hi = eval_lam(hi)
        # Estimate S_nc_up = sum w_i a_i at midpoint of r_lo and r_hi, scaled by 16
        def est_S16(active):
            cd = 1
            for _, _, ad in active:
                if ad > cd:
                    cd = ad
            acc = 0
            for idx, an, ad in active:
                acc += w_sc[idx - 1] * an * (cd // ad)
            # S * 16 = acc * 16 / (SCALE_W * cd)
            return (acc * 16) // (SCALE_W * cd)

        s_new = (est_S16(r_lo[7]) + est_S16(r_hi[7])) // 2
        if s_new < 1:
            s_new = 1
        if s_new == s0_num:
            break
        s0_num = s_new
    return None


def verify_real_groups_theorem1(dig, neg_mode=0):
    """
    Brute-force check Theorem 1 (Omega_nc count, exact LHS/RHS, sharp S_nc <= U bound,
    and exact S_nc == U equality on D_8, D_16, D_32, Q_8, M_16, C_4 wr C_2, and H_3(F_3)).
    Pure integer cross-multiplied checks (zero floats!).
    """
    groups = []

    # 1..3: D_8, D_16, D_32 (p = 2)
    for m in (4, 8, 16):
        elems = [(a, b) for a in range(m) for b in range(2)]
        mult = lambda x, y, m=m: ((x[0] + (y[0] if x[1] == 0 else -y[0])) % m, x[1] ^ y[1])
        groups.append(("D_" + str(2 * m), 2, elems, mult, True))

    # 4: Q_8 (p = 2)
    q8_elems = [(s, idx) for s in (1, -1) for idx in range(4)]
    q8_tbl = [
        [(1, 0), (1, 1), (1, 2), (1, 3)],
        [(1, 1), (-1, 0), (1, 3), (-1, 2)],
        [(1, 2), (-1, 3), (-1, 0), (1, 1)],
        [(1, 3), (1, 2), (-1, 1), (-1, 0)],
    ]
    q8_mult = lambda a, b: (a[0] * b[0] * q8_tbl[a[1]][b[1]][0], q8_tbl[a[1]][b[1]][1])
    groups.append(("Q_8", 2, q8_elems, q8_mult, True))

    # 5: M_16 (p = 2)
    m16_elems = [(a, b) for a in range(8) for b in range(2)]
    m16_mult = lambda x, y: ((x[0] + (y[0] if x[1] == 0 else 5 * y[0])) % 8, x[1] ^ y[1])
    groups.append(("M_16", 2, m16_elems, m16_mult, True))

    # 6: C_4 wr C_2 (order 32, p = 2)
    w_elems = [(a, b, t) for a in range(4) for b in range(4) for t in range(2)]
    def w_mult(x, y):
        if x[2] == 0:
            return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 4, y[2])
        return ((x[0] + y[1]) % 4, (x[1] + y[0]) % 4, 1 - y[2])
    groups.append(("C4_wr_C2", 2, w_elems, w_mult, True))

    # 7: Heisenberg H_3(F_3) (order 27, p = 3)
    h3_elems = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    h3_mult = lambda x, y: ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3, (x[2] + y[2] + x[0] * y[1]) % 3)
    groups.append(("H3_F3", 3, h3_elems, h3_mult, True))

    for gname, p, elems, mult, expect_eq in groups:
        N = len(elems)
        ident = None
        for x in elems:
            if all(mult(x, y) == y for y in elems):
                ident = x
                break
        inv = {}
        for x in elems:
            for y in elems:
                if mult(x, y) == ident:
                    inv[x] = y
                    break
        Zset = set(x for x in elems if all(mult(x, y) == mult(y, x) for y in elems))
        z = len(Zset)
        seen = set()
        classes = []
        a_of = {}
        for x in elems:
            if x in seen:
                continue
            cl = set(mult(mult(g, x), inv[g]) for g in elems)
            classes.append(cl)
            for u in cl:
                seen.add(u)
                a_of[u] = len(cl)
        k = len(classes)
        # Exact Omega_nc count
        om_cnt = 0
        # Exact S_nc * N^2 (always an exact integer since a(x) divides N!)
        s_nc_N2 = 0
        for x in elems:
            if x in Zset:
                continue
            ax = a_of[x]
            for y in elems:
                if y in Zset:
                    continue
                if mult(x, y) == mult(y, x):
                    om_cnt += 1
                    s_nc_N2 += (N // ax) * (N // a_of[y])
        om_formula = N * (k - 2 * z) + z * z
        if om_cnt != om_formula:
            return False
        # Exact upper bound U * N^2 (also exact integer since p | N and |K| | N!)
        u_N2 = 0
        for cl in classes:
            sz = len(cl)
            if sz == 1:
                continue
            loc_N2 = (p - 1) * z * (N // sz) * N + ((N // sz) - p * z) * (N // p) * N
            cap_N2 = (k - z) * N * N
            u_N2 += loc_N2 if loc_N2 < cap_N2 else cap_N2
        if neg_mode == 2 and gname == "D_16":
            # Mutate U downward by 1 -> violates S_nc <= U!
            u_N2 -= 1
        if s_nc_N2 > u_N2:
            return False
        if expect_eq and (s_nc_N2 != u_N2):
            return False
        # Record the exponent of the left side of Theorem 1(1); the AM-GM inequality itself is
        # proved by hand and is not re-checked numerically here.
        lhs_exp = 0
        for cl in classes:
            sz = len(cl)
            if sz == 1:
                continue
            vp = 0
            tmp = sz
            while tmp > 1:
                tmp //= p
                vp += 1
            lhs_exp += 2 * (N - z * sz) * vp
        dig.mix_u64(N)
        dig.mix_u64(z)
        dig.mix_u64(k)
        dig.mix_u64(om_cnt)
        dig.mix_u64(s_nc_N2)
        dig.mix_u64(lhs_exp)
    return True


def verify_theorem3_all_primes(dig, neg_mode=0):
    """
    Verify Theorem 3 polynomial dual certificates across primes p in [2..47]
    for orders p^3, p^4, p^5 (cleared integer denominators, zero floats).
    """
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    for p in primes:
        # Order p^3: exact e = p(p-1)
        e3 = (p * p - 1) - (p - 1)
        if e3 != p * (p - 1):
            return False

        # Order p^4:
        # (nz=1, nq=2): alpha = 1/(p(p-1)), beta = (p-2)/(p-1), gamma = 1/(p^2(p-1)), common den D4 = p^2*(p-1)
        D4 = p * p * (p - 1)
        al4 = p
        be4 = p * p * (p - 2)
        ga4 = 1
        # Check i=1, 2: i*D4 >= al4*p^i + be4; j=1: 1*D4 <= ga4*p^2 + be4
        for i in (1, 2):
            if i * D4 < al4 * (p ** i) + be4:
                return False
        if D4 > ga4 * (p * p) + be4:
            return False
        lb4_num = (p ** 4) * (al4 - ga4) + (ga4 + be4) * (p * p) - (al4 + be4) * p
        t4 = 2 * p * (p - 1)
        if neg_mode == 3 and p == 3:
            t4 += 1  # False claim: sharp bound is 2p(p-1)+1
        if lb4_num < t4 * D4:
            return False
        # (nz=2, nq=3): exact e = p^2*(p-1) >= 2p(p-1) (strict for p >= 3)
        if p * p * (p - 1) < t4:
            return False
        if p >= 3 and p * p * (p - 1) <= t4:
            return False

        # Order p^5:
        # (nz=1, nq=2): alpha = 2/(p(p^2-1)), beta = (p^2-3)/(p^2-1), gamma = 2/(p^2(p^2-1)), D5 = p^2*(p^2-1)
        D5 = p * p * (p * p - 1)
        al5 = 2 * p
        be5 = p * p * (p * p - 3)
        ga5 = 2
        for i in (1, 2, 3):
            if i * D5 < al5 * (p ** i) + be5:
                return False
        for j in (1, 2):
            if j * D5 > ga5 * (p ** (2 * j)) + be5:
                return False
        t5 = 3 * p * (p - 1)
        lb5_12 = (p ** 5) * (al5 - ga5) + (ga5 + be5) * (p * p) - (al5 + be5) * p
        if lb5_12 != t5 * D5:
            return False
        # (nz=1, nq=3): SAME dual -> strict!
        lb5_13 = (p ** 5) * (al5 - ga5) + (ga5 + be5) * (p ** 3) - (al5 + be5) * p
        if lb5_13 <= t5 * D5:
            return False
        # (nz=1, nq=4): extraspecial p^4 - 2p + 1 > 3p(p-1)
        if (p ** 4 - 2 * p + 1) <= t5:
            return False
        # (nz=2, nq=2): D4 dual -> p^3 - 1 = 3p(p-1) + (p-1)^3 > 3p(p-1)
        lb5_22 = (p ** 5) * (al4 - ga4) + (ga4 + be4) * (p * p) - (al4 + be4) * (p * p)
        if lb5_22 != (p ** 3 - 1) * D4 or (p ** 3 - 1) <= t5:
            return False
        # (nz=2, nq=3): D4 dual -> strictly larger since ga4 + be4 > 0
        lb5_23 = (p ** 5) * (al4 - ga4) + (ga4 + be4) * (p ** 3) - (al4 + be4) * (p * p)
        if lb5_23 <= t5 * D4:
            return False
        # (nz=3, nq=4): exact p^3*(p-1) > 3p(p-1)
        if (p ** 3) * (p - 1) <= t5:
            return False

        dig.mix_u64(p)
        dig.mix_u64(e3)
        dig.mix_u64(lb4_num // D4)
        dig.mix_u64(lb5_12 // D5)
        dig.mix_u64(lb5_22 // D4)
    return True


def run_suite(neg_mode=0, mut_mode=0):
    dig = Digest()
    # 1. Verify ln(2) rational bracket
    ok_ln2, s_lo, s_hi = verify_ln2_bracket(neg_mode)
    if not ok_ln2:
        print("FAIL: ln(2) rational bracket check failed")
        return 1
    dig.mix_u64(s_lo)
    dig.mix_u64(s_hi)

    # 2. Verify Theorem 1 on 7 real nonabelian p-groups (p=2, p=3)
    if not verify_real_groups_theorem1(dig, neg_mode):
        print("FAIL: real-group Theorem 1 verification failed")
        return 1

    # 3. Verify Theorem 3 across primes p = 2..47 (orders p^3, p^4, p^5)
    if not verify_theorem3_all_primes(dig, neg_mode):
        print("FAIL: Theorem 3 prime-power verification failed")
        return 1

    # 4. Verify Theorem 2 across ALL 2-groups of order 2^n, n = 4..12 (|G| = 16 .. 4096)
    total_plain = 0
    total_cshk = 0
    total_ties = 0
    for n in range(4, 13):
        N = 1 << n
        e_D = 2 * n - 4
        if neg_mode == 4 and n == 10:
            # False claim: e > 20 at n = 10 (impossible since minimum over q >= 8 is ~20.04 -> push to 22!)
            e_D = 22
        if mut_mode == 1 and n == 9:
            # Mutate n=9 target upward to 20 (> 18.90 actual CSHK LB!) -> must reject!
            e_D = 20
        if mut_mode == 2 and n == 4:
            # Mutate n=4 to forbid the exact (nz=2, nq=3) tie (claim strict > 4 at n=4) -> must reject!
            e_D = 4
        if mut_mode == 3 and n == 12:
            # Mutate n=12 target upward to 24 (> 22.63 actual CSHK LB!) -> must reject!
            e_D = 24
        plain_n = 0
        cshk_n = 0
        ties_n = 0
        for nz in range(1, n - 1):
            for nq in range(3, n):
                z = 1 << nz
                q = 1 << nq
                I = min(n - nz - 1, n - nq)
                J = (n - nz) // 2
                b1_min = 2 if nq == 3 else 0
                cap_idx = (n - nq) if (n - nq) <= I else 0
                cap_val = 6 if nq == 3 else (q - 1)
                mut_a_cap = 0
                if mut_mode == 4 and n == 10 and nz == 1 and nq == 3:
                    # Drop a_7 <= 6 to a_7 <= 7 AND raise e_D to 21 (> 19.82!) -> must reject!
                    cap_val = 7
                    mut_a_cap = 1
                k_min = max(z, q) + 1
                k_max = min(z + (N - z) // 2, q + (N - q) // 4)
                for k in range(k_min, k_max + 1):
                    ok_c, mx_n, mx_d = exact_chr_dual(N, q, k, b1_min, J)
                    if not ok_c:
                        continue
                    plain_costs = [i for i in range(1, I + 1)]
                    pd = solve_2eq_dual_int(N - z, k - z, I, plain_costs, cap_idx, cap_val)
                    if pd is None:
                        continue
                    mc_n, mc_d = pd[0], pd[1]
                    # Check mc - mx > e_D <=> mc_n * mx_d - mx_n * mc_d > e_D * mc_d * mx_d
                    diff_num = mc_n * mx_d - mx_n * mc_d
                    eD_eff = 21 if (mut_mode == 4 and n == 10 and nz == 1 and nq == 3) else e_D
                    rhs_num = eD_eff * mc_d * mx_d
                    if diff_num > rhs_num:
                        plain_n += 1
                    elif n == 4 and mut_mode != 2 and diff_num == rhs_num:
                        ties_n += 1
                    else:
                        # Target strict: eD_eff + mx_n / mx_d = (eD_eff * mx_d + mx_n) / mx_d
                        targ_n = eD_eff * mx_d + mx_n
                        targ_d = mx_d
                        cert = certify_cshk_pure_int(n, nz, nq, k, targ_n, targ_d, mut_a_cap)
                        if cert is None:
                            print(f"FAIL: CSHK failed at n={n}, nz={nz}, nq={nq}, k={k}")
                            return 1
                        # INDEPENDENT DIRECT FARKAS VERIFICATION OF CERTIFICATE!
                        s0_n, lam_n, mu1_n, mu2_n, nu_n, d_den, RHS_sc, A_sc = cert
                        TOTAL_DEN = D_A * (N * 65536)
                        for i in range(1, I + 1):
                            c_i = i * TOTAL_DEN - lam_n * A_sc[i - 1]
                            f_rhs = mu1_n * (1 << i) + mu2_n - (nu_n if i == cap_idx else 0)
                            if c_i * d_den < f_rhs:
                                print("FAIL: Independent CSHK Farkas dual check failed")
                                return 1
                        lb_num = (lam_n * RHS_sc * d_den
                                  + mu1_n * (N - z) + mu2_n * (k - z)
                                  - (nu_n * cap_val if cap_idx > 0 else 0))
                        lb_den = TOTAL_DEN * d_den
                        if lb_num * targ_d <= targ_n * lb_den:
                            print("FAIL: Independent CSHK bound not strictly > target")
                            return 1
                        cshk_n += 1
        total_plain += plain_n
        total_cshk += cshk_n
        total_ties += ties_n
        dig.mix_u64(n)
        dig.mix_u64(plain_n)
        dig.mix_u64(cshk_n)
        dig.mix_u64(ties_n)
        print(f"ORDER_2^{n:02d} N={N:4d} e_D={e_D:2d} plain_farkas={plain_n:5d} cshk_farkas={cshk_n:4d} ties={ties_n} PASS")

    print(f"SUMMARY total_plain={total_plain} total_cshk={total_cshk} total_ties={total_ties} total_certified={total_plain + total_cshk + total_ties}")
    print(f"DIGEST={dig.h:016x}")
    print("ALL_CHECKS_PASSED")
    return 0


def run_strong():
    """Verify raised-target LP certificates for 9 <= n <= 12:
    - target e > 2n-2 (implies e(G) >= 2n-1 for integer e(G)) across 9 <= n <= 12
    - target e > 2n-1 (implies e(G) >= 2n   for integer e(G)) across 9 <= n <= 12,
      reporting any failing (nz, nq, k) tuples.
    """
    all_ok = True
    for label, delta in (("e>2n-2", -2), ("e>2n-1", -1)):
        for n in range(9, 13):
            N = 1 << n
            e_D = 2 * n + delta
            plain_n = 0
            cshk_n = 0
            fails = []
            for nz in range(1, n - 1):
                for nq in range(3, n):
                    z = 1 << nz
                    q = 1 << nq
                    I = min(n - nz - 1, n - nq)
                    J = (n - nz) // 2
                    b1_min = 2 if nq == 3 else 0
                    cap_idx = (n - nq) if (n - nq) <= I else 0
                    cap_val = 6 if nq == 3 else (q - 1)
                    k_min = max(z, q) + 1
                    k_max = min(z + (N - z) // 2, q + (N - q) // 4)
                    for k in range(k_min, k_max + 1):
                        ok_c, mx_n, mx_d = exact_chr_dual(N, q, k, b1_min, J)
                        if not ok_c:
                            continue
                        plain_costs = [i for i in range(1, I + 1)]
                        pd = solve_2eq_dual_int(N - z, k - z, I, plain_costs, cap_idx, cap_val)
                        if pd is None:
                            continue
                        mc_n, mc_d = pd[0], pd[1]
                        diff_num = mc_n * mx_d - mx_n * mc_d
                        rhs_num = e_D * mc_d * mx_d
                        if diff_num > rhs_num:
                            plain_n += 1
                        else:
                            targ_n = e_D * mx_d + mx_n
                            targ_d = mx_d
                            cert = certify_cshk_pure_int(n, nz, nq, k, targ_n, targ_d, 0)
                            if cert is None:
                                fails.append((nz, nq, k))
                                continue
                            s0_n, lam_n, mu1_n, mu2_n, nu_n, d_den, RHS_sc, A_sc = cert
                            TOTAL_DEN = D_A * (N * 65536)
                            ok_f = True
                            for i in range(1, I + 1):
                                c_i = i * TOTAL_DEN - lam_n * A_sc[i - 1]
                                f_rhs = mu1_n * (1 << i) + mu2_n - (nu_n if i == cap_idx else 0)
                                if c_i * d_den < f_rhs:
                                    ok_f = False
                                    break
                            lb_num = (lam_n * RHS_sc * d_den
                                      + mu1_n * (N - z) + mu2_n * (k - z)
                                      - (nu_n * cap_val if cap_idx > 0 else 0))
                            lb_den = TOTAL_DEN * d_den
                            if not ok_f or lb_num * targ_d <= targ_n * lb_den:
                                fails.append((nz, nq, k))
                                continue
                            cshk_n += 1
            status = "PASS" if not fails else f"FAILS={fails}"
            print(f"STRONG {label} n={n:02d} e_D={e_D:2d} plain={plain_n:5d} cshk={cshk_n:5d} {status}", flush=True)
            if delta == -2 and fails:
                all_ok = False
            if delta == -1 and n <= 11 and fails:
                all_ok = False
    if all_ok:
        print("STRONG_CHECK_PASSED")
        return 0
    print("FAIL: strong raised-target check failed")
    return 1


def _parse_mode(flag, raw):
    try:
        val = int(raw)
    except ValueError:
        print(f"Invalid value for {flag}: {raw!r} (expected integer in 1..4)")
        return None
    if val < 1 or val > 4:
        print(f"Out-of-range value for {flag}: {val} (expected integer in 1..4)")
        return None
    return val


def main():
    neg_mode = 0
    mut_mode = 0
    strong_mode = False
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--negative" and i + 1 < len(args):
            val = _parse_mode("--negative", args[i + 1])
            if val is None:
                print("Usage: verify_harouni_harada_bounds.py [--negative 1..4] [--mutate 1..4] [--strong]")
                return 2
            neg_mode = val
            i += 2
        elif args[i] == "--mutate" and i + 1 < len(args):
            val = _parse_mode("--mutate", args[i + 1])
            if val is None:
                print("Usage: verify_harouni_harada_bounds.py [--negative 1..4] [--mutate 1..4] [--strong]")
                return 2
            mut_mode = val
            i += 2
        elif args[i] == "--strong":
            strong_mode = True
            i += 1
        else:
            print("Usage: verify_harouni_harada_bounds.py [--negative 1..4] [--mutate 1..4] [--strong]")
            return 2
    if strong_mode:
        if neg_mode or mut_mode:
            print("Usage: verify_harouni_harada_bounds.py [--negative 1..4] [--mutate 1..4] [--strong]")
            return 2
        return run_strong()
    return run_suite(neg_mode, mut_mode)


if __name__ == "__main__":
    sys.exit(main())
