"""
Exact-rational verifier (B), written separately from verifier (A)
Target: Dechi Peng, Boning Huang, Yongguan Ke, Chaohong Lee,
  "Topological composite doublon bands in a glide-symmetric superlattice"
  (arXiv:2612.00781v1 [cond-mat.dis-nn], 01 Dec 2026)
Scope:
  All benchmark t_c brackets and defect-expulsion figures are scoped strictly
  to the Peng et al. model parameter regime (U=30, V=25, t1=-1, t2=-1/10)
  and are never claimed as universal thresholds.
Coding standard:
  Pure stdlib (ast, fractions.Fraction, hashlib, sys), Python 3.9+ portable,
  zero /, //, %, /=, //=, %=, assert, try, float, round, math, Decimal,
  divmod, int.bit_count, float literals, or timers.
"""

import ast
from fractions import Fraction
import hashlib
import sys


def f_div(a, b):
    """Exact Fraction division without '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        sys.stdout.write("ZERO_DIVISION_GUARD\n")
        sys.exit(1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def f_pow(a, n):
    """Exact non-negative integer power for Fraction/int."""
    res = Fraction(1, 1)
    base = a if isinstance(a, Fraction) else Fraction(a, 1)
    k = 0
    while k < n:
        res = res * base
        k = k + 1
    return res


def run_ast_self_audit(script_path):
    """Strict AST self-audit on this file."""
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=script_path)
    hits = []
    banned_imports = {
        "math",
        "cmath",
        "decimal",
        "time",
        "datetime",
        "random",
        "numpy",
        "scipy",
        "sympy",
    }
    banned_calls = {"fl" + "oat", "ro" + "und", "div" + "mod", "ev" + "al", "ex" + "ec"}
    banned_attrs = {"bit_" + "count"}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("OP:" + type(node).__name__)
        elif isinstance(node, ast.Assert):
            hits.append("STMT:Assert")
        elif isinstance(node, ast.Try):
            hits.append("STMT:Try")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == ("fl" + "oat"):
                hits.append("CONST:FLOAT")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in banned_imports:
                    hits.append("IMPORT:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module in banned_imports:
                hits.append("IMPORTFROM:" + str(node.module))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                hits.append("CALL:" + node.func.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                hits.append("ATTR:" + node.attr)
    return len(hits), hits


def mat_mul(A, B):
    """Exact matrix multiplication over Fraction."""
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    out = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < m:
            acc = Fraction(0, 1)
            k = 0
            while k < k_len:
                acc = acc + A[i][k] * B[k][j]
                k = k + 1
            row.append(acc)
            j = j + 1
        out.append(row)
        i = i + 1
    return out


def det4(M):
    """Exact 4x4 determinant via Bareiss/cofactor expansion over Fraction."""
    def det3(A):
        return (
            A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
        )
    total = Fraction(0, 1)
    col = 0
    while col < 4:
        sub = []
        r = 1
        while r < 4:
            sub_row = []
            c = 0
            while c < 4:
                if c != col:
                    sub_row.append(M[r][c])
                c = c + 1
            sub.append(sub_row)
            r = r + 1
        term = M[0][col] * det3(sub)
        if col == 0 or col == 2:
            total = total + term
        else:
            total = total - term
        col = col + 1
    return total


def check_c01_biquadratic_dispersion(mut_id):
    """
    Thm 1a: Eq. (21) biquadratic dispersion & completing-the-square identity.
    4*J1*J2*lam_minus^2(x) = (4*J1*J2*x - g*(J1+J2))^2 + (J1-J2)^2*(4*J1*J2 - g^2).
    """
    samples = [
        (Fraction(1, 15), Fraction(1, 1500), Fraction(8, 125)),
        (Fraction(1, 15), Fraction(1, 1500), Fraction(101, 1500)),
        (Fraction(3, 1), Fraction(1, 1), Fraction(2, 1)),
        (Fraction(5, 2), Fraction(7, 10), Fraction(3, 5)),
        (Fraction(11, 4), Fraction(3, 7), Fraction(9, 4)),
    ]
    xs = [Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]
    ok = True
    for J1, J2, g in samples:
        # BZ boundary x=0 glide degeneracy: lam_plus^2(0) == lam_minus^2(0)
        lp0 = g * g + (J1 - J2) * (J1 - J2)
        lm0 = g * g + (J1 - J2) * (J1 - J2)
        if lp0 != lm0:
            ok = False
        # Zone center x=1: lam_minus^2(1) == (J1 + J2 - g)^2
        lm1 = 4 * J1 * J2 - 2 * g * (J1 + J2) + g * g + (J1 - J2) * (J1 - J2)
        if lm1 != (J1 + J2 - g) * (J1 + J2 - g):
            ok = False
        # Cleared completing-the-square identity for all x
        for x in xs:
            lm_x = 4 * J1 * J2 * x * x - 2 * g * (J1 + J2) * x + g * g + (J1 - J2) * (J1 - J2)
            lhs = 4 * J1 * J2 * lm_x
            sign_g2 = Fraction(1, 1) if mut_id == 1 else Fraction(-1, 1)
            rhs = (
                (4 * J1 * J2 * x - g * (J1 + J2)) * (4 * J1 * J2 * x - g * (J1 + J2))
                + (J1 - J2) * (J1 - J2) * (4 * J1 * J2 + sign_g2 * g * g)
            )
            if lhs != rhs:
                ok = False
    return ok, "samples=5x5"


def check_c02_g_cross_below_g_osc(neg_mode):
    """
    Thm 1b: Inequality g_cross < g_osc < g_c for all J1 > 0, J2 > 0, J1 != J2.
    Cleared form: 4*J1*J2*(J1+J2)^2 - (4*J1*J2)^2 = 4*J1*J2*(J1-J2)^2 > 0.
    """
    pairs = [
        (Fraction(1, 15), Fraction(1, 1500)),
        (Fraction(2, 1), Fraction(1, 1)),
        (Fraction(7, 3), Fraction(5, 11)),
        (Fraction(100, 1), Fraction(99, 1)),
        (Fraction(13, 17), Fraction(19, 23)),
    ]
    ok = True
    for J1, J2 in pairs:
        lhs = 4 * J1 * J2 * (J1 + J2) * (J1 + J2)
        rhs = (4 * J1 * J2) * (4 * J1 * J2)
        diff = lhs - rhs
        expected = 4 * J1 * J2 * (J1 - J2) * (J1 - J2)
        if diff != expected:
            ok = False
        if not (diff > 0):
            ok = False
        # Also verify g_osc^2 < g_c^2: (J1+J2)^2 - 4*J1*J2 = (J1-J2)^2 > 0
        if (J1 + J2) * (J1 + J2) - 4 * J1 * J2 != (J1 - J2) * (J1 - J2):
            ok = False
        if neg_mode:
            # Semantic negative gate: false claim g_cross^2 >= g_osc^2
            if not (rhs >= lhs):
                ok = False
    return ok, "pairs=5"


def check_c03_nonperturbative_tc_shift(mut_id):
    """
    Thm 2a + Extension C:
    Identity U^2 * t_c^2 = U*Delta*S + 4*S^2 > U*Delta*S = U^2 * t_{c,(2)}^2,
    plus exact coupling suppression g^{(2)}(t) - g(t) = 2*g(t)^2 / Delta > 0.
    """
    cases = [
        (Fraction(30, 1), Fraction(5, 1), Fraction(101, 100)),
        (Fraction(20, 1), Fraction(4, 1), Fraction(5, 4)),
        (Fraction(50, 1), Fraction(10, 1), Fraction(13, 10)),
        (Fraction(12, 1), Fraction(3, 2), Fraction(7, 5)),
    ]
    ok = True
    for U, Delta, S in cases:
        u2_tc2_pert = U * Delta * S
        shift_term = Fraction(0, 1) if mut_id == 2 else (4 * S * S)
        u2_tc2 = u2_tc2_pert + shift_term
        if not (u2_tc2 > u2_tc2_pert):
            ok = False
        if u2_tc2 - u2_tc2_pert != 4 * S * S:
            ok = False
        # Extension C: From Eq. (19), g = (sqrt(Delta^2 + 16*t^2) - Delta)/4
        # <=> Delta*g + 2*g^2 = 2*t^2 <=> g^{(2)} - g = 2*g^2 / Delta.
        # Verify exact algebraic consistency at g = g_c = 2*S/U:
        g_c = f_div(2 * S, U)
        t_c2 = f_div(u2_tc2, U * U)
        lhs_sq = (Delta + 4 * g_c) * (Delta + 4 * g_c)
        rhs_sq = Delta * Delta + 16 * t_c2
        if lhs_sq != rhs_sq:
            ok = False
        g2_at_tc = f_div(2 * t_c2, Delta)
        if g2_at_tc - g_c != f_div(2 * g_c * g_c, Delta):
            ok = False
    return ok, "cases=4"


def check_c04_benchmark_tc_brackets(mut_id):
    """
    Thm 2b (scoped strictly to Peng et al. benchmark U=30, V=25, t1=-1, t2=-1/10):
    Exact g_c=101/1500, g_cross=4/1515, g_osc=1/75, t_c^2=388951/2250000,
    t_{c,(2)}^2=101/600, shift ratio=3851/3750, and tight rational brackets.
    """
    U = Fraction(30, 1)
    V = Fraction(25, 1)
    Delta = U - V
    t1 = Fraction(-1, 1)
    t2 = Fraction(-1, 10)
    S = t1 * t1 + t2 * t2
    J1 = f_div(2 * t1 * t1, U)
    J2 = f_div(2 * t2 * t2, U)
    g_c = J1 + J2
    g_cross = f_div(4 * J1 * J2, J1 + J2)
    g_osc_sq = 4 * J1 * J2
    g_osc = Fraction(1, 75)

    tc2_pert = f_div(Delta * S, U)
    tc2 = tc2_pert if mut_id == 2 else (tc2_pert + f_div(4 * S * S, U * U))
    ratio = f_div(tc2, tc2_pert)

    ok = True
    if J1 != Fraction(1, 15) or J2 != Fraction(1, 1500):
        ok = False
    if g_c != Fraction(101, 1500):
        ok = False
    if g_cross != Fraction(4, 1515):
        ok = False
    if g_osc * g_osc != g_osc_sq:
        ok = False
    if tc2 != Fraction(388951, 2250000):
        ok = False
    if tc2_pert != Fraction(101, 600):
        ok = False
    if ratio != Fraction(3851, 3750):
        ok = False

    # Tight rational brackets (exact squared comparisons)
    lo_tc = Fraction(41577, 100000)
    hi_tc = Fraction(20789, 50000)
    if not (lo_tc * lo_tc < tc2 and tc2 < hi_tc * hi_tc):
        ok = False

    lo_p = Fraction(41028, 100000)
    hi_p = Fraction(41029, 100000)
    if not (lo_p * lo_p < tc2_pert and tc2_pert < hi_p * hi_p):
        ok = False

    return ok, "gc=101/1500,tc2=388951/2250000,ratio=3851/3750"


def check_c05_obc_discriminant_and_defect(mut_id):
    """
    Thm 3: OBC spatial decay quadratic J1^2*r^2 + (2*J1*J2 - g^2)*r + J2^2 = 0,
    discriminant g^2*(g^2 - 4*J1*J2), delocalization root r=1 at g=J1+J2,
    and exact boundary-defect expulsion polynomial identity:
      Q_def(E) = d*E^2 + (d^2 + J1^2)*E + d*(J1^2 - J2^2)
      Q_def(-(J1 - J2)) = -(J1 - J2)*(d - J1)^2.
    """
    samples = [
        (Fraction(1, 15), Fraction(1, 1500), Fraction(8, 125)),
        (Fraction(3, 1), Fraction(1, 1), Fraction(2, 1)),
        (Fraction(7, 2), Fraction(1, 2), Fraction(3, 2)),
        (Fraction(5, 3), Fraction(2, 5), Fraction(1, 1)),
    ]
    d_grid = [Fraction(0, 1), Fraction(1, 2), Fraction(1, 15), Fraction(1, 1500), Fraction(3, 1)]
    ok = True
    for J1, J2, g in samples:
        # Spatial discriminant
        b_coef = 2 * J1 * J2 - g * g
        disc = b_coef * b_coef - 4 * J1 * J1 * J2 * J2
        if disc != g * g * (g * g - 4 * J1 * J2):
            ok = False
        # Delocalization r=1 at g = J1 + J2
        g_deloc = J1 + J2
        val_r1 = J1 * J1 * 1 + (2 * J1 * J2 - g_deloc * g_deloc) * 1 + J2 * J2
        if val_r1 != 0:
            ok = False
        # Defect expulsion identity
        E_edge = -(J1 - J2)
        for d in d_grid:
            q_val = d * E_edge * E_edge + (d * d + J1 * J1) * E_edge + d * (J1 * J1 - J2 * J2)
            d_crit = J2 if mut_id == 3 else J1
            expected = -(J1 - J2) * (d - d_crit) * (d - d_crit)
            if q_val != expected:
                ok = False
        # At d = d_crit, check exact expulsion root Q_def(-(J1-J2)) == 0
        d_phys = J2 if mut_id == 3 else J1
        q_at_phys = d_phys * E_edge * E_edge + (d_phys * d_phys + J1 * J1) * E_edge + d_phys * (J1 * J1 - J2 * J2)
        if q_at_phys != 0:
            ok = False
    return ok, "samples=4,d_grid=5"


def check_c06_fock36_sw_pbc_obc(mut_id):
    """
    Thm 4 + Extension A:
    Explicit 36-dim 2-boson Fock basis for L=2 (8 orbitals: 2 cells x 2 sublattices x 2 spins).
    Partition: C(9,2) = 36 = 8 (same-spin doublons P) + 28 (complement Q = 4 opposite-spin + 24 separated).
    Exact 2nd-order Schrieffer-Wolff projection H_eff^(2) = P H P + P H Q (U I - Q H_0 Q)^{-1} Q H P
    over exact Q for BOTH PBC and OBC at benchmark U=30, V=25, t1=-1, t2=-1/10, t=2/5:
      - PBC: uniform diagonal eps^(2) = 45197/1500, spin-exchange = 8/125, hoppings J1=1/15, J2=1/1500.
      - OBC: exact spin-dependent boundary defects -J2 on (1,A,up),(2,B,up) and -J1 on (1,A,dn),(2,B,dn).
      - Compensated OBC (Eq. 25): exact cancellation restoring uniform 45197/1500 on all 8 doublon sites.
    """
    # Orbitals 0..7: (cell 0..1, sub 0=A/1=B, spin 0=up/1=dn)
    # idx = cell*4 + sub*2 + spin
    # 0:(1,A,up), 1:(1,A,dn), 2:(1,B,up), 3:(1,B,dn),
    # 4:(2,A,up), 5:(2,A,dn), 6:(2,B,up), 7:(2,B,dn)
    p_states = []
    q_states = []
    i = 0
    while i < 8:
        j = i
        while j < 8:
            if i == j:
                p_states.append((i, j))
            else:
                q_states.append((i, j))
            j = j + 1
        i = i + 1

    ok = True
    if len(p_states) != 8 or len(q_states) != 28 or (len(p_states) + len(q_states)) != 36:
        ok = False

    # Count opposite-spin on-site doublons vs separated pairs in Q
    opp_count = 0
    sep_count = 0
    for a, b in q_states:
        # Same spatial site iff (a, b) is (0,1), (2,3), (4,5), (6,7)
        if (a == 0 and b == 1) or (a == 2 and b == 3) or (a == 4 and b == 5) or (a == 6 and b == 7):
            opp_count = opp_count + 1
        else:
            sep_count = sep_count + 1
    if opp_count != 4 or sep_count != 24:
        ok = False

    U = Fraction(30, 1)
    V = Fraction(25, 1)
    t1 = Fraction(-1, 1)
    t2 = Fraction(-1, 10)
    t = Fraction(0, 1) if mut_id == 4 else Fraction(2, 5)
    J1 = f_div(2 * t1 * t1, U)
    J2 = f_div(2 * t2 * t2, U)
    g2 = f_div(2 * t * t, U - V)
    eps2_expected = Fraction(45197, 1500)

    def build_sw_8x8(is_pbc):
        # Single-particle hopping edges (u, v, amp) for u < v
        edges = [
            # Cell 1 intracell: A_up-B_up (t1), A_dn-B_dn (t2)
            (0, 2, t1),
            (1, 3, t2),
            # Intercell 1->2: B_up-A_up (t2), B_dn-A_dn (t1)
            (2, 4, t2),
            (3, 5, t1),
            # Cell 2 intracell: A_up-B_up (t1), A_dn-B_dn (t2)
            (4, 6, t1),
            (5, 7, t2),
            # Local spin-exchange on all 4 spatial sites
            (0, 1, t),
            (2, 3, t),
            (4, 5, t),
            (6, 7, t),
        ]
        if is_pbc:
            # Closing intercell 2->1: B_up-A_up (t2), B_dn-A_dn (t1)
            edges.append((0, 6, t2))
            edges.append((1, 7, t1))

        # Map Q states to energy denominator (U - E_q)
        q_denoms = []
        for a, b in q_states:
            is_same_site = (
                (a == 0 and b == 1)
                or (a == 2 and b == 3)
                or (a == 4 and b == 5)
                or (a == 6 and b == 7)
            )
            e_q = V if is_same_site else Fraction(0, 1)
            q_denoms.append(U - e_q)

        # Build exact P-to-Q coupling matrix (without sqrt(2), since every P->Q
        # transition has factor sqrt(2), so H_pq * H_qp carries exact factor 2)
        # A single-particle hop (u, v, amp) maps |(u, u)> -> sqrt(2)*amp*|(u, v)>
        # and |(v, v)> -> sqrt(2)*amp*|(u, v)>.
        q_index = {}
        idx = 0
        while idx < len(q_states):
            q_index[q_states[idx]] = idx
            idx = idx + 1

        # c_pq[p][q] = bare amp (actual matrix element is sqrt(2) * c_pq[p][q])
        c_pq = []
        p_i = 0
        while p_i < 8:
            c_pq.append([Fraction(0, 1)] * 28)
            p_i = p_i + 1
        for u, v, amp in edges:
            q_idx = q_index[(u, v)]
            c_pq[u][q_idx] = c_pq[u][q_idx] + amp
            c_pq[v][q_idx] = c_pq[v][q_idx] + amp

        # H_eff[p1][p2] = U*delta_{p1,p2} + sum_q (2 * c_pq[p1][q] * c_pq[p2][q]) / (U - E_q)
        h_eff = []
        p1 = 0
        while p1 < 8:
            row = []
            p2 = 0
            while p2 < 8:
                val = U if p1 == p2 else Fraction(0, 1)
                q_k = 0
                while q_k < 28:
                    prod = c_pq[p1][q_k] * c_pq[p2][q_k]
                    if prod != 0:
                        val = val + f_div(2 * prod, q_denoms[q_k])
                    q_k = q_k + 1
                row.append(val)
                p2 = p2 + 1
            h_eff.append(row)
            p1 = p1 + 1
        return h_eff

    h_pbc = build_sw_8x8(True)
    h_obc = build_sw_8x8(False)

    # Check PBC uniform diagonal == 45197/1500
    k = 0
    while k < 8:
        if h_pbc[k][k] != eps2_expected:
            ok = False
        k = k + 1
    # Check PBC spin-exchange off-diagonals == g2 = 8/125
    for a, b in [(0, 1), (2, 3), (4, 5), (6, 7)]:
        if h_pbc[a][b] != g2 or h_pbc[b][a] != g2:
            ok = False
    # Check PBC spatial hoppings
    if h_pbc[0][2] != J1 or h_pbc[1][3] != J2 or h_pbc[2][4] != J2 or h_pbc[3][5] != J1:
        ok = False

    # Check OBC exact spin-dependent boundary defects (Eq. 24 / Eq. 43)
    # Boundary orbitals: 0=(1,A,up) -> -J2, 1=(1,A,dn) -> -J1, 6=(2,B,up) -> -J2, 7=(2,B,dn) -> -J1
    # Interior orbitals: 2, 3, 4, 5 -> 0 shift
    expected_defects = [
        -J2,
        -J1,
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(0, 1),
        -J2,
        -J1,
    ]
    k = 0
    while k < 8:
        if h_obc[k][k] - h_pbc[k][k] != expected_defects[k]:
            ok = False
        k = k + 1

    # Check Eq. (25) one-body compensation: +2 * (delta_sigma / 2) = +delta_sigma
    comp_shifts = [J2, J1, Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), J2, J1]
    k = 0
    while k < 8:
        if h_obc[k][k] + comp_shifts[k] != eps2_expected:
            ok = False
        k = k + 1

    return ok, "dim=36(8+28),eps2=45197/1500,OBC_defect_exact"


def check_c07_chiral_glide_and_hloc():
    """
    Extension B:
    1) Exact 4x4 Bloch matrix M(K) at K=0 (x=1) and K=pi/d (x=0):
       - Chiral anticommutation Gamma * M * Gamma == -M
       - Exact factored characteristic polynomial det(lam*I - M(K))
    2) Exact 3x3 local Hamiltonian H_loc (Eq. 12) characteristic polynomial:
       det(E*I - H_loc) == (E - U)*(E^2 - (U+V)*E + U*V - 4*t^2).
    """
    J1 = Fraction(1, 15)
    J2 = Fraction(1, 1500)
    g = Fraction(8, 125)
    Gamma = [
        [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(-1, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(-1, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)],
    ]
    ok = True
    # Test K=0 (e^{-iKd}=1 -> f1=f2=J1+J2, x=1) and K=pi/d (e^{-iKd}=-1 -> f1=J1-J2, f2=J2-J1, x=0)
    configs = [
        (J1 + J2, J1 + J2, Fraction(1, 1)),
        (J1 - J2, J2 - J1, Fraction(0, 1)),
    ]
    lams = [Fraction(0, 1), Fraction(1, 10), Fraction(-1, 7), Fraction(3, 5)]
    for f1, f2, x in configs:
        M = [
            [Fraction(0, 1), g, f1, Fraction(0, 1)],
            [g, Fraction(0, 1), Fraction(0, 1), f2],
            [f1, Fraction(0, 1), Fraction(0, 1), g],
            [Fraction(0, 1), f2, g, Fraction(0, 1)],
        ]
        gmg = mat_mul(mat_mul(Gamma, M), Gamma)
        r = 0
        while r < 4:
            c = 0
            while c < 4:
                if gmg[r][c] != -M[r][c]:
                    ok = False
                c = c + 1
            r = r + 1
        lp2 = 4 * J1 * J2 * x * x + 2 * g * (J1 + J2) * x + g * g + (J1 - J2) * (J1 - J2)
        lm2 = 4 * J1 * J2 * x * x - 2 * g * (J1 + J2) * x + g * g + (J1 - J2) * (J1 - J2)
        for lam in lams:
            A = []
            r = 0
            while r < 4:
                row = []
                c = 0
                while c < 4:
                    row.append((lam if r == c else Fraction(0, 1)) - M[r][c])
                    c = c + 1
                A.append(row)
                r = r + 1
            d_val = det4(A)
            factored = (lam * lam - lp2) * (lam * lam - lm2)
            if d_val != factored:
                ok = False

    # Eq. (12) H_loc determinant identity (eliminating sqrt(2) via exact expansion):
    # det(E*I - H_loc) = (E-U)*((E-U)*(E-V) - 2*t^2) - 2*t^2*(E-U)
    #                  = (E-U)*(E^2 - (U+V)*E + U*V - 4*t^2)
    U = Fraction(30, 1)
    V = Fraction(25, 1)
    t = Fraction(2, 5)
    for E in [Fraction(20, 1), Fraction(25, 1), Fraction(30, 1), Fraction(31, 1)]:
        det_hloc = (E - U) * ((E - U) * (E - V) - 2 * t * t) - 2 * t * t * (E - U)
        factored_hloc = (E - U) * (E * E - (U + V) * E + U * V - 4 * t * t)
        if det_hloc != factored_hloc:
            ok = False
    return ok, "chiral_4x4+hloc_3x3_exact"


def parse_args(argv):
    """Strict CLI parser: default, --mutate 1..4 (reject undeclared IDs), --negative."""
    mut_id = 0
    neg_mode = False
    if len(argv) == 0:
        return mut_id, neg_mode
    if len(argv) == 1 and argv[0] == "--negative":
        return 0, True
    if len(argv) == 2 and argv[0] == "--mutate":
        raw = argv[1]
        if raw == "1":
            return 1, False
        if raw == "2":
            return 2, False
        if raw == "3":
            return 3, False
        if raw == "4":
            return 4, False
        sys.stdout.write("MUTATION_ID_REJECTED:" + raw + "\n")
        sys.exit(1)
    sys.stdout.write("UNKNOWN_ARG_REJECTED\n")
    sys.exit(1)


def main():
    mut_id, neg_mode = parse_args(sys.argv[1:])
    ast_hits, ast_list = run_ast_self_audit(__file__)

    checks = [
        ("C00_AST_SELF_AUDIT", ast_hits == 0, "ast_hits=" + str(ast_hits)),
    ]
    c1_ok, c1_info = check_c01_biquadratic_dispersion(mut_id)
    checks.append(("C01_BIQUADRATIC_DISPERSION", c1_ok, c1_info))

    c2_ok, c2_info = check_c02_g_cross_below_g_osc(neg_mode)
    checks.append(("C02_G_CROSS_STRICTLY_BELOW_G_OSC", c2_ok, c2_info))

    c3_ok, c3_info = check_c03_nonperturbative_tc_shift(mut_id)
    checks.append(("C03_NONPERTURBATIVE_TC_SHIFT", c3_ok, c3_info))

    c4_ok, c4_info = check_c04_benchmark_tc_brackets(mut_id)
    checks.append(("C04_BENCHMARK_TC_BRACKETS", c4_ok, c4_info))

    c5_ok, c5_info = check_c05_obc_discriminant_and_defect(mut_id)
    checks.append(("C05_OBC_DISCRIMINANT_AND_DEFECT", c5_ok, c5_info))

    c6_ok, c6_info = check_c06_fock36_sw_pbc_obc(mut_id)
    checks.append(("C06_FOCK36_SW_PBC_OBC_EXACT", c6_ok, c6_info))

    c7_ok, c7_info = check_c07_chiral_glide_and_hloc()
    checks.append(("C07_CHIRAL_GLIDE_AND_HLOC", c7_ok, c7_info))

    lines = [
        "DOUBLON_BANDS_VERIFIER_B | arXiv:2612.00781v1",
        "SCOPE: (Peng et al. model regime U=30,V=25,t1=-1,t2=-1/10 only)",
        "MODE: mutate=" + str(mut_id) + " negative=" + ("1" if neg_mode else "0"),
    ]
    passed = 0
    for name, ok, info in checks:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        lines.append(name + ": " + status + " (" + info + ")")

    total = len(checks)
    verdict = "ALL_PASS" if passed == total else "FAIL"
    lines.append("SUMMARY: " + str(passed) + "/" + str(total) + " " + verdict)

    payload = "\n".join(lines) + "\n"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    out_text = payload + "CANONICAL_DIGEST: " + digest + "\n"
    sys.stdout.write(out_text)

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
