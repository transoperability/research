"""Exact Rational and Graph-Theoretic Verifier for Conjecture 1 in Banerjee et al. (arXiv:2612.08546v1).

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).
Scope: Canonical 1-step polynomial mass-action CRN realization of rational functional responses
satisfying (A1)-(A4) and (2.2) under operations O1 and O2.

Pure-stdlib exact arithmetic verifier:
- Zero float, zero Decimal, zero math, zero random, zero timers, zero assert,
  zero ast.Div (/), zero ast.FloorDiv (//), zero bit_count.
- Deterministic across -I -B and -I -B -O.
- Built-in CLI --mutate 1..4 fault-injection checks (each exits with code 1).
"""

import ast
from collections import defaultdict
from fractions import Fraction
import sys


def fdiv(a, b):
    """Exact rational division without ast.Div or ast.FloorDiv."""
    if b == 0:
        raise ZeroDivisionError("fdiv by zero")
    return Fraction(a, b)


def exact_rank_3col(vecs, mutate_rank=False):
    """Exact rank over Q of a list of 3-component integer vectors (pure Fraction)."""
    if mutate_rank:
        return 2
    mat = [[Fraction(v[0]), Fraction(v[1]), Fraction(v[2])] for v in vecs]
    rank = 0
    for col in range(3):
        piv = None
        for row in range(rank, len(mat)):
            if mat[row][col] != 0:
                piv = row
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        pv = mat[rank][col]
        for row in range(rank + 1, len(mat)):
            factor = fdiv(mat[row][col], pv)
            for c2 in range(col, 3):
                mat[row][c2] = mat[row][c2] - factor * mat[rank][c2]
        rank += 1
    return rank


def analyze_crn(reactions, mutate_rank=False):
    """Compute exact CRN invariants (|R|, n, ell, s, delta) and complex/component sets."""
    complexes = set()
    adj = defaultdict(set)
    vecs = []
    for r_cplx, p_cplx in reactions:
        complexes.add(r_cplx)
        complexes.add(p_cplx)
        adj[r_cplx].add(p_cplx)
        adj[p_cplx].add(r_cplx)
        vecs.append((p_cplx[0] - r_cplx[0], p_cplx[1] - r_cplx[1], p_cplx[2] - r_cplx[2]))
    visited = set()
    ell = 0
    for c in sorted(complexes):
        if c not in visited:
            ell += 1
            stack = [c]
            visited.add(c)
            while stack:
                u = stack.pop()
                for v in sorted(adj[u]):
                    if v not in visited:
                        visited.add(v)
                        stack.append(v)
    s = exact_rank_3col(vecs, mutate_rank=mutate_rank)
    n = len(complexes)
    delta = n - ell - s
    return {
        "num_reactions": len(reactions),
        "n": n,
        "ell": ell,
        "s": s,
        "delta": delta,
        "complexes": complexes,
        "adj": adj,
    }


def build_canonical_crn(A_set, B_set, has_af, drop_af_growth=False):
    """Build canonical 1-step mass-action CRN for D(u, y) = sum_{j in A} a_j y^j + u * sum_{j in B} c_j y^j.

    With u = x (has_af=False) or u = x + xi (has_af=True, Operation O1).
    ODE:
      dx/dt = x - (1/k) x^2 - x y s
      dy/dt = beta x y s (+ beta xi y s if has_af) - d y
      ds/dt = -s^2 (D_x dx/dt + D_y dy/dt)
    """
    A_eff = (A_set | B_set) if has_af else set(A_set)
    B_eff = set(B_set)

    dx_pos = {(1, 0, 0)}
    dx_neg = {(2, 0, 0), (1, 1, 1)}
    dy_pos = {(1, 1, 1)}
    if has_af and not drop_af_growth:
        dy_pos = dy_pos | {(0, 1, 1)}
    dy_neg = {(0, 1, 0)}

    Dx = {(0, j, 0) for j in B_eff}
    Dy = {(0, j - 1, 0) for j in A_eff if j >= 1} | {(1, j - 1, 0) for j in B_eff if j >= 1}

    ds_pos = set()
    ds_neg = set()
    for da, db, _ in Dx:
        for ma, mb, mg in dx_neg:
            ds_pos.add((da + ma, db + mb, mg + 2))
        for ma, mb, mg in dx_pos:
            ds_neg.add((da + ma, db + mb, mg + 2))
    for da, db, _ in Dy:
        for ma, mb, mg in dy_neg:
            ds_pos.add((da + ma, db + mb, mg + 2))
        for ma, mb, mg in dy_pos:
            ds_neg.add((da + ma, db + mb, mg + 2))

    reactions = set()
    for m in dx_pos:
        reactions.add((m, (m[0] + 1, m[1], m[2])))
    for m in dx_neg:
        reactions.add((m, (m[0] - 1, m[1], m[2])))
    for m in dy_pos:
        reactions.add((m, (m[0], m[1] + 1, m[2])))
    for m in dy_neg:
        reactions.add((m, (m[0], m[1] - 1, m[2])))
    for m in ds_pos:
        reactions.add((m, (m[0], m[1], m[2] + 1)))
    for m in ds_neg:
        reactions.add((m, (m[0], m[1], m[2] - 1)))
    return sorted(reactions)


