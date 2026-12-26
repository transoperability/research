"""Exact rational verifier for the three-bank counterexample tolerance ranges.

Verifies:
1. Page-1 bank-0 forcing proof at E = 1/10 via 158*U_1 + 52*L_0 + 49*L_2 + (499/10)*lo_0:
   52*xi_0 + 49*xi_2 >= 81/500, optimal value 81/26000, xi_0=0 lower bound 81/24500,
   strict optimality gap 243/1274000.
2. Exact parametric dual-margin interval 0 < E < 355/3469 where
   Delta(E) = (355 - 3469*E)/50 > 0 and closed-form primal witness r*(E) attains
   sum(xi) = Delta(E)/52 with xi_0 > 0, forcing bank 0 on every Phase-1 optimum.
3. Exact unique-feasibility interval 70/851 < E < 355/3469 where F(E) = {(2,)} and
   greedy SELECT fails, together with the exact blocking constraints at both endpoints:
   - Lower blocker E = 70/851: Farkas combination 140*U_1 + 50*L_2 + 87*(r_0 >= 1-E)
     + 104*(r_2 >= l_2(E)) yields 0 <= 70 - 851*E for LP({0}); at E = 70/851,
     r = (781/851, 731/851, 301/851) enters LP({0}) and SELECT succeeds.
   - Upper blocker E = 355/3469: the dual combination 158*U_1 + 52*L_0 + 49*L_2
     + (499/10)*(r_0 >= l_0(E)) hits Delta(E) = 0 and r*(355/3469) =
     (1349/3469, 2689/3469, 2889/3469) enters LP(empty) and SELECT succeeds,
     well before the Round-2 stall ceiling E = 30/259 (bank-1 Psi_1(l(E)) = 1).
"""

from fractions import Fraction
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import verify_cds_select_20261203_v2 as base


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def solve_phase1_rel(N, at, E, lo, hi, fix_xi0_zero=False):
    n = len(N)
    A = [
        [Fraction(1 if i == j else 0) + N[i][j] for j in range(n)]
        for i in range(n)
    ]
    Aub = []
    bub = []
    for i in range(n):
        Aub.append(list(A[i]) + [Fraction(0), Fraction(0), Fraction(0)])
        bub.append(at[i] + E)
    for i in range(n):
        row = [-x for x in A[i]] + [
            Fraction(-1 if j == i else 0) for j in range(n)
        ]
        Aub.append(row)
        bub.append(-at[i] + E)
    bnds = [(lo[i], hi[i]) for i in range(n)] + [
        (Fraction(0), Fraction(0))
        if (fix_xi0_zero and j == 0)
        else (Fraction(0), None)
        for j in range(n)
    ]
    c = [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1)]
    return base.exact_lp_solve(c, Aub, bub, bnds)


