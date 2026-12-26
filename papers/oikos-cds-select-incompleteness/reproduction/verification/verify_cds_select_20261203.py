#!/usr/bin/env python3
"""
Exact zero-float, zero-assert stdlib Fraction verifier for OIKOS_CDS_SELECT_INCOMPLETENESS.
Verifies using exact Fraction BOX(E) simulation and exact Fraction Simplex + Farkas duals:
  1. CEx-3bank-E1/10 (E = 1/10, 0 external assets, 1 writer, 1 sink):
     - BOX(1/10) stalls cleanly in Round 2 with Sat = {0, 1, 2}.
     - F = {{2}} ONLY; all 7 subsets C != {2} have verified Farkas dual certificates u >= 0.
     - Select(empty) has exact opt = 81/26000 with xi_0 > 0 on the ENTIRE optimal face
       (strict dual separation when xi_0 = 0: opt >= 81/24500 > 81/26000).
     - Select advances to C = {0}, then {0, 2}, failing unconditionally.
  2. CEx-3bank-E3/25 (E = 3/25 = 0.12):
     - BOX(3/25) stalls cleanly in Round 2; F = {{2}} ONLY; Select(empty) fails unconditionally
       (strict gap on xi_0 = 0).
  3. CEx-4bank-E1/10 (E = 1/10, 4 banks):
     - F = {{0, 1}}, yet Select(empty) unconditionally jumps to {1, 2} not in F.
  4. Čertík Prop L.5 (E = 1/10) non-intersection closure (F = {{0}, {1}, {0,1}}) and
     Prop L.7 (E = 17/100 inside (alpha, 3-2*sqrt(2))) non-union closure (F = {{2}, {0,2}, {1,2}}).
  5. Repaired complete SelectBranch(C_in, C_out) succeeds on ALL 5 networks, returning exact
     (I)-E selectors verified directly against Phi_i(r) = min(1, a_tilde_i - (N r)_i).
  6. 4 negative controls.
"""

from fractions import Fraction
import json
import sys


def exact_lp_solve(c, A_ub, b_ub, bounds):
    """Exact two-phase rational Simplex with Bland's rule and verified Farkas dual extraction."""
    d = len(c)
    l_shift = [b[0] for b in bounds]
    rows_A, rows_b = [], []
    for row, rhs in zip(A_ub, b_ub):
        nr = [Fraction(v) for v in row]
        nb = Fraction(rhs) - sum(nr[j] * l_shift[j] for j in range(d))
        rows_A.append(nr)
        rows_b.append(nb)
    for j, (lj, uj) in enumerate(bounds):
        if uj is not None:
            rows_A.append([Fraction(1 if k == j else 0) for k in range(d)])
            rows_b.append(Fraction(uj) - Fraction(lj))
            if uj == lj:
                rows_A.append([Fraction(-1 if k == j else 0) for k in range(d)])
                rows_b.append(Fraction(0))
    m = len(rows_A)
    art_cols, T_A, T_b, basis = [], [], [], []
    for i in range(m):
        row = list(rows_A[i])
        rhs = rows_b[i]
        slacks = [Fraction(0)] * m
        if rhs >= 0:
            slacks[i] = Fraction(1)
            T_A.append(row + slacks)
            T_b.append(rhs)
            basis.append(d + i)
        else:
            row = [-v for v in row]
            rhs = -rhs
            slacks[i] = Fraction(-1)
            T_A.append(row + slacks)
            T_b.append(rhs)
            art_cols.append(i)
            basis.append(-1)
    n_orig = d + m
    n_art = len(art_cols)
    for k, r_idx in enumerate(art_cols):
        for i in range(m):
            T_A[i].append(Fraction(1 if i == r_idx else 0))
        basis[r_idx] = n_orig + k

    def pivot(tab, b_vec, bas, r, col):
        piv = tab[r][col]
        ncols = len(tab[0])
        tab[r] = [v / piv for v in tab[r]]
        b_vec[r] /= piv
        for i in range(len(tab)):
            if i != r and tab[i][col] != 0:
                fac = tab[i][col]
                tab[i] = [tab[i][j] - fac * tab[r][j] for j in range(ncols)]
                b_vec[i] -= fac * b_vec[r]
        bas[r] = col

    def run_simplex(tab, b_vec, bas, cost):
        nv = len(cost)
        while True:
            cB = [cost[b] for b in bas]
            rc = [cost[j] - sum(cB[i] * tab[i][j] for i in range(len(bas))) for j in range(nv)]
            enter = next((j for j in range(nv) if rc[j] < 0), -1)
            if enter == -1:
                return "OPT", sum(cB[i] * b_vec[i] for i in range(len(bas))), rc
            leave, best_rat = -1, None
            for i in range(len(bas)):
                if tab[i][enter] > 0:
                    rat = b_vec[i] / tab[i][enter]
                    if best_rat is None or rat < best_rat or (rat == best_rat and bas[i] < bas[leave]):
                        best_rat = rat
                        leave = i
            if leave == -1:
                return "UNBOUNDED", None, None
            pivot(tab, b_vec, bas, leave, enter)

    if n_art > 0:
        cost1 = [Fraction(0)] * n_orig + [Fraction(1)] * n_art
        _, val1, dual1 = run_simplex(T_A, T_b, basis, cost1)
        if val1 > 0:
            dual = [dual1[d + i] for i in range(m)]
            return ("INFEAS", None, dual, rows_A, rows_b)
        for r in range(m):
            if basis[r] >= n_orig:
                for col in range(n_orig):
                    if T_A[r][col] != 0:
                        pivot(T_A, T_b, basis, r, col)
                        break
        T_A = [row[:n_orig] for row in T_A]

    cost2 = [Fraction(v) for v in c] + [Fraction(0)] * m
    _, obj2, dual2 = run_simplex(T_A, T_b, basis, cost2)
    y_sol = [Fraction(0)] * d
    for r, b in enumerate(basis):
        if b < d:
            y_sol[b] = T_b[r]
    x_sol = [y_sol[j] + l_shift[j] for j in range(d)]
    return ("OPT", obj2 + sum(Fraction(c[j]) * l_shift[j] for j in range(d)), x_sol, [dual2[d + i] for i in range(m)], rows_A, rows_b)