def eval_F_G_partials_exact(A_coeffs, B_coeffs, x, y, xi):
    """Exact Fraction evaluation of D, D_u, D_y, F, G, F_x, F_y, G_x, G_y."""
    u = x + xi
    P0 = Fraction(0)
    P0_y = Fraction(0)
    for j, c in A_coeffs.items():
        P0 = P0 + c * (y ** j)
        if j >= 1:
            P0_y = P0_y + c * j * (y ** (j - 1))
    P1 = Fraction(0)
    P1_y = Fraction(0)
    for j, c in B_coeffs.items():
        P1 = P1 + c * (y ** j)
        if j >= 1:
            P1_y = P1_y + c * j * (y ** (j - 1))
    D = P0 + u * P1
    D_u = P1
    D_y = P0_y + u * P1_y
    D2 = D * D
    F = fdiv(x, D)
    G = fdiv(u, D)
    F_x = fdiv(P0 + xi * P1, D2)
    F_y = fdiv(-x * D_y, D2)
    G_x = fdiv(P0, D2)
    G_y = fdiv(-u * D_y, D2)
    return {
        "D": D, "D_u": D_u, "D_y": D_y,
        "F": F, "G": G, "F_x": F_x, "F_y": F_y, "G_x": G_x, "G_y": G_y,
    }