def main():
    N = [
        [Fraction(0), Fraction(2, 5), Fraction(12, 5)],
        [Fraction(4, 5), Fraction(0), Fraction(11, 10)],
        [Fraction(1, 2), Fraction(14, 5), Fraction(0)],
    ]
    e_ext = [Fraction(0), Fraction(0), Fraction(0)]
    at = [sum(row) for row in N]
    A = [
        [Fraction(1 if i == j else 0) + N[i][j] for j in range(3)]
        for i in range(3)
    ]
    l_coeff = [at[i] + Fraction(1) for i in range(3)]
    checks = 0

    # 1. Exact symbolic cancellation for fixed dual:
    #    158*U_1 + 52*L_0 + 49*L_2 + (499/10)*lo_0  =>  52*xi_0 + 49*xi_2 >= 71/10 - (3469/50)*E
    w_u1, w_l0, w_l2, w_lo0 = Fraction(158), Fraction(52), Fraction(49), Fraction(499, 10)
    coeff_r = [
        w_u1 * A[1][j] - w_l0 * A[0][j] - w_l2 * A[2][j] - (w_lo0 if j == 0 else Fraction(0))
        for j in range(3)
    ]
    check(coeff_r == [Fraction(0), Fraction(0), Fraction(0)], f"Dual r-cancellation failed: {coeff_r}")
    rhs_const = w_u1 * at[1] - w_l0 * at[0] - w_l2 * at[2]
    rhs_E = w_u1 + w_l0 + w_l2 - w_lo0 * l_coeff[0]
    check(rhs_const == Fraction(-71, 10), f"Dual rhs_const mismatch: {rhs_const}")
    check(rhs_E == Fraction(3469, 50), f"Dual rhs_E mismatch: {rhs_E}")
    E_upper = Fraction(355, 3469)
    check(Fraction(71, 10) - Fraction(3469, 50) * E_upper == Fraction(0), "E_upper root mismatch")
    checks += 4

    # 2. Exact symbolic Farkas identity for LP({0}) lower blocker:
    #    140*U_1 + 50*L_2 + 87*(r_0 >= 1-E) + 104*(r_2 >= l_2(E))  =>  0 <= 14 - (851/5)*E = (70 - 851*E)/5
    f_u1, f_l2, f_r0, f_r2 = Fraction(140), Fraction(50), Fraction(87), Fraction(104)
    f_coeff_r = [
        f_u1 * A[1][j]
        - f_l2 * A[2][j]
        - (f_r0 if j == 0 else Fraction(0))
        - (f_r2 if j == 2 else Fraction(0))
        for j in range(3)
    ]
    check(f_coeff_r == [Fraction(0), Fraction(0), Fraction(0)], f"LP(0) Farkas r-cancellation failed: {f_coeff_r}")
    f_rhs_const = f_u1 * at[1] - f_l2 * at[2] - f_r0
    f_rhs_E = f_u1 + f_l2 + f_r0 - f_r2 * l_coeff[2]
    check(f_rhs_const == Fraction(14), f"LP(0) Farkas rhs_const mismatch: {f_rhs_const}")
    check(f_rhs_E == Fraction(-851, 5), f"LP(0) Farkas rhs_E mismatch: {f_rhs_E}")
    E_lower = Fraction(70, 851)
    check(Fraction(70) - Fraction(851) * E_lower == Fraction(0), "E_lower root mismatch")
    checks += 4

    # 3. Round-2 stall ceiling: bank 1 Psi_1(l(E)) = 19/10 - (777/100)*E >= 1 <=> E <= 30/259
    s_bank1 = sum(N[1][j] * l_coeff[j] for j in range(3))
    check(s_bank1 == Fraction(777, 100), f"Bank-1 slope mismatch: {s_bank1}")
    E_stall = Fraction(30, 259)
    check(at[1] - s_bank1 * E_stall == Fraction(1), "E_stall root mismatch")
    check(E_lower < Fraction(1, 10) < E_upper < E_stall, "Endpoint ordering failed")
    checks += 3

    # 4. Closed-form primal optimal witness r*(E) and xi_0*(E) = (355 - 3469*E)/2600
    def r_star(E):
        return [
            Fraction(19, 5) * E,
            Fraction(173, 208) - Fraction(115, 208) * E,
            Fraction(101, 104) - Fraction(703, 520) * E,
        ]

    def xi0_star(E):
        return Fraction(71, 520) - Fraction(3469, 2600) * E

    E10 = Fraction(1, 10)
    r10 = r_star(E10)
    check(r10 == [Fraction(19, 50), Fraction(323, 416), Fraction(4347, 5200)], f"r*(1/10) mismatch: {r10}")
    check(xi0_star(E10) == Fraction(81, 26000), "xi0*(1/10) mismatch")
    gap10 = Fraction(81, 24500) - Fraction(81, 26000)
    check(gap10 == Fraction(243, 1274000), f"gap10 mismatch: {gap10}")
    checks += 3

    # 5. Exact endpoint, interior, and just-outside checks via full box + enumerate_F + LP + SELECT
    eps = Fraction(1, 10000)
    cases = [
        (Fraction(10, 193), "STALL", [(0,), (0, 1), (2,)], "SUCCESS", True),
        (E_lower - eps, "STALL", [(0,), (2,)], "SUCCESS", True),
        (E_lower, "STALL", [(0,), (2,)], "SUCCESS", True),
        (E_lower + eps, "STALL", [(2,)], "FAIL_PHASE1", True),
        (Fraction(9, 100), "STALL", [(2,)], "FAIL_PHASE1", True),
        (E10, "STALL", [(2,)], "FAIL_PHASE1", True),
        (E_upper - eps, "STALL", [(2,)], "FAIL_PHASE1", True),
        (E_upper, "STALL", [(), (2,)], "SUCCESS", True),
        (E_upper + eps, "STALL", [(), (2,)], "SUCCESS", False),
        (E_stall, "STALL", [(), (2,)], "SUCCESS", False),
        (E_stall + eps, "NOT_STALL", None, None, False),
    ]

    for E, exp_box, exp_F, exp_sel, exp_tight in cases:
        st, lo, hi, _, rnds = base.run_box_exact(N, e_ext, E)
        check(st == exp_box, f"Box status mismatch at E={E}: got {st}, expected {exp_box}")
        checks += 1
        if exp_box == "STALL":
            check(rnds == 2, f"Expected 2 stall rounds at E={E}, got {rnds}")
            check(lo == [l_coeff[i] * E for i in range(3)], f"lo(E) formula mismatch at E={E}")
            check(hi == [Fraction(1) - E for _ in range(3)], f"hi(E) formula mismatch at E={E}")
            Sat, F_sets, _, farkas_cnt = base.enumerate_F_exact(N, at, E, lo, hi)
            check(Sat == [0, 1, 2], f"Sat mismatch at E={E}")
            check(F_sets == exp_F, f"F(E) mismatch at E={E}: got {F_sets}, expected {exp_F}")
            check(len(F_sets) + farkas_cnt == 8, f"Farkas partition mismatch at E={E}")
            sel = base.run_certik_select(N, at, E, lo, hi)
            check(sel[0] == exp_sel, f"SELECT mismatch at E={E}: got {sel[0]}, expected {exp_sel}")
            res = solve_phase1_rel(N, at, E, lo, hi, fix_xi0_zero=False)
            res0 = solve_phase1_rel(N, at, E, lo, hi, fix_xi0_zero=True)
            check(res[0] == "OPT" and res0[0] == "OPT", f"LP solve failed at E={E}")
            if exp_tight:
                delta = Fraction(71, 10) - Fraction(3469, 50) * E
                check(res[1] == delta * Fraction(1, 52), f"Optimum != Delta/52 at E={E}")
                check(res0[1] == delta * Fraction(1, 49), f"Optimum(xi0=0) != Delta/49 at E={E}")
                rs = r_star(E)
                x0 = xi0_star(E)
                check(x0 == res[1], f"xi0_star mismatch at E={E}")
                for i in range(3):
                    check(lo[i] <= rs[i] <= hi[i], f"r_star box violation at E={E}, i={i}")
                    Ar_i = sum(A[i][j] * rs[j] for j in range(3))
                    check(Ar_i <= at[i] + E, f"r_star U_{i} violation at E={E}")
                    slack_i = x0 if i == 0 else Fraction(0)
                    check(Ar_i + slack_i >= at[i] - E, f"r_star L_{i} violation at E={E}")
            else:
                check(res[1] == Fraction(0), f"Expected zero optimum for E > E_upper at E={E}")
            checks += 7

    # 6. Exact boundary witnesses at E = 70/851 (C={0}) and E = 355/3469 (C=empty)
    w_lo_pt = [Fraction(781, 851), Fraction(731, 851), Fraction(301, 851)]
    for i in range(3):
        Ar_i = sum(A[i][j] * w_lo_pt[j] for j in range(3))
        check(Ar_i <= at[i] + E_lower, f"Lower boundary witness U_{i} failed")
        if i != 0:
            check(Ar_i >= at[i] - E_lower, f"Lower boundary witness L_{i} failed")
    check(w_lo_pt[0] == Fraction(1) - E_lower, "Lower boundary witness r_0 != 1-E")
    check(w_lo_pt[2] == l_coeff[2] * E_lower, "Lower boundary witness r_2 != l_2(E)")

    w_hi_pt = [Fraction(1349, 3469), Fraction(2689, 3469), Fraction(2889, 3469)]
    check(w_hi_pt == r_star(E_upper), "Upper boundary witness != r*(355/3469)")
    for i in range(3):
        Ar_i = sum(A[i][j] * w_hi_pt[j] for j in range(3))
        check(at[i] - E_upper <= Ar_i <= at[i] + E_upper, f"Upper boundary witness constraint {i} failed")
    checks += 5

    width = E_upper - E_lower
    check(width == Fraction(59275, 2952119), f"Window width mismatch: {width}")
    checks += 1

    print(
        f"VERIFIED_E10_TOLERANCE_RANGES checks={checks} fails=0 "
        f"dual_margin_range=(0,355/3469) unique_F2_range=(70/851,355/3469) "
        f"window_width=59275/2952119 stall_ceiling=30/259"
    )


if __name__ == "__main__":
    main()
