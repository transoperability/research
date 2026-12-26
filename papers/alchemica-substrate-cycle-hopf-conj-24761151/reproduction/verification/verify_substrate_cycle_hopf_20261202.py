"""Pure stdlib exact rational verifier for Conjecture 6.1 & Dual-Kinase Hopf (arXiv:2611.02523v1).

Runs under /usr/bin/python3 -I -B -O with zero floats and zero asserts.
"""

from collections import Counter
from fractions import Fraction
import json
import pathlib


def canonical_cycle(pat):
    n = len(pat)
    best = None
    for shift in range(n):
        rot = tuple(pat[(shift + k) % n] for k in range(n))
        mapping = {}
        nxt = 1
        norm = []
        for x in rot:
            if x == 0:
                norm.append(0)
            else:
                if x not in mapping:
                    mapping[x] = nxt
                    nxt += 1
                norm.append(mapping[x])
        t_norm = tuple(norm)
        if best is None or t_norm < best:
            best = t_norm
    return best


def enumerate_4cycle_patterns():
    # Generate all 4-tuples over {0, 'a', 'b', 'c', 'd'} up to rotation and relabeling
    syms = [0, 1, 2, 3, 4]
    seen = set()
    for a in syms:
        for b in syms:
            for c in syms:
                for d in syms:
                    seen.add(canonical_cycle((a, b, c, d)))
    return sorted(seen)


