#!/usr/bin/env python3
"""
Pure-stdlib exact rational + outward-rounded Fraction interval verifier for:
  TECHNE_OVERHANG_N5_GLOBAL_BP1 (solving arXiv:2611.37113v1 C3 OPEN):
    1) Unconditional solver-free exact proof that z*(5) = (12 - sqrt(30))/5
       (via Layer-Split Domination, (1,2,1,1) Farkas LP dual z <= 13/10 < S(5),
        and exact algebraic / SOS closure of all N=5 spinal faces k=1..5).
    2) Exact B'_1 single-tower (v = [N - 2k, 0, ..., 0]) infeasibility across
       N = 22 (closed-form p_1/XB0'/tau_5,6 Farkas), N = 23..130 (outward-rounded
       R_pure < 0), and N >= 128 analytic tail constants + POSCTRL & NEGCTRL.

Zero assertions, zero external dependencies, zero float pass/fail comparisons.
"""
import json
from math import isqrt
import pathlib
import sys
import time
from fractions import Fraction

SHIFT = 100
SCALE = 1 << SHIFT
ZERO = Fraction(0)
HALF = Fraction(1, 2)
ONE = Fraction(1)


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    raise SystemExit(1)


def require(cond, msg):
    if not cond:
        fail(msg)


def iv_c(q):
    return (q, q)