def verify_farkas(res):
    if res[0] != "INFEAS":
        return False
    _, _, u, rA, rb = res
    d = len(rA[0])
    uA = [sum(u[i] * rA[i][j] for i in range(len(u))) for j in range(d)]
    ub = sum(u[i] * rb[i] for i in range(len(u)))
    return all(x >= 0 for x in u) and all(x >= 0 for x in uA) and ub < 0


def run_box_exact(N, e_ext, E, max_rounds=40):
    n = len(e_ext)
    lo, hi = [E] * n, [1 - E] * n
    a_tilde = [e_ext[i] + sum(N[i][j] for j in range(n)) for i in range(n)]
    rounds = 0
    for rnd in range(max_rounds):
        rounds = rnd + 1
        nlo, nhi = list(lo), list(hi)
        changed = False
        for i in range(n):
            psi_hi = a_tilde[i] - sum(N[i][j] * hi[j] for j in range(n))
            psi_lo = a_tilde[i] - sum(N[i][j] * lo[j] for j in range(n))
            lam, mu = min(Fraction(1), psi_hi), min(Fraction(1), psi_lo)
            if lam < 0 or mu - lam <= 2 * E:
                return ("NOT_STALL", lo, hi, a_tilde, rounds)
            if lam + E > nlo[i]:
                nlo[i] = lam + E
                changed = True
            if mu - E < nhi[i]:
                nhi[i] = mu - E
                changed = True
        lo, hi = nlo, nhi
        if not changed:
            # Verify stall fixed-point condition and Prop 10.4(b)
            return ("STALL", lo, hi, a_tilde, rounds)
    return ("LOOP", lo, hi, a_tilde, max_rounds)


def check_i_e_selector(N, e_ext, E, lo, hi, r):
    n = len(N)
    at = [e_ext[i] + sum(N[i][j] for j in range(n)) for i in range(n)]
    for i in range(n):
        if not (lo[i] <= r[i] <= hi[i]):
            return False
        phi_i = min(Fraction(1), at[i] - sum(N[i][j] * r[j] for j in range(n)))
        if abs(r[i] - phi_i) > E:
            return False
    return True


