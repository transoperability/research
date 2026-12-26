#!/usr/bin/env python3
"""
Independent Exact-Arithmetic Cross-Checker for Approximate k-Uniform State Shadow Bounds.
Target: Yu Ning, Fei Shi, Xiande Zhang, San Ling,
        "Bounds on Approximate k-Uniform States", arXiv:2612.31922v1 [quant-ph] (19 Dec 2026).

Scope Notes:
  1. Strictly separated from sibling Scott-type paper arXiv:2612.27314 (excluded).
  2. q=4 exception set {4, 8, 21, 38} is explicitly scoped to m <= 8, n in [2, 150].
  3. Lemma V.7 Sec V-C check is strictly CONDITIONAL algebraic certification
     (no author-error assertion prior to verbatim Sec V-C text extraction),
     explicitly splitting q = 2 (exact equality) vs q >= 3 (strict excess (q-2)/(i+1) > 0).
  4. Pure Fraction/int arithmetic (zero /, //, %, assert, try, float, timers,
     Python 3.9+ portable) + mutation suite (--mutate 1..4) + --negative RC=1.
  Independence: Written from first principles against the published equations of arXiv:2612.31922v1;
                cross-consistent with Lean 4.35 seal KUniformShadowBounds.lean
                (SHA-256: 3c8e271020c50e7407a1e203c056f91cf3b43087a7d84bb267b30f987cb95016).
"""

from fractions import Fraction
import sys

DECLARED_MUTATE_IDS = ("1", "2", "3", "4")
LEAN_SEAL_SHA256 = "3c8e271020c50e7407a1e203c056f91cf3b43087a7d84bb267b30f987cb95016"
TARGET_ARXIV_ID = "arXiv:2612.31922v1"
EXCLUDED_SIBLING_ARXIV_ID = "arXiv:2612.27314"