def pillar_1_table1_and_O2(mutate_O2=False, mutate_rank=False, drop_af_growth=False):
    """Pillar 1: Reproduce Paper Eq. (5.6), Eq. (5.10), Table 1 (RD/BD/CM), and disprove O2."""
    # Exact reaction lists from Banerjee et al. (arXiv:2612.08546v1) Eq. (5.6) and Eq. (5.10)
    R_5_6 = [
        ((1, 1, 1), (0, 1, 1)), ((1, 0, 0), (2, 0, 0)), ((2, 0, 0), (1, 0, 0)),
        ((1, 1, 1), (1, 2, 1)), ((0, 1, 0), (0, 0, 0)), ((1, 0, 2), (1, 0, 1)),
        ((1, 2, 3), (1, 2, 4)), ((1, 1, 2), (1, 1, 1)), ((1, 1, 3), (1, 1, 4)),
        ((1, 1, 2), (1, 1, 3)), ((2, 1, 3), (2, 1, 2)), ((0, 1, 2), (0, 1, 3)),
        ((1, 1, 3), (1, 1, 2)), ((2, 1, 2), (2, 1, 3)), ((2, 0, 2), (2, 0, 3)),
    ]
    R_5_10 = [
        ((1, 1, 1), (0, 1, 1)), ((1, 0, 0), (2, 0, 0)), ((2, 0, 0), (1, 0, 0)),
        ((2, 1, 2), (2, 1, 3)), ((0, 1, 0), (0, 0, 0)), ((1, 1, 1), (1, 2, 1)),
        ((0, 1, 1), (0, 2, 1)), ((0, 1, 3), (0, 1, 2)), ((1, 1, 3), (1, 1, 4)),
        ((1, 0, 2), (1, 0, 1)), ((2, 1, 3), (2, 1, 2)), ((0, 1, 2), (0, 1, 3)),
        ((1, 1, 3), (1, 1, 2)), ((1, 1, 3), (1, 1, 1)), ((2, 0, 2), (2, 0, 3)),
        ((1, 1, 2), (1, 1, 3)), ((1, 1, 2), (1, 1, 1)), ((1, 2, 3), (1, 2, 4)),
    ]
    a56 = analyze_crn(R_5_6, mutate_rank=mutate_rank)
    a510 = analyze_crn(R_5_10, mutate_rank=mutate_rank)
    if (a56["num_reactions"], a56["n"], a56["ell"], a56["s"], a56["delta"]) != (15, 20, 8, 3, 9):
        return False, f"Eq (5.6) mismatch: {a56}"
    if (a510["num_reactions"], a510["n"], a510["ell"], a510["s"], a510["delta"]) != (18, 21, 8, 3, 10):
        return False, f"Eq (5.10) mismatch: {a510}"

    # Canonical Table 1 models
    models = [
        ("RD", {1}, {0}, (16, 7, 3, 6), (17, 7, 3, 7)),
        ("BD", {0, 1}, {0}, (16, 7, 3, 6), (17, 7, 3, 7)),
        ("CM", {0, 1}, {0, 1}, (20, 8, 3, 9), (21, 8, 3, 10)),
    ]
    deltas = {}
    for name, A_s, B_s, exp0, exp1 in models:
        r0 = build_canonical_crn(A_s, B_s, False, drop_af_growth=drop_af_growth)
        r1 = build_canonical_crn(A_s, B_s, True, drop_af_growth=drop_af_growth)
        i0 = analyze_crn(r0, mutate_rank=mutate_rank)
        i1 = analyze_crn(r1, mutate_rank=mutate_rank)
        if (i0["n"], i0["ell"], i0["s"], i0["delta"]) != exp0:
            return False, f"{name} no-AF mismatch: got {(i0['n'], i0['ell'], i0['s'], i0['delta'])}, exp {exp0}"
        if (i1["n"], i1["ell"], i1["s"], i1["delta"]) != exp1:
            return False, f"{name} with-AF mismatch: got {(i1['n'], i1['ell'], i1['s'], i1['delta'])}, exp {exp1}"
        deltas[name] = (i0["delta"], i1["delta"])

    # Operation O2 check: BD -> CM (without AF and with AF) and RD -> CM
    expected_O2_jump = 1 if mutate_O2 else 3
    o2_no_af = deltas["CM"][0] - deltas["BD"][0]
    o2_with_af = deltas["CM"][1] - deltas["BD"][1]
    o2_rd = deltas["CM"][0] - deltas["RD"][0]
    o1_o2 = deltas["CM"][1] - deltas["BD"][0]
    if o2_no_af != expected_O2_jump or o2_with_af != expected_O2_jump or o2_rd != expected_O2_jump:
        return False, f"O2 jump mismatch: got ({o2_no_af}, {o2_with_af}, {o2_rd}), expected {expected_O2_jump}"
    if o1_o2 != 4:
        return False, f"O1+O2 jump mismatch: got {o1_o2}, expected 4"

    return True, (
        f"Eq(5.6)={a56['delta']} Eq(5.10)={a510['delta']} "
        f"RD={deltas['RD']} BD={deltas['BD']} CM={deltas['CM']} "
        f"Delta_O2={o2_no_af} Delta_O1O2={o1_o2}"
    )


def pillar_2_degree_one_necessity():
    """Pillar 2: Certify that deg_u(D) >= 2 violates Assumption (A4) (F_x > 0 for all x, y > 0)."""
    # For D(x, y) = P_0(y) + P_1(y) x + ... + P_d(y) x^d with P_d(y) > 0 and d >= 2:
    # Numerator of F_x(x, y, 0) is N(x, y) = P_0(y) - sum_{m=2}^d (m - 1) P_m(y) x^m.
    # At y = 1, choose rational x_0 = 1 + P_0(1) / P_d(1) >= 1:
    # Then (d - 1) P_d(1) x_0^d >= P_d(1) * x_0^2 > P_d(1) * (P_0(1) / P_d(1)) = P_0(1), so N(x_0, 1) < 0.
    witness_count = 0
    for d in (2, 3, 4, 5):
        for p0_num in (1, 3, 7):
            for pd_num in (1, 2, 5):
                p0 = Fraction(p0_num, 2)
                pd = Fraction(pd_num, 3)
                x0 = Fraction(1) + fdiv(p0, pd)
                # N(x0) <= p0 - (d - 1) * pd * (x0 ** d)
                num_fx = p0 - (d - 1) * pd * (x0 ** d)
                if num_fx >= 0:
                    return False, f"Degree {d} witness failed: num_fx={num_fx}"
                witness_count += 1
    return True, f"deg_u(D)>=2_violates_A4_certified_witnesses={witness_count}"


