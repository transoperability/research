"""Pure-rational 10-gate verification suite for polarographic ohmic-drop inversion, sensitivity, and independent bounds."""

import ast
import sys
from fractions import Fraction as F
from pathlib import Path


def qdiv(num, den):
    n = F(num)
    d = F(den)
    if d == 0:
        sys.exit(1)
    return n * F(d.denominator, d.numerator)


def require(cond, label):
    if not cond:
        sys.stdout.write(f"FAIL: {label}\n")
        sys.exit(1)


def rho_of_r(r):
    return qdiv(F(4), F(3) * (F(1) - r)) - qdiv(F(16), F(3))


def interval_invert(r_lo, r_hi):
    if r_hi < F(3, 4) or r_lo >= F(1):
        return ("INCOMPATIBLE", None, None)
    eff_lo = r_lo if r_lo >= F(3, 4) else F(3, 4)
    rho_lo = rho_of_r(eff_lo)
    if r_hi >= F(1):
        return ("UNBOUNDED_ABOVE", rho_lo, None)
    return ("FINITE", rho_lo, rho_of_r(r_hi))


def gate1_first_harmonic_and_tomes():
    for u in [F(1, 10), F(1, 3), F(1, 2), F(1), F(2), F(3), F(7, 2)]:
        g = qdiv(u, (F(1) + u) * (F(1) + u))
        lhs = F(1, 4) - g
        rhs = qdiv((u - F(1)) * (u - F(1)), F(4) * (F(1) + u) * (F(1) + u))
        require(lhs == rhs and lhs >= F(0), "Gate 1 SOS identity")

    for p in [F(1, 10), F(1, 4), F(1, 3), F(2, 5)]:
        u_p = qdiv(p, F(1) - p)
        u_q = qdiv(F(1) - p, p)
        require(u_p * u_q == F(1), "Gate 1 reciprocal symmetry")
        require(qdiv(u_q, u_p) == qdiv((F(1) - p) * (F(1) - p), p * p), "Gate 1 ratio identity")

    u_q1 = qdiv(F(1, 4), F(3, 4))
    u_q3 = qdiv(F(3, 4), F(1, 4))
    require(u_q1 == F(1, 3) and u_q3 == F(3) and qdiv(u_q3, u_q1) == F(9), "Gate 1 Tomes quartiles")
    g_q1 = qdiv(u_q1, (F(1) + u_q1) * (F(1) + u_q1))
    g_q3 = qdiv(u_q3, (F(1) + u_q3) * (F(1) + u_q3))
    require(g_q1 == F(3, 16) and g_q3 == F(3, 16), "Gate 1 quartile conductance")


def gate2_second_harmonic_sos():
    for u in [F(1, 5), F(1, 3), F(1, 2), F(1), F(2), F(3), F(26, 7), F(4)]:
        d3 = (F(1) + u) * (F(1) + u) * (F(1) + u)
        y2 = qdiv(u * (F(1) - u), d3)
        lhs = F(1, 108) - y2 * y2
        poly_sq = (u * u - F(4) * u + F(1)) * (u * u - F(4) * u + F(1))
        poly_pos = u * u + F(14) * u + F(1)
        rhs = qdiv(poly_sq * poly_pos, F(108) * d3 * d3)
        require(lhs == rhs and lhs >= F(0), "Gate 2 second-harmonic SOS")


def gate3_ohmic_conductance_ceiling():
    for rho in [F(0), F(1, 2), F(1), F(4), F(16, 3), F(12)]:
        g_max = qdiv(F(1), F(4) + rho)
        for y in [F(1, 8), F(1, 4), F(1, 2), F(3, 4), F(7, 8)]:
            z = y * (F(1) - y)
            g_app = qdiv(z, F(1) + rho * z)
            lhs = g_max - g_app
            rhs = qdiv((F(1) - F(2) * y) * (F(1) - F(2) * y), (F(4) + rho) * (F(1) + rho * z))
            require(lhs == rhs and lhs >= F(0), "Gate 3 ohmic SOS")
            if y == F(1, 2):
                require(lhs == F(0), "Gate 3 peak")
            else:
                require(lhs > F(0), "Gate 3 strict interior deficit")