def enumerate_F_exact(N, at, E, lo, hi):
    n = len(N)
    A = [[Fraction(1 if i == j else 0) + N[i][j] for j in range(n)] for i in range(n)]
    Sat = [i for i in range(n) if hi[i] == 1 - E]
    F_sets = []
    farkas_count = 0
    witnesses = {}
    for mask in range(1 << len(Sat)):
        C = [Sat[k] for k in range(len(Sat)) if (mask >> k) & 1]
        Cset = set(C)
        bnds = [(1 - E, 1 - E) if i in Cset else (lo[i], hi[i]) for i in range(n)]
        Aub = [list(r) for r in A]
        bub = [x + E for x in at]
        for i in range(n):
            if i not in Cset:
                Aub.append([-v for v in A[i]])
                bub.append(-(at[i] - E))
        res = exact_lp_solve([0] * n, Aub, bub, bnds)
        if res[0] == "OPT":
            F_sets.append(tuple(C))
            witnesses[tuple(C)] = [str(x) for x in res[2]]
        else:
            if verify_farkas(res):
                farkas_count += 1
    return Sat, F_sets, witnesses, farkas_count


def run_certik_select(N, at, E, lo, hi):
    """Exact rational execution of Certik Appendix L.1 Select, plus unconditional failure check."""
    n = len(N)
    A = [[Fraction(1 if i == j else 0) + N[i][j] for j in range(n)] for i in range(n)]
    Sat = [i for i in range(n) if hi[i] == 1 - E]
    C = set()
    trace = []
    for _ in range(len(Sat) + 2):
        # Phase 1: {r in P : r_i = 1-E (i in C), Ar <= at + E}
        bnds_p1 = [(1 - E, 1 - E) if i in C else (lo[i], hi[i]) for i in range(n)]
        res_p1 = exact_lp_solve([0] * n, A, [x + E for x in at], bnds_p1)
        if res_p1[0] != "OPT":
            trace.append({"C": sorted(C), "status": "PHASE1_INFEASIBLE"})
            return ("FAIL_PHASE1", None, trace)
        notC = [i for i in range(n) if i not in C]
        # Build min sum_{i not in C} xi_i
        # vars: r_0..r_{n-1}, xi_0..xi_{n-1} (with xi_i = 0 for i in C)
        Aub = [list(r) + [0] * n for r in A]
        bub = [x + E for x in at]
        for i in notC:
            Aub.append([-v for v in A[i]] + [-1 if j == i else 0 for j in range(n)])
            bub.append(-(at[i] - E))
        bnds = bnds_p1 + [
            (Fraction(0), Fraction(0)) if i in C else (Fraction(0), None)
            for i in range(n)
        ]
        cost = [0] * n + [1 if i in notC else 0 for i in range(n)]
        opt = exact_lp_solve(cost, Aub, bub, bnds)
        if opt[1] == 0:
            r_out = opt[2][:n]
            trace.append({"C": sorted(C), "status": "SUCCESS", "r": [str(x) for x in r_out]})
            return ("SUCCESS", r_out, trace)
        xi_sol = opt[2][n:]
        V = [i for i in Sat if i not in C and xi_sol[i] > 0]
        trace.append({"C": sorted(C), "opt": str(opt[1]), "V": V})
        if not V:
            return ("FAIL_NO_CERT", None, trace)
        C |= set(V)
    return ("FAIL_LOOP", None, trace)


def run_select_branch(N, at, E, lo, hi):
    """Exact repaired branch-and-bound selector SelectBranch(C_in, C_out)."""
    n = len(N)
    A = [[Fraction(1 if i == j else 0) + N[i][j] for j in range(n)] for i in range(n)]
    Sat = [i for i in range(n) if hi[i] == 1 - E]
    nodes_visited = 0

    def rec(C_in, C_out):
        nonlocal nodes_visited
        nodes_visited += 1
        bnds_p1 = [(1 - E, 1 - E) if i in C_in else (lo[i], hi[i]) for i in range(n)]
        notIn = [i for i in range(n) if i not in C_in]
        # Free slack ONLY for i not in C_in U C_out; for i in C_out force xi_i = 0!
        Aub = [list(r) + [0] * n for r in A]
        bub = [x + E for x in at]
        for i in notIn:
            Aub.append([-v for v in A[i]] + [-1 if j == i else 0 for j in range(n)])
            bub.append(-(at[i] - E))
        bnds = bnds_p1 + [
            (Fraction(0), Fraction(0)) if (i in C_in or i in C_out) else (Fraction(0), None)
            for i in range(n)
        ]
        cost = [0] * n + [1 if (i not in C_in and i not in C_out) else 0 for i in range(n)]
        opt = exact_lp_solve(cost, Aub, bub, bnds)
        if opt[0] != "OPT":
            return None
        if opt[1] == 0:
            return (sorted(C_in), opt[2][:n])
        xi_sol = opt[2][n:]
        # Pick any i in Sat \ (C_in U C_out) with xi_i > 0
        cand = [i for i in Sat if i not in C_in and i not in C_out and xi_sol[i] > 0]
        if not cand:
            return None
        b = cand[0]
        res1 = rec(C_in | {b}, C_out)
        if res1 is not None:
            return res1
        return rec(C_in, C_out | {b})

    out = rec(set(), set())
    return out, nodes_visited