def pillar_3_three_class_decomposition(drop_af_growth=False):
    """Pillar 3: Verify exact 3-class vertex/edge decomposition on representative & non-trivial (A, B)."""
    test_cases = [
        ("RD", {1}, {0}),
        ("BD", {0, 1}, {0}),
        ("CM", {0, 1}, {0, 1}),
        ("Minimal_CE_D1", {0}, {1}),
        ("CE_D2", {0, 1}, {0, 2}),
        ("CE_k3", {0, 1}, {2, 3, 4}),
        ("HighDeg_Mixed", {0, 2, 5}, {0, 1, 3, 5, 7}),
    ]
    for label, A_s, B_s in test_cases:
        R0 = set(build_canonical_crn(A_s, B_s, False, drop_af_growth=drop_af_growth))
        R1 = set(build_canonical_crn(A_s, B_s, True, drop_af_growth=drop_af_growth))
        i0 = analyze_crn(sorted(R0))
        i1 = analyze_crn(sorted(R1))
        V0 = i0["complexes"]
        V1 = i1["complexes"]
        U = (B_s - A_s) - {0}

        # Check Class 1: (0, 2, 1) not in V0, (0, 1, 1) in V0
        if (0, 1, 1) not in V0:
            return False, f"{label}: (0,1,1) missing from V0"
        if (0, 2, 1) in V0:
            return False, f"{label}: (0,2,1) unexpectedly in V0"

        # Check exact new vertex set V1 \ V0 = {(0,2,1)} union {(0,j,2),(0,j,3) : j in U}
        expected_new_V = {(0, 2, 1)} if not drop_af_growth else set()
        for j in U:
            expected_new_V.add((0, j, 2))
            expected_new_V.add((0, j, 3))
        if (V1 - V0) != expected_new_V:
            return False, f"{label}: V1-V0 mismatch: got {sorted(V1 - V0)}, exp {sorted(expected_new_V)}"

        # Check every j in U forms an isolated 2-vertex reversible component {(0,j,2), (0,j,3)} in N'
        for j in U:
            u1, u2 = (0, j, 2), (0, j, 3)
            if i1["adj"][u1] != {u2} or i1["adj"][u2] != {u1}:
                return False, f"{label}: j={j} not isolated 2-vertex component"

        # Check all other new reactions in R1 \ R0 (outside Class 1 and Class 2b isolated pairs)
        # are reverse edges of edges already in R0
        for r_c, p_c in (R1 - R0):
            if (r_c, p_c) == ((0, 1, 1), (0, 2, 1)):
                continue
            if r_c[0] == 0 and r_c[1] in U and {r_c[2], p_c[2]} == {2, 3}:
                continue
            if (p_c, r_c) not in R0:
                return False, f"{label}: unexpected new reaction {(r_c, p_c)} not reverse of R0 edge"

    return True, f"3class_decomposition_certified_cases={len(test_cases)}"


def pillar_4_exhaustive_990(mutate_formula=False, mutate_rank=False, drop_af_growth=False):
    """Pillar 4: Exhaustively verify all 990 predator-dependent pairs (A, B) subset of {0,1,2,3,4}."""
    total = 0
    exact_one_count = 0
    gt_one_count = 0
    for maskA in range(1, 32):
        A_s = {j for j in range(5) if (maskA >> j) & 1}
        for maskB in range(0, 32):
            B_s = {j for j in range(5) if (maskB >> j) & 1}
            if not ((A_s | B_s) - {0}):
                continue
            total += 1
            r0 = build_canonical_crn(A_s, B_s, False, drop_af_growth=drop_af_growth)
            r1 = build_canonical_crn(A_s, B_s, True, drop_af_growth=drop_af_growth)
            i0 = analyze_crn(r0, mutate_rank=mutate_rank)
            i1 = analyze_crn(r1, mutate_rank=mutate_rank)
            U = (B_s - A_s) - {0}
            u_card = len(U)
            pred_delta = 1 if mutate_formula else (1 + u_card)
            pred_dn = 1 + 2 * u_card
            pred_dl = u_card
            dn = i1["n"] - i0["n"]
            dl = i1["ell"] - i0["ell"]
            ds = i1["s"] - i0["s"]
            dd = i1["delta"] - i0["delta"]
            if (dn, dl, ds, dd) != (pred_dn, pred_dl, 0, pred_delta):
                return False, (
                    f"Mismatch at A={sorted(A_s)} B={sorted(B_s)}: "
                    f"got (dn={dn}, dl={dl}, ds={ds}, dd={dd}), "
                    f"pred (dn={pred_dn}, dl={pred_dl}, ds=0, dd={pred_delta})"
                )
            if dd == 1:
                exact_one_count += 1
            else:
                gt_one_count += 1
    if total != 990:
        return False, f"Expected 990 pairs, got {total}"
    return True, f"exhaustive_990=990/990 exact_delta1={exact_one_count} counterexamples_delta_ge2={gt_one_count}"