def gate4_ohmic_algebraic_inversion():
    for rho in [F(0), F(1, 3), F(1), F(5, 2), F(16, 3), F(20)]:
        g_half = qdiv(F(1), F(4) + rho)
        g_qtr = qdiv(F(3, 16), F(1) + rho * F(3, 16))
        r_g = qdiv(g_qtr, g_half)
        require(r_g == qdiv(F(3) * (F(4) + rho), F(16) + F(3) * rho), "Gate 4 R_g closed form")
        require(F(3, 4) <= r_g < F(1), "Gate 4 R_g domain")
        rho_rec = qdiv(F(4) * (F(4) * r_g - F(3)), F(3) * (F(1) - r_g))
        require(rho_rec == rho and rho_rec == rho_of_r(r_g), "Gate 4 exact inversion")


def gate5_ilkovic_ratios():
    bar_d = qdiv(F(1), F(1) + F(1, 6))
    bar_k = qdiv(F(1), F(1) + F(2, 3))
    bar_c = qdiv(F(1), F(1) - F(1, 3))
    require(bar_d == F(6, 7) and bar_k == F(3, 5) and bar_c == F(3, 2), "Gate 5 DME ratios")
    require(qdiv(bar_c, bar_d) == F(7, 4), "Gate 5 7/4 limit")

    g_vals = []
    for s in [F(0), F(1, 4), F(1, 2), F(3, 4), F(9, 10)]:
        g_dc = qdiv(F(1) - s ** 7, F(1) - s ** 4)
        num_poly = F(1) + s + s ** 2 + s ** 3 + s ** 4 + s ** 5 + s ** 6
        den_poly = F(1) + s + s ** 2 + s ** 3
        g_poly = qdiv(num_poly, den_poly)
        deficit = F(7, 4) - g_dc
        pos_fac = F(3) + F(6) * s + F(9) * s ** 2 + F(12) * s ** 3 + F(8) * s ** 4 + F(4) * s ** 5
        deficit_fac = qdiv((F(1) - s) * pos_fac, F(4) * den_poly)
        require(g_dc == g_poly and deficit == deficit_fac and deficit > F(0), "Gate 5 gated ratio")
        require(F(1) <= g_dc < F(7, 4), "Gate 5 bounds")
        g_vals.append(g_dc)
    return g_vals


def gate6_ilkovic_monotonicity(g_vals):
    for i in range(len(g_vals) - 1):
        require(g_vals[i] < g_vals[i + 1], "Gate 6 strict monotonicity")
    for s in [F(1, 5), F(1, 2), F(4, 5), F(1)]:
        den = F(1) + s + s ** 2 + s ** 3
        gp = qdiv((s ** 3) * (F(4) + F(8) * s + F(12) * s ** 2 + F(9) * s ** 3 + F(6) * s ** 4 + F(3) * s ** 5), den * den)
        require(gp > F(0), "Gate 6 positive derivative")
        if s == F(1):
            require(gp == F(21, 8), "Gate 6 endpoint slope")


def gate7_deford_hume_telescoping():
    systems = [
        [F(1), F(10), F(50), F(100)],
        [F(1), F(2), F(0), F(5), F(16)],
        [F(1), F(0), F(9)],
    ]
    for betas in systems:
        n_max = len(betas) - 1
        for x in [F(1, 4), F(1, 2), F(1), F(2)]:
            f0 = sum(betas[j] * (x ** j) for j in range(n_max + 1))
            f_prev = f0
            tele = F(0)
            for k in range(1, n_max + 1):
                f_curr = qdiv(f_prev - betas[k - 1], x)
                tele = tele + (x ** k) * f_curr
                f_prev = f_curr
            n_bar = qdiv(sum(j * betas[j] * (x ** j) for j in range(n_max + 1)), f0)
            require(n_bar == qdiv(tele, f0) and F(0) < n_bar < n_max, "Gate 7 telescoping")

            e_j2 = qdiv(sum(j * j * betas[j] * (x ** j) for j in range(n_max + 1)), f0)
            var_m = e_j2 - n_bar * n_bar
            pair_sum = F(0)
            for i in range(n_max + 1):
                for j in range(i + 1, n_max + 1):
                    pair_sum = pair_sum + (j - i) * (j - i) * betas[i] * betas[j] * (x ** (i + j))
            require(var_m == qdiv(pair_sum, f0 * f0) and var_m > F(0), "Gate 7 variance")

            lhs_var = qdiv(n_max * n_max, F(4)) - var_m
            interior = qdiv(sum(j * (n_max - j) * betas[j] * (x ** j) for j in range(1, n_max)), f0)
            rhs_var = (n_bar - qdiv(n_max, F(2))) ** 2 + interior
            require(lhs_var == rhs_var and lhs_var >= F(0), "Gate 8 Popoviciu ceiling")