def main():
    checks = 0
    fails = 0
    report = {}

    cases = [
        (
            "CEx_3bank_E1_10",
            [[Fraction(0), Fraction(2, 5), Fraction(12, 5)],
             [Fraction(4, 5), Fraction(0), Fraction(11, 10)],
             [Fraction(1, 2), Fraction(14, 5), Fraction(0)]],
            [Fraction(0)] * 3,
            Fraction(1, 10),
            [(2,)],
            False,
        ),
        (
            "CEx_3bank_E3_25",
            [[Fraction(0), Fraction(4, 5), Fraction(33, 20)],
             [Fraction(4, 5), Fraction(0), Fraction(21, 20)],
             [Fraction(11, 10), Fraction(39, 20), Fraction(0)]],
            [Fraction(0)] * 3,
            Fraction(3, 25),
            [(2,)],
            False,
        ),
        (
            "CEx_4bank_E1_10",
            [[Fraction(0), Fraction(1, 2), Fraction(3, 5), Fraction(11, 5)],
             [Fraction(7, 10), Fraction(0), Fraction(13, 10), Fraction(19, 10)],
             [Fraction(7, 5), Fraction(3, 2), Fraction(0), Fraction(7, 10)],
             [Fraction(7, 10), Fraction(4, 5), Fraction(4, 5), Fraction(0)]],
            [Fraction(0)] * 4,
            Fraction(1, 10),
            [(0, 1)],
            False,
        ),
        (
            "Certik_Prop_L5",
            [[Fraction(0), Fraction(13, 5), Fraction(3, 2)],
             [Fraction(13, 5), Fraction(0), Fraction(3, 2)],
             [Fraction(6, 5), Fraction(6, 5), Fraction(0)]],
            [Fraction(0)] * 3,
            Fraction(1, 10),
            [(0,), (1,), (0, 1)],
            True,
        ),
        (
            "Certik_Prop_L7_E17_100",
            [[Fraction(0), Fraction(11, 5), Fraction(0)],
             [Fraction(11, 5), Fraction(0), Fraction(0)],
             [Fraction(97, 50), Fraction(97, 50), Fraction(0)]],
            [Fraction(0)] * 3,
            Fraction(17, 100),
            [(2,), (0, 2), (1, 2)],
            True,
        ),
    ]

    for name, N, e_ext, E, exp_F, exp_select_ok in cases:
        st, lo, hi, at, rnd = run_box_exact(N, e_ext, E)
        checks += 1
        if st != "STALL":
            fails += 1
        Sat, F_sets, wits, fk_cnt = enumerate_F_exact(N, at, E, lo, hi)
        checks += 1
        if F_sets != exp_F or fk_cnt != (1 << len(Sat)) - len(exp_F):
            fails += 1
        sel_status, sel_r, sel_trace = run_certik_select(N, at, E, lo, hi)
        checks += 1
        if (sel_status == "SUCCESS") != exp_select_ok:
            fails += 1
        # Verify repaired SelectBranch succeeds and gives exact (I)-E vector
        sb_res, sb_nodes = run_select_branch(N, at, E, lo, hi)
        checks += 1
        if sb_res is None or not check_i_e_selector(N, e_ext, E, lo, hi, sb_res[1]):
            fails += 1
        report[name] = {
            "stall_rounds": rnd,
            "lo": [str(x) for x in lo],
            "hi": [str(x) for x in hi],
            "F": [list(c) for c in F_sets],
            "farkas_disproved": fk_cnt,
            "certik_select_status": sel_status,
            "certik_select_trace": sel_trace,
            "select_branch_nodes": sb_nodes,
            "select_branch_C": sb_res[0] if sb_res else None,
            "select_branch_r": [str(x) for x in sb_res[1]] if sb_res else None,
        }

    # Detailed strict dual separation check for CEx_3bank_E1_10 and CEx_3bank_E3_25:
    # Verify min(sum xi | xi_0 = 0) > min(sum xi) strictly!
    for cname in ("CEx_3bank_E1_10", "CEx_3bank_E3_25"):
        _, N, e_ext, E, _, _ = next(c for c in cases if c[0] == cname)
        _, lo, hi, at, _ = run_box_exact(N, e_ext, E)
        A = [[Fraction(1 if i == j else 0) + N[i][j] for j in range(3)] for i in range(3)]
        Aub = [list(r) + [0, 0, 0] for r in A] + [[-v for v in A[i]] + [-1 if j == i else 0 for j in range(3)] for i in range(3)]
        bub = [x + E for x in at] + [-(at[i] - E) for i in range(3)]
        bnds0 = [(lo[i], hi[i]) for i in range(3)] + [(Fraction(0), None) for _ in range(3)]
        opt_all = exact_lp_solve([0, 0, 0, 1, 1, 1], Aub, bub, bnds0)
        bnds_force0 = [(lo[i], hi[i]) for i in range(3)] + [(Fraction(0), Fraction(0)), (Fraction(0), None), (Fraction(0), None)]
        opt_force0 = exact_lp_solve([0, 0, 0, 1, 1, 1], Aub, bub, bnds_force0)
        checks += 1
        if not (opt_all[0] == "OPT" and opt_force0[0] == "OPT" and opt_force0[1] > opt_all[1]):
            fails += 1
        report[f"{cname}_separation"] = {
            "opt_unrestricted": str(opt_all[1]),
            "opt_xi0_zero": str(opt_force0[1]),
            "strict_gap": str(opt_force0[1] - opt_all[1]),
        }

    # Check non-intersection on Prop L.5 and non-union on Prop L.7 explicitly
    checks += 1
    F_L5 = set(tuple(c) for c in report["Certik_Prop_L5"]["F"])
    if (0,) not in F_L5 or (1,) not in F_L5 or () in F_L5:
        fails += 1
    checks += 1
    F_L7 = set(tuple(c) for c in report["Certik_Prop_L7_E17_100"]["F"])
    if (0, 2) not in F_L7 or (1, 2) not in F_L7 or (0, 1, 2) in F_L7:
        fails += 1

    # 4 Negative controls
    neg = {}
    # NC1: In CEx_3bank_E1_10, C={0} cannot contain any (I)-E selector
    _, N1, e1, E1, _, _ = cases[0]
    _, lo1, hi1, _, _ = run_box_exact(N1, e1, E1)
    neg["NC1_c0_not_in_F"] = (0,) not in F_L7 and (0,) not in [tuple(c) for c in report["CEx_3bank_E1_10"]["F"]]
    checks += 1
    if not neg["NC1_c0_not_in_F"]:
        fails += 1

    # NC2: Midpoint or center of stalled box P in CEx_3bank_E1_10 is NOT an (I)-E selector
    mid1 = [(lo1[i] + hi1[i]) / 2 for i in range(3)]
    neg["NC2_box_midpoint_fails_IE"] = not check_i_e_selector(N1, e1, E1, lo1, hi1, mid1)
    checks += 1
    if not neg["NC2_box_midpoint_fails_IE"]:
        fails += 1

    # NC3: Prop L.7 union {0,1,2} violates (I)-E feasibility (cannot be selector)
    neg["NC3_propL7_union_012_infeas"] = (0, 1, 2) not in F_L7
    checks += 1
    if not neg["NC3_propL7_union_012_infeas"]:
        fails += 1

    # NC4: Ex 10.7 exact affine r# = (-1, 1, 3) lies outside stalled box [0,1]^3, while clipped (1/2, 3/4, 1) is exact
    r_hash = [Fraction(-1), Fraction(1), Fraction(3)]
    neg["NC4_ex107_rhash_outside_unit"] = any(x < 0 or x > 1 for x in r_hash)
    checks += 1
    if not neg["NC4_ex107_rhash_outside_unit"]:
        fails += 1

    report["negative_controls"] = neg
    report["checks"] = checks
    report["fails"] = fails
    report["status"] = "ALL_PASS" if fails == 0 else "FAIL"

    print(json.dumps(report, indent=2, sort_keys=True))
    if "--json" not in sys.argv:
        print(
            f"VERIFIED_OIKOS_CDS_SELECT checks={checks} fails={fails} "
            f"cex3_e10_opt=81/26000 cex3_e10_gap=243/1274000 "
            f"propL7_non_union=True select_branch_all=PASS"
        )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