def pillar_5_unbounded_counterexample_family(mutate_formula=False, drop_af_growth=False):
    """Pillar 5: Certify minimal CE D1(u,y)=1+c*u*y and unbounded family D^(k) for k=1..10."""
    # Minimal counterexample D1(u, y) = 1 + c*u*y (A={0}, B={1}, U={1})
    r0_min = build_canonical_crn({0}, {1}, False, drop_af_growth=drop_af_growth)
    r1_min = build_canonical_crn({0}, {1}, True, drop_af_growth=drop_af_growth)
    i0_min = analyze_crn(r0_min)
    i1_min = analyze_crn(r1_min)
    dd_min = i1_min["delta"] - i0_min["delta"]
    expected_min = 1 if mutate_formula else 2
    if (i0_min["delta"], i1_min["delta"], dd_min) != (5, 7, expected_min):
        return False, f"Minimal CE D1 failed: {(i0_min['delta'], i1_min['delta'], dd_min)}"

    # Exact A1-A4 & (2.2) rational verification on D1 and D^(k) (k=1..10)
    grid = [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(5)]
    xi_grid = [Fraction(0), Fraction(1, 3), Fraction(2)]

    # Verify D1(u, y) = 1 + u*y satisfies A1-A4 and (2.2)
    A_d1 = {0: Fraction(1)}
    B_d1 = {1: Fraction(1)}
    for x in grid:
        for y in grid:
            for xi in xi_grid:
                res = eval_F_G_partials_exact(A_d1, B_d1, x, y, xi)
                if not (res["F"] > 0 and res["F_x"] > 0 and res["G_x"] > 0 and res["F_y"] < 0 and res["G_y"] < 0):
                    return False, f"D1 failed A1-A4 at {(x, y, xi)}"
        # (2.2) exact limit y->0 of F_x(x, y, 0) == 1 identically!
        res_y0 = eval_F_G_partials_exact(A_d1, B_d1, x, Fraction(0), Fraction(0))
        if res_y0["F_x"] != Fraction(1):
            return False, f"D1 failed (2.2) lim_y->0 F_x=1 at x={x}"
    for y in grid:
        res_x0 = eval_F_G_partials_exact(A_d1, B_d1, Fraction(0), y, Fraction(1, 2))
        res_x0_noaf = eval_F_G_partials_exact(A_d1, B_d1, Fraction(0), y, Fraction(0))
        if res_x0["F_y"] != 0 or res_x0_noaf["G_y"] != 0:
            return False, f"D1 failed (2.2) x->0 limits at y={y}"

    # Unbounded family D^(k)(u, y) = 1 + y + sum_{j=2}^{k+1} u * y^j for k = 1..10
    family_deltas = []
    for k in range(1, 11):
        A_k = {0, 1}
        B_k = set(range(2, k + 2))
        r0 = build_canonical_crn(A_k, B_k, False, drop_af_growth=drop_af_growth)
        r1 = build_canonical_crn(A_k, B_k, True, drop_af_growth=drop_af_growth)
        i0 = analyze_crn(r0)
        i1 = analyze_crn(r1)
        dd = i1["delta"] - i0["delta"]
        exp_dd = 1 if mutate_formula else (1 + k)
        if dd != exp_dd:
            return False, f"Family k={k} mismatch: got dd={dd}, exp {exp_dd}"
        # Verify A1-A4 and (2.2) on exact rational test point
        A_c = {0: Fraction(1), 1: Fraction(1)}
        B_c = {j: Fraction(1) for j in range(2, k + 2)}
        res = eval_F_G_partials_exact(A_c, B_c, Fraction(3, 2), Fraction(2, 3), Fraction(1, 2))
        if not (res["F"] > 0 and res["F_x"] > 0 and res["G_x"] > 0 and res["F_y"] < 0 and res["G_y"] < 0):
            return False, f"Family k={k} failed A1-A4"
        res_y0 = eval_F_G_partials_exact(A_c, B_c, Fraction(3, 2), Fraction(0), Fraction(0))
        if res_y0["F_x"] != Fraction(1):
            return False, f"Family k={k} failed (2.2) lim_y->0 F_x=1"
        family_deltas.append(dd)

    return True, f"minimal_D1_delta={i0_min['delta']}->{i1_min['delta']}(+2) family_k1..10_deltas={family_deltas}"


