#!/usr/bin/env python3
r"""Exact rational verifier for abelian-invariant zonoid cut-cone collapse.

Zero-float, pure-Fraction verification of:
  1. Universal l1-conjugation identity ||Phi(g) - Phi(h)||_1 = F_{h-g}(u, v)
     and exact constructive cut-cone decomposition for finite abelian groups
     Z_4, Z_5, Z_6, Z_7, Z_2^2, Z_2^3, and Z_2 x Z_3.
  2. Commutator subadditivity F_{a+b}(u, v) <= F_a(u, v) + F_b(u, v),
     exact self-pairing defect 2 F_1(u, u) - F_2(u, u) >= 2 sum |u_k u_{k+2} - u_{k+1}^2|
     for n in {4, 5, 6, 7, 8}, even-n cross-term 2 F_1(1, 1_alt) - F_2(1, 1_alt) = 4 n^2,
     atomic zonotope quantitative defect bound, and the pullback automorphism identity
     P_{0,1}(Pi_a(Z)) = P_{0,a}(Z), P_{0,2}(Pi_a(Z)) = P_{0,2a}(Z) for generators a in (Z/nZ)^x.
  3. Exact G-equivariant cut-lift convergence P(Z_L) / (8L) -> C for C_5(2)
     (closed-form P_01 = 8L + 12, P_02 = 16L + 16, ratio = 2 - 2/(2L + 3)),
     explicit error bound K(C) = W^2/8 + 2W + 12, and full-dimensional
     epsilon-perturbed Z_2^2 cut lift.
  4. Sharp separation witnesses:
     - C_5(5/2) in int(Lor_5^{+, C_5}) \ CUT_5^{C_5} (exact LDL^T inertia (1, 4, 0));
     - M_7 = Circ_7(0, 5, 2, 3, 3, 2, 5) and M_7' = Circ_7(0, 10, 5, 6, 6, 5, 10)
       in (MET_7^{Z_7} cap int(Lor_7^{+, Z_7})) \ HYP_7^{Z_7} (with M_7' in full int(MET_7),
       exact 5-gonal excess +2, and exact positive-definite LDL^T pivots of (-M)|_{1^perp});
     - Explicit 26-generator full-dimensional two-orbit (S_3 x S_4)-invariant 7D zonotope Z
       whose exact projection matrix P(Z) lies in int(MET_7) \ HYP_7 (hence NOT in CUT_7),
       and explicit 3-generator two-orbit Z_2-invariant 3D zonotope violating the triangle
       inequality, showing that unscaled cut-cone collapse fails without transitivity already
       for two-orbit actions.

Usage:
  python3 -I -S -B verify_abelian_zonoid_cut.py
  python3 -I -S -B -O verify_abelian_zonoid_cut.py
  python3 -I -S -B verify_abelian_zonoid_cut.py --negative  (exit 1)
"""

import sys
from fractions import Fraction
from itertools import combinations, product


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def group_elements(moduli):
    return list(product(*(range(m) for m in moduli)))


def g_add(a, b, moduli):
    return tuple((x + y) % m for x, y, m in zip(a, b, moduli))


def g_neg(a, moduli):
    return tuple((-x) % m for x, m in zip(a, moduli))


def g_sub(a, b, moduli):
    return tuple((x - y) % m for x, y, m in zip(a, b, moduli))


def exact_l1_cut_decomposition(vectors, n):
    """Given n vectors in Q^D, return exact cut weights {mask: Fraction}
    and verify sum_{S} w_S delta(S)_{i,j} == ||v_i - v_j||_1 for all i, j.
    """
    dim = len(vectors[0])
    weights = {}
    for coord in range(dim):
        vals = sorted((vectors[i][coord], i) for i in range(n))
        mask = 0
        for r in range(n - 1):
            mask |= (1 << vals[r][1])
            diff = vals[r + 1][0] - vals[r][0]
            if diff < 0:
                fail("Sorting error in l1 cut decomposition")
            if diff > 0:
                canon = min(mask, ((1 << n) - 1) ^ mask)
                weights[canon] = weights.get(canon, Fraction(0)) + diff
    for i in range(n):
        for j in range(n):
            l1 = sum(abs(vectors[i][c] - vectors[j][c]) for c in range(dim))
            cut_sum = Fraction(0)
            for mask, w in weights.items():
                bi = (mask >> i) & 1
                bj = (mask >> j) & 1
                if bi != bj:
                    cut_sum += w
            if cut_sum != l1:
                fail("Cut reconstruction mismatch at (%d, %d)" % (i, j))
    return weights


