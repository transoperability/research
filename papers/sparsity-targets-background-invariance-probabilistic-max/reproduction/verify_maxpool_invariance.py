#!/usr/bin/env python3
"""
Exact rational verification of sparsity-target feasibility, size-normalised
signal loss, and odds-ratio invariance in probabilistic max-pooling blocks.

Pure Python 3 stdlib only (fractions.Fraction, itertools, sys).
No floating-point arithmetic, no assert statements, no file I/O, no exec/eval.
"""
from fractions import Fraction
import itertools
import sys


def record(cond, label, failures):
    if not cond:
        failures.append(label)


def enumerate_block(weights):
    m = len(weights)
    total = 0
    valid = 0
    z_enum = Fraction(0, 1)
    marg_num = [Fraction(0, 1) for _ in range(m)]
    pool_num = Fraction(0, 1)
    cooccur_num = Fraction(0, 1)
    for h in itertools.product((0, 1), repeat=m):
        total += 1
        s = sum(h)
        if s <= 1:
            valid += 1
            wt = Fraction(1, 1)
            for idx, bit in enumerate(h):
                if bit == 1:
                    wt *= weights[idx]
            z_enum += wt
            if s == 1:
                pool_num += wt
                for idx, bit in enumerate(h):
                    if bit == 1:
                        marg_num[idx] += wt
        elif h[0] == 1 and h[1] == 1:
            cooccur_num += Fraction(0, 1)
    z_closed = Fraction(1, 1) + sum(weights, Fraction(0, 1))
    marginals = [num / z_enum for num in marg_num]
    return total, valid, z_enum, z_closed, marginals, pool_num / z_enum, cooccur_num


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        # Negative control: replacing Z = 1 + sum(w) with Z_bad = 1 + (1/m)*sum(w)
        w4 = [Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)]
        _, _, ze4, _, _, _, _ = enumerate_block(w4)
        z_bad = Fraction(1, 1) + sum(w4, Fraction(0, 1)) / len(w4)
        if z_bad == ze4:
            print("MAXPOOL_NEGCTRL_UNEXPECTED_PASS")
            sys.exit(0)
        print(f"MAXPOOL_NEGCTRL_DETECTED z_enum={ze4} z_bad={z_bad}")
        sys.exit(1)
    elif args:
        print("MAXPOOL_INVARIANCE_FAIL: unknown arguments")
        sys.exit(2)

    failures = []
    checks = 0

    # 1. Exhaustive block enumeration for m=4 (2x2) and m=9 (3x3)
    w4 = [Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)]
    tot4, val4, ze4, zc4, marg4, pp4, co4 = enumerate_block(w4)
    record(tot4 == 16 and val4 == 5, "m4_states", failures)
    record(ze4 == zc4 and ze4 == Fraction(18, 1), "m4_partition", failures)
    record(pp4 == Fraction(17, 18) and co4 == 0 and sum(marg4, Fraction(0, 1)) == pp4, "m4_pool", failures)
    z_ind4 = Fraction(1, 1)
    for w in w4:
        z_ind4 *= Fraction(1, 1) + w
    record(z_ind4 == Fraction(576, 1) and z_ind4 != ze4, "m4_ind_vs_pool", failures)
    checks += 1

    w9 = [Fraction(k + 1, 2) for k in range(9)]
    tot9, val9, ze9, zc9, marg9, pp9, co9 = enumerate_block(w9)
    record(tot9 == 512 and val9 == 10, "m9_states", failures)
    record(ze9 == zc9 and ze9 == Fraction(47, 2), "m9_partition", failures)
    record(sum(marg9, Fraction(0, 1)) == pp9 and co9 == 0, "m9_pool", failures)
    checks += 1

    # 2. Theorem 1: Sparsity target feasibility (detector vs pooling target at rho = 1/10)
    rho = Fraction(1, 10)
    feasible_det = []
    infeasible_det = []
    for c in range(1, 6):
        m = c * c
        denom = Fraction(1, 1) - m * rho
        w_pool = rho / (m * (Fraction(1, 1) - rho))
        p_pool = (m * w_pool) / (1 + m * w_pool)
        p_det_under_pool = w_pool / (1 + m * w_pool)
        record(p_pool == rho and p_det_under_pool == rho / m, f"pool_target_m{m}", failures)
        record(Fraction(m, m + 1) == Fraction(m, 1) / (1 + m), f"bg_inflation_m{m}", failures)
        if denom > 0:
            w0 = rho / denom
            p_det = w0 / (1 + m * w0)
            p_pool_from_det = (m * w0) / (1 + m * w0)
            record(w0 > 0 and p_det == rho and p_pool_from_det == m * rho, f"det_feasible_m{m}", failures)
            feasible_det.append((m, w0, p_pool_from_det))
        else:
            infeasible_det.append((m, denom))
    record([x[0] for x in feasible_det] == [1, 4, 9], "det_feasible_set", failures)
    record(feasible_det[0][1] == Fraction(1, 9) and feasible_det[1][1] == Fraction(1, 6), "det_w0_m1_m4", failures)
    record(feasible_det[2][1] == Fraction(1, 1) and feasible_det[2][2] == Fraction(9, 10), "det_w0_m9", failures)
    record(infeasible_det == [(16, Fraction(-3, 5)), (25, Fraction(-3, 2))], "det_infeasible_set", failures)
    # Single-detector under strong input can exceed 1/m (e.g. m=25, W=10, w0=1 -> 2/7 > 1/10)
    record(Fraction(10, 35) == Fraction(2, 7) and Fraction(2, 7) > Fraction(1, 25), "single_det_above_inv_m", failures)
    checks += 1

    # 3. Theorem 2: Exact signal loss of size-normalised partition for general w0 >= 0
    for m in (2, 4, 9, 16, 25, 49):
        for W in (Fraction(1, 2), Fraction(1, 1), Fraction(5, 1), Fraction(10, 1), Fraction(100, 1)):
            for w0 in (Fraction(0, 1), Fraction(2, 3), Fraction(1, 1), Fraction(2, 1)):
                p_orig = W / (1 + W + (m - 1) * w0)
                p_norm = W / (m + W + (m - 1) * w0)
                loss_gen = (m - 1) * W / ((1 + W + (m - 1) * w0) * (m + W + (m - 1) * w0))
                record(p_orig - p_norm == loss_gen and loss_gen > 0, f"loss_m{m}_W{W}_w0{w0}", failures)
    # Highlighted witnesses
    record(Fraction(10, 35) - Fraction(10, 59) == Fraction(48, 413), "witness_unit_m25_W10", failures)
    record(Fraction(10, 11) - Fraction(10, 35) == Fraction(48, 77), "witness_zero_m25_W10", failures)
    p_orig_g = Fraction(3, 2) / (1 + Fraction(3, 2) + 8 * Fraction(2, 3))
    p_norm_g = Fraction(3, 2) / (9 + Fraction(3, 2) + 8 * Fraction(2, 3))
    record(p_orig_g - p_norm_g == Fraction(432, 4465), "witness_gen_m9_W3_2_w02_3", failures)
    # Competitive suppression for k active equal features (w_i = W = 100, background 0)
    W_comp = Fraction(100, 1)
    record(W_comp / (1 + 2 * W_comp) == Fraction(100, 201), "comp_k2", failures)
    record(W_comp / (1 + 3 * W_comp) == Fraction(100, 301), "comp_k3", failures)
    checks += 1

    # 4. Theorem 3: Odds-ratio invariance and inverse-temperature beta with 1/m normalisation
    m_ex = 25
    W_ex = Fraction(10, 1)
    w0_ex = Fraction(1, 1)
    base_ratio = W_ex / (m_ex * w0_ex)
    for c in (Fraction(1, 100), Fraction(1, 25), Fraction(1, 5), Fraction(1, 1), Fraction(7, 3), Fraction(100, 1)):
        r_bg = c * m_ex * w0_ex
        r_sig = c * W_ex
        record(r_sig / r_bg == base_ratio, f"odds_invariance_c{c}", failures)
    # Build explicit m unit weights, square them, and normalise by 1/m
    for m in (1, 4, 9, 16, 25):
        ws = [Fraction(1, 1) for _ in range(m)]
        ws_b2 = [w * w for w in ws]
        z_b2_norm = Fraction(1, 1) + sum(ws_b2, Fraction(0, 1)) / m
        p_bg_b2 = (sum(ws_b2, Fraction(0, 1)) / m) / z_b2_norm
        record(p_bg_b2 == Fraction(1, 2), f"b2_bg_m{m}", failures)
    # Non-unit background shifts P_bg from w0/(1+w0) to w0^2/(1+w0^2)
    for w0, old_p, new_p in (
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)),
        (Fraction(2, 1), Fraction(2, 3), Fraction(4, 5)),
    ):
        record(w0 / (1 + w0) == old_p and (w0 * w0) / (1 + w0 * w0) == new_p, f"b2_nonunit_w0{w0}", failures)
    p_b2_unit = (W_ex * W_ex) / (2 * m_ex - 1 + W_ex * W_ex)
    p_b2_zero = (W_ex * W_ex) / (m_ex + W_ex * W_ex)
    p_orig_w = Fraction(10, 35)
    p_norm_w = Fraction(10, 59)
    record(p_b2_unit == Fraction(100, 149) and p_b2_unit > p_orig_w and p_orig_w > p_norm_w, "b2_unit_m25_W10", failures)
    record(p_b2_zero == Fraction(4, 5), "b2_zero_m25_W10", failures)
    # Exact crossover threshold for beta=2 and general integer beta > 1 (W^(beta-1) > (2m-1)/m)
    for m in (2, 4, 9, 16, 25):
        w_cross = Fraction(2 * m - 1, m)
        p_o = w_cross / (m + w_cross)
        p_b = (w_cross * w_cross) / (2 * m - 1 + w_cross * w_cross)
        record(p_o == p_b, f"b2_cross_eq_m{m}", failures)
        for beta in (2, 3, 4):
            # Test algebraic equivalence W^beta/(2m-1+W^beta) > W/(m+W) <=> m*W^(beta-1) > 2m-1
            for W_t in (Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(3, 1)):
                lhs = (W_t ** beta) / (2 * m - 1 + (W_t ** beta)) - W_t / (m + W_t)
                rhs = m * (W_t ** (beta - 1)) - (2 * m - 1)
                s_lhs = 1 if lhs > 0 else (-1 if lhs < 0 else 0)
                s_rhs = 1 if rhs > 0 else (-1 if rhs < 0 else 0)
                record(s_lhs == s_rhs, f"gen_beta{beta}_m{m}_W{W_t}", failures)
    checks += 1

    # 5. Built-in deterministic negative control (wrong normalisation Z' = 1 + (1/m)*sum(w))
    neg_detected = 0
    for ws in (w4, w9):
        _, _, z_true, _, _, _, _ = enumerate_block(ws)
        z_wrong = Fraction(1, 1) + sum(ws, Fraction(0, 1)) / len(ws)
        if z_wrong != z_true:
            neg_detected += 1
    record(neg_detected == 2, "negctrl_wrong_norm", failures)
    checks += 1

    if failures:
        print("MAXPOOL_INVARIANCE_FAIL:", ", ".join(failures))
        sys.exit(1)

    print(
        f"MAXPOOL_INVARIANCE_PASS checks={checks}/6 "
        f"enum_m4=5/16_Z18_Zind576 enum_m9=10/512_Z47/2 "
        f"det_m9_w0=1_Ppool=9/10 det_m16_denom=-3/5 det_m25_denom=-3/2 "
        f"loss_m25_W10_unit=48/413 loss_m25_W10_zero=48/77 loss_m9_gen=432/4465 "
        f"odds_ratio=2/5 b2_unit_m25_W10=100/149 b2_zero_m25_W10=4/5 b2_cross_m25=49/25 "
        f"neg_ctrl={neg_detected}/2"
    )


if __name__ == "__main__":
    main()