def pillar_6_iff_characterization():
    """Pillar 6: Certify exact iff criterion: Delta_O1(delta) == 1 iff (B \\ A) cap Z_{>=1} == empty."""
    iff_verified = 0
    for maskA in range(1, 32):
        A_s = {j for j in range(5) if (maskA >> j) & 1}
        for maskB in range(0, 32):
            B_s = {j for j in range(5) if (maskB >> j) & 1}
            if not ((A_s | B_s) - {0}):
                continue
            r0 = build_canonical_crn(A_s, B_s, False)
            r1 = build_canonical_crn(A_s, B_s, True)
            dd = analyze_crn(r1)["delta"] - analyze_crn(r0)["delta"]
            cond = len((B_s - A_s) - {0}) == 0
            if (dd == 1) != cond:
                return False, f"IFF failed at A={sorted(A_s)} B={sorted(B_s)}"
            iff_verified += 1
    return True, f"iff_criterion_verified={iff_verified}/990"


def pillar_7_self_ast_hygiene():
    """Pillar 7: Strict exact-arithmetic AST self-audit on this script."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    violations = []
    banned_names = {"float", "Decimal", "bit_count", "perf_counter", "time", "datetime", "random"}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Assert)):
            violations.append((type(node).__name__, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            violations.append((f"Name:{node.id}", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            violations.append((f"Attr:{node.attr}", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "time", "datetime", "random", "decimal"}:
                    violations.append((f"Import:{alias.name}", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"math", "time", "datetime", "random", "decimal"}:
                violations.append((f"ImportFrom:{node.module}", getattr(node, "lineno", 0)))
    if violations:
        return False, f"STRICT_AST_VIOLATIONS={len(violations)} {violations}"
    return True, "STRICT_AST_VIOLATIONS=0"


def main(argv):
    mutate_mode = 0
    if len(argv) == 3 and argv[1] == "--mutate":
        mutate_mode = int(argv[2])
        if mutate_mode not in (1, 2, 3, 4):
            print(f"INVALID_MUTATE_MODE={mutate_mode}")
            return 2
    elif len(argv) != 1:
        print("USAGE: verify_biocontrol_crn.py [--mutate 1|2|3|4]")
        return 2

    m_formula = (mutate_mode == 1)
    m_O2 = (mutate_mode == 2)
    m_drop_af = (mutate_mode == 3)
    m_rank = (mutate_mode == 4)

    pillars = [
        ("PILLAR_1_TABLE1_AND_O2", lambda: pillar_1_table1_and_O2(m_O2, m_rank, m_drop_af)),
        ("PILLAR_2_DEGREE1_NECESSITY", pillar_2_degree_one_necessity),
        ("PILLAR_3_3CLASS_PROOF", lambda: pillar_3_three_class_decomposition(m_drop_af)),
        ("PILLAR_4_EXHAUSTIVE_990", lambda: pillar_4_exhaustive_990(m_formula, m_rank, m_drop_af)),
        ("PILLAR_5_UNBOUNDED_CE_FAMILY", lambda: pillar_5_unbounded_counterexample_family(m_formula, m_drop_af)),
        ("PILLAR_6_IFF_CRITERION", pillar_6_iff_characterization),
        ("PILLAR_7_SELF_AST_HYGIENE", pillar_7_self_ast_hygiene),
    ]

    all_pass = True
    print(f"VERIFY_BIOCONTROL_CRN MUTATE_MODE={mutate_mode}")
    for name, fn in pillars:
        ok, detail = fn()
        status = "PASS" if ok else "FAIL"
        print(f"{name}: {status} | {detail}")
        if not ok:
            all_pass = False

    if all_pass:
        print("OVERALL_STATUS: PASS (7/7 PILLARS)")
        return 0
    print("OVERALL_STATUS: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