def verify_conjugation_identity(name, moduli, u_list, v_list):
    elems = group_elements(moduli)
    n = len(elems)
    u = {g: Fraction(u_list[i]) for i, g in enumerate(elems)}
    v = {g: Fraction(v_list[i]) for i, g in enumerate(elems)}

    phi = []
    for g in elems:
        vec = []
        for x in elems:
            xg = g_add(x, g, moduli)
            uxg = u[xg]
            for y in elems:
                nyg = g_neg(g_add(y, g, moduli), moduli)
                vec.append(uxg * v[nyg])
        phi.append(vec)

    F_vals = {}
    for d in elems:
        s = Fraction(0)
        for k in elems:
            kd = g_add(k, d, moduli)
            for l in elems:
                ld = g_add(l, d, moduli)
                s += abs(u[k] * v[ld] - u[kd] * v[l])
        F_vals[d] = s

    for i, g in enumerate(elems):
        for j, h in enumerate(elems):
            l1 = sum(abs(phi[i][c] - phi[j][c]) for c in range(n * n))
            d = g_sub(h, g, moduli)
            if l1 != F_vals[d]:
                fail("Conjugation mismatch for %s at g=%s, h=%s" % (name, g, h))

    weights = exact_l1_cut_decomposition(phi, n)
    if any(w < 0 for w in weights.values()):
        fail("Negative cut weight in %s" % name)

    for a in elems:
        for b in elems:
            ab = g_add(a, b, moduli)
            if F_vals[ab] > F_vals[a] + F_vals[b]:
                fail("Subadditivity failed for %s at a=%s, b=%s" % (name, a, b))

    return n, len(weights), sum(weights.values(), Fraction(0))


def zonotope_P_matrix(generators):
    """Exact 2-projection area matrix P_{i,j}(Z) = 4 sum_{a<b} |w_a[i] w_b[j] - w_a[j] w_b[i]|."""
    m = len(generators)
    n = len(generators[0])
    P = [[Fraction(0)] * n for _ in range(n)]
    for a in range(m):
        wa = generators[a]
        for b in range(a + 1, m):
            wb = generators[b]
            for i in range(n):
                for j in range(i + 1, n):
                    det = abs(wa[i] * wb[j] - wa[j] * wb[i])
                    if det != 0:
                        P[i][j] += 4 * det
                        P[j][i] += 4 * det
    return P


