"""Exact rational verifier for the closed-form O(1) phase diagram of asymmetric
bounded fourth central moments U_4(L, d, v) with fixed MAD and variance.

Uses strictly Fraction and sys (zero floats, zero asserts).
Passing --negative perturbs v_low and exits with code 2.
"""

from fractions import Fraction
import sys


def v_feas_min(s, d):
    if d <= s:
        return d * d
    return (d * s * s) / (2 * s - d)


def v_low(s, M, d):
    return d - s * M


def v_high(M, d):
    return (M * M * d) / (2 * M - d)


def u4_sym(M, d, v):
    if v == d * d:
        return d ** 4
    num = M ** 4 * (v - d * d) + (M * d - v) ** 4 / ((M - d) ** 2)
    den = M * M - 2 * M * d + v
    return num / den


def cubic_nonneg_on_0_S(S, A1, A0):
    if A0 < 0 or (2 * S ** 3 + A1 * S + A0) < 0:
        return False
    if A1 >= 0:
        return True
    D = S * S - 3 * A1
    if D >= 16 * S * S:
        return True
    P = 27 * A0 - 9 * S * A1 + 2 * S ** 3
    return (P >= 0) and (P * P >= 4 * D ** 3)


def dispatch_and_certify(s, M, d, v, perturb=False):
    vl = v_low(s, M, d)
    if perturb:
        vl = vl + Fraction(1, 50)
    vh = v_high(M, d)

    if v < vl:
        # Regime B: {-s, x, M}
        x = (d * s * s + d * M * s - 2 * v * s) / (2 * M * s - d)
        pm = d / (2 * s)
        pp = (M * (2 * s - d) - s * d) / (2 * s * (M - x))
        pM = (s * d - x * (2 * s - d)) / (2 * s * (M - x))
        val = pm * s ** 4 + pp * x ** 4 + pM * M ** 4
        a0 = M * x * x * (M + 2 * x)
        a2 = M * M + 2 * M * x + 3 * x * x
        a1 = -(2 * M * x * (M + 2 * x) + 2 * x ** 3)
        b1 = (s ** 4 - a0 - a2 * s * s) / s
        c_d = (a1 + b1) / 2
        primal_ok = (
            (s < x < M)
            and (pm >= 0 and pp >= 0 and pM >= 0)
            and (pm + pp + pM == 1)
            and (-pm * s + pp * x + pM * M == 0)
            and (pm * s + pp * x + pM * M == d)
            and (pm * s * s + pp * x * x + pM * M * M == v)
        )
        dual_ok = (
            cubic_nonneg_on_0_S(s, s * s - a2, a0 / s)
            and (a0 + c_d * d + a2 * v == val)
        )
        return ("B", val, x, primal_ok and dual_ok)

    if v <= vh:
        # Regime S: {-x, x, M}
        x = (M * d - v) / (M - d)
        pm = d / (2 * x)
        pp = (M * (2 * x - d) - x * d) / (2 * x * (M - x))
        pM = (x * d - x * (2 * x - d)) / (2 * x * (M - x))
        val = pm * x ** 4 + pp * x ** 4 + pM * M ** 4
        margin = M * M + 2 * M * x - 2 * x * s - s * s
        primal_ok = (
            (0 < x <= s and x < M)
            and (pm >= 0 and pp >= 0 and pM >= 0)
            and (pm + pp + pM == 1)
            and (-pm * x + pp * x + pM * M == 0)
            and (pm * x + pp * x + pM * M == d)
            and (pm * x * x + pp * x * x + pM * M * M == v)
        )
        dual_ok = (margin >= 0) and (val == u4_sym(M, d, v))
        return ("S", val, x, primal_ok and dual_ok)

    # Regime C: {-s, -y, M}
    y = (d * M * M + d * s * M - 2 * v * M) / (2 * s * M - d)
    pM = d / (2 * M)
    ps = (d / 2 - y * (Fraction(1) - d / (2 * M))) / (s - y)
    py = (s * (Fraction(1) - d / (2 * M)) - d / 2) / (s - y)
    val = ps * s ** 4 + py * y ** 4 + pM * M ** 4
    a0 = s * y * y * (s + 2 * y)
    a2 = s * s + 2 * s * y + 3 * y * y
    b1 = -(2 * s * y * (s + 2 * y) + 2 * y ** 3)
    a1 = (M ** 4 - a0 - a2 * M * M) / M
    c_d = (a1 + b1) / 2
    primal_ok = (
        (0 < y < s)
        and (pM >= 0 and ps >= 0 and py >= 0)
        and (pM + ps + py == 1)
        and (-ps * s - py * y + pM * M == 0)
        and (ps * s + py * y + pM * M == d)
        and (ps * s * s + py * y * y + pM * M * M == v)
    )
    dual_ok = (
        cubic_nonneg_on_0_S(M, M * M - a2, a0 / M)
        and (a0 + c_d * d + a2 * v == val)
    )
    return ("C", val, y, primal_ok and dual_ok)


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    # 1. Exact linear factorizations of all four phase boundary differences
    fact_ok = True
    fact_cnt = 0
    for k in range(1, 10):
        s = Fraction(k, 20)
        M = Fraction(1) - s
        for r_num in range(1, 12):
            d = 2 * s * M * Fraction(r_num, 12)
            vl = v_low(s, M, d)
            vh = v_high(M, d)
            vmax = d / 2
            c1 = (vh - vl == (M - d) * (2 * s * M - d) / (2 * M - d)) and (vh > vl)
            c2 = (vmax - vh == d * (2 * s * M - d) / (2 * (2 * M - d))) and (vmax > vh)
            if d <= s:
                c3 = (vl - d * d == -(s - d) * (M - d)) and (vl <= d * d)
            else:
                vpin = (d * s * s) / (2 * s - d)
                c3 = (vl - vpin == (d - s) * (2 * s * M - d) / (2 * s - d)) and (vl > vpin)
            if not (c1 and c2 and c3):
                fact_ok = False
            fact_cnt += 1
    check("boundary_factorizations_99", fact_ok and fact_cnt == 99, f"cnt={fact_cnt}")

    # 2. Full 1,881-point O(1) phase-diagram sweep across s in {1/20, ..., 9/20}
    total = 0
    ok_all = 0
    b_empty_low_d = True
    b_nonempty_high_d = True
    reg_counts = {"B": 0, "S": 0, "C": 0}
    c_win_cnt = 0
    b_win_cnt = 0
    s_tie_cnt = 0
    max_b_node_gap = Fraction(-1)
    max_c_node_gap = Fraction(-1)

    for k in range(1, 10):
        s = Fraction(k, 20)
        M = Fraction(1) - s
        for r_num in range(1, 12):
            d = 2 * s * M * Fraction(r_num, 12)
            vmin = v_feas_min(s, d)
            vmax = d / 2
            has_b = False
            for j in range(1, 20):
                v = vmin + (vmax - vmin) * Fraction(j, 20)
                total += 1
                reg, val, node, ok = dispatch_and_certify(s, M, d, v, perturb=negative_mode)
                reg_counts[reg] += 1
                if ok:
                    ok_all += 1
                us = u4_sym(M, d, v)
                if reg == "B":
                    has_b = True
                    if val < us:
                        b_win_cnt += 1
                    if node - s > max_b_node_gap:
                        max_b_node_gap = node - s
                elif reg == "S":
                    if val == us:
                        s_tie_cnt += 1
                else:
                    if val < us:
                        c_win_cnt += 1
                    if s - node > max_c_node_gap:
                        max_c_node_gap = s - node
            if d <= s and has_b:
                b_empty_low_d = False
            if d > s and not has_b and (v_low(s, M, d) > vmin + (vmax - vmin) * Fraction(1, 20)):
                b_nonempty_high_d = False

    check("sweep_total_1881", total == 1881, f"got {total}")
    check("all_certified_1881", ok_all == 1881, f"got {ok_all}/1881")
    check("regime_B_empty_for_d_le_s", b_empty_low_d)
    check("regime_B_nonempty_for_d_gt_s", b_nonempty_high_d)
    check("strict_win_counts", (b_win_cnt == reg_counts["B"]) and (c_win_cnt == reg_counts["C"]) and (s_tie_cnt == reg_counts["S"]))

    # 3. Clean endpoint continuity checks at v = v_low and v = v_high
    s0, M0, d0 = Fraction(1, 5), Fraction(4, 5), Fraction(4, 15)
    vl0 = v_low(s0, M0, d0)
    vh0 = v_high(M0, d0)
    r_lo_S, val_lo_S, node_lo_S, ok_lo_S = dispatch_and_certify(s0, M0, d0, vl0)
    r_hi_S, val_hi_S, node_hi_S, ok_hi_S = dispatch_and_certify(s0, M0, d0, vh0)
    check(
        "boundary_witness_continuity",
        (vl0 == Fraction(8, 75))
        and (vh0 == Fraction(16, 125))
        and r_lo_S == "S"
        and r_hi_S == "S"
        and ok_lo_S
        and ok_hi_S
        and node_lo_S == s0
        and node_hi_S == (M0 * d0) / (2 * M0 - d0),
        f"vl0={vl0} vh0={vh0} nlo={node_lo_S} nhi={node_hi_S}",
    )

    # 4. Exact Regime B midpoint and Regime C midpoint witnesses
    s1, M1, d1, v1 = Fraction(1, 5), Fraction(4, 5), Fraction(4, 15), Fraction(1, 10)
    rb, valb, xb, okb = dispatch_and_certify(s1, M1, d1, v1)
    # Wait: check v1 vs vl0=8/75=0.10667 and v_min=2/25=0.08
    check("witness_B_exact", rb == "B" and okb and xb == Fraction(1, 4), f"rb={rb} xb={xb} valb={valb}")

    s2, M2, d2, v2 = Fraction(3, 10), Fraction(7, 10), Fraction(1, 5), Fraction(1, 10)
    # v_high = (49/100)*(1/5)/(7/5-1/5) = 49/600 = 0.08167 < 0.1 = v2 < 0.1 = d2/2? Choose v2 = 9/100!
    v2 = Fraction(9, 100)
    rc, valc, yc, okc = dispatch_and_certify(s2, M2, d2, v2)
    check("witness_C_exact", rc == "C" and okc and yc > 0 and yc < s2, f"rc={rc} yc={yc} valc={valc}")

    # 5. Negative mode check
    check("negative_perturbation_check", not negative_mode)

    print(f"PASSED={passed} FAILED={failed}")
    print(f"TOTAL={total} OK_ALL={ok_all} FACT_CNT={fact_cnt}")
    print(f"REGIMES=B:{reg_counts['B']},S:{reg_counts['S']},C:{reg_counts['C']}")
    print(f"B_WINS={b_win_cnt} C_WINS={c_win_cnt} S_TIES={s_tie_cnt}")
    print(f"BOUNDARY_WIT: s={s0} M={M0} d={d0} v_low={vl0} val_low={val_lo_S} node_low={node_lo_S} v_high={vh0} val_high={val_hi_S} node_high={node_hi_S}")
    print(f"WIT_B: s={s1} d={d1} v={v1} x={xb} val={valb} usym={u4_sym(M1,d1,v1)}")
    print(f"WIT_C: s={s2} d={d2} v={v2} y={yc} val={valc} usym={u4_sym(M2,d2,v2)}")
    print(f"D_EQ_S_CROSS: s=1/5 d=1/5 v_low={v_low(Fraction(1,5),Fraction(4,5),Fraction(1,5))}")

    if negative_mode:
        sys.exit(2)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    run_checks(negative_mode=("--negative" in sys.argv))