def gate8_deford_hume_witnesses():
    x_w = F(1, 2)
    betas_coop = [F(1), F(0), F(0), F(0), F(16)]
    f0_c = sum(betas_coop[j] * (x_w ** j) for j in range(5))
    nb_c = qdiv(sum(j * betas_coop[j] * (x_w ** j) for j in range(5)), f0_c)
    var_c = qdiv(sum(j * j * betas_coop[j] * (x_w ** j) for j in range(5)), f0_c) - nb_c * nb_c
    require(nb_c == F(2) and var_c == F(4), "Gate 8 all-or-nothing equality")

    betas_mid = [F(1), F(0), F(1), F(0), F(16)]
    f0_m = sum(betas_mid[j] * (x_w ** j) for j in range(5))
    nb_m = qdiv(sum(j * betas_mid[j] * (x_w ** j) for j in range(5)), f0_m)
    var_m = qdiv(sum(j * j * betas_mid[j] * (x_w ** j) for j in range(5)), f0_m) - nb_m * nb_m
    require(nb_m == F(2) and var_m == F(32, 9), "Gate 8 intermediate gap")


def gate9_ohmic_interval_sensitivity():
    r_grid = [F(3, 4), F(4, 5), F(5, 6), F(7, 8), F(9, 10), F(19, 20), F(99, 100)]
    count = 0
    for i in range(len(r_grid)):
        for j in range(i + 1, len(r_grid)):
            r1, r2 = r_grid[i], r_grid[j]
            diff_direct = rho_of_r(r2) - rho_of_r(r1)
            diff_formula = qdiv(F(4) * (r2 - r1), F(3) * (F(1) - r1) * (F(1) - r2))
            require(diff_direct == diff_formula and diff_direct > F(0), "Gate 9 sensitivity identity")
            count += 1
    require(count == 21, "Gate 9 pair count")

    # Explicit witness [4/5, 7/8] -> [4/3, 16/3], delta rho = 4
    st, lo, hi = interval_invert(F(4, 5), F(7, 8))
    require(st == "FINITE" and lo == F(4, 3) and hi == F(16, 3) and hi - lo == F(4), "Gate 9 finite witness")

    # Clipped lower endpoint [7/10, 4/5] -> [0, 4/3]
    st2, lo2, hi2 = interval_invert(F(7, 10), F(4, 5))
    require(st2 == "FINITE" and lo2 == F(0) and hi2 == F(4, 3), "Gate 9 clipped lower")

    # Touching 1: [7/8, 1] -> unbounded above
    st3, lo3, hi3 = interval_invert(F(7, 8), F(1))
    require(st3 == "UNBOUNDED_ABOVE" and lo3 == F(16, 3) and hi3 is None, "Gate 9 unbounded")

    # Incompatible: [3/5, 7/10] and [1, 11/10]
    st4, _, _ = interval_invert(F(3, 5), F(7, 10))
    st5, _, _ = interval_invert(F(1), F(11, 10))
    require(st4 == "INCOMPATIBLE" and st5 == "INCOMPATIBLE", "Gate 9 incompatible")


def gate10_source_ast_check():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            require(False, "Division operator forbidden")
        if isinstance(node, ast.Assert):
            require(False, "Assert statement forbidden")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            require(False, "Float literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "eval", "exec"}:
            require(False, f"Forbidden call: {node.func.id}")


def main():
    gate1_first_harmonic_and_tomes()
    gate2_second_harmonic_sos()
    gate3_ohmic_conductance_ceiling()
    gate4_ohmic_algebraic_inversion()
    g_vals = gate5_ilkovic_ratios()
    gate6_ilkovic_monotonicity(g_vals)
    gate7_deford_hume_telescoping()
    gate8_deford_hume_witnesses()
    gate9_ohmic_interval_sensitivity()
    gate10_source_ast_check()
    sys.stdout.write("ALL 10 GATES PASSED (exact rational arithmetic)\n")


if __name__ == "__main__":
    main()