def verify_self_pairing_defect():
    results = []
    for n in [4, 5, 6, 7, 8]:
        u = [Fraction(k * k + 1, k + 2) for k in range(n)]
        F1 = sum(abs(u[k] * u[(l + 1) % n] - u[(k + 1) % n] * u[l])
                 for k in range(n) for l in range(n))
        F2 = sum(abs(u[k] * u[(l + 2) % n] - u[(k + 2) % n] * u[l])
                 for k in range(n) for l in range(n))
        lhs = 2 * F1 - F2
        rhs = 2 * sum(abs(u[k] * u[(k + 2) % n] - u[(k + 1) % n] ** 2) for k in range(n))
        if lhs < rhs or rhs <= 0:
            fail("Self-pairing defect bound failed for n=%d" % n)
        # Also verify atomic zonotope quantitative defect corollary for single orbit of u
        orbit_gens = [[u[(k + g) % n] / Fraction(n) for k in range(n)] for g in range(n)]
        P_orb = zonotope_P_matrix(orbit_gens)
        if 2 * P_orb[0][1] - P_orb[0][2] < Fraction(4, n * n) * (rhs / Fraction(2)):
            fail("Atomic zonotope quantitative defect bound failed for n=%d" % n)
        cross = None
        if n % 2 == 0:
            ones = [Fraction(1)] * n
            alt = [Fraction(1 if k % 2 == 0 else -1) for k in range(n)]
            F1_c = sum(abs(ones[k] * alt[(l + 1) % n] - ones[(k + 1) % n] * alt[l])
                       for k in range(n) for l in range(n))
            F2_c = sum(abs(ones[k] * alt[(l + 2) % n] - ones[(k + 2) % n] * alt[l])
                       for k in range(n) for l in range(n))
            cross = 2 * F1_c - F2_c
            if F1_c != Fraction(2 * n * n) or F2_c != Fraction(0) or cross != Fraction(4 * n * n):
                fail("Even-n cross-term identity failed for n=%d" % n)
        results.append((n, lhs, rhs, cross))

    # Verify pullback coordinate permutation (Pi_a w)_k = w_{a*k mod n} for Z_5 and Z_7
    for n, gens_a in [(5, [1, 2, 3, 4]), (7, [1, 2, 3, 4, 5, 6])]:
        u0 = [Fraction(k * k + 3, k + 1) for k in range(n)]
        z_gens = [[u0[(k + g) % n] for k in range(n)] for g in range(n)]
        P_base = zonotope_P_matrix(z_gens)
        for a in gens_a:
            pi_gens = [[w[(a * k) % n] for k in range(n)] for w in z_gens]
            P_pi = zonotope_P_matrix(pi_gens)
            if P_pi[0][1] != P_base[0][a % n] or P_pi[0][2] != P_base[0][(2 * a) % n]:
                fail("Pullback Pi_a identity failed for n=%d, a=%d" % (n, a))
            if P_pi[0][2] >= 2 * P_pi[0][1]:
                fail("Strict facet bound failed under Pi_a for n=%d, a=%d" % (n, a))

    return results


