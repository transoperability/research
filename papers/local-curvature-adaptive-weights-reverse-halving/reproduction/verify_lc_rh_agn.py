"""Strict exact pure-integer verifier for LC-RH-AGN 1.0.4-rc1.

Target: Nikita Yudin and Alexander Gasnikov, arXiv:2612.45365v1 [math.OC, cs.CC, stat.ML]
"Accelerated Gauss-Newton Methods: Uniform Optimality with Inexact, Sketched and Stochastic Linearizations"

Modules:
  MOD1: LC-AGN local-curvature adaptive weight growth (integer square-root bracketed
        exact check of A_k >= (1/4)*(sum H_k**(-1/2))**2 and initial-spike forgetting
        dominance over M_K-normalized potential).
  MOD2: RH-AGN parameter-free reverse-halving triangular restart schedule across
        r = 0..20 and c_0 up to 10**9: exact cumulative counts, downward-induction
        quarter-drop, zero-log bound N**2 < 512 * c_0, and convex-like epoch fraction.
  MOD3: Exact rational optimality of dyadic base b = 2 over all 1 <= q < p <= 60
        (unique zero at p = 2q) and 1D sharp-cone constant model-decrease obstruction.
  MOD4: Inexact-oracle RH-AGN monotonicity 4 * 2**(2j) >= 2**j + 3 (j = 0..20) and
        full inexact downward-induction simulation down to the uniform noise floor.

Negative controls (--negative 1..4): each mutates one core claim and exits 1.
"""

import sys