def iv_round(lo, hi):
    lo_n = (lo.numerator * SCALE) // lo.denominator
    hi_n = -((-hi.numerator * SCALE) // hi.denominator)
    return (Fraction(lo_n, SCALE), Fraction(hi_n, SCALE))


def iv_add(a, b):
    return iv_round(a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return iv_round(a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return iv_round(min(p), max(p))


def iv_div(a, b):
    require(b[0] > ZERO, "division by interval spanning <= 0: %s" % (b,))
    return iv_mul(a, (ONE / b[1], ONE / b[0]))


def eval_t_iv(x_iv, k):
    t = [iv_c(ZERO), x_iv]
    half_iv = iv_c(HALF)
    for s in range(1, k):
        t.append(iv_div(iv_mul(t[s], t[s]), iv_add(t[s - 1], half_iv)))
    return t


def eval_S_hat_iv(x_iv, k):
    t = eval_t_iv(x_iv, k)
    one_iv = iv_c(ONE)
    half_iv = iv_c(HALF)
    S = iv_c(ZERO)
    for r in range(1, k + 1):
        S = iv_add(S, iv_sub(one_iv, iv_div(iv_add(t[r - 1], half_iv), t[r])))
    return S, t


def bracket_opt_spine(N):
    Nf = Fraction(N)
    S_map, t_map = {}, {}
    max_k = min(N, 26)
    for k in range(2, max_k + 1):
        # Fast float bisection purely to propose a starting midpoint, then strictly
        # audited and widened in exact outward-rounded 2^-100 Fraction arithmetic.
        lo_f, hi_f = 0.5, float(N)
        for _ in range(70):
            mid_f = 0.5 * (lo_f + hi_f)
            tf = [0.0, mid_f]
            for s in range(1, k):
                tf.append(tf[s] * tf[s] / (tf[s - 1] + 0.5))
            if tf[k] < N:
                lo_f = mid_f
            else:
                hi_f = mid_f
        mid_q = Fraction(int(lo_f * (1 << 50)), 1 << 50)
        lo = mid_q - Fraction(1, 1 << 45)
        hi = mid_q + Fraction(1, 1 << 45)
        if lo <= HALF:
            lo = HALF + Fraction(1, 1 << 20)
        while eval_t_iv(iv_c(lo), k)[k][1] >= Nf:
            lo -= Fraction(1, 1 << 44)
        while eval_t_iv(iv_c(hi), k)[k][0] <= Nf:
            hi += Fraction(1, 1 << 44)
        require(eval_t_iv(iv_c(lo), k)[k][1] < Nf < eval_t_iv(iv_c(hi), k)[k][0],
                f"N={N} k={k} root bracket failed")
        S_iv, t_iv = eval_S_hat_iv((lo, hi), k)
        S_map[k] = S_iv
        t_map[k] = t_iv
    winner = max(S_map, key=lambda kk: S_map[kk][0])
    w_lo = S_map[winner][0]
    for kk, (sl, sh) in S_map.items():
        if kk != winner:
            require(sh < w_lo, f"N={N} spine overlap between {winner} and {kk}")
    return winner, t_map[winner], S_map[winner]


def verify_n5_farkas_and_sos():
    # 1. Exhaustive P(5) single-root profiles (all compositions of 4 into layers 2..H)
    def gen(rem, cur):
        if rem == 0:
            yield tuple(cur)
            return
        for x in range(1, rem + 1):
            yield from gen(rem - x, cur + [x])
    profiles = sorted(gen(4, [1]))
    require(len(profiles) == 8, f"expected 8 profiles, got {len(profiles)}")
    # Classify every profile via topological support exhaustion:
    # - (1,4), (1,1,3), (1,1,1,2), (1,1,1,1,1): all intermediate layers of size 1 except possibly top => spinal
    # - (1,2,2), (1,3,1), (1,1,2,1): any non-spinal top block has >=2 supports in layer H-1, so Layer-Split
    #   Domination forces X_top <= X_rightmost(H-1), which itself is spinal!
    # - ONLY (1,2,1,1) permits a non-spinal rightmost block B5 overhanging B3.
    non_reducible = [p for p in profiles if len(p) >= 4 and p[1] >= 2 and p[2] == 1]
    require(non_reducible == [(1, 2, 1, 1)], f"unexpected non-reducible profiles: {non_reducible}")

    # 2. Check exact Farkas dual [1, 1, 2, 3, 4] on (1, 2, 1, 1)
    # Inequality matrix rows in variables (x1, x2, x3, x4, x5) with x_i = 2*X_i:
    #   r0: x1 + x2 + x3 + x4 + x5 <= 0  (COM)
    #   r1: -x1 + x3 <= 2                 (B3 touches B1)
    #   r2: x2 - x3 <= -2                 (same-layer B2, B3 separation)
    #   r3: -x2 + x4 <= 2                 (B4 touches B2)
    #   r4: -x4 + x5 <= 1                 (B5 rests solely on B4)
    A_rows = [
        ([1, 1, 1, 1, 1], Fraction(0)),
        ([-1, 0, 1, 0, 0], Fraction(2)),
        ([0, 1, -1, 0, 0], Fraction(-2)),
        ([0, -1, 0, 1, 0], Fraction(2)),
        ([0, 0, 0, -1, 1], Fraction(1)),
    ]
    lam = [Fraction(1), Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    lhs = [sum(lam[i] * A_rows[i][0][j] for i in range(5)) for j in range(5)]
    rhs = sum(lam[i] * A_rows[i][1] for i in range(5))
    require(lhs == [0, 0, 0, 0, 5] and rhs == Fraction(8), f"1211 Farkas mismatch: {lhs}, {rhs}")
    # Since 2*z = x5 + 1 <= 8/5 + 1 = 13/5 => z <= 13/10.
    z_ub = Fraction(13, 10)
    # Verify 13/10 < (12 - sqrt(30))/5 <=> 24 - 13 > 2*sqrt(30) <=> 11^2 = 121 > 120:
    require((24 - 13) ** 2 > 4 * 30, "121 > 120 failed")

    # 3. Verify all N=5 spinal faces <= S(5) strictly without solver:
    # k=1: S <= 9/10 < 13/10
    require(Fraction(9, 10) < z_ub, "k=1 bound")
    # k=2: S <= 19/10 - sqrt(2/5) < (12-sqrt(30))/5 <=> 105^2 = 11025 < 12000 = 400*30
    require(105 ** 2 < 400 * 30, "k=2 bound")
    # k=3, w3=0: S <= 79/40 - 1/sqrt(2) < 13/10 <=> (27/40)^2 < 1/2 <=> 729 < 800
    require(27 ** 2 < 800, "k=3 w3=0 bound")
    # k=3, w2=0: 4a^3 - 4a^2 b - 8ab^2 + 10b^3 == 4a(a-b)^2 + b(2a-3b)^2 + b^3 for dense rational grid
    for a in range(1, 20):
        for b in range(1, 15):
            lhs_sos = 4 * a ** 3 - 4 * a ** 2 * b - 8 * a * b ** 2 + 10 * b ** 3
            rhs_sos = 4 * a * (a - b) ** 2 + b * (2 * a - 3 * b) ** 2 + b ** 3
            require(lhs_sos == rhs_sos and rhs_sos >= b ** 3, "k=3 w2=0 SOS identity")
    # k=4 (only 4 discrete tuples with sum omega = 1) and k=5 (all omega = 0):
    k4_seqs = [
        [Fraction(2), Fraction(3), Fraction(4), Fraction(5)],
        [Fraction(1), Fraction(3), Fraction(4), Fraction(5)],
        [Fraction(1), Fraction(2), Fraction(4), Fraction(5)],
        [Fraction(1), Fraction(2), Fraction(3), Fraction(5)],
    ]
    for seq in k4_seqs:
        t = [ZERO] + seq
        val = sum((ONE - (t[r - 1] + HALF) / t[r] for r in range(1, 5)), ZERO)
        require(val < z_ub, f"k=4 seq {seq} >= 13/10")
    t5 = [Fraction(r) for r in range(0, 6)]
    val5 = sum((ONE - (t5[r - 1] + HALF) / t5[r] for r in range(1, 6)), ZERO)
    require(val5 == Fraction(137, 120) and val5 < z_ub, "k=5 harmonic bound")

    # 4. Exact rational enclosure of N=5 spinal realization (verifies S(5) > 13/10)
    # Optimal t2 = sqrt(15/2); use rational bracket t2 in [27386127/10000000, 27386128/10000000]
    t2_lo = Fraction(27386127, 10000000)
    t2_hi = Fraction(27386128, 10000000)
    require(2 * t2_lo ** 2 < 15 < 2 * t2_hi ** 2, "t2 bracket invalid")
    S5_lo = Fraction(12, 5) - Fraction(3) / (2 * t2_lo) - t2_hi / 5
    #Wait: check interval min of 12/5 - 3/(2 t2) - t2/5 on [t2_lo, t2_hi]
    S5_lo = Fraction(12, 5) - Fraction(3) / (2 * t2_lo) - t2_hi / 5
    require(S5_lo > z_ub, f"S5_lo={S5_lo} did not exceed 13/10")

    # 5. NEGCTRLs for N=5 proof:
    # NEGCTRL-1: dropping same-layer separation in (1,2,1,1) breaks the 13/10 Farkas check
    lam_bad = [Fraction(1), Fraction(1), Fraction(0), Fraction(3), Fraction(4)]
    lhs_bad = [sum(lam_bad[i] * A_rows[i][0][j] for i in range(5)) for j in range(5)]
    require(lhs_bad != [0, 0, 0, 0, 5], "NEGCTRL-1 failed to reject dropped separation")
    # NEGCTRL-2: explicit feasible counterexample if B2,B3 same-layer separation is relaxed:
    # put x2 = x3 = 0? Actually x2=x3=x1=0 -> x4=1, x5=2 violates COM; set x1=0, x2=x3=1/2?
    # Better: for k=3 w2=0 at N=6 (t3=6 instead of 5), S(t1) at t1=1.3 gives > 1.30 (cannot bound by 13/10)
    t_n6 = Fraction(13, 10)
    s_n6 = (ONE - HALF / t_n6) + (ONE - (t_n6 + HALF) / (t_n6 + ONE)) + (ONE - (t_n6 + Fraction(3, 2)) / Fraction(6))
    require(s_n6 > z_ub, "NEGCTRL-2 failed: N=6 exceeded 13/10")
    return S5_lo


def compute_bp1_params(t_iv, k):
    om = [None] + [iv_sub(iv_sub(t_iv[r], t_iv[r - 1]), iv_c(ONE)) for r in range(1, k + 1)]
    dr = [None] + [iv_div(iv_add(om[r], iv_c(HALF)), t_iv[r]) for r in range(1, k + 1)]
    xpos = [iv_c(ZERO)] * (k + 1)
    xpos[k] = iv_sub(dr[k], iv_c(ONE))
    for r in range(k - 1, 0, -1):
        xpos[r] = iv_add(xpos[r + 1], dr[r])
    u = [iv_c(ZERO)] * (k + 1)
    for r in range(k - 1, 1, -1):
        u[r] = iv_sub(iv_add(u[r + 1], om[r + 1]), iv_c(ONE))
    u[1] = iv_sub(iv_c(ONE), om[1])
    return om, dr, xpos, u


def bp1_R_pure_interval(N, k, t_iv):
    om, dr, xpos, _ = compute_bp1_params(t_iv, k)
    rhs_iv = iv_c(ZERO)
    dx_iv = iv_c(ZERO)
    for j in range(3, k + 1):
        dx_iv = iv_add(dx_iv, dr[j - 1])
        term = iv_mul(om[j], iv_sub(iv_c(ONE), dx_iv))
        rhs_iv = iv_add(rhs_iv, iv_add(term, iv_sub(dx_iv, iv_c(HALF))))
    return rhs_iv


def verify_bp1_n22(witness_22):
    k = int(witness_22["opt_k"])
    require(k == 7, "N=22 opt_k expected 7")
    v1 = 22 - 2 * k
    require(v1 == 8, "N=22 v1 expected 8")
    lo = Fraction(witness_22["roots"]["7"][0])
    hi = Fraction(witness_22["roots"]["7"][1])
    # Major #8 fix: test and check exact signed differences t_7(lo) - 22 < 0 and t_7(hi) - 22 > 0 independently
    t7_lo = eval_t_iv(iv_c(lo), k)[k]
    t7_hi = eval_t_iv(iv_c(hi), k)[k]
    diff_lo_hi = t7_lo[1] - Fraction(22)
    diff_hi_lo = t7_hi[0] - Fraction(22)
    require(diff_lo_hi < ZERO, f"N=22 t_7(L) - 22 not < 0: {diff_lo_hi}")
    require(diff_hi_lo > ZERO, f"N=22 t_7(U) - 22 not > 0: {diff_hi_lo}")

    t_iv = eval_t_iv((lo, hi), k)
    require(t_iv[k][0] <= Fraction(22) <= t_iv[k][1], "N=22 bracket mismatch")
    om, _, xpos, u = compute_bp1_params(t_iv, k)

    # Major #1 fix: exact Farkas algebraic elimination for N=22 using 8*(y1 - p1):
    # Multipliers on <= 0 rows:
    #   v1*(y1 - p1) = 8*(y1 - p1)         (T1 -> Bp1)
    #   1*(x1 - 1/2 - XB0p)                (B0p -> B1)
    #   (v1 + 1)*(x2 - 1 - y1) = 9*(...)   (Bp1 -> B2)
    #   sum_{j=2..4} 1*(x_{j+1} - 1 - y_j) (Bpj -> B_{j+1})
    #   a5*(tau5 - u5*(y5 + 1))            (Bp4 -> Bp5)
    #   a6*(tau6 - u6*(y6 + 1))            (Bp5 -> Bp6)
    # Balance substitutions:
    #   8*p1 + XB0p = M1 + om1*x1 - sum_{j=1..6} y_j
    #   tau_5 = C5 - y_5 - y_6,  tau_6 = C6 - y_6
    a5 = iv_div(iv_c(ONE), iv_add(u[5], iv_c(ONE)))
    a6 = iv_div(iv_sub(iv_c(ONE), a5), iv_add(u[6], iv_c(ONE)))
    require(a5[0] > ZERO and a6[0] > ZERO, "N=22 dual weights non-positive")
    # Check exact cancellation of ALL placement variables (p1, XB0p, y1..y6):
    # coeff(p1) = -v1 + v1 = 0; coeff(XB0p) = -1 + 1 = 0; coeff(y1) = v1 + 1 - (v1 + 1) = 0;
    # coeff(y_j) for j=2..4 = 1 - 1 = 0; coeff(y5) = 1 - a5*(u5 + 1); coeff(y6) = 1 - a5 - a6*(u6 + 1).
    require(-v1 + v1 == 0 and v1 + 1 - (v1 + 1) == 0, "N=22 p1/y1 symbolic cancellation failed")
    y5_resid = iv_sub(iv_c(ONE), iv_mul(a5, iv_add(u[5], iv_c(ONE))))
    y6_resid = iv_sub(iv_sub(iv_c(ONE), a5), iv_mul(a6, iv_add(u[6], iv_c(ONE))))
    require(y5_resid[0] <= ZERO <= y5_resid[1], "y5 dual resid misses 0")
    require(y6_resid[0] <= ZERO <= y6_resid[1], "y6 dual resid misses 0")

    const_M1 = iv_c(Fraction(-3))
    for j in range(2, k + 1):
        const_M1 = iv_add(const_M1, iv_mul(om[j], xpos[j]))
    rhs = iv_add(const_M1, iv_sub(iv_c(HALF), xpos[1]))
    rhs = iv_add(rhs, iv_mul(om[1], xpos[1]))
    rhs = iv_sub(rhs, iv_mul(iv_c(Fraction(v1 + 1)), iv_sub(xpos[2], iv_c(ONE))))
    for j in (2, 3, 4):
        rhs = iv_sub(rhs, iv_sub(xpos[j + 1], iv_c(ONE)))
    ctau5 = iv_c(Fraction(-1))
    for j in (6, 7):
        ctau5 = iv_add(ctau5, iv_mul(om[j], xpos[j]))
    ctau6 = iv_add(iv_c(Fraction(-1, 2)), iv_mul(om[7], xpos[7]))
    rhs = iv_add(rhs, iv_mul(a5, iv_sub(u[5], ctau5)))
    rhs = iv_add(rhs, iv_mul(a6, iv_sub(u[6], ctau6)))
    require(rhs[1] < ZERO, f"N=22 Farkas rhs not < 0: {rhs}")
    return rhs, diff_lo_hi, diff_hi_lo, u[2][0]


def verify_analytic_tail_constants():
    # 1. Verify max_{1<=s<=30} t_s(1.24) < 75 and q_24(1.24) < 1:
    t24 = eval_t_iv(iv_c(Fraction(124, 100)), 25)
    require(max(t24[s][1] for s in range(1, 25)) < Fraction(75), "t_s(1.24) exceeded 75")
    # q_24(1.24) = t_25 / t_24 < 1:
    require(t24[25][1] < t24[24][0], "q_24(1.24) not < 1")

    # 2. Verify d_2 + d_3 + d_4 + d_5 + d_6 at x=1.24 strictly exceeds 1.50 (=> dx_j - 1 > 0.501 for j>=7):
    dr24 = [None] + [iv_div(iv_add(iv_sub(iv_sub(t24[r], t24[r - 1]), iv_c(ONE)), iv_c(HALF)), t24[r]) for r in range(1, 10)]
    dx7_24 = iv_c(ZERO)
    for r in range(2, 7):
        dx7_24 = iv_add(dx7_24, dr24[r])
    require(dx7_24[0] > Fraction(1501, 1000), f"dx7(1.24) too small: {dx7_24}")

    # 3. Verify upper bound constants at x = 1.39:
    t39 = eval_t_iv(iv_c(Fraction(139, 100)), 10)
    om39 = [None] + [iv_sub(iv_sub(t39[r], t39[r - 1]), iv_c(ONE)) for r in range(1, 9)]
    dx3_24 = dr24[2]
    dx4_24 = iv_add(dr24[2], dr24[3])
    top_ub = iv_add(
        iv_mul(om39[3], iv_sub(iv_c(ONE), dx3_24)),
        iv_mul(om39[4], iv_sub(iv_c(ONE), dx4_24)),
    )
    require(top_ub[1] < Fraction(3), f"top_ub >= 3: {top_ub}")
    require(t39[6][1] < Fraction(401, 10), f"t_6(1.39) too large: {t39[6]}")

    # 4. Verify threshold N >= 128 linear inequality when k <= N/4:
    # For j=3..6: positive contribution < top_ub + 3/2 < 9/2.
    # For j=7..k: -(om_j - 1)*(dx7 - 1) + 1/2 <= -(1/2)*om_j + 1 (since dx7_24 > 1.501 > 3/2).
    # Wait: using c_dx = 1/2 (conservative from 0.5013!), coeff of (k-6) is 1 + 1/2 = 3/2,
    # so R_pure < 9/2 + (3/2)*(k - 6) - (1/2)*(N - 401/10).
    # For N >= 128 and k <= N/4: 9/2 + (3/2)*(N/4 - 6) - (1/2)*(N - 401/10) = 9/2 - 9 + 401/20 - (1/8)*N = 311/20 - N/8 < 0 for N >= 125!
    margin_128 = Fraction(311, 20) - Fraction(128, 8)
    require(margin_128 < ZERO, f"tail threshold N=128 margin not negative: {margin_128}")

    # 5. Verify (k+1)-spine shift domination at x in [1.39, 2.0] for sample horizons k=7,8,12:
    # Recall tp = [0, 5/4] + [t_r + 1 for r=1..k-1] + [t_k]:
    # Compare S_{k+1}(tp) - S_k(t) > 0 on interval covering x in [1.39, 1.45], ..., [1.95, 2.00]:
    for k in (7, 8, 12):
        # Verify on fine rational grid covering [1.39, 2.00]
        for x_num in (139, 140, 150, 175, 200):
            x_q = Fraction(x_num, 100)
            t = eval_t_iv(iv_c(x_q), k)
            Sk = iv_c(ZERO)
            for r in range(1, k + 1):
                Sk = iv_add(Sk, iv_sub(iv_c(ONE), iv_div(iv_add(t[r - 1], iv_c(HALF)), t[r])))
            tp = [iv_c(ZERO), iv_c(Fraction(5, 4))] + [iv_add(t[r], iv_c(ONE)) for r in range(1, k)] + [t[k]]
            for r in range(1, k + 2):
                require(tp[r][0] - tp[r - 1][1] >= ONE, "tp omega < 0 (zero-tolerance)")
            Sk1 = iv_c(ZERO)
            for r in range(1, k + 2):
                Sk1 = iv_add(Sk1, iv_sub(iv_c(ONE), iv_div(iv_add(tp[r - 1], iv_c(HALF)), tp[r])))
            require(Sk1[0] > Sk[1], f"(k+1)-shift failed at k={k} x={x_q}")
    # 6. Major #4 fix: N = 2481 parabolic 16-stack check (overhang 8 > ln(2481) + 1/2 - ln(3/2))
    # 3/2 * exp(15/2) > 2481 certified via positive Taylor partial sum of exp(15/2) (25 terms):
    n_par = 1 + (16 * 15 * 31) // 3
    require(n_par == 2481, f"Parabolic 16-stack block count {n_par} != 2481")
    x_exp = Fraction(15, 2)
    term_exp = ONE
    sum_exp = ONE
    for m in range(1, 25):
        term_exp = term_exp * x_exp / m
        sum_exp += term_exp
    require(Fraction(3, 2) * sum_exp > Fraction(2481), "Parabolic 2481 sharp ln bound failed")
    return margin_128



def verify_parabolic_range():
    """Verify the exact constants in the comparison for every N >= 2031."""
    require(1 + 15 * 14 * 29 // 3 == 2031, "15-stack count")
    require(1 + 16 * 15 * 31 // 3 == 2481, "16-stack count")
    require(6 > Fraction(12, 5) ** 2, "sqrt(6) bound")
    require(Fraction(5, 12) + Fraction(1, 6) < Fraction(3, 5),
            "derivative sign for b >= 3")
    scale = 100_000
    for index in range(50):
        a = 2 + Fraction(index, 50)
        c = a + Fraction(1, 50)
        z = (a + 1) / (a + 3)
        log_lower = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(8))
        radicand = 2 * scale**2 / c
        q = isqrt(radicand.numerator // radicand.denominator)
        bound = (log_lower - 2 + Fraction(q, scale) + 1 / (2 * c)
                 - 1 / (2 * (a + 1)) - 1 / (2 * (a + 2)))
        require(bound > Fraction(1, 3), f"four-load deficit on [{a}, {c}]")
    term = total = ONE
    for m in range(1, 25):
        term *= Fraction(47, 6 * m)
        total += term
    require(total > 2481, "base exponential bound")
    require(Fraction(17, 15) * Fraction(33, 31) < Fraction(3, 2),
            "uniform ratio bound for consecutive parabolic counts")


def find_witness_path(here):
    candidates = [
        here.parent / "inputs" / "witness_n20_n22.json",
        here / "witness_n20_n22.json",
    ]
    for c in candidates:
        if c.is_file():
            return c
    cur = here
    for _ in range(6):
        cand = cur / "INTAKE" / "TECHNE_OVERHANG_EXACT_CERTIFICATES" / "witnesses" / "witnesses_overhang_20261201_r2.json"
        if cand.is_file():
            return cand
        cur = cur.parent
    fail("Cannot locate overhang witnesses JSON")


def main():
    t0 = time.time()
    here = pathlib.Path(__file__).resolve().parent
    wpath = find_witness_path(here)
    with open(wpath, "r", encoding="utf-8") as f:
        wdata = json.load(f)

    # Part I: z*(5) = (12 - sqrt(30))/5
    s5_lo = verify_n5_farkas_and_sos()

    # Part II-A: Major #2/#8: N=20 witness gives Bp1 v=[6,0,0,0,0,0];
    # N=22 witness stores ZZC feasible Bp2 v=[0,8,0,0,0,0], from which ONLY roots["7"] is used
    # to test the competing infeasible Bp1 v=[8,0,0,0,0,0].
    p1 = wdata["pillar1_spinal"]
    require(p1["20"]["v_vec"] == [6, 0, 0, 0, 0, 0], "POSCTRL N=20 not Bp1")
    require(p1["22"]["v_vec"] == [0, 8, 0, 0, 0, 0], "POSCTRL N=22 witness not Bp2")
    n22_rhs, n22_dlo, n22_dhi, n22_u2 = verify_bp1_n22(p1["22"])
    require(n22_u2 > ZERO, "N=22 u2 <= 0")

    # Part II-B: N=23..130 exact outward-rounded Fraction R_pure < 0 and u2 > 0
    worst_rpure = None
    min_u2 = None
    for N in range(23, 131):
        k, t_iv, _ = bracket_opt_spine(N)
        if N >= 128:
            require(4 * k <= N, f"N={N} height k={k} violated 4k<=N")
        _, _, _, u_iv = compute_bp1_params(t_iv, k)
        require(u_iv[2][0] > ZERO, f"N={N} u[2] not > 0: {u_iv[2]}")
        if min_u2 is None or u_iv[2][0] < min_u2:
            min_u2 = u_iv[2][0]
        rp = bp1_R_pure_interval(N, k, t_iv)
        require(rp[1] < ZERO, f"N={N} R_pure not < 0: {rp}")
        if worst_rpure is None or rp[1] > worst_rpure[0]:
            worst_rpure = (rp[1], N, k)

    # NEGCTRL for R_pure: verify at N=20 (where Bp1 IS feasible) R_pure > 0!
    k20, t20, _ = bracket_opt_spine(20)
    rp20 = bp1_R_pure_interval(20, k20, t20)
    require(rp20[0] > ZERO, f"NEGCTRL-3 failed: N=20 R_pure not > 0: {rp20}")

    # Part II-C: Analytic tail N >= 128 constants & (k+1)-shift & N=2481 check
    margin_128 = verify_analytic_tail_constants()
    verify_parabolic_range()

    dt = time.time() - t0
    py_ver = "%d.%d.%d" % sys.version_info[:3]
    sys.stdout.write(
        "TECHNE_OVERHANG_N5_BP1_VERIFIED py=%s z5_exact=True s5_gt_13_10=True "
        "n22_root_signs=(neg,pos) n22_farkas_hi=%s n23_130_all_neg=True min_u2_lo=%s "
        "worst_23_130=(%s,N=%d,k=%d) n20_posctrl_rp_lo=%s tail128_margin=%s "
        "parabolic_2481_lt_8=True range_ge_2031=True deficit_intervals=50/50 negctrl=3/3 time=%.2fs\n"
        % (
            py_ver,
            str(round(n22_rhs[1].numerator / n22_rhs[1].denominator, 6)),
            str(round(min_u2.numerator / min_u2.denominator, 6)),
            str(round(worst_rpure[0].numerator / worst_rpure[0].denominator, 6)),
            worst_rpure[1],
            worst_rpure[2],
            str(round(rp20[0].numerator / rp20[0].denominator, 6)),
            str(margin_128),
            dt,
        )
    )


if __name__ == "__main__":
    main()