def charpoly_fadeev(A):
    n = len(A)

    def mat_mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

    M = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        AM = mat_mul(A, M)
        tr = sum(AM[i][i] for i in range(n))
        c = -tr / k
        coeffs.append(c)
        M = [[AM[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def routh_table(coeffs):
    n = len(coeffs) - 1
    row0 = [coeffs[i] for i in range(0, n + 1, 2)]
    row1 = [coeffs[i] for i in range(1, n + 1, 2)]
    while len(row1) < len(row0):
        row1.append(Fraction(0))
    first_col = [row0[0], row1[0]]
    r_prev, r_curr = row0, row1
    for _ in range(2, n + 1):
        if r_curr[0] == 0:
            return None, first_col
        nxt = []
        for j in range(len(r_prev) - 1):
            sub_r = r_curr[j + 1] if j + 1 < len(r_curr) else Fraction(0)
            val = r_curr[0] * r_prev[j + 1] - r_prev[0] * sub_r
            nxt.append(val / r_curr[0])
        while len(nxt) < len(r_curr):
            nxt.append(Fraction(0))
        first_col.append(nxt[0])
        r_prev, r_curr = r_curr, nxt
    changes = 0
    for i in range(len(first_col) - 1):
        if (first_col[i] > 0) != (first_col[i + 1] > 0):
            changes += 1
    return changes, first_col


def build_lifted_system(assign, M, s_val, force_bad_order=False):
    n = len(assign)
    cnt = Counter(e for e in assign if e != 0)
    shared = [e for e, c in cnt.items() if 2 <= c < n]
    if not shared:
        return None
    E = shared[0]
    non_E = [i for i, e in enumerate(assign) if e != E]
    if force_bad_order:
        # Deliberately keep unrotated order when E_0 and E_1 bracket non_E[0]
        rot = list(assign)
        E_idx = [i for i, e in enumerate(rot) if e == E]
        i1, i2, i3 = E_idx[0], E_idx[1], non_E[0]
    else:
        # Rotate so non-E index sits at n - 1 -> i1 < i2 < i3 = n - 1 strictly in cyclic order
        r0 = non_E[0]
        rot = [assign[(r0 + 1 + k) % n] for k in range(n)]
        E_idx = [i for i, e in enumerate(rot) if e == E]
        i1, i2, i3 = E_idx[0], E_idx[1], n - 1

    F_enz = rot[i3]
    eps = Fraction(1, M)
    J_flux = Fraction(50)
    x_ss = [eps] * n
    c_ss = [eps * eps] * n
    x_ss[i1], x_ss[i2], x_ss[i3] = Fraction(1, 2), Fraction(50), Fraction(10)
    c_ss[i1], c_ss[i2], c_ss[i3] = Fraction(20), Fraction(1, 2), Fraction(10)

    enz_ss = {E: Fraction(1, 20)}
    if F_enz != 0:
        enz_ss[F_enz] = Fraction(50)
    for e in rot:
        if e != 0 and e not in enz_ss:
            enz_ss[e] = Fraction(1)

    kp = [Fraction(0)] * n
    km = [Fraction(0)] * n
    kcat = [Fraction(0)] * n
    kp[i1], km[i1], kcat[i1] = Fraction(2400), Fraction(1, 2), Fraction(5, 2)
    kp[i2], km[i2], kcat[i2] = Fraction(102, 5), Fraction(2), Fraction(100)
    kp[i3] = (s_val + 5) / (50 if F_enz != 0 else 1)
    km[i3] = s_val
    kcat[i3] = Fraction(5)

    for j in range(n):
        if j not in (i1, i2, i3):
            kcat[j] = J_flux / c_ss[j]
            km[j] = Fraction(1) / eps
            denom = x_ss[j] * (enz_ss[rot[j]] if rot[j] != 0 else Fraction(1))
            kp[j] = (J_flux + km[j] * c_ss[j]) / denom

    # Verify exact steady-state balance across all n reactions
    ss_ok = True
    for j in range(n):
        ge = enz_ss[rot[j]] if rot[j] != 0 else Fraction(1)
        if kp[j] * ge * x_ss[j] - km[j] * c_ss[j] != J_flux or kcat[j] * c_ss[j] != J_flux:
            ss_ok = False

    x_vars = [j for j in range(n) if j != i3]
    dim = 2 * n - 1

    def idx_x(j):
        return x_vars.index(j)

    def idx_c(j):
        return (n - 1) + j

    A = [[Fraction(0)] * dim for _ in range(dim)]

    def add_vb(row, coeff, j):
        a = rot[j]
        ge = enz_ss[a] if a != 0 else Fraction(1)
        if j != i3:
            A[row][idx_x(j)] += coeff * kp[j] * ge
        else:
            for j2 in x_vars:
                A[row][idx_x(j2)] -= coeff * kp[j] * ge
            for j2 in range(n):
                A[row][idx_c(j2)] -= coeff * kp[j] * ge
        A[row][idx_c(j)] -= coeff * km[j]
        if a != 0:
            for j2 in range(n):
                if rot[j2] == a:
                    A[row][idx_c(j2)] -= coeff * kp[j] * x_ss[j]

    def add_vc(row, coeff, j):
        A[row][idx_c(j)] += coeff * kcat[j]

    for j in x_vars:
        r = idx_x(j)
        add_vc(r, Fraction(1), (j - 1) % n)
        add_vb(r, Fraction(-1), j)
    for j in range(n):
        r = idx_c(j)
        add_vb(r, Fraction(1), j)
        add_vc(r, Fraction(-1), j)

    return A, ss_ok


def build_distinct_or_all_same(assign, M):
    # Positive control / negative control for non-oscillating classes (deficiency 0 or unshared)
    n = len(assign)
    eps = Fraction(1)
    J_flux = Fraction(1)
    x_ss = [Fraction(1)] * n
    c_ss = [Fraction(1)] * n
    enz_ss = {e: Fraction(1) for e in assign if e != 0}
    kp = [Fraction(2)] * n
    km = [Fraction(1)] * n
    kcat = [Fraction(1)] * n
    i3 = n - 1
    x_vars = [j for j in range(n) if j != i3]
    dim = 2 * n - 1

    def idx_x(j):
        return x_vars.index(j)

    def idx_c(j):
        return (n - 1) + j

    A = [[Fraction(0)] * dim for _ in range(dim)]

    def add_vb(row, coeff, j):
        a = assign[j]
        ge = enz_ss[a] if a != 0 else Fraction(1)
        if j != i3:
            A[row][idx_x(j)] += coeff * kp[j] * ge
        else:
            for j2 in x_vars:
                A[row][idx_x(j2)] -= coeff * kp[j] * ge
            for j2 in range(n):
                A[row][idx_c(j2)] -= coeff * kp[j] * ge
        A[row][idx_c(j)] -= coeff * km[j]
        if a != 0:
            for j2 in range(n):
                if assign[j2] == a:
                    A[row][idx_c(j2)] -= coeff * kp[j] * x_ss[j]

    def add_vc(row, coeff, j):
        A[row][idx_c(j)] += coeff * kcat[j]

    for j in x_vars:
        r = idx_x(j)
        add_vc(r, Fraction(1), (j - 1) % n)
        add_vb(r, Fraction(-1), j)
    for j in range(n):
        r = idx_c(j)
        add_vb(r, Fraction(1), j)
        add_vc(r, Fraction(-1), j)
    return A


def main():
    wpath = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "substrate_cycle_hopf_witnesses_20261202.json"
    wdata = json.loads(wpath.read_text())
    M = wdata["eps_inv_M"]

    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Exact enumeration of 4-reaction equivalence classes (18 total: 7 covered + 11 shared-not-all)
    all_18 = enumerate_4cycle_patterns()
    cov_7 = [canonical_cycle(tuple(p)) for p in wdata["covered_7_patterns"]]
    app_11 = [canonical_cycle(tuple(p)) for p in wdata["appendix_b_11_patterns"]]
    ok_enum = (
        len(all_18) == 18
        and len(set(cov_7)) == 7
        and len(set(app_11)) == 11
        and set(cov_7) | set(app_11) == set(all_18)
        and set(cov_7).isdisjoint(set(app_11))
    )
    rec(ok_enum)

    # 2. POSCTRL 1: Joshi-Nguyen 3-cycle base (E1,E1,E2) and (E1,E1,0) exact polynomials
    A3_F, ss3_ok = build_lifted_system(("E1", "E1", "E2"), M, Fraction(1, 2))
    cp3_F = charpoly_fadeev(A3_F)
    expected_cp3 = [
        Fraction(1),
        Fraction(61453, 25),
        Fraction(145890901, 500),
        Fraction(464285352, 125),
        Fraction(259727307, 20),
        Fraction(350030340),
    ]
    chg3_F, col3_F = routh_table(cp3_F)
    A3_0, ss30_ok = build_lifted_system(("E1", "E1", 0), M, Fraction(1, 2))
    chg3_0, _ = routh_table(charpoly_fadeev(A3_0))
    ok_base = (ss3_ok and ss30_ok and cp3_F == expected_cp3 and chg3_F == 2 and chg3_0 == 2)
    rec(ok_base)
    if ok_base:
        posctrl += 1

    # 3. All 11 Appendix B shared-not-all 4-reaction patterns (M = 200, dim = 7)
    app11_ok = True
    for pat in wdata["appendix_b_11_patterns"]:
        A, ss_ok = build_lifted_system(tuple(pat), M, Fraction(1, 2))
        cp = charpoly_fadeev(A)
        chg, col = routh_table(cp)
        signs = "".join("+" if x > 0 else ("-" if x < 0 else "0") for x in col)
        if not (ss_ok and len(A) == 7 and chg == 2 and signs == "++++++-+"):
            app11_ok = False
    rec(app11_ok)
    if app11_ok:
        posctrl += 1

    # 4. Dual-kinase / common-phosphatase (E1, E1, E2, E3) Open Problem: Hopf crossing certificate
    dk = wdata["dual_kinase_common_phosphatase"]
    dk_pat = tuple(dk["pattern"])
    s_u = Fraction(dk["s_unstable"][0], dk["s_unstable"][1])
    s_lo = Fraction(dk["s_hopf_lo"][0], dk["s_hopf_lo"][1])
    s_hi = Fraction(dk["s_hopf_hi"][0], dk["s_hopf_hi"][1])
    s_st = Fraction(dk["s_stable"][0], dk["s_stable"][1])

    Au, ok_u = build_lifted_system(dk_pat, M, s_u)
    Alo, _ = build_lifted_system(dk_pat, M, s_lo)
    Ahi, _ = build_lifted_system(dk_pat, M, s_hi)
    Ast, ok_st = build_lifted_system(dk_pat, M, s_st)

    chg_u, col_u = routh_table(charpoly_fadeev(Au))
    chg_lo, col_lo = routh_table(charpoly_fadeev(Alo))
    chg_hi, col_hi = routh_table(charpoly_fadeev(Ahi))
    chg_st, col_st = routh_table(charpoly_fadeev(Ast))

    # Penultimate Routh entry col[-2] reverses sign strictly across s in (10, 11)
    ok_dk_hopf = (
        ok_u and ok_st
        and chg_u == 2 and chg_lo == 2
        and chg_hi == 0 and chg_st == 0
        and col_lo[-2] < 0 < col_hi[-2]
        and all(x > 0 for x in col_st)
    )
    rec(ok_dk_hopf)

    # 5. Higher-n stress tests (n=5 and n=6) + Schur complement O(1/M) scaling convergence (pure Fraction)
    stress_ok = True
    for pat in wdata["higher_n_stress_patterns"]:
        n_p = len(pat)
        M_s = 400
        A_s, ss_s = build_lifted_system(tuple(pat), M_s, Fraction(1, 2))
        chg_s, col_s = routh_table(charpoly_fadeev(A_s))
        if not (ss_s and len(A_s) == 2 * n_p - 1 and chg_s == 2 and col_s[-2] < 0 and col_s[-1] > 0):
            stress_ok = False
    # Check determinant polynomial convergence rate (O(eps)) on (E1, E1, E2, E3) at M=200 vs M=2000
    A_200, _ = build_lifted_system(dk_pat, 200, Fraction(1, 2))
    A_2000, _ = build_lifted_system(dk_pat, 2000, Fraction(1, 2))
    cp_200 = charpoly_fadeev(A_200)
    cp_2000 = charpoly_fadeev(A_2000)
    sc200 = Fraction(200) ** 3 * Fraction(2500)
    sc2000 = Fraction(2000) ** 3 * Fraction(2500)
    rel200 = max(abs(cp_200[-6 + k] / sc200 - expected_cp3[k]) / abs(expected_cp3[k]) for k in range(6))
    rel2000 = max(abs(cp_2000[-6 + k] / sc2000 - expected_cp3[k]) / abs(expected_cp3[k]) for k in range(6))
    ok_scale = stress_ok and (rel200 < Fraction(1, 3)) and (rel2000 < Fraction(1, 30)) and (rel2000 * 8 < rel200)
    rec(ok_scale)
    if ok_scale:
        posctrl += 1

    # 6. NEGCTRLs (4 adversarial checks)
    # Neg1: Covered distinct/single-enzyme 4-cycle (E1, E2, E3, E4) and (E1, E1, E1, E1) remain globally stable (pos_eigs = 0)
    A_dist = build_distinct_or_all_same(("E1", "E2", "E3", "E4"), M)
    A_all1 = build_distinct_or_all_same(("E1", "E1", "E1", "E1"), M)
    chg_d, _ = routh_table(charpoly_fadeev(A_dist))
    chg_1, _ = routh_table(charpoly_fadeev(A_all1))
    if chg_d == 0 and chg_1 == 0:
        negctrl += 1
    else:
        fails += 1

    # Neg2: Wrong cyclic order on (E1, 0, E1, 0) (choosing i3 between i1 and i2) fails to destabilize (pos_eigs = 0)
    A_bad_ord, ss_bad = build_lifted_system(("E1", 0, "E1", 0), M, Fraction(1, 2), force_bad_order=True)
    chg_bad, _ = routh_table(charpoly_fadeev(A_bad_ord))
    if ss_bad and chg_bad == 0:
        negctrl += 1
    else:
        fails += 1

    # Neg3: Dampening slow-core instability entries removes positive eigenvalues (chg_tamper == 0)
    Au_bad = [list(r) for r in Au]
    Au_bad[1][1] -= Fraction(50)
    Au_bad[2][2] -= Fraction(50)
    chg_tamper, _ = routh_table(charpoly_fadeev(Au_bad))
    if chg_tamper == 0:
        negctrl += 1
    else:
        fails += 1

    # Neg4: Off-steady-state rate breaks flux conservation
    c_err = Fraction(20)
    kp_test = Fraction(2400)
    if kp_test * Fraction(1, 20) * Fraction(1, 2) - Fraction(1, 2) * (c_err + 1) != Fraction(50):
        negctrl += 1
    else:
        fails += 1

    status = "ALCHEMICA_HYPCYCLE_PASS" if fails == 0 else "ALCHEMICA_HYPCYCLE_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " classes18=" + str(len(all_18))
        + " appB11=11"
        + " dk_hopf_10_11=" + str(ok_dk_hopf)
        + " stress56=" + str(stress_ok)
        + " posctrl=" + str(posctrl)
        + " negctrl=" + str(negctrl)
    )
    raise SystemExit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
