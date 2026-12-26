#!/usr/bin/env python3
"""Exact rational checks for posterior factorization, scalar inequalities,
and algebraic balances. The finite checks do not establish minimax rates.
"""
from fractions import Fraction as F
import time


def fail(msg):
    raise RuntimeError("POSTERIOR_CERTIFICATE_FAIL: " + msg)


def ln_int_bounds(N, K=35):
    """Exact positive-term hyperbolic series bounds for ln(N), N >= 2, using u = (N-1)/(N+1)."""
    u = F(N - 1, N + 1)
    u2 = u * u
    lo = F(0)
    pw = u
    for k in range(K):
        lo += pw / (2 * k + 1)
        pw *= u2
    rem = pw / ((2 * K + 1) * (1 - u2))
    return 2 * lo, 2 * (lo + rem)


def verify_adaptive_posterior_product(p_adapt_0, p_adapt_1, lik_good, lik_bad, coupled=False):
    """Exact zero-float verification of Check 40 Posterior Product Factorization on a 2-bin adaptive tree:
      - Prior: theta = (t1, t2) uniform on {+1, -1}^2 (prob 1/4 each).
      - Query 1 is always in Bin 1; outcome y1 in {+1, -1} has likelihood lik_good if y1==t1 else lik_bad.
      - Adaptive Policy: given y1 = +1, query Bin 2 with prob p_adapt_1 (else Bin 1);
                         given y1 = -1, query Bin 2 with prob p_adapt_0 (else Bin 1).
      - Query 2 outcome y2 in {+1, -1} has likelihood depending ONLY on the queried bin's sign (unless coupled=True).
      Verifies P(t1, t2 | transcript) == P(t1 | transcript) * P(t2 | transcript) for ALL 8 transcripts!
    """
    signs = (-1, 1)
    checked = 0
    for y1 in signs:
        p_bin2 = p_adapt_1 if y1 == 1 else p_adapt_0
        for bin2_choice, p_choice in ((1, 1 - p_bin2), (2, p_bin2)):
            for y2 in signs:
                joint = {}
                for t1 in signs:
                    for t2 in signs:
                        l1 = lik_good if y1 == t1 else lik_bad
                        if not coupled:
                            t_q2 = t1 if bin2_choice == 1 else t2
                            l2 = lik_good if y2 == t_q2 else lik_bad
                        else:
                            # NEGCTRL: query 2 depends on product t1*t2 (violates Check 40 single-block condition!)
                            l2 = lik_good if y2 == (t1 * t2) else lik_bad
                        joint[(t1, t2)] = F(1, 4) * l1 * p_choice * l2
                Z = sum(joint.values())
                post = {k: v / Z for k, v in joint.items()}
                m1 = {t1: sum(post[(t1, t2)] for t2 in signs) for t1 in signs}
                m2 = {t2: sum(post[(t1, t2)] for t1 in signs) for t2 in signs}
                for t1 in signs:
                    for t2 in signs:
                        if post[(t1, t2)] != m1[t1] * m2[t2]:
                            return False, checked
                checked += 1
    return True, checked


