#!/usr/bin/env python3
"""
Standalone exact pure-Python verifier for:
  Universal Qudit Fourier Coset-Union Spectra, Extremal Uncertainty Bounds,
  and Butson-Hadamard Separation (Henry Chan Jung, December 2026).

Requirements:
  - Python 3.9+ standard library only
  - Exact integer arithmetic in Z[omega_p] = Z[x]/(Phi_p(x))
  - Zero float literals/operations, zero assert statements (safe under python3 -I -B -O)
"""

import itertools
import random
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAIL: " + msg + "\n")
    sys.exit(1)


# --- Exact arithmetic in Z[omega_p] for prime p ---

def z_zero(p):
    return (0,) * (p - 1)


def z_omega(exp, p):
    k = exp % p
    if k < p - 1:
        return tuple(1 if i == k else 0 for i in range(p - 1))
    return (-1,) * (p - 1)


def z_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def z_mul(a, b, p):
    res = [0] * (p - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y == 0:
                continue
            k = (i + j) % p
            if k < p - 1:
                res[k] += x * y
            else:
                for m in range(p - 1):
                    res[m] -= x * y
    return tuple(res)


def z_conj(a, p):
    res = [0] * (p - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        k = (-i) % p
        if k < p - 1:
            res[k] += x
        else:
            for m in range(p - 1):
                res[m] -= x
    return tuple(res)


def z_scale(c, a):
    return tuple(c * x for x in a)


def z_real_nonneg(a, p):
    """Exact sign check a >= 0 for real elements a in Z[omega_p] cap R (p in {2, 3, 5})."""
    if a != z_conj(a, p):
        fail("Non-real element passed to z_real_nonneg")
    if p in (2, 3):
        return a[0] >= 0
    if p == 5:
        # In basis (1, w, w^2, w^3) with w^4 = -(1+w+w^2+w^3):
        # conj(a0 + a1 w + a2 w^2 + a3 w^3) = a0 + a1(-1-w-w^2-w^3) + a2 w^3 + a3 w^2
        # Reality => a1 = 0 and a2 = a3? Wait:
        # w + w^4 = -1 - w^2 - w^3; w^2 + w^3 = w^2 + w^3!
        # So any real element has a1 == 0 and a2 == a3, equal to a0 + a2*(w^2 + w^3)
        # where w^2 + w^3 = (-1 - sqrt(5))/2!
        # Wait: let's check directly: a0 + a2*(-1 - sqrt(5))/2 = (2*a0 - a2 - a2*sqrt(5))/2 >= 0
        # <=> (2*a0 - a2) >= a2 * sqrt(5).
        if a[1] != 0 or a[2] != a[3]:
            fail("Unexpected real representation in Z[w_5]: " + str(a))
        lhs = 2 * a[0] - a[2]
        b = a[2]
        # Check lhs >= b * sqrt(5)
        if b == 0:
            return lhs >= 0
        if b > 0:
            return lhs >= 0 and lhs * lhs >= 5 * b * b
        # b < 0: b*sqrt(5) < 0, so lhs >= b*sqrt(5) <=> lhs >= 0 or lhs*lhs <= 5*b*b
        return lhs >= 0 or lhs * lhs <= 5 * b * b
    fail("Unsupported prime for z_real_nonneg: " + str(p))


def gram_power_traces_z(M, p, max_k):
    """Exact real cyclotomic traces tr((M M^*)^k) in Z[omega_p] cap R for k = 1..max_k."""
    r = len(M)
    c = len(M[0])
    if r <= c:
        G = [[z_zero(p) for _ in range(r)] for _ in range(r)]
        for i in range(r):
            for j in range(r):
                s = z_zero(p)
                for t in range(c):
                    s = z_add(s, z_mul(M[i][t], z_conj(M[j][t], p), p))
                G[i][j] = s
        sz = r
    else:
        G = [[z_zero(p) for _ in range(c)] for _ in range(c)]
        for i in range(c):
            for j in range(c):
                s = z_zero(p)
                for t in range(r):
                    s = z_add(s, z_mul(z_conj(M[t][i], p), M[t][j], p))
                G[i][j] = s
        sz = c

    traces = []
    cur = G
    for k in range(1, max_k + 1):
        tr = z_zero(p)
        for i in range(sz):
            tr = z_add(tr, cur[i][i])
        if tr != z_conj(tr, p):
            fail("Non-real Hermitian Gram trace encountered")
        if p in (2, 3):
            for m in range(1, p - 1):
                if tr[m] != 0:
                    fail("Non-rational-integer trace for p in {2,3}")
        traces.append(tr)
        if k < max_k:
            nxt = [[z_zero(p) for _ in range(sz)] for _ in range(sz)]
            for i in range(sz):
                for j in range(sz):
                    s = z_zero(p)
                    for t in range(sz):
                        s = z_add(s, z_mul(cur[i][t], G[t][j], p))
                    nxt[i][j] = s
            cur = nxt
    return traces


# --- Linear algebra over F_p ---

def dot_p(x, y, p):
    s = 0
    for a, b in zip(x, y):
        s += a * b
    return s % p


def add_p(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def scale_p(c, x, p):
    return tuple((c * a) % p for a in x)


def span_p(basis, n, p):
    elems = {(0,) * n}
    for b in basis:
        new_elems = set()
        for e in elems:
            for c in range(p):
                new_elems.add(add_p(e, scale_p(c, b, p), p))
        elems = new_elems
    return sorted(elems)


def rref_p(rows, cols, p):
    """Return (rref_rows, pivot_cols) over F_p."""
    mat = [list(row) for row in rows]
    m = len(mat)
    pivots = []
    r = 0
    for c in range(cols):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = pow(mat[r][c] % p, p - 2, p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] % p != 0:
                fac = mat[i][c] % p
                mat[i] = [(mat[i][j] - fac * mat[r][j]) % p for j in range(cols)]
        pivots.append(c)
        r += 1
    return mat[:r], pivots


def solve_linear_p(A_rows, rhs, p):
    """Solve A x = rhs over F_p where A is square invertible (r x r)."""
    r = len(A_rows)
    if r == 0:
        return []
    aug = [list(A_rows[i]) + [rhs[i] % p] for i in range(r)]
    for c in range(r):
        piv = None
        for i in range(c, r):
            if aug[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            fail("Singular pairing matrix in complement normalization")
        aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c] % p, p - 2, p)
        aug[c] = [(x * inv) % p for x in aug[c]]
        for i in range(r):
            if i != c and aug[i][c] % p != 0:
                fac = aug[i][c] % p
                aug[i] = [(aug[i][j] - fac * aug[c][j]) % p for j in range(r + 1)]
    return [aug[i][r] for i in range(r)]


def decompose_and_verify_trial(n, p, U_basis, V_basis, raw_R, raw_C, wrong_r_shift=0):
    U = span_p(U_basis, n, p)
    V = span_p(V_basis, n, p)
    d = len(U_basis)
    e = len(V_basis)

    # Radicals K = U cap V^perp, L = V cap U^perp
    K = [u for u in U if all(dot_p(u, v, p) == 0 for v in V_basis)]
    L = [v for v in V if all(dot_p(u, v, p) == 0 for u in U_basis)]

    # Basis of K and complement U_0 in U
    K_set = set(K)
    U0_basis = []
    cur_span = set(K)
    for u in U_basis:
        if u not in cur_span:
            U0_basis.append(u)
            new_s = set()
            for x in cur_span:
                for c in range(p):
                    new_s.add(add_p(x, scale_p(c, u, p), p))
            cur_span = new_s

    V0_basis = []
    cur_span_v = set(L)
    for v in V_basis:
        if v not in cur_span_v:
            V0_basis.append(v)
            new_s = set()
            for x in cur_span_v:
                for c in range(p):
                    new_s.add(add_p(x, scale_p(c, v, p), p))
            cur_span_v = new_s

    r = len(U0_basis)
    if r != len(V0_basis):
        fail("Complement dimension mismatch")
    if len(K) != p ** (d - r) or len(L) != p ** (e - r):
        fail("Radical cardinality mismatch")

    # Pairing matrix P_uv[i][j] = U0_basis[i] . V0_basis[j] (r x r, invertible)
    P_uv = [[dot_p(U0_basis[i], V0_basis[j], p) for j in range(r)] for i in range(r)]
    P_vu = [[P_uv[j][i] for j in range(r)] for i in range(r)]

    # Normalize each a in raw_R so a_norm . V0_basis[j] == 0:
    # a_norm = a + sum_i c_i U0_basis[i] => sum_i c_i P_uv[i][j] = - (a . V0_basis[j])
    R_norm = []
    for a in raw_R:
        rhs = [(-dot_p(a, V0_basis[j], p)) % p for j in range(r)]
        coeffs = solve_linear_p(P_vu, rhs, p)
        an = a
        for ci, ui in zip(coeffs, U0_basis):
            an = add_p(an, scale_p(ci, ui, p), p)
        R_norm.append(an)

    # Normalize each b in raw_C so U0_basis[i] . b_norm == 0:
    # b_norm = b + sum_j c_j V0_basis[j] => sum_j P_uv[i][j] c_j = - (U0_basis[i] . b)
    C_norm = []
    for b in raw_C:
        rhs = [(-dot_p(U0_basis[i], b, p)) % p for i in range(r)]
        coeffs = solve_linear_p(P_uv, rhs, p)
        bn = b
        for cj, vj in zip(coeffs, V0_basis):
            bn = add_p(bn, scale_p(cj, vj, p), p)
        C_norm.append(bn)

    # Extract bases of K and L for character indexing
    K_basis = []
    ks = {(0,) * n}
    for kvec in K:
        if kvec not in ks:
            K_basis.append(kvec)
            ns = set()
            for x in ks:
                for c in range(p):
                    ns.add(add_p(x, scale_p(c, kvec, p), p))
            ks = ns

    L_basis = []
    ls = {(0,) * n}
    for lvec in L:
        if lvec not in ls:
            L_basis.append(lvec)
            ns = set()
            for x in ls:
                for c in range(p):
                    ns.add(add_p(x, scale_p(c, lvec, p), p))
            ls = ns

    # Group R_norm by alpha(l) = a . l on L_basis; C_norm by beta(k) = k . b on K_basis
    R_groups = {}
    for a in R_norm:
        alpha = tuple(dot_p(a, lv, p) for lv in L_basis)
        R_groups.setdefault(alpha, []).append(a)

    C_groups = {}
    for b in C_norm:
        beta = tuple(dot_p(kv, b, p) for kv in K_basis)
        C_groups.setdefault(beta, []).append(b)

    # Full sets A and B
    A = [add_p(a, u, p) for a in raw_R for u in U]
    B = [add_p(b, v, p) for b in raw_C for v in V]
    S = [[z_omega(dot_p(x, y, p), p) for y in B] for x in A]

    max_k = min(len(A), len(B), 4)
    full_traces = gram_power_traces_z(S, p, max_k)

    # Sum reduced block traces with exact scale p^{r + k(d + e - r)} in Z[omega_p]
    r_eff = r + wrong_r_shift
    block_sum = [z_zero(p) for _ in range(max_k)]
    num_blocks = 0
    for alpha, rlist in R_groups.items():
        for beta, clist in C_groups.items():
            num_blocks += 1
            M_ab = [[z_omega(dot_p(a, b, p), p) for b in clist] for a in rlist]
            bt = gram_power_traces_z(M_ab, p, max_k)
            for k in range(1, max_k + 1):
                fac = p ** (r_eff + k * (d + e - r_eff))
                block_sum[k - 1] = z_add(block_sum[k - 1], z_scale(fac, bt[k - 1]))

            # Theorem 2 exact real cyclotomic check on block (alpha, beta):
            ra, cb = len(rlist), len(clist)
            ra_cb_z = z_scale(ra * cb, z_omega(0, p))
            if bt[0] != ra_cb_z:
                fail("Block Frobenius trace mismatch")
            if max_k >= 2:
                diff_floor = z_add(z_scale(min(ra, cb), bt[1]), z_scale(-((ra * cb) ** 2), z_omega(0, p)))
                if not z_real_nonneg(diff_floor, p):
                    fail("Block Cauchy-Schwarz floor violated")
                diff_ceil = z_add(z_scale((ra * cb) ** 2, z_omega(0, p)), z_scale(-1, bt[1]))
                if not z_real_nonneg(diff_ceil, p):
                    fail("Block rank-1 ceiling violated")

    if wrong_r_shift == 0:
        if full_traces != block_sum:
            fail("Theorem 1 Gram trace mismatch for p=" + str(p) + " n=" + str(n))
        ceil_sq = len(raw_R) * len(raw_C) * (p ** (d + e - r))
        rk_ub = min(len(A), len(B))
        for k in range(1, max_k + 1):
            ub_z = z_scale(rk_ub * (ceil_sq ** k), z_omega(0, p))
            diff_g = z_add(ub_z, z_scale(-1, full_traces[k - 1]))
            if not z_real_nonneg(diff_g, p):
                fail("Theorem 2 radical-rank ceiling violated")
        return True, (num_blocks > 1)
    else:
        return (full_traces != block_sum), False


def random_subspace(rng, n, p, dim):
    all_vecs = list(itertools.product(range(p), repeat=n))
    basis = []
    sp = {(0,) * n}
    for _ in range(dim):
        cands = [v for v in all_vecs if v not in sp]
        v = rng.choice(cands)
        basis.append(v)
        ns = set()
        for x in sp:
            for c in range(p):
                ns.add(add_p(x, scale_p(c, v, p), p))
        sp = ns
    return basis, sorted(sp)


def sample_coset_reps(rng, n, p, sub_elems, max_cosets):
    all_vecs = list(itertools.product(range(p), repeat=n))
    sub_set = set(sub_elems)
    seen = set()
    reps = []
    for v in all_vecs:
        if v not in seen:
            reps.append(v)
            for u in sub_elems:
                seen.add(add_p(v, u, p))
    cnt = rng.randint(1, min(max_cosets, len(reps)))
    return rng.sample(reps, cnt)


def main():
    rng = random.Random(20261209)

    # 1. Multi-prime Theorem 1 & Theorem 2 exact verification
    prime_plans = [
        (2, [(1, 4), (2, 6), (3, 8), (4, 8), (5, 4)], 3),   # 30 binary trials
        (3, [(1, 6), (2, 10), (3, 8)], 3),                  # 24 ternary (qutrit) trials
        (5, [(1, 6), (2, 10)], 2),                          # 16 quinary (ququint) trials
    ]
    total_trials = 0
    multi_block_trials = 0
    saved_nontrivial = None

    for p, n_list, max_c in prime_plans:
        for n, num_t in n_list:
            for _ in range(num_t):
                # Keep |A|, |B| moderate so exact Z[w_p] matrix powers stay fast
                max_dim = min(n, 2 if p >= 3 else 3)
                d = rng.randint(0, max_dim)
                e = rng.randint(0, max_dim)
                Ub, U_el = random_subspace(rng, n, p, d)
                Vb, V_el = random_subspace(rng, n, p, e)
                R = sample_coset_reps(rng, n, p, U_el, max_c)
                C = sample_coset_reps(rng, n, p, V_el, max_c)
                ok, is_mb = decompose_and_verify_trial(n, p, Ub, Vb, R, C, wrong_r_shift=0)
                if not ok:
                    fail("Trial failed")
                total_trials += 1
                if is_mb:
                    multi_block_trials += 1
                if saved_nontrivial is None and p == 3 and n == 2 and d >= 1 and e >= 1:
                    saved_nontrivial = (n, p, Ub, Vb, R, C)

    # 2. Theorem 3(1): Exhaustive classification of ALL 16 normalized (hence all 512) 3x3 {+1, -1} matrices
    spectra_3x3 = {}
    for bits in itertools.product((1, -1), repeat=4):
        M = [
            [1, 1, 1],
            [1, bits[0], bits[1]],
            [1, bits[2], bits[3]],
        ]
        G = [[sum(M[i][k] * M[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
        G2 = [[sum(G[i][k] * G[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        G3 = [[sum(G2[i][k] * G[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        tr = (sum(G[i][i] for i in range(3)), sum(G2[i][i] for i in range(3)), sum(G3[i][i] for i in range(3)))
        spectra_3x3[tr] = spectra_3x3.get(tr, 0) + 1

    expected_3x3 = {(9, 33, 129): 6, (9, 49, 297): 9, (9, 81, 729): 1}
    if spectra_3x3 != expected_3x3:
        fail("3x3 sign trichotomy mismatch: " + str(spectra_3x3))

    # 3. Theorem 3(2): Qudit BH(3, 3) and BH(5, 5) exact floor attainment
    bh3 = [[z_omega(i * j, 3) for j in range(3)] for i in range(3)]
    tr_bh3 = gram_power_traces_z(bh3, 3, 3)
    if tr_bh3 != [z_scale(v, z_omega(0, 3)) for v in (9, 27, 81)]:
        fail("BH(3, 3) Gram traces mismatch: " + str(tr_bh3))

    bh5 = [[z_omega(i * j, 5) for j in range(5)] for i in range(5)]
    tr_bh5 = gram_power_traces_z(bh5, 5, 3)
    if tr_bh5 != [z_scale(v, z_omega(0, 5)) for v in (25, 125, 625)]:
        fail("BH(5, 5) Gram traces mismatch: " + str(tr_bh5))

    # Also verify full 3-qutrit coset realization of BH(3, 3): n=3, p=3, U=V=<(0,0,1)>
    ok_qutrit, _ = decompose_and_verify_trial(
        3, 3, [(0, 0, 1)], [(0, 0, 1)],
        [(0, 0, 0), (1, 0, 0), (2, 0, 0)],
        [(0, 0, 0), (1, 0, 0), (2, 0, 0)],
        wrong_r_shift=0,
    )
    if not ok_qutrit:
        fail("Full 3-qutrit BH(3, 3) coset realization failed")

    # 4. Negative controls (3/3)
    neg_pass = 0
    # negative_control 1: perturb one entry of BH(3, 3) -> tr(G^2) must strictly exceed 27
    bh3_bad = [list(row) for row in bh3]
    bh3_bad[2][2] = z_omega(0, 3)  # was w_3^{4 mod 3} = w_3^1
    tr_bh3_bad = gram_power_traces_z(bh3_bad, 3, 2)
    if tr_bh3_bad[1][0] <= 27:
        fail("NEGATIVE_CONTROL 1 failed: perturbed BH(3, 3) did not increase tr(G^2)")
    neg_pass += 1

    # negative_control 2: verify no 3x3 {+1, -1} matrix achieves BH(2, 3) flat trace tr(G^2) = 27
    if any(tr[1] == 27 for tr in spectra_3x3):
        fail("NEGATIVE_CONTROL 2 failed: impossible BH(2, 3) found")
    neg_pass += 1

    # negative_control 3: shifting pairing rank r -> r + 1 breaks Theorem 1 Gram-trace identity
    if saved_nontrivial is None:
        fail("No nontrivial qutrit trial saved for NEGATIVE_CONTROL 3")
    sn, sp, sUb, sVb, sR, sC = saved_nontrivial
    disagreed, _ = decompose_and_verify_trial(sn, sp, sUb, sVb, sR, sC, wrong_r_shift=1)
    if not disagreed:
        fail("NEGATIVE_CONTROL 3 failed: wrong pairing rank r+1 still matched traces")
    neg_pass += 1

    print(
        "PHYSICA_QUDIT_FOURIER_PASS "
        "trials_p235=" + str(total_trials) + "/" + str(total_trials) + " "
        "multi_block=" + str(multi_block_trials) + " "
        "qubit_3x3_classes=3(6/9/1) "
        "bh_qudit=2/2(BH3_BH5) "
        "negative_control=" + str(neg_pass) + "/3"
    )


if __name__ == "__main__":
    main()