def verify_cut_lift_convergence():
    ratios = []
    for L in [1, 10, 100]:
        Lf = Fraction(L)
        gens = [[Lf] * 5]
        for g in range(5):
            vec = [Fraction(1 if ((k - g) % 5) in (0, 1) else 0) for k in range(5)]
            gens.append(vec)
        P = zonotope_P_matrix(gens)
        p01 = P[0][1]
        p02 = P[0][2]
        for i in range(5):
            if P[i][(i + 1) % 5] != p01 or P[i][(i + 2) % 5] != p02:
                fail("Cut-lift C_5 invariance failed at L=%d" % L)
        expected_p01 = Fraction(8 * L + 12)
        expected_p02 = Fraction(16 * L + 16)
        if p01 != expected_p01 or p02 != expected_p02:
            fail("Cut-lift closed form mismatch at L=%d: got (%s, %s)" % (L, p01, p02))
        ratio = p02 / p01
        if ratio != Fraction(2) - Fraction(2, 2 * L + 3):
            fail("Cut-lift ratio formula mismatch at L=%d" % L)
        ratios.append((L, p01, p02, ratio))

    # Full-dimensional epsilon-perturbed Z_2^2 cut lift + explicit K(C) bound check
    L_val = Fraction(10000)
    eps = Fraction(1, L_val * L_val)
    # Target C = delta({0,1}) (which is Z_2^2-invariant with W = sum alpha_S = 1)
    # Using the construction in Theorem 1.1(b): alpha_S / (4|G|) = 1/16 over g in Z_2^2
    gens_k4_thm = [[L_val] * 4]
    for s_set in [{0, 1}, {0, 1}, {2, 3}, {2, 3}]:
        gens_k4_thm.append([Fraction(1, 16) if i in s_set else Fraction(0) for i in range(4)])
    for i in range(4):
        e = [Fraction(0)] * 4
        e[i] = eps
        gens_k4_thm.append(e)
    P_k4_thm = zonotope_P_matrix(gens_k4_thm)
    W = Fraction(1)
    K_C = W * W / Fraction(8) + 2 * W + Fraction(12)
    target = [[Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
              [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
              [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
              [Fraction(1), Fraction(1), Fraction(0), Fraction(0)]]
    for i in range(4):
        for j in range(4):
            if i != j:
                err = P_k4_thm[i][j] / L_val - target[i][j]
                if err < 0 or err > K_C / L_val:
                    fail("Explicit K(C) bound failed at (%d,%d): err=%s" % (i, j, err))

    # Original scaled Z_2^2 lift (eps = 1/10000)
    eps_orig = Fraction(1, 10000)
    gens_k4 = [[L_val] * 4]
    for s_set in [{0, 1}, {0, 1}, {2, 3}, {2, 3}]:
        gens_k4.append([Fraction(1 if i in s_set else 0) for i in range(4)])
    for i in range(4):
        e = [Fraction(0)] * 4
        e[i] = eps_orig
        gens_k4.append(e)
    P_k4 = zonotope_P_matrix(gens_k4)
    norm_01 = P_k4[0][1] / (16 * L_val)
    norm_02 = P_k4[0][2] / (16 * L_val)
    norm_03 = P_k4[0][3] / (16 * L_val)
    if norm_01 >= Fraction(1, 1000) or abs(norm_02 - 1) >= Fraction(1, 1000) or abs(norm_03 - 1) >= Fraction(1, 1000):
        fail("Z_2^2 full-dimensional cut-lift convergence failed")

    return ratios, (norm_01, norm_02, norm_03), K_C


def exact_ldlt_pivots_on_perp(M):
    """Exact rational LDL^T pivots of (-M) restricted to 1^perp via e_1 - e_0, ..., e_{n-1} - e_0.
    All pivots > 0 with M*1 = r*1 (r > 0) certifies exact inertia (1, n-1, 0), i.e. M in int(Lor_n^+).
    """
    n = len(M)
    G = [[M[i + 1][0] + M[0][j + 1] - M[i + 1][j + 1] - M[0][0]
          for j in range(n - 1)] for i in range(n - 1)]
    A = [row[:] for row in G]
    pivots = []
    for k in range(n - 1):
        piv = A[k][k]
        pivots.append(piv)
        if piv == 0:
            fail("Zero pivot encountered in exact LDL^T")
        for i in range(k + 1, n - 1):
            factor = A[i][k] / piv
            for j in range(k + 1, n - 1):
                A[i][j] -= factor * A[k][j]
    return pivots


def verify_separation_witnesses(negative_mode=False):
    # 1. C_5(5/2) in int(Lor_5^{+, C_5}) \ CUT_5^{C_5}
    r = Fraction(5, 2)
    d5 = [Fraction(0), Fraction(1), r, r, Fraction(1)]
    M5 = [[d5[(i - j) % 5] for j in range(5)] for i in range(5)]
    row_sum_5 = sum(M5[0])
    piv5 = exact_ldlt_pivots_on_perp(M5)
    if row_sum_5 <= 0 or any(p <= 0 for p in piv5):
        fail("C_5(5/2) failed strict Lorentzian certification")
    tri_excess_5 = M5[0][2] - M5[0][1] - M5[1][2]
    if tri_excess_5 != Fraction(1, 2):
        fail("C_5(5/2) triangle excess mismatch")

    # 2. M_7 = Circ_7(0, 5, 2, 3, 3, 2, 5) and M_7' = Circ_7(0, 10, 5, 6, 6, 5, 10)
    z7_results = []
    for label, d_triple, strict_tri in [
        ("M_7(5,2,3)", (5, 2, 3), False),
        ("M_7'(10,5,6)", (10, 5, 6), True),
    ]:
        d1, d2, d3 = (Fraction(x) for x in d_triple)
        d7 = [Fraction(0), d1, d2, d3, d3, d2, d1]
        M7 = [[d7[(i - j) % 7] for j in range(7)] for i in range(7)]
        for i in range(7):
            for j in range(7):
                for k in range(7):
                    if i != j and j != k and i != k:
                        slack = M7[i][j] + M7[j][k] - M7[i][k]
                        if slack < 0 or (strict_tri and slack <= 0):
                            fail("%s failed triangle inequality at (%d,%d,%d)" % (label, i, j, k))
        row_sum_7 = sum(M7[0])
        piv7 = exact_ldlt_pivots_on_perp(M7)
        if row_sum_7 <= 0 or any(p <= 0 for p in piv7):
            fail("%s failed strict Lorentzian certification" % label)
        b = [1, 1, 1, 0, -1, -1, 0]
        if sum(b) != 1:
            fail("Hypermetric vector sum != 1")
        hyp = sum(Fraction(b[i] * b[j]) * M7[i][j] for i in range(7) for j in range(7))
        if hyp != Fraction(2):
            fail("%s hypermetric excess mismatch: got %s" % (label, hyp))
        z7_results.append((label, row_sum_7, piv7, hyp))

    # 3. Negative control: reject M_7(5,2,3) as a member of CUT_7^{Z_7} (exit code 1)
    if negative_mode:
        hyp_val = z7_results[0][3]
        if hyp_val > 0:
            sys.stderr.write(
                "NEGATIVE CONTROL TRIGGERED: M_7(5,2,3) violates 5-gonal hypermetric "
                "inequality with b^T M_7 b = %s > 0 (not in CUT_7^{Z_7}).\n" % hyp_val
            )
            sys.exit(1)
        fail("Negative control failed to trigger")

    # 4. Non-transitive two-orbit Z_2-invariant full-dim 3D zonotope violating triangle inequality
    gens3 = [
        [Fraction(10), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(10)],
        [Fraction(1), Fraction(1), Fraction(1)],
    ]
    P3 = zonotope_P_matrix(gens3)
    tri_viol_3 = P3[0][2] - P3[0][1] - P3[1][2]
    if tri_viol_3 != Fraction(320):
        fail("3D non-transitive zonotope triangle violation mismatch: got %s" % tri_viol_3)

    # 5. Explicit 26-generator full-dimensional two-orbit (S_3 x S_4)-invariant 7D zonotope Z
    D = [Fraction(3)] * 3 + [Fraction(4)] * 4
    L7 = Fraction(20)
    gens7 = [[L7 * D[k] for k in range(7)]]
    for i in range(3):
        for j1, j2 in combinations(range(3, 7), 2):
            gens7.append([D[k] if k in (i, j1, j2) else Fraction(0) for k in range(7)])
    for k in range(7):
        e = [Fraction(0)] * 7
        e[k] = Fraction(1, 10)
        gens7.append(e)
    P7 = zonotope_P_matrix(gens7)
    pAA, pBB, pAB = P7[0][1], P7[3][4], P7[0][3]
    for i in range(7):
        for j in range(i + 1, 7):
            expected = pAA if (i < 3 and j < 3) else (pBB if (i >= 3 and j >= 3) else pAB)
            if P7[i][j] != expected:
                fail("7D zonotope S_3 x S_4 invariance failed at (%d,%d)" % (i, j))
    for i in range(7):
        for j in range(7):
            for k in range(7):
                if i != j and j != k and i != k:
                    if P7[i][j] + P7[j][k] <= P7[i][k]:
                        fail("7D zonotope failed strict triangle inequality")
    b7 = [-1, -1, -1, 1, 1, 1, 1]
    hyp7 = sum(Fraction(b7[i] * b7[j]) * P7[i][j] for i in range(7) for j in range(7))
    if hyp7 != Fraction(991434, 25):
        fail("7D S_3 x S_4 zonotope 7-gonal hypermetric excess mismatch: got %s" % hyp7)

    return (row_sum_5, piv5, tri_excess_5), z7_results, (P3[0][1], P3[0][2], tri_viol_3), (pAA, pBB, pAB, hyp7)




def verify_general_abelian_defect():
    """Check 2 F_a(u,u) - F_{2a}(u,u) >= 2 sum_{k in G} |u_k u_{k+2a} - u_{k+a}^2|
    on G = Z_2 x Z_6 with a = (1, 1) (order 6) for three exact rational vectors."""
    mod = (2, 6)
    elems = group_elements(mod)
    idx = {g: i for i, g in enumerate(elems)}
    def gadd(x, y):
        return tuple((x[i] + y[i]) % mod[i] for i in range(len(mod)))
    a = (1, 1)
    two_a = gadd(a, a)
    test_vectors = [
        [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 3), Fraction(5, 6),
         Fraction(-1, 3), Fraction(4, 5), Fraction(7, 2), Fraction(-2, 5),
         Fraction(1, 4), Fraction(-5, 3), Fraction(3, 2), Fraction(1, 6)],
        [Fraction(2), Fraction(-1), Fraction(3), Fraction(0),
         Fraction(-2), Fraction(5), Fraction(1), Fraction(-4),
         Fraction(2), Fraction(3), Fraction(-1), Fraction(4)],
        [Fraction(1, 3), Fraction(2, 3), Fraction(-1, 2), Fraction(5, 4),
         Fraction(3, 5), Fraction(-7, 6), Fraction(1, 7), Fraction(4, 3),
         Fraction(-2, 9), Fraction(5, 2), Fraction(-1, 5), Fraction(3, 4)],
    ]
    results = []
    for u in test_vectors:
        F_a = Fraction(0)
        F_2a = Fraction(0)
        for k in elems:
            for l in elems:
                uk = u[idx[k]]
                ul = u[idx[l]]
                uka = u[idx[gadd(k, a)]]
                ula = u[idx[gadd(l, a)]]
                uk2a = u[idx[gadd(k, two_a)]]
                ul2a = u[idx[gadd(l, two_a)]]
                F_a += abs(uk * ula - uka * ul)
                F_2a += abs(uk * ul2a - uk2a * ul)
        lhs = 2 * F_a - F_2a
        rhs = 2 * sum(
            abs(u[idx[k]] * u[idx[gadd(k, two_a)]]
                - u[idx[gadd(k, a)]] ** 2)
            for k in elems
        )
        if lhs < rhs:
            fail("General abelian defect inequality failed on Z_2 x Z_6: %s < %s" % (lhs, rhs))
        if rhs <= 0:
            fail("General abelian defect RHS not strictly positive: %s" % rhs)
        results.append((lhs, rhs))
    return results



def verify_general_abelian_nonattainment():
    """Verify Proposition 4.2 witnesses on non-cyclic abelian groups:
    1. G = Z_2 x Z_4 (n=8), a = (0,1) (order m=4, even):
       - Mixed-sign coset pattern u with coset values (2, 3) and signs (+1, -1):
         u_{k+2a} = u_k so F_{2a}(u,u) = 0, while F_a(u,u) = 384 and D = 2 F_a - F_{2a} = 768 > 0.
       - Single-sign coset pattern (coset indicators for G/<a>) has D = 0 and subspace dim 8/4 = 2.
    2. G = Z_2 x Z_3 (n=6), a = (0,1) (order m=3, odd):
       - Coset-indicator zonotope (2 generators, dim 6/3 = 2) achieves P_{0,a} = P_{0,2a} = 0
         with non-zero inter-coset area P_{(0,0),(1,0)} = 4 > 0, showing dim(Z) <= n/m is sharp.
    """
    # Part 1: Z_2 x Z_4, a = (0,1), order m = 4
    mod4 = (2, 4)
    elems4 = group_elements(mod4)
    idx4 = {g: i for i, g in enumerate(elems4)}
    a4 = (0, 1)
    two_a4 = g_add(a4, a4, mod4)
    # Mixed-sign vector: coset c=0 has u(0,j) = 2*(+1)^j, coset c=1 has u(1,j) = 3*(-1)^j
    u_mix = [Fraction(2) if g[0] == 0 else (Fraction(3) if g[1] % 2 == 0 else Fraction(-3)) for g in elems4]
    Fa_mix = Fraction(0)
    F2a_mix = Fraction(0)
    for k in elems4:
        for l in elems4:
            uk, ul = u_mix[idx4[k]], u_mix[idx4[l]]
            uka, ula = u_mix[idx4[g_add(k, a4, mod4)]], u_mix[idx4[g_add(l, a4, mod4)]]
            uk2a, ul2a = u_mix[idx4[g_add(k, two_a4, mod4)]], u_mix[idx4[g_add(l, two_a4, mod4)]]
            Fa_mix += abs(uk * ula - uka * ul)
            F2a_mix += abs(uk * ul2a - uk2a * ul)
    D_mix = 2 * Fa_mix - F2a_mix
    if Fa_mix != Fraction(384) or F2a_mix != Fraction(0) or D_mix != Fraction(768):
        fail("Z_2xZ_4 mixed-sign defect mismatch: Fa=%s F2a=%s D=%s" % (Fa_mix, F2a_mix, D_mix))

    # Single-sign coset indicators on Z_2 x Z_4: 2 linearly independent generators (dim 8/4 = 2)
    gens4_coset = [
        [Fraction(1 if g[0] == 0 else 0) for g in elems4],
        [Fraction(1 if g[0] == 1 else 0) for g in elems4],
    ]
    P4_coset = zonotope_P_matrix(gens4_coset)
    if P4_coset[idx4[(0, 0)]][idx4[a4]] != Fraction(0) or P4_coset[idx4[(0, 0)]][idx4[two_a4]] != Fraction(0):
        fail("Z_2xZ_4 coset-indicator zonotope should attain P_{0,a} = P_{0,2a} = 0")
    if P4_coset[idx4[(0, 0)]][idx4[(1, 0)]] != Fraction(4):
        fail("Z_2xZ_4 coset-indicator inter-coset area mismatch")

    # Part 2: Z_2 x Z_3, a = (0,1), order m = 3
    mod3 = (2, 3)
    elems3 = group_elements(mod3)
    idx3 = {g: i for i, g in enumerate(elems3)}
    a3 = (0, 1)
    two_a3 = g_add(a3, a3, mod3)
    gens3_coset = [
        [Fraction(1 if g[0] == 0 else 0) for g in elems3],
        [Fraction(1 if g[0] == 1 else 0) for g in elems3],
    ]
    P3_coset = zonotope_P_matrix(gens3_coset)
    if P3_coset[idx3[(0, 0)]][idx3[a3]] != Fraction(0) or P3_coset[idx3[(0, 0)]][idx3[two_a3]] != Fraction(0):
        fail("Z_2xZ_3 coset-indicator zonotope should attain P_{0,a} = P_{0,2a} = 0")
    if P3_coset[idx3[(0, 0)]][idx3[(1, 0)]] != Fraction(4):
        fail("Z_2xZ_3 coset-indicator inter-coset area mismatch")

    return (Fa_mix, F2a_mix, D_mix), P4_coset[idx4[(0, 0)]][idx4[(1, 0)]], P3_coset[idx3[(0, 0)]][idx3[(1, 0)]]


def main():
    args = sys.argv[1:]
    if args == []:
        negative_mode = False
    elif args == ["--negative"]:
        negative_mode = True
    else:
        sys.stderr.write("Usage: python3 -I -S -B verify_abelian_zonoid_cut.py [--negative]\n")
        sys.exit(2)

    groups = [
        ("Z_4", (4,), [1, -2, 3, 5], [2, 1, -1, 4]),
        ("Z_5", (5,), [1, 3, -2, 5, 2], [4, -1, 2, 1, -3]),
        ("Z_6", (6,), [1, -1, 2, 4, -3, 1], [2, 3, -1, 1, 2, -2]),
        ("Z_7", (7,), [1, 2, -1, 3, 0, -2, 4], [-1, 3, 2, -2, 1, 4, 0]),
        ("Z_2^2", (2, 2), [1, -3, 2, 5], [2, 1, -4, 3]),
        ("Z_2^3", (2, 2, 2), [1, -2, 3, 0, -1, 4, 2, -3], [2, 1, -1, 3, 4, -2, 0, 1]),
        ("Z_2xZ_3", (2, 3), [1, -2, 3, 4, -1, 2], [3, 1, -2, 0, 2, -3]),
    ]

    print("=== CHECK 1: Universal l1-Conjugation Identity & Cut-Cone Membership ===")
    for name, mod, u_l, v_l in groups:
        n, n_cuts, total_w = verify_conjugation_identity(name, mod, u_l, v_l)
        print("  %s (n=%d): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; "
              "cut_support=%d, total_weight=%s" % (name, n, n_cuts, total_w))

    print("=== CHECK 2: Self-Pairing Defect, Pullback Pi_a & Even-n Cross-Term ===")
    defects = verify_self_pairing_defect()
    for n, lhs, rhs, cross in defects:
        if cross is None:
            print("  n=%d (odd):  2F_1-F_2 = %s >= %s > 0" % (n, lhs, rhs))
        else:
            print("  n=%d (even): 2F_1-F_2 = %s >= %s > 0; cross(1,1_alt) = %s == 4n^2" % (n, lhs, rhs, cross))
    print("  Pullback Pi_a identity verified for all generators a in (Z/5Z)^x and (Z/7Z)^x.")
    gen_defects = verify_general_abelian_defect()
    for t_idx, (lhs, rhs) in enumerate(gen_defects, 1):
        print("  Z_2xZ_6 a=(1,1) trial %d: 2F_a-F_{2a} = %s >= %s > 0" % (t_idx, lhs, rhs))
    (fa_m, f2a_m, d_m), p4_inter, p3_inter = verify_general_abelian_nonattainment()
    print("  Z_2xZ_4 a=(0,1) mixed-sign: F_a=%s, F_{2a}=%s, 2F_a-F_{2a}=%s > 0" % (fa_m, f2a_m, d_m))
    print("  Coset-indicator sharpness: Z_2xZ_4 (dim 2) inter-coset P=%s, Z_2xZ_3 (dim 2) inter-coset P=%s (both P_{0,a}=P_{0,2a}=0)" % (p4_inter, p3_inter))

    print("=== CHECK 3: Exact G-Equivariant Cut-Lift Convergence & K(C) Bound ===")
    ratios, k4_norms, K_C = verify_cut_lift_convergence()
    for L, p01, p02, rat in ratios:
        print("  C_5(2) lift L=%3d: P_01=%s, P_02=%s, ratio=%s" % (L, p01, p02, rat))
    print("  Z_2^2 full-dim lift (L=10000, eps=1/10000): norm=(%s, %s, %s)" % k4_norms)
    print("  Z_2^2 explicit error bound K(delta({0,1})) = %s verified at L=10000." % K_C)

    print("=== CHECK 4: Sharp Separation Witnesses ===")
    c5_res, z7_res, z3_res, z7_nt_res = verify_separation_witnesses(negative_mode=negative_mode)
    print("  C_5(5/2): row_sum=%s, tri_excess=%s, LDL^T_pivots=%s" % (
        c5_res[0], c5_res[2], [str(x) for x in c5_res[1]]))
    for label, rsum, pivs, hyp in z7_res:
        print("  %s: row_sum=%s, 5-gonal_excess=%s, LDL^T_pivots=%s" % (
            label, rsum, hyp, [str(x) for x in pivs]))
    print("  3D Z_2-inv two-orbit zonotope: P_01=%s, P_02=%s, tri_excess=%s > 0" % z3_res)
    print("  7D (S_3xS_4)-inv 26-gen zonotope: A-A=%s, B-B=%s, A-B=%s, 7-gonal_excess=%s > 0 (in int(MET_7) \\ HYP_7)" % z7_nt_res)
    print("ALL CHECKS PASSED (ZERO FLOATS, EXACT RATIONAL ARITHMETIC).")


if __name__ == "__main__":
    main()