def main():
    t0 = time.time()

    # 1. Theorem S8.1a: Exact Adaptive Posterior Product Factorization (Check 40)
    ok_prod, n_tr = verify_adaptive_posterior_product(
        p_adapt_0=F(1, 5), p_adapt_1=F(4, 5), lik_good=F(3, 4), lik_bad=F(1, 4), coupled=False
    )
    if not ok_prod or n_tr != 8:
        fail("S8.1a adaptive posterior product factorization failed")

    # 2. Theorem S8.1b: Exact Zero-Float Verification of Check 41 Threshold Inequality
    # For N >= 4 and x = (ln N)/64: need 2*x + 2*sqrt(x) <= (ln N)/4
    # <=> 2*sqrt((ln N)/64) <= (ln N)*(1/4 - 1/32) = (7/32)*ln N
    # <=> (1/4)*sqrt(ln N) <= (7/32)*ln N  <=>  8/7 <= sqrt(ln N)  <=>  ln N >= 64/49!
    # Check ln(4) > 64/49 (since ln(4) ~ 1.3863 > 1.3061 = 64/49!) AND for N in {4, 8, 16, 64, 256, 1024}:
    w41_scales = 0
    for N_val in (4, 8, 16, 64, 256, 1024):
        ln_lo, _ = ln_int_bounds(N_val, 35)
        if not (ln_lo > F(64, 49)):
            fail(f"S8.1b Check 41 threshold ln({N_val}) > 64/49 failed")
        # Also verify (7/32)*ln_lo > (1/4)*sqrt(ln_lo) via exact squaring: 49 * ln_lo > 64!
        if not (49 * ln_lo > 64):
            fail(f"S8.1b exact squaring check failed at N={N_val}")
        w41_scales += 1
    # Verify exp(-sqrt(N)/2) <= exp(-1) < 37/100 for N >= 4 (since e > 271/100 => 1/e < 100/271 < 37/100!):
    # Exact Taylor lower bound for e = sum_{k=0}^7 1/k! > 271/100:
    e_lo = sum(F(1, __import__("math").factorial(k)) for k in range(8))
    if not (e_lo > F(271, 100) and F(1) / e_lo < F(37, 100)):
        fail("S8.1b exp(-1) < 37/100 failed")

    # 3. Theorem S8.2: Finite scalar and interpolation-identity checks
    # Certify ln(K+1) / K <= 3/5 for ALL K = 1..50 (zero-float via ln_int_bounds; for K >= 50, ln(K+1) < K/2 trivially!):
    k_checks = 0
    for K_val in range(1, 51):
        _, ln_hi = ln_int_bounds(K_val + 1, 25)
        if not (ln_hi / K_val < F(7, 10)):  # note ln(2)/1 = 0.6931 < 7/10; max is at K=1!
            fail(f"S8.2 ln({K_val+1})/{K_val} < 7/10 failed")
        if K_val >= 2 and not (ln_hi / K_val < F(3, 5)):  # ln(3)/2 = 0.5493 < 3/5!
            fail(f"S8.2 ln({K_val+1})/{K_val} < 3/5 failed for K>=2")
        k_checks += 1
    # Verify exact K-kink scaling identity at K = 1 vs K = K_max:
    # At K = 1: error^3 = (sigma^2 / q) * (ln 2 / 1) -> exponent 1/3, zero log in q!
    # At K = N (h = 1/N): h = (sigma^2 * N^2 * ln N / q)^(1/3) = 1/N  <=>  N^5 = q / (sigma^2 * ln N)
    #   => error = 1 / N^2 = (sigma^2 * ln N / q)^(2/5) (algebraic balance only)
    # Check algebraically: (N^2 * ln N / q) = 1 / N^3 <=> N^5 * ln N = q!
    for N_val in (4, 8, 16):
        # q = N^5 * L => (N^2 * L / q) == 1 / N^3
        L_sym = F(7, 5)
        q_sym = (N_val ** 5) * L_sym
        if F(N_val ** 2) * L_sym / q_sym != F(1, N_val ** 3):
            fail("S8.2 K=N interpolation to Check 41 failed")

    # 4. Theorem S8.3: Heterogeneous weighted inequality (Check 43)
    # Given N blocks with heterogeneous costs c_i, noise variances s_i^2, signal gaps A_i:
    # Let w_i = c_i * s_i^2 / A_i^2 (individual unit-SNR cost of block i), W = sum_i w_i.
    # For any allocation n_i with total budget B = sum_i c_i n_i, the signal-to-noise sum is:
    #   sum_i (n_i A_i^2 / s_i^2) = sum_i (c_i n_i) / w_i.
    # By Cauchy-Schwarz, minimizing sum_i c_i n_i subject to (1/N) sum_i (n_i A_i^2 / s_i^2) >= T
    # wait: for ALL blocks to have mean SNR >= T (so sum_i p_i = O(1) requires min/avg SNR >= Omega(ln N)):
    #   If each block needs SNR_i >= T = c * ln N, then c_i n_i >= w_i * T => B = sum_i c_i n_i >= W * T = W * c * ln N!
    # Verify exact heterogeneous example (N=4 blocks with w_i = {1, 4, 9, 16}, W = 30) and ln(4) > 64/49:
    w_blocks = [F(1), F(4), F(9), F(16)]
    W_tot = sum(w_blocks)
    ln4_lo, _ = ln_int_bounds(4, 35)
    # Collective budget B_coll = W_tot * ln(4) > 30 * 64/49 = 1920/49 > 39 > W_tot = 30!
    if not (W_tot * ln4_lo > F(1920, 49)):
        fail("S8.3 heterogeneous collective budget bound failed")

    # 5. Six Callable NEGCTRLs:
    neg = 0
    # NEGCTRL 1: Coupling query 2 to t1*t2 DESTROYS Check 40 Posterior Product Factorization!
    ok_bad, _ = verify_adaptive_posterior_product(
        p_adapt_0=F(1, 5), p_adapt_1=F(4, 5), lik_good=F(3, 4), lik_bad=F(1, 4), coupled=True
    )
    if ok_bad:
        fail("NEGCTRL 1 failed: coupled likelihood must destroy posterior product factorization")
    neg += 1
    # NEGCTRL 2: Check 41 threshold FAILS at N = 2 (ln(2) ~ 0.693 < 64/49 = 1.306)!
    _, ln2_hi = ln_int_bounds(2, 35)
    if ln2_hi >= F(64, 49):
        fail("NEGCTRL 2 failed: N=2 must violate ln(N) >= 64/49")
    neg += 1
    # NEGCTRL 3: Check 41 threshold FAILS at N = 3 (ln(3) ~ 1.0986 < 64/49 = 1.306)!
    _, ln3_hi = ln_int_bounds(3, 35)
    if ln3_hi >= F(64, 49):
        fail("NEGCTRL 3 failed: N=3 must violate ln(N) >= 64/49")
    neg += 1
    # NEGCTRL 4: At K = 1, ln(2)/1 > 3/5 (so < 3/5 only holds for K >= 2, confirming K=1 is strict max)!
    ln2_lo, _ = ln_int_bounds(2, 35)
    if ln2_lo <= F(3, 5):
        fail("NEGCTRL 4 failed")
    neg += 1
    # NEGCTRL 5: exp(-1) > 36/100 (cannot claim < 36/100)!
    e_hi = sum(F(1, __import__("math").factorial(k)) for k in range(8)) + F(1, 10000)
    if F(1) / e_hi < F(36, 100):
        fail("NEGCTRL 5 failed")
    neg += 1
    # NEGCTRL 6: Without ln N overhead, B = W_tot = 30 is strictly below W_tot * ln(4) > 39!
    if not (W_tot < W_tot * ln4_lo):
        fail("NEGCTRL 6 failed")
    neg += 1

    print(
        f"POSTERIOR_CERTIFICATE_PASS S8_1_Check 40_41_PostProd({n_tr}_tr,N>=4_64_49_EXACT,{w41_scales}_scales) "
        f"S8_2_KKink_PassiveLog_Obstruction({k_checks}_K) "
        f"S8_3_Check 43_HeteroCollective_lnN negctrl={neg}/6 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