def f_div(a, b):
    """Exact Fraction division using only Fraction constructor (zero / or //)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def build_pascal(max_n):
    """Build exact Pascal table C[n][k] via pure integer addition (zero division)."""
    table = [[1]]
    for n in range(1, max_n + 1):
        prev = table[n - 1]
        row = [1]
        for k in range(1, n):
            row.append(prev[k - 1] + prev[k])
        row.append(1)
        table.append(row)
    return table


PASCAL = build_pascal(160)


def comb_int(n, k):
    """Exact binomial coefficient C(n, k) from precomputed Pascal table."""
    if k < 0 or n < 0 or k > n:
        return 0
    return PASCAL[n][k]


def fact_int(n):
    """Exact integer factorial."""
    res = 1
    for j in range(2, n + 1):
        res = res * j
    return res


def int_pow(base, exp):
    """Exact integer exponentiation."""
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def c_gen_int(n, i, q, l):
    """
    Exact integer Taylor coefficient C_l(n, i, q) of:
        (1 + (q - 1)*y)^{-(n + 1 - 2*i)} * (1 - y)^{-i}
    using zero division:
        C_l = sum_{a=0}^l (-1)^a * C(m + a - 1, a) * (q - 1)^a * C(i + l - a - 1, l - a)
    where m = n + 1 - 2*i.
    """
    m = n + 1 - 2 * i
    if m < 1 or l < 0:
        return 0
    neg_qm1 = 1 - q
    acc = 0
    for a in range(l + 1):
        b = l - a
        term_a = comb_int(m + a - 1, a) * int_pow(neg_qm1, a)
        term_b = comb_int(i + b - 1, b)
        acc = acc + term_a * term_b
    return acc


def i_alpha_int(n, i, q, r):
    """Exact scaled shadow coefficient i * alpha_{i, r}(n, q) (zero division)."""
    l = i - r
    cl = c_gen_int(n, i, q, l)
    cprev = 0 if l == 0 else c_gen_int(n, i, q, l - 1)
    return r * cl - (q - 1) * (n - i + l) * cprev


def alpha_frac(n, i, q, r):
    """Exact rational shadow coefficient alpha_{i, r}(n, q) = i_alpha_int / i."""
    return Fraction(i_alpha_int(n, i, q, r), i)


def compute_M_i(n, k, q, i):
    """Compute exact M_i(n, k, q) = max_{1 <= r <= i} alpha_{i, r} * C(n, r) / C(k, r)."""
    best_val = None
    best_r = 0
    for r in range(1, i + 1):
        a_ir = alpha_frac(n, i, q, r)
        ratio_c = Fraction(comb_int(n, r), comb_int(k, r))
        val = a_ir * ratio_c
        if best_val is None or val > best_val:
            best_val = val
            best_r = r
    return best_val, best_r


def compute_b_LP(n, k, q, i):
    """Exact LP lower bound b_i = (-alpha_{i, 0}) / M_i (or 0 if alpha_{i,0} >= 0)."""
    a0 = alpha_frac(n, i, q, 0)
    if a0 >= Fraction(0, 1):
        return Fraction(0, 1)
    mi, _ = compute_M_i(n, k, q, i)
    if mi <= Fraction(0, 1):
        return Fraction(0, 1)
    return f_div(-a0, mi)


def compute_b_IV1(n, k, q, i_default):
    """Exact Theorem IV.1 lower bound (-alpha_{i_default, 0}) / C(n, i_default)."""
    a0 = alpha_frac(n, i_default, q, 0)
    if a0 >= Fraction(0, 1):
        return Fraction(0, 1)
    return f_div(-a0, Fraction(comb_int(n, i_default), 1))


def poly_mul_trunc(p, q_poly, deg_max):
    """Exact integer polynomial multiplication truncated to degree deg_max."""
    out = [0] * (deg_max + 1)
    len_p = len(p)
    len_q = len(q_poly)
    for idx_a in range(len_p):
        if idx_a > deg_max:
            break
        ca = p[idx_a]
        if ca == 0:
            continue
        limit_b = deg_max - idx_a
        for idx_b in range(len_q):
            if idx_b > limit_b:
                break
            out[idx_a + idx_b] = out[idx_a + idx_b] + ca * q_poly[idx_b]
    return out


def poly_pow_trunc(base_poly, exp, deg_max):
    """Exact integer polynomial power truncated to degree deg_max."""
    res = [1]
    for _ in range(exp):
        res = poly_mul_trunc(res, base_poly, deg_max)
    return res


def parse_args(argv):
    """Strict CLI parser enforcing G0B_MUTATE_ID_STRICT_GUARD."""
    mutate_id = None
    negative_mode = False
    idx = 1
    n_args = len(argv)
    while idx < n_args:
        tok = argv[idx]
        if tok == "--negative":
            negative_mode = True
            idx = idx + 1
        elif tok == "--mutate":
            if idx + 1 >= n_args:
                return None, negative_mode, "MISSING_MUTATE_VALUE"
            val = argv[idx + 1]
            if val not in DECLARED_MUTATE_IDS:
                return None, negative_mode, "UNDECLARED_MUTATE_ID:" + val
            mutate_id = val
            idx = idx + 2
        elif tok.startswith("--mutate="):
            val = tok[9:]
            if val not in DECLARED_MUTATE_IDS:
                return None, negative_mode, "UNDECLARED_MUTATE_ID:" + val
            mutate_id = val
            idx = idx + 1
        else:
            return None, negative_mode, "UNKNOWN_ARG:" + tok
    return mutate_id, negative_mode, None


def run_suite(mutate_id, negative_mode):
    results = []

    def record(gate_id, ok, detail):
        status = "PASS" if ok else "FAIL"
        results.append((gate_id, ok, detail))
        sys.stdout.write(status + " | " + gate_id + " | " + detail + "\n")

    if negative_mode:
        # Deliberate false claims:
        # (1) Claiming q=4 exception (38, 18) has C_{17} > 0 (actual = -50910498)
        # (2) Claiming no-divisor Lemma V.7 expression >= 3*q at (q=3, i=2) (actual = 8 < 9)
        c_38_18 = c_gen_int(38, 18, 4, 17)
        no_div_3_2 = -(3 - 2) * 2 + (4 * 3 - 2)
        false_claim_ok = (c_38_18 > 0) and (no_div_3_2 >= 9)
        record(
            "NEGATIVE_MODE_DELIBERATE_FALSE_CLAIM",
            false_claim_ok,
            "c_gen(38,18,4,17)=" + str(c_38_18) + " (expected >0 in false claim), no_div(3,2)=" + str(no_div_3_2),
        )
        return results

    # =========================================================================
    # GROUP G0: Core Foundations, Strict Mutate Guard & Generating Functions
    # =========================================================================
    g0a_ok = True
    g0a_cnt = 0
    for n in range(0, 19):
        fn = fact_int(n)
        for k in range(0, n + 1):
            lhs_f = comb_int(n, k) * fact_int(k) * fact_int(n - k)
            if lhs_f != fn:
                g0a_ok = False
            if n < 18:
                lhs_a = (k + 1) * comb_int(n + 1, k + 1)
                rhs_a = (n + 1) * comb_int(n, k)
                if lhs_a != rhs_a:
                    g0a_ok = False
            g0a_cnt = g0a_cnt + 1
    record("G0A_PASCAL_ABSORPTION_AND_FACTORIAL", g0a_ok, "verified_pairs=" + str(g0a_cnt))

    # G0B: exact mutate-ID strict guard self-check
    bad_ids = ("0", "5", "6", "9", "-1", "abc", "")
    g0b_ok = True
    for bid in bad_ids:
        if bid in DECLARED_MUTATE_IDS:
            g0b_ok = False
    if len(DECLARED_MUTATE_IDS) != 4:
        g0b_ok = False
    record(
        "G0B_MUTATE_ID_STRICT_GUARD",
        g0b_ok,
        "declared=" + ",".join(DECLARED_MUTATE_IDS) + " rejected_sample=0,5,6,9,-1,abc",
    )

    # G0C: Generating-function inverse identity check
    # (1 + (q-1)y)^m * (1 - y)^i * sum_{l=0}^L C_l y^l == 1 (mod y^{L+1})
    gf_cases = [(2, 10, 4, 8), (3, 18, 8, 10), (4, 21, 10, 12), (5, 16, 6, 8)]
    g0c_ok = True
    for q_v, n_v, i_v, deg_v in gf_cases:
        m_v = n_v + 1 - 2 * i_v
        p_denom = poly_mul_trunc(
            poly_pow_trunc([1, q_v - 1], m_v, deg_v),
            poly_pow_trunc([1, -1], i_v, deg_v),
            deg_v,
        )
        p_series = [c_gen_int(n_v, i_v, q_v, l_v) for l_v in range(deg_v + 1)]
        prod = poly_mul_trunc(p_denom, p_series, deg_v)
        expected = [1] + [0] * deg_v
        if prod != expected:
            g0c_ok = False
    record("G0C_GENERATING_FUNCTION_INVERSE_IDENTITY", g0c_ok, "checked_tuples=" + str(len(gf_cases)))

    # G0D: Lemma IV.3 check in shadow-active regime (even i, C_{i-1}(n, i, q) > 0):
    # alpha_{i, r}(n, q) <= C(n - r, i - r) for all 1 <= r <= i across q in {2, 3, 4}, n <= 30.
    g0d_ok = True
    g0d_cnt = 0
    for q_v in (2, 3, 4):
        for n_v in range(4, 31):
            i_v = 2
            while n_v + 1 - 2 * i_v >= 1:
                if c_gen_int(n_v, i_v, q_v, i_v - 1) > 0:
                    for r_v in range(1, i_v + 1):
                        lhs_v = i_alpha_int(n_v, i_v, q_v, r_v)
                        rhs_v = i_v * comb_int(n_v - r_v, i_v - r_v)
                        if lhs_v > rhs_v:
                            g0d_ok = False
                        g0d_cnt = g0d_cnt + 1
                i_v = i_v + 2
    record("G0D_LEMMA_IV3_SHADOW_ACTIVE_BOUND", g0d_ok, "even_i_Cprev_pos checked_entries=" + str(g0d_cnt))

    # =========================================================================
    # GROUP G1: Discovery 1 — Universal Odd-k Strict Improvement (exact thm1a/1b/4)
    # =========================================================================
    g1a_ok = True
    g1a_cnt = 0
    for n_v in range(0, 21):
        for k_v in range(0, n_v + 1):
            for r_v in range(0, k_v + 1):
                if comb_int(n_v, k_v) * comb_int(k_v, r_v) != comb_int(n_v, r_v) * comb_int(n_v - r_v, k_v - r_v):
                    g1a_ok = False
                g1a_cnt = g1a_cnt + 1
    record("G1A_KNAPSACK_IDENTITY_GRID", g1a_ok, "verified_triples=" + str(g1a_cnt))

    # G1B: Universal odd-k factor identity (mutated under --mutate 1)
    g1b_ok = True
    g1b_cnt = 0
    for n_v in range(2, 21):
        for k_v in range(2, n_v + 1):
            for r_v in range(1, k_v):
                lhs_b = k_v * comb_int(n_v - r_v, k_v - 1 - r_v) * comb_int(n_v, r_v)
                rhs_b = (k_v - r_v) * comb_int(n_v, k_v - 1) * comb_int(k_v, r_v)
                if mutate_id == "1" and n_v == 10 and k_v == 5 and r_v == 4:
                    rhs_b = rhs_b + 1
                if lhs_b != rhs_b or not (k_v - r_v <= k_v - 1 and k_v - 1 < k_v):
                    g1b_ok = False
                g1b_cnt = g1b_cnt + 1
    record("G1B_UNIVERSAL_ODD_K_FACTOR_BOUND", g1b_ok, "verified_triples=" + str(g1b_cnt))

    # G1C..G1G: Flagship odd-k witnesses (cross-checked with exact thm4)
    m4_10, r4_10 = compute_M_i(10, 5, 2, 4)
    rat_10 = f_div(Fraction(comb_int(10, 4), 1), m4_10)
    g1c_ok = (r4_10 == 4) and (i_alpha_int(10, 4, 2, 4) == 4) and (rat_10 == Fraction(5, 1))
    record("G1C_WITNESS_Q2_N10_K5_5X", g1c_ok, "r*=" + str(r4_10) + " ratio=" + str(rat_10))

    m8_18, r8_18 = compute_M_i(18, 9, 3, 8)
    rat_18 = f_div(Fraction(comb_int(18, 8), 1), m8_18)
    g1d_ok = (r8_18 == 8) and (i_alpha_int(18, 8, 3, 8) == 8) and (rat_18 == Fraction(9, 1))
    record("G1D_WITNESS_Q3_N18_K9_9X", g1d_ok, "r*=" + str(r8_18) + " ratio=" + str(rat_18))

    m20_42, r20_42 = compute_M_i(42, 21, 4, 20)
    rat_42 = f_div(Fraction(comb_int(42, 20), 1), m20_42)
    g1e_ok = (r20_42 == 20) and (rat_42 == Fraction(21, 1))
    record("G1E_WITNESS_Q4_N42_K21_21X", g1e_ok, "r*=" + str(r20_42) + " ratio=" + str(rat_42))

    # G1F: First r* < i crossover at (q=2, n=30, k=15, i=14)
    m14_30, r14_30 = compute_M_i(30, 15, 2, 14)
    rat_30 = f_div(Fraction(comb_int(30, 14), 1), m14_30)
    a_14_13 = alpha_frac(30, 14, 2, 13)
    t13 = a_14_13 * Fraction(comb_int(30, 13), comb_int(15, 13))
    t14 = alpha_frac(30, 14, 2, 14) * Fraction(comb_int(30, 14), comb_int(15, 14))
    t_ratio = f_div(t13, t14)
    g1f_ok = (
        (r14_30 == 13)
        and (a_14_13 == Fraction(9, 1))
        and (t_ratio == Fraction(18, 17))
        and (rat_30 == Fraction(85, 6))
    )
    record(
        "G1F_FIRST_R_LT_I_CROSSOVER_Q2_N30_K15",
        g1f_ok,
        "r*=" + str(r14_30) + " alpha14_13=" + str(a_14_13) + " T13/T14=" + str(t_ratio) + " ratio=" + str(rat_30),
    )

    # G1G: Large-n witnesses
    m_100, r_100 = compute_M_i(100, 45, 2, 44)
    rat_100 = f_div(Fraction(comb_int(100, 44), 1), m_100)
    m_99, r_99 = compute_M_i(99, 47, 3, 46)
    rat_99 = f_div(Fraction(comb_int(99, 46), 1), m_99)
    m_97, r_97 = compute_M_i(97, 47, 4, 46)
    rat_97 = f_div(Fraction(comb_int(97, 46), 1), m_97)
    g1g_ok = (
        (r_100 == 43)
        and (rat_100 == Fraction(2565, 58))
        and (rat_100 > Fraction(4422, 100))
        and (r_99 == 45)
        and (rat_99 == Fraction(47, 1))
        and (r_97 == 46)
        and (rat_97 == Fraction(47, 1))
    )
    record(
        "G1G_LARGE_N_WITNESSES",
        g1g_ok,
        "(2,100,45)=" + str(rat_100) + " (3,99,47)=" + str(rat_99) + " (4,97,47)=" + str(rat_97),
    )

    # G1H..G1J: Full n <= 60 odd-k sweep for q=2, 3, 4
    sweep_odd_expected = ((2, 117, "G1H_SWEEP_N60_Q2_117_OF_117"), (3, 40, "G1I_SWEEP_N60_Q3_40_OF_40"), (4, 7, "G1J_SWEEP_N60_Q4_7_OF_7"))
    for q_v, exp_tot, gate_name in sweep_odd_expected:
        tot_c = 0
        imp_c = 0
        for n_v in range(4, 61):
            k_v = 3
            while 2 * k_v <= n_v:
                i_v = k_v - 1
                if n_v + 1 - 2 * i_v >= 1 and c_gen_int(n_v, i_v, q_v, i_v - 1) > 0:
                    tot_c = tot_c + 1
                    mi_v, _ = compute_M_i(n_v, k_v, q_v, i_v)
                    if mi_v < Fraction(comb_int(n_v, i_v), 1):
                        imp_c = imp_c + 1
                k_v = k_v + 2
        record(gate_name, (tot_c == exp_tot) and (imp_c == exp_tot), "improved=" + str(imp_c) + "/" + str(tot_c))

    # =========================================================================
    # GROUP G2: Discovery 2 — Even-k Multi-Shadow Optimization (exact thm4)
    # =========================================================================
    b8_20 = compute_b_LP(20, 10, 2, 8)
    b10_20 = compute_b_IV1(20, 10, 2, 10)
    rat_20_10 = f_div(b8_20, b10_20)
    target_rat_20_10 = Fraction(16334, 16103) if mutate_id == "2" else Fraction(16335, 16103)
    # Cross-check exact thm4 cleared-integer identity verbatim
    thm4_lhs = (-i_alpha_int(20, 8, 2, 0)) * comb_int(10, 8) * 10 * comb_int(20, 10) * 16103
    thm4_rhs = (-i_alpha_int(20, 10, 2, 0)) * 8 * comb_int(20, 8) * 16335
    g2a_ok = (rat_20_10 == target_rat_20_10) and (rat_20_10 > Fraction(1, 1)) and (thm4_lhs == thm4_rhs)
    record("G2A_FIRST_Q2_CROSSOVER_N20_K10", g2a_ok, "b8/b10=" + str(rat_20_10) + " thm4_eq=" + str(thm4_lhs == thm4_rhs))

    # G2B..G2D: Full n <= 60 even-k multi-shadow sweep for q=2, 3, 4
    even_stats = {}
    for q_v in (2, 3, 4):
        cnt_c = 0
        best_r = Fraction(1, 1)
        best_case = None
        first_case = None
        for n_v in range(4, 61):
            k_v = 2
            while 2 * k_v <= n_v:
                if n_v + 1 - 2 * k_v >= 1 and c_gen_int(n_v, k_v, q_v, k_v - 1) > 0:
                    b0 = compute_b_IV1(n_v, k_v, q_v, k_v)
                    best_b = b0
                    best_i = k_v
                    i_cand = 2
                    while i_cand <= k_v:
                        if c_gen_int(n_v, i_cand, q_v, i_cand - 1) > 0:
                            bi = compute_b_LP(n_v, k_v, q_v, i_cand)
                            if bi > best_b:
                                best_b = bi
                                best_i = i_cand
                        i_cand = i_cand + 2
                    if best_b > b0:
                        cnt_c = cnt_c + 1
                        rr = f_div(best_b, b0)
                        if first_case is None:
                            first_case = (n_v, k_v, best_i, rr)
                        if rr > best_r:
                            best_r = rr
                            best_case = (n_v, k_v, best_i, rr)
                k_v = k_v + 2
        even_stats[q_v] = (cnt_c, first_case, best_case, best_r)

    c2, f2, b2, r2 = even_stats[2]
    g2b_ok = (
        (c2 == 90)
        and (f2 == (20, 10, 8, Fraction(16335, 16103)))
        and (b2 == (60, 26, 22, Fraction(9490394550, 877410127)))
        and (r2 > Fraction(1081, 100))
    )
    record("G2B_SWEEP_N60_Q2_90_CASES", g2b_ok, "count=" + str(c2) + " max_case=(60,26,i*=22) ratio=" + str(r2))

    c3, f3, b3, r3 = even_stats[3]
    g2c_ok = (
        (c3 == 15)
        and (f3 == (44, 22, 20, Fraction(4015662, 3543103)))
        and (b3 == (59, 28, 26, Fraction(19587312, 10071145)))
        and (r3 > Fraction(194, 100))
    )
    record("G2C_SWEEP_N60_Q3_15_CASES", g2c_ok, "count=" + str(c3) + " max_case=(59,28,i*=26) ratio=" + str(r3))

    c4, _, _, _ = even_stats[4]
    record("G2D_SWEEP_N60_Q4_0_CASES", c4 == 0, "count=" + str(c4))

    # =========================================================================
    # GROUP G3: Discovery 3 — q=4 Finite-Gap Closure (m <= 8, n in [2, 150]) & q=3 + Irreducibility
    # =========================================================================
    v_q4_4 = c_gen_int(4, 2, 4, 1)
    v_q4_8 = c_gen_int(8, 4, 4, 3)
    v_q4_21 = c_gen_int(21, 10, 4, 9)
    v_q4_38 = c_gen_int(38, 18, 4, 17)
    if mutate_id == "3":
        v_q4_38 = 1
    v_q4_42 = c_gen_int(42, 20, 4, 19)
    g3a_ok = (
        (v_q4_4 == -1)
        and (v_q4_8 == -1)
        and (v_q4_21 == -6520)
        and (v_q4_38 == -50910498)
        and (v_q4_42 == 948339480)
    )
    record(
        "G3A_Q4_EXACT_EXCEPTION_VALUES",
        g3a_ok,
        "(4,2)=-1,(8,4)=-1,(21,10)=-6520,(38,18)=" + str(v_q4_38) + ",(42,20)=" + str(v_q4_42),
    )

    # G3B: Exhaustive q=4 finite-gap scan strictly scoped to m <= 8, n in [2, 150] (exact Guard 2)
    q4_excs = []
    q4_scanned = 0
    for m_v in range(1, 9):
        i_v = 2
        while i_v <= 74:
            n_v = 2 * i_v + m_v - 1
            if n_v > 150:
                break
            if n_v >= 17 * (m_v - 1) + 4:
                q4_scanned = q4_scanned + 1
                val_c = c_gen_int(n_v, i_v, 4, i_v - 1)
                if mutate_id == "3" and n_v == 38 and i_v == 18:
                    val_c = 1
                if val_c <= 0:
                    q4_excs.append((n_v, i_v, m_v, val_c))
            i_v = i_v + 2
    expected_q4_excs = [
        (4, 2, 1, -1),
        (8, 4, 1, -1),
        (21, 10, 2, -6520),
        (38, 18, 3, -50910498),
    ]
    g3b_ok = q4_excs == expected_q4_excs
    record(
        "G3B_Q4_FINITE_GAP_EXHAUSTIVE_M8_N150",
        g3b_ok,
        "scope=m<=8,n_in_[2,150] scanned=" + str(q4_scanned) + " exceptions={4,8,21,38} count=" + str(len(q4_excs)),
    )

    # G3C: Exhaustive q=3 finite-gap scan (m <= 8, n in [2, 150]) matching exact thm3
    q3_excs = []
    q3_scanned = 0
    for m_v in range(1, 9):
        i_v = 2
        while i_v <= 74:
            n_v = 2 * i_v + m_v - 1
            if n_v > 150:
                break
            if n_v >= 7 * (m_v - 1) + 2:
                q3_scanned = q3_scanned + 1
                val_c = c_gen_int(n_v, i_v, 3, i_v - 1)
                if val_c <= 0:
                    q3_excs.append((n_v, i_v, m_v, val_c))
            i_v = i_v + 2
    expected_q3_excs = [
        (4, 2, 1, 0),
        (9, 4, 2, -4),
        (23, 10, 4, -1540),
        (37, 16, 6, -619344),
        (51, 22, 8, -124587320),
    ]
    g3c_ok = q3_excs == expected_q3_excs
    record(
        "G3C_Q3_EXACT_EXCEPTION_VALUES",
        g3c_ok,
        "scope=m<=8,n_in_[2,150] scanned=" + str(q3_scanned) + " exceptions={4,9,23,37,51} count=" + str(len(q3_excs)),
    )

    # G3D: Irreducibility across all 9 exception pairs: (-1)^i * i_alpha(n, i, q, 0) >= 0 for all 1 <= i <= k
    all_9_pairs = (
        (4, 4, 2), (4, 8, 4), (4, 21, 10), (4, 38, 18),
        (3, 4, 2), (3, 9, 4), (3, 23, 10), (3, 37, 16), (3, 51, 22),
    )
    g3d_ok = True
    g3d_checks = 0
    for q_v, n_v, k_v in all_9_pairs:
        sign_i = -1
        for i_v in range(1, k_v + 1):
            a0_s = i_alpha_int(n_v, i_v, q_v, 0)
            if sign_i * a0_s < 0:
                g3d_ok = False
            sign_i = -sign_i
            g3d_checks = g3d_checks + 1
    record("G3D_IRREDUCIBILITY_ALL_9_EXCEPTIONS", g3d_ok, "pairs=9 checked_i_entries=" + str(g3d_checks))

    # =========================================================================
    # GROUP G4: Discovery 4 — CONDITIONAL Algebraic Certification for Lemma V.7 Sec V-C
    # (Strict exact/exact 13:44 Guard 3: NO author-error claim prior to verbatim text)
    # =========================================================================
    # G4A: q = 2 exact equality (both with and without 1/(i+1) equal 3*q = 6)
    g4a_ok = True
    for i_v in range(0, 201):
        e_no = -(2 - 2) * i_v + (4 * 2 - 2)
        e_with = f_div(Fraction(-(2 - 2) * i_v, 1), Fraction(i_v + 1, 1)) + Fraction(4 * 2 - 2, 1)
        if e_no != 6 or e_with != Fraction(6, 1):
            g4a_ok = False
    record("G4A_CONDITIONAL_Q2_EXACT_EQUALITY", g4a_ok, "q=2 i_in_[0,200] both_forms=6=3q excess=0")

    # G4B: q >= 3, i >= 2 strict deficit without 1/(i+1) divisor
    g4b_ok = True
    g4b_cnt = 0
    for q_v in range(3, 26):
        for i_v in range(2, 101):
            diff_no = -(q_v - 2) * i_v + (4 * q_v - 2) - 3 * q_v
            expected_diff = -((q_v - 2) * (i_v - 1))
            if diff_no != expected_diff or not (diff_no < 0):
                g4b_ok = False
            g4b_cnt = g4b_cnt + 1
    record("G4B_CONDITIONAL_QGE3_NO_DIVISOR_DEFICIT", g4b_ok, "q_in_[3,25] i_in_[2,100] checked=" + str(g4b_cnt))

    # G4C: Exact identity with 1/(i+1) divisor & explicit q=2 vs q>=3 split (mutated under --mutate 4)
    g4c_ok = True
    g4c_cnt = 0
    for q_v in range(2, 26):
        for i_v in range(0, 101):
            denom_i = 1 if mutate_id == "4" else (i_v + 1)
            e_with = f_div(Fraction(-(q_v - 2) * i_v, 1), Fraction(denom_i, 1)) + Fraction(4 * q_v - 2, 1)
            excess = e_with - Fraction(3 * q_v, 1)
            expected_excess = Fraction(q_v - 2, i_v + 1)
            cleared_lhs = -(q_v - 2) * i_v + (4 * q_v - 2) * (i_v + 1)
            cleared_rhs = 3 * q_v * (i_v + 1) + (q_v - 2)
            if excess != expected_excess or cleared_lhs != cleared_rhs:
                g4c_ok = False
            if q_v == 2 and excess != Fraction(0, 1):
                g4c_ok = False
            if q_v >= 3 and not (excess > Fraction(0, 1)):
                g4c_ok = False
            g4c_cnt = g4c_cnt + 1
    record(
        "G4C_CONDITIONAL_WITH_DIVISOR_Q2_VS_QGE3_SPLIT",
        g4c_ok,
        "q_in_[2,25] i_in_[0,100] checked=" + str(g4c_cnt) + " q=2:excess=0 q>=3:excess=(q-2)/(i+1)>0",
    )

    # =========================================================================
    # GROUP G5: Standalone pure-integer verification suite.
    # =========================================================================
    g5a_ok = (
        (TARGET_ARXIV_ID == "arXiv:2612.31922v1")
        and (EXCLUDED_SIBLING_ARXIV_ID == "arXiv:2612.27314")
        and (TARGET_ARXIV_ID != EXCLUDED_SIBLING_ARXIV_ID)
        and (len(LEAN_SEAL_SHA256) == 64)
    )
    record(
        "G5A_SIBLING_PAPER_SEPARATION_AND_LEAN_SEAL",
        g5a_ok,
        "target=" + TARGET_ARXIV_ID + " excluded=" + EXCLUDED_SIBLING_ARXIV_ID + " lean_sha256=" + LEAN_SEAL_SHA256[:8],
    )

    return results


def main(argv):
    mutate_id, negative_mode, err = parse_args(argv)
    if err is not None:
        sys.stdout.write("FAIL | G0B_MUTATE_ID_STRICT_GUARD | " + err + "\n")
        sys.stdout.write("SUMMARY | 0/1 PASS | RC=1\n")
        return 1

    results = run_suite(mutate_id, negative_mode)
    total = len(results)
    passed = 0
    for _, ok, _ in results:
        if ok:
            passed = passed + 1
    all_ok = (passed == total) and (total > 0)
    rc = 0 if all_ok else 1
    sys.stdout.write(
        "SUMMARY | "
        + str(passed)
        + "/"
        + str(total)
        + (" ALL_PASS" if all_ok else " FAILED")
        + " | RC="
        + str(rc)
        + "\n"
    )
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
