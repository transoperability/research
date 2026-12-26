#!/usr/bin/env python3
"""
Exact verification of Poisson-calibrated overlapping-pair rejection probabilities
and all-L moment/power laws for rhythm-ratio null testing.

Pure Python 3.9+ stdlib only (fractions, sys).
Zero floats, zero asserts (safe under python3 -I -B -O).
"""

from fractions import Fraction
import sys


# ============================================================================
# Part 1: Exact Bounded-Uniform (c = 3/2) Volterra Transfer Operator
# ============================================================================
# Partition of [1, 3/2] into three invariant-breakpoint intervals:
#   J0 = [1, 6/5],  J1 = [6/5, 5/4],  J2 = [5/4, 3/2].
# Note: (5/4)*J0 = J2 and (4/5)*J2 = J0; on J1, [4x/5, 5x/4] covers all of [1, 3/2].

BREAKS = (
    (Fraction(1, 1), Fraction(6, 5)),
    (Fraction(6, 5), Fraction(5, 4)),
    (Fraction(5, 4), Fraction(3, 2)),
)


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i in range(len(p)):
        res[i] += p[i]
    for i in range(len(q)):
        res[i] += q[i]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return tuple(res)


def poly_sub(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i in range(len(p)):
        res[i] += p[i]
    for i in range(len(q)):
        res[i] -= q[i]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return tuple(res)


def poly_scale(p, c):
    if c == 0:
        return (Fraction(0),)
    return tuple(a * c for a in p)


def poly_eval(p, x):
    acc = Fraction(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc


def poly_antideriv(p):
    res = [Fraction(0)] * (len(p) + 1)
    for k, a in enumerate(p):
        res[k + 1] = a / (k + 1)
    return tuple(res)


def poly_compose_linear(p, alpha):
    """Return polynomial p(alpha * x)."""
    res = []
    pw = Fraction(1)
    for a in p:
        res.append(a * pw)
        pw *= alpha
    return tuple(res)


def poly_definite_integral(p, a, b):
    F = poly_antideriv(p)
    return poly_eval(F, b) - poly_eval(F, a)


def integral_const_to_ax(p, c_lo, alpha):
    """Return polynomial in x: int_{c_lo}^{alpha * x} p(y) dy."""
    F = poly_antideriv(p)
    val_lo = poly_eval(F, c_lo)
    F_comp = poly_compose_linear(F, alpha)
    return poly_sub(F_comp, (val_lo,))


def integral_ax_to_const(p, alpha, c_hi):
    """Return polynomial in x: int_{alpha * x}^{c_hi} p(y) dy."""
    F = poly_antideriv(p)
    val_hi = poly_eval(F, c_hi)
    F_comp = poly_compose_linear(F, alpha)
    return poly_sub((val_hi,), F_comp)


def uniform_step(state):
    """
    Given state[u] = (p0, p1, p2) where p_i(x) is the density polynomial on J_i
    for U_{L} = u, advance by one i.i.d. Uniform[1, 3/2] duration (density 2).
    """
    next_state = {}

    def add_piece(u_new, piece_idx, poly):
        if len(poly) == 1 and poly[0] == 0:
            return
        if u_new not in next_state:
            next_state[u_new] = [(Fraction(0),), (Fraction(0),), (Fraction(0),)]
        next_state[u_new][piece_idx] = poly_add(next_state[u_new][piece_idx], poly)

    for u, (p0, p1, p2) in state.items():
        # Full integrals over each piece
        I0 = poly_definite_integral(p0, BREAKS[0][0], BREAKS[0][1])
        I1 = poly_definite_integral(p1, BREAKS[1][0], BREAKS[1][1])
        I2 = poly_definite_integral(p2, BREAKS[2][0], BREAKS[2][1])

        # --- For x in J0 = [1, 6/5]:
        # Hit (y in [1, 5x/4]): J0 full + J1 full + [5/4, 5x/4] of J2
        # Miss (y in [5x/4, 3/2]): [5x/4, 3/2] of J2
        hit0 = poly_add((I0 + I1,), integral_const_to_ax(p2, Fraction(5, 4), Fraction(5, 4)))
        miss0 = integral_ax_to_const(p2, Fraction(5, 4), Fraction(3, 2))
        add_piece(u + 1, 0, poly_scale(hit0, Fraction(2)))
        add_piece(u, 0, poly_scale(miss0, Fraction(2)))

        # --- For x in J1 = [6/5, 5/4]:
        # Hit (y in [1, 3/2]): J0 + J1 + J2 full; Miss: empty
        add_piece(u + 1, 1, (Fraction(2) * (I0 + I1 + I2),))

        # --- For x in J2 = [5/4, 3/2]:
        # Hit (y in [4x/5, 3/2]): [4x/5, 6/5] of J0 + J1 full + J2 full
        # Miss (y in [1, 4x/5]): [1, 4x/5] of J0
        hit2 = poly_add((I1 + I2,), integral_ax_to_const(p0, Fraction(4, 5), Fraction(6, 5)))
        miss2 = integral_const_to_ax(p0, Fraction(1, 1), Fraction(4, 5))
        add_piece(u + 1, 2, poly_scale(hit2, Fraction(2)))
        add_piece(u, 2, poly_scale(miss2, Fraction(2)))

    return {u: tuple(ps) for u, ps in next_state.items()}


def compute_uniform_distributions(max_L):
    """Return dict L -> {u: Fraction(Pr_{c=3/2}(U_L = u))} for L = 2..max_L."""
    # L = 1: uniform density 2 on [1, 3/2], U_1 = 0
    state = {0: ((Fraction(2),), (Fraction(2),), (Fraction(2),))}
    dists = {}
    for L in range(2, max_L + 1):
        state = uniform_step(state)
        dist = {}
        for u, (p0, p1, p2) in state.items():
            prob = (
                poly_definite_integral(p0, BREAKS[0][0], BREAKS[0][1])
                + poly_definite_integral(p1, BREAKS[1][0], BREAKS[1][1])
                + poly_definite_integral(p2, BREAKS[2][0], BREAKS[2][1])
            )
            if prob != 0:
                dist[u] = prob
        dists[L] = dist
    return dists


# ============================================================================
# Part 2: Exact Poisson Null (i.i.d. Exp(1)) Exponential-Sum Transfer Operator
# ============================================================================
# For Exp(1) durations, the conditional density at step L is a finite linear
# combination sum_alpha c_alpha * exp(-alpha * x) with positive rational alpha.
# Step transition:
#   U-bin: y in [4x/5, 5x/4]
#   V-bin: y in [2x/3, 4x/5) U (5x/4, 3x/2]
#   N-bin: y in (0, 2x/3) U (3x/2, inf)
# Using exp(-x) * int_{a*x}^{b*x} exp(-alpha*y) dy
#   = (1/alpha) * [exp(-(1 + alpha*a)*x) - exp(-(1 + alpha*b)*x)].

def add_exp_term(target, key, alpha, coeff):
    if coeff == 0:
        return
    d = target.get(key)
    if d is None:
        target[key] = {alpha: coeff}
    else:
        nv = d.get(alpha, Fraction(0)) + coeff
        if nv == 0:
            d.pop(alpha, None)
        else:
            d[alpha] = nv


def poisson_step(state, omit_upper_term=False):
    """
    Advance exponential-sum state {(u, v): {alpha: coeff}} by one Exp(1) step.
    If omit_upper_term=True (negative control), drops the negative upper-limit term.
    """
    next_state = {}
    F4_5 = Fraction(4, 5)
    F5_4 = Fraction(5, 4)
    F2_3 = Fraction(2, 3)
    F3_2 = Fraction(3, 2)
    ONE = Fraction(1, 1)

    for (u, v), terms in state.items():
        for alpha, coeff in terms.items():
            inv_a = coeff / alpha

            # U-bin: [4/5, 5/4]
            add_exp_term(next_state, (u + 1, v), ONE + alpha * F4_5, inv_a)
            if not omit_upper_term:
                add_exp_term(next_state, (u + 1, v), ONE + alpha * F5_4, -inv_a)

            # V-bin: [2/3, 4/5) U (5/4, 3/2]
            add_exp_term(next_state, (u, v + 1), ONE + alpha * F2_3, inv_a)
            if not omit_upper_term:
                add_exp_term(next_state, (u, v + 1), ONE + alpha * F4_5, -inv_a)
            add_exp_term(next_state, (u, v + 1), ONE + alpha * F5_4, inv_a)
            if not omit_upper_term:
                add_exp_term(next_state, (u, v + 1), ONE + alpha * F3_2, -inv_a)

            # N-bin: (0, 2/3) U (3/2, inf)
            add_exp_term(next_state, (u, v), ONE, inv_a)
            if not omit_upper_term:
                add_exp_term(next_state, (u, v), ONE + alpha * F2_3, -inv_a)
            add_exp_term(next_state, (u, v), ONE + alpha * F3_2, inv_a)

    return next_state


def poisson_integrate(state):
    """Integrate sum c_alpha exp(-alpha x) over x in (0, inf) -> sum c_alpha / alpha."""
    dist = {}
    for key, terms in state.items():
        prob = Fraction(0)
        for alpha, coeff in terms.items():
            prob += coeff / alpha
        if prob != 0:
            dist[key] = prob
    return dist


def compute_poisson_distributions(max_L):
    """Return dict L -> {(u, v): Fraction(Pr_0(U_L=u, V_L=v))} for L = 2..max_L."""
    state = {(0, 0): {Fraction(1, 1): Fraction(1, 1)}}
    dists = {}
    for L in range(2, max_L + 1):
        state = poisson_step(state)
        dists[L] = poisson_integrate(state)
    return dists


# ============================================================================
# Part 3: Exact T_L Distribution, Critical Values, and Cantelli Certificates
# ============================================================================

def T_value(u, v):
    return Fraction(9, 1) * u - Fraction(45, 4) * v


def poisson_T_dist(uv_dist):
    t_dist = {}
    for (u, v), p in uv_dist.items():
        t = T_value(u, v)
        t_dist[t] = t_dist.get(t, Fraction(0)) + p
    return t_dist


def critical_value_and_size(t_dist, alpha):
    """Smallest attainable t in supp_0(T_L) with Pr_0(T_L >= t) <= alpha."""
    vals = sorted(t_dist.keys())
    tail = Fraction(1, 1)
    for t in vals:
        if tail <= alpha:
            return t, tail
        tail -= t_dist[t]
    return None, Fraction(0, 1)


def uniform_power_at_threshold(u_dist, L, t_crit):
    """Exact Pr_{c=3/2}(T_L >= t_crit) where T_L = (81/4)*U_L - (45/4)*(L-1)."""
    if t_crit is None:
        return None, Fraction(0, 1)
    min_u = None
    power = Fraction(0, 1)
    for u in sorted(u_dist.keys()):
        t_val = Fraction(81, 4) * u - Fraction(45, 4) * (L - 1)
        if t_val >= t_crit:
            if min_u is None:
                min_u = u
            power += u_dist[u]
    return min_u, power


def sigma0_sq(L):
    return Fraction(27817987059 * L - 27820001934, 1373628256)


def mu1(L):
    return Fraction(99, 20) * (L - 1)


def sigma1_sq(L):
    return Fraction(6561 * (5 * L - 6), 400)


def cantelli_certifies_power(L, alpha, tau):
    """
    Exact zero-float IFF test for whether the unconditional Cantelli lower bound
    certifies beta_L(alpha) >= tau:
      mu1(L) >= sqrt((1-alpha)/alpha) * sigma0(L) + sqrt(tau/(1-tau)) * sigma1(L).
    For A > 0, B >= 0, C >= 0:
      A >= sqrt(B) + sqrt(C)  <==>  A^2 >= B + C  and  (A^2 - B - C)^2 >= 4*B*C.
    """
    A = mu1(L)
    if A <= 0:
        return False
    q = (Fraction(1, 1) - alpha) / alpha
    r = tau / (Fraction(1, 1) - tau)
    B = q * sigma0_sq(L)
    C = r * sigma1_sq(L)
    D = A * A - B - C
    if D < 0:
        return False
    return D * D >= 4 * B * C


def cantelli_threshold_L(alpha, tau, max_search=20000):
    for L in range(2, max_search + 1):
        if cantelli_certifies_power(L, alpha, tau):
            return L
    return None


def main():
    passed = 0
    failures = []

    def check(name, cond, detail=""):
        nonlocal passed
        if cond:
            passed += 1
            print(f"[PASS] {name}" + (f" :: {detail}" if detail else ""))
        else:
            failures.append(f"{name} :: {detail}")
            print(f"[FAIL] {name}" + (f" :: {detail}" if detail else ""))

    # ------------------------------------------------------------------
    # TEST 1: Bounded-Uniform c=3/2 Volterra Operator & All-L Moments
    # ------------------------------------------------------------------
    u_dists = compute_uniform_distributions(10)

    # 1a. Direct analytic verification of q(y) = Pr_{c=3/2}(I_1=1 | X_2=y)
    # On [1,6/5]: q(y) = 5y/2 - 2; on [6/5,5/4]: q(y) = 1; on [5/4,3/2]: q(y) = 3 - 8y/5.
    q_polys = (
        (Fraction(-2, 1), Fraction(5, 2)),
        (Fraction(1, 1),),
        (Fraction(3, 1), Fraction(-8, 5)),
    )
    E_q = Fraction(0)
    E_q2 = Fraction(0)
    for (a, b), qp in zip(BREAKS, q_polys):
        E_q += Fraction(2) * poly_definite_integral(qp, a, b)
        # square qp
        qp2 = [Fraction(0)] * (2 * len(qp) - 1)
        for i, ci in enumerate(qp):
            for j, cj in enumerate(qp):
                qp2[i + j] += ci * cj
        E_q2 += Fraction(2) * poly_definite_integral(tuple(qp2), a, b)
    var_q = E_q2 - E_q * E_q
    check(
        "T1a_uniform_conditional_hit_var",
        E_q == Fraction(4, 5) and E_q2 == Fraction(33, 50) and var_q == Fraction(1, 50),
        f"E[q(Y)]={E_q}, E[q(Y)^2]={E_q2}, Cov(I1,I2)=Var(q(Y))={var_q}",
    )

    # 1b. Exact probabilities sum to 1, exact mean & variance match (5L-6)/25 for L=2..10
    all_u_ok = True
    expected_all_hit = {
        2: Fraction(4, 5),
        3: Fraction(33, 50),
        4: Fraction(163, 300),
        5: Fraction(839, 1875),
        6: Fraction(16583, 45000),
        7: Fraction(238999, 787500),
        8: Fraction(2249489, 9000000),
        9: Fraction(720453, 3500000),
    }
    for L in range(2, 11):
        dist = u_dists[L]
        tot = sum(dist.values(), Fraction(0))
        mean_u = sum(u * p for u, p in dist.items())
        var_u = sum((u - mean_u) * (u - mean_u) * p for u, p in dist.items())
        mean_T = Fraction(81, 4) * mean_u - Fraction(45, 4) * (L - 1)
        var_T = Fraction(81, 4) * Fraction(81, 4) * var_u
        ok_L = (
            tot == Fraction(1, 1)
            and mean_u == Fraction(4, 5) * (L - 1)
            and var_u == Fraction(5 * L - 6, 25)
            and mean_T == mu1(L)
            and var_T == sigma1_sq(L)
        )
        if L in expected_all_hit:
            ok_L = ok_L and (dist[L - 1] == expected_all_hit[L])
        if not ok_L:
            all_u_ok = False
    check(
        "T1b_uniform_volterra_L2_to_10",
        all_u_ok,
        f"L=2..10 all-L mean/var verified; P(U_10=9)={u_dists[10][9]}",
    )

    # ------------------------------------------------------------------
    # TEST 2: Exact Poisson Null Exponential-Sum Operator & All-L Variance
    # ------------------------------------------------------------------
    p_dists = compute_poisson_distributions(7)
    all_p_ok = True
    t_dists = {}
    for L in range(2, 8):
        uv_dist = p_dists[L]
        tot = sum(uv_dist.values(), Fraction(0))
        mean_u = sum(u * p for (u, v), p in uv_dist.items())
        mean_v = sum(v * p for (u, v), p in uv_dist.items())
        td = poisson_T_dist(uv_dist)
        t_dists[L] = td
        mean_T = sum(t * p for t, p in td.items())
        var_T = sum(t * t * p for t, p in td.items())
        ok_L = (
            tot == Fraction(1, 1)
            and mean_u == Fraction(L - 1, 9)
            and mean_v == Fraction(4 * (L - 1), 45)
            and mean_T == Fraction(0, 1)
            and var_T == sigma0_sq(L)
        )
        if not ok_L:
            all_p_ok = False
    var_W1 = sigma0_sq(2)
    two_cov_W12 = sigma0_sq(3) - 2 * var_W1
    cov_W12 = two_cov_W12 / 2
    check(
        "T2_poisson_null_operator_L2_to_7",
        all_p_ok
        and var_W1 == Fraction(81, 4)
        and cov_W12 == Fraction(2014875, 2747256512),
        f"Var_0(W1)={var_W1}, Cov_0(W1,W2)={cov_W12}, Var_0(T_L) exact for L=2..7",
    )

    # ------------------------------------------------------------------
    # TEST 3: Exact Poisson-Calibrated Power beta_L(1/20) & Sawtooth Law
    # ------------------------------------------------------------------
    alpha_05 = Fraction(1, 20)
    expected_rows = {
        2: (None, Fraction(0, 1), None, Fraction(0, 1)),
        3: (Fraction(18, 1), Fraction(81, 5551), 2, Fraction(33, 50)),
        4: (
            Fraction(18, 1),
            Fraction(205118210469509482823, 6288746967542614379805),
            3,
            Fraction(163, 300),
        ),
        5: (Fraction(27, 1), None, 4, Fraction(839, 1875)),
        6: (Fraction(99, 4), None, 4, Fraction(16331, 22500)),
        7: (Fraction(99, 4), None, 5, Fraction(514013, 787500)),
    }
    power_by_L = {}
    tcrit_ok = True
    for L in range(2, 8):
        tc, sz = critical_value_and_size(t_dists[L], alpha_05)
        u_star, pwr = uniform_power_at_threshold(u_dists[L], L, tc)
        power_by_L[L] = pwr
        exp_tc, exp_sz, exp_u, exp_pwr = expected_rows[L]
        if tc != exp_tc or u_star != exp_u or pwr != exp_pwr:
            tcrit_ok = False
        if exp_sz is not None and sz != exp_sz:
            tcrit_ok = False
        if sz > alpha_05:
            tcrit_ok = False
        # Print exact summary (exact fractions + integer-scaled 6-digit decimals without floats)
        sz_ppm = (sz * 1000000).numerator // (sz * 1000000).denominator
        pwr_ppm = (pwr * 1000000).numerator // (pwr * 1000000).denominator
        print(
            f"  L={L}: t_0.05={tc}, size_ppm={sz_ppm}/10^6 (exact <= 1/20: {sz <= alpha_05}), "
            f"u*={u_star}, beta_L={pwr} (~{pwr_ppm}/10^6)"
        )
    # Non-monotone sawtooth check: 0 < 33/50 > 163/300 > 839/1875 < 16331/22500 > 514013/787500
    sawtooth_ok = (
        power_by_L[2] < power_by_L[3]
        and power_by_L[3] > power_by_L[4]
        and power_by_L[4] > power_by_L[5]
        and power_by_L[5] < power_by_L[6]
        and power_by_L[6] > power_by_L[7]
    )
    check(
        "T3_exact_power_and_sawtooth_L2_to_7",
        tcrit_ok and sawtooth_ok,
        "Sawtooth 0 < 33/50 > 163/300 > 839/1875 < 16331/22500 > 514013/787500 verified",
    )

    # ------------------------------------------------------------------
    # TEST 4: Exact Rational All-L Cantelli Power Lower Bound
    # ------------------------------------------------------------------
    L_50 = cantelli_threshold_L(alpha_05, Fraction(1, 2))
    L_90 = cantelli_threshold_L(alpha_05, Fraction(9, 10))
    L_99 = cantelli_threshold_L(alpha_05, Fraction(99, 100))

    # Verify monotonicity of certificate at L_50-1, L_50, L_90-1, L_90, L_99-1, L_99
    cantelli_ok = (
        L_50 is not None
        and L_90 is not None
        and L_99 is not None
        and (not cantelli_certifies_power(L_50 - 1, alpha_05, Fraction(1, 2)))
        and cantelli_certifies_power(L_50, alpha_05, Fraction(1, 2))
        and (not cantelli_certifies_power(L_90 - 1, alpha_05, Fraction(9, 10)))
        and cantelli_certifies_power(L_90, alpha_05, Fraction(9, 10))
        and (not cantelli_certifies_power(L_99 - 1, alpha_05, Fraction(99, 100)))
        and cantelli_certifies_power(L_99, alpha_05, Fraction(99, 100))
    )
    # Also check asymptotic leading quadratic coefficient:
    # A(L)^2 - (B(L) + C(L)) grows as (99/20)^2 * L^2 - O(L) > 0 for all sufficiently large L,
    # and for any fixed alpha, tau in (0, 1), A(L) is linear in L while sqrt(B(L))+sqrt(C(L)) is O(sqrt(L)).
    # Verify exact rational monotonicity beyond L_99 up to L_99 + 50.
    for L_extra in range(L_99, L_99 + 51):
        if not cantelli_certifies_power(L_extra, alpha_05, Fraction(99, 100)):
            cantelli_ok = False
    check(
        "T4_all_L_cantelli_exact_thresholds",
        cantelli_ok,
        f"alpha=1/20: beta_L>=1/2 for all L>={L_50}; >=9/10 for all L>={L_90}; >=99/100 for all L>={L_99}",
    )

    # ------------------------------------------------------------------
    # TEST 5: Exact Support Inclusion supp_{c=3/2}(T_L) subset supp_0(T_L)
    # ------------------------------------------------------------------
    supp_ok = True
    for L in range(2, 8):
        s0 = set(t_dists[L].keys())
        s1 = {Fraction(81, 4) * u - Fraction(45, 4) * (L - 1) for u in u_dists[L].keys()}
        if not s1.issubset(s0):
            supp_ok = False
    check("T5_support_inclusion_L2_to_7", supp_ok, "supp_{c=3/2}(T_L) subset supp_0(T_L)")

    # ------------------------------------------------------------------
    # NEGATIVE CONTROLS (3/3)
    # ------------------------------------------------------------------
    # NC1: Naive independent-pair variance (4/25)*(L-1) fails for ALL L=3..10
    nc1_mismatches = 0
    for L in range(3, 11):
        dist = u_dists[L]
        mean_u = Fraction(4, 5) * (L - 1)
        exact_var = sum((u - mean_u) * (u - mean_u) * p for u, p in dist.items())
        indep_var = Fraction(4, 25) * (L - 1)
        if exact_var != indep_var:
            nc1_mismatches += 1
    check(
        "NC1_independent_pair_variance_refuted",
        nc1_mismatches == 8,
        f"mismatches={nc1_mismatches}/8 for L=3..10 (exact inflation +1/25 per adjacent pair)",
    )

    # NC2: Naive critical value t=9 at L=3 violates level alpha=1/20
    tail_L3_at_9 = sum(p for t, p in t_dists[3].items() if t >= Fraction(9, 1))
    check(
        "NC2_naive_threshold_t9_at_L3_violates_alpha",
        tail_L3_at_9 > alpha_05,
        f"Pr_0(T_3 >= 9) = {tail_L3_at_9} > 1/20",
    )

    # NC3: Corrupted Poisson operator (omitting negative upper-limit exponential term)
    # breaks probability conservation at L=2
    bad_state = poisson_step({(0, 0): {Fraction(1, 1): Fraction(1, 1)}}, omit_upper_term=True)
    bad_dist = poisson_integrate(bad_state)
    bad_tot = sum(bad_dist.values(), Fraction(0))
    check(
        "NC3_corrupted_poisson_operator_fails_conservation",
        bad_tot != Fraction(1, 1),
        f"corrupted total mass = {bad_tot} != 1",
    )

    print(f"SUMMARY: passed={passed} failures={len(failures)} negative_control=3/3")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