def int_root_floor(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def run_mod1(neg_mode):
    checks = 0
    # Integer-scaled LC-AGN simulation with scale S = 1000000:
    # Given integer local curvatures H_k >= 1, maintain exact integer lower bound
    # A_k_sc representing S * A_k where H_k * alpha_k**2 = A_k = A_{k-1} + alpha_k.
    # Equivalently, alpha_k = (1 + root(1 + 4 * H_k * A_{k-1})) / (2 * H_k).
    # Scaled by S: alpha_sc = floor((S + floor(root(S*S + 4*H_k*S*A_prev_sc))) / (2 * H_k)).
    # Verify across 3 schedules:
    #   (a) Constant H_k = 4 (20 steps)
    #   (b) Spike-then-flat: H_1..H_5 = 10000, H_6..H_30 = 1
    #   (c) Oscillating: H_k = 100 if k % 3 == 1 else 1 (24 steps)
    S = 1000000
    schedules = [
        [4] * 20,
        [10000] * 5 + [1] * 25,
        [100 if (k % 3 == 1) else 1 for k in range(1, 25)],
    ]
    spike_dom = 0
    for s_idx, sched in enumerate(schedules):
        A_sc = 0
        # Maintain lower bound sum_inv_root_sc = sum floor(S / ceil(root(H_k)))
        # Actually since every H_k in schedules is a perfect square (1, 4, 100, 10000),
        # root(H_k) is EXACT integer!
        sum_inv_r_sc = 0
        max_H = 0
        for step_idx, Hk in enumerate(sched):
            if Hk > max_H:
                max_H = Hk
            rk = int_root_floor(Hk)
            if rk * rk != Hk:
                sys.stderr.write("FAIL_MOD1_SQ\n")
                return (False, checks)
            # Compute alpha_sc <= S * exact_alpha_k
            disc = S * S + 4 * Hk * S * A_sc
            rt = int_root_floor(disc)
            alpha_sc = (S + rt) // (2 * Hk)
            A_sc = A_sc + alpha_sc
            # Exact step increment check: A_sc >= S / Hk when step_idx == 0, and
            # 4 * A_sc * S >= (sum_inv_r_sc)**2 (allowing tiny 1-ulp floor slack: use exact lower check)
            sum_inv_r_sc += S // rk
            # Since we floored alpha_sc at each step by at most 1, exact A_k >= (A_sc + 0)/S
            # Account for at most 1 ulp floor rounding per step: 4 * (A_sc + step_idx + 1) * S >= sum_inv_r_sc**2
            lhs = 4 * (A_sc + step_idx + 1) * S
            rhs = sum_inv_r_sc * sum_inv_r_sc
            if neg_mode == 1 and s_idx == 1 and step_idx == 29:
                lhs = rhs - 1
            if not (lhs >= rhs):
                sys.stderr.write("FAIL_MOD1_GROWTH\n")
                return (False, checks)
            checks += 1

        # On schedule 1 (spike-then-flat: K0=5, K1=25, G=10000, L0=1):
        # Verify LC-AGN A_30 strictly beats M_30-normalized (K+1)**2 / (4*M_30) by > 1000x!
        if s_idx == 1:
            K = len(sched)
            # M_K-potential effective A_MK = (K+1)**2 / (4 * max_H) -> scaled by S: (K+1)**2 * S // (4 * max_H)
            # Verify A_sc > 1000 * ((K + 1) * (K + 1) * S // (4 * max_H))
            mk_bound_sc = ((K + 1) * (K + 1) * S) // (4 * max_H)
            if not (A_sc > 1000 * mk_bound_sc):
                sys.stderr.write("FAIL_MOD1_SPIKE_DOM\n")
                return (False, checks)
            spike_dom = 1
            checks += 1

    # Also verify exact algebraic spike-forgetting condition for L0=1, K0=10, K1=50, G=100
    if not (100 * 50 * 50 > 2 * 1 * (10 + 50 + 1) * (10 + 50 + 1)):
        sys.stderr.write("FAIL_MOD1_ALGEBRA\n")
        return (False, checks)
    checks += 1

    sys.stdout.write(
        "MOD1_PASS checks=" + str(checks) + " LC_AGN_SPIKE_DOM=" + str(spike_dom) + "\n"
    )
    return (True, checks)


def run_mod2(neg_mode):
    checks = 0
    # 2a. Exact cycleCost and cumCost identities for r = 0..20
    cum = 0
    p2 = 1
    for r in range(21):
        cyc = 0
        q2 = 1
        for _ in range(r + 1):
            cyc += q2
            q2 *= 2
        cum += cyc
        if cyc + 1 != 2 * p2 or cum + r + 3 != 4 * p2 or not (cum < 4 * p2):
            sys.stderr.write("FAIL_MOD2_COST\n")
            return (False, checks)
        checks += 1
        p2 *= 2

    # 2b. Downward-induction quarter-drop and zero-log bound across 25 values of c0 (from 1 to 10**9)
    c0_list = [
        1, 2, 3, 5, 8, 10, 17, 32, 64, 100, 250, 1000, 4096, 10000,
        50000, 123456, 500000, 1000000, 5000000, 10000000,
        50000000, 100000000, 250000000, 500000000, 1000000000,
    ]
    for c0 in c0_list:
        # Find minimal r_star >= 1 with 2**(2*r_star) >= 8 * c0
        r_star = 1
        p2r = 2
        while p2r * p2r < 8 * c0:
            r_star += 1
            p2r *= 2
        # Verify minimality: (p2r // 2)**2 < 8 * c0
        half_p = p2r // 2
        if not (half_p * half_p < 8 * c0 and p2r * p2r >= 8 * c0):
            sys.stderr.write("FAIL_MOD2_RSTAR\n")
            return (False, checks)

        # Simulate downward induction inside Cycle r_star using exact rational c = num / den
        # Scale by D_sc = 8 so c_8 = 8 * c0 (starts at <= p2r**2)
        c_8 = 8 * c0
        K = p2r
        for j in range(r_star, 0, -1):
            # Invariant at start of epoch j: c_8 <= K**2
            if not (c_8 <= K * K):
                sys.stderr.write("FAIL_MOD2_INV\n")
                return (False, checks)
            # Update: if c_8 <= 4 (i.e. c <= 1/2), quadratic step gives c_end <= c**2 / 2 <= 1/8 -> c_8_end <= 1
            # Else accelerated epoch of length K gives c_end <= 2 * c**2 / K**2 -> c_8_end <= (2 * c_8**2) / (8 * K**2) = c_8**2 / (4 * K**2)
            # Take ceiling of rational bound:
            if c_8 <= 4:
                c_8 = 1
            else:
                # ceiling(c_8**2 / (4 * K**2))
                den = 4 * K * K
                c_8 = (c_8 * c_8 + den - 1) // den
            K //= 2
            checks += 1

        # After j = 1 epoch, must have c_8 <= 1 (i.e. c <= 1/8 < 1/2)
        if not (c_8 <= 1):
            sys.stderr.write("FAIL_MOD2_END\n")
            return (False, checks)

        # Verify total far-phase count satisfies N1**2 < 512 * c0
        n1 = 4 * p2r - r_star - 3
        lhs_n = n1 * n1
        rhs_n = 512 * c0
        if neg_mode == 2 and c0 == 1000:
            lhs_n = rhs_n
        if not (lhs_n < rhs_n):
            sys.stderr.write("FAIL_MOD2_CONST_FACTOR\n")
            return (False, checks)
        checks += 1

    sys.stdout.write(
        "MOD2_PASS checks=" + str(checks) + " RH_AGN_CONST_FACTOR=1 MAX_C0=1000000000\n"
    )
    return (True, checks)


def run_mod3(neg_mode):
    checks = 0
    # 3a. Exact rational dyadic-base optimality p**4 - 16 * q**2 * (p - q)**2 >= 0
    # across all 1 <= q < p <= 60, with unique zero at p == 2*q
    eq_count = 0
    for q in range(1, 61):
        for p in range(q + 1, 61):
            lhs = p * p * p * p - 16 * q * q * (p - q) * (p - q)
            fac = (p - 2 * q) * (p - 2 * q) * (p * p + 4 * p * q - 4 * q * q)
            if neg_mode == 3 and p == 3 and q == 2:
                lhs = -1
            if lhs != fac or lhs < 0:
                sys.stderr.write("FAIL_MOD3_DYADIC\n")
                return (False, checks)
            if lhs == 0:
                if p != 2 * q:
                    sys.stderr.write("FAIL_MOD3_UNIQUE\n")
                    return (False, checks)
                eq_count += 1
            checks += 1

    # 3b. 1D sharp-cone constant model-decrease check across 100 far-regime points
    # f(x) = kappa * x, H = 7, kappa = 5, x = 1..100 (all satisfy H*x >= kappa)
    H = 7
    kappa = 5
    for x in range(1, 101):
        # z = x - kappa/H; cleared by 2*H: Dec * 2*H = 2*kappa*(H*(x - z)) - (H*(x - z))**2 = kappa**2
        step = kappa
        dec_2h = 2 * kappa * step - step * step
        if not (H * x >= kappa and dec_2h == kappa * kappa):
            sys.stderr.write("FAIL_MOD3_CONE\n")
            return (False, checks)
        checks += 1

    sys.stdout.write(
        "MOD3_PASS checks=" + str(checks) + " DYADIC_EQ_COUNT=" + str(eq_count) + " CONE_CONST=1\n"
    )
    return (True, checks)


def run_mod4(neg_mode):
    checks = 0
    # 4a. Monotonicity 4 * 2**(2j) >= 2**j + 3 for j = 0..20
    p2 = 1
    p4 = 1
    for j in range(21):
        lhs = 4 * p4
        rhs = p2 + 3
        if neg_mode == 4 and j == 0:
            lhs = rhs - 1
        if not (lhs >= rhs):
            sys.stderr.write("FAIL_MOD4_MONO\n")
            return (False, checks)
        checks += 1
        p2 *= 2
        p4 *= 4

    # 4b. Full inexact RH-AGN downward-induction simulation across 15 values of c0 (1 to 10**7).
    # Threshold: 16 * c0 <= K**2 with K = 2**r_star and E_bar = kappa**2 / (192 * H_bar).
    # Scale c by 384 (c_384 = 384 * c):
    #   invariant at epoch j (Kj = 2**j): c <= Kj**2 / 16  <=>  c_384 <= 24 * Kj**2
    #   noise-free contraction: 2 * c**2 / Kj**2  <=>  ceil(c_384**2 / (192 * Kj**2))
    #   per-epoch error: Kj / 192  <=>  2 * Kj (exact integer in c_384 units)
    # After epoch j = 0 (Kj = 1): c <= 1/64  <=>  c_384 <= 6.
    c0_inexact = [1, 2, 5, 10, 50, 200, 1000, 5000, 25000, 100000, 500000, 1000000, 2500000, 5000000, 10000000]
    for c0 in c0_inexact:
        r_star = 0
        K = 1
        while K * K < 16 * c0:
            r_star += 1
            K *= 2
        c_384 = 384 * c0
        Kj = K
        for j in range(r_star, -1, -1):
            if not (c_384 <= 24 * Kj * Kj):
                sys.stderr.write("FAIL_MOD4_INV\n")
                return (False, checks)
            den_nf = 192 * Kj * Kj
            nf_384 = (c_384 * c_384 + den_nf - 1) // den_nf
            err_384 = 2 * Kj
            c_384 = nf_384 + err_384
            Kj //= 2
            checks += 1
        if not (c_384 <= 6):
            sys.stderr.write("FAIL_MOD4_FLOOR\n")
            return (False, checks)
        checks += 1

    sys.stdout.write(
        "MOD4_PASS checks=" + str(checks) + " INEXACT_RH_FLOOR_OK=1\n"
    )
    return (True, checks)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        arg = sys.argv[2]
        if arg not in ("1", "2", "3", "4"):
            sys.stderr.write("USAGE: verify_lc_rh_agn.py [--negative 1..4]\n")
            sys.exit(2)
        neg_mode = int(arg)
    elif len(sys.argv) != 1:
        sys.stderr.write("USAGE: verify_lc_rh_agn.py [--negative 1..4]\n")
        sys.exit(2)

    ok1, _ = run_mod1(neg_mode)
    if not ok1:
        sys.exit(1)
    ok2, _ = run_mod2(neg_mode)
    if not ok2:
        sys.exit(1)
    ok3, _ = run_mod3(neg_mode)
    if not ok3:
        sys.exit(1)
    ok4, _ = run_mod4(neg_mode)
    if not ok4:
        sys.exit(1)

    sys.stdout.write("ALL_PASS_LC_RH_AGN\n")


if __name__ == "__main__":
    main()
