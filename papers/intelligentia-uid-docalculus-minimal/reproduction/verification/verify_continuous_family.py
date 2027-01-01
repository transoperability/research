#!/usr/bin/env python3
"""Exact rational verifier for the continuous fiber of positive Figure 1 models.

Verifies over exact fractions.Fraction (pure Python standard library, no floats,
no assert statements so -I -B and -I -B -O execute identically):
1. Uniform 2x2 interior matrix C = [[1/4, 1/4], [1/4, 1/4]]:
   - Dense rational grid of b = (t, 1-t), a = (s, 1-s), 0 < t, s < 1.
   - Strict positivity, normalization, agreement on P(X,Z), P(Z,W), P(X,T),
     invariant target P(W,T) = 1/4 in every cell, and injectivity of (t,s) -> P_{t,s}.
   - Boundary loss of strict positivity (t or s in {0, 1}), off-slice marginal shift,
     and coupled-leaf breakdown when W _|_ T | (X, Z) fails.
2. General strictly positive interior matrix C in (0, 1)^{m x n} with binary leaves:
   - Exact rational RREF and nullspace bases for ker(C^T) and ker(C).
   - Non-uniform rank-1 2x2 C = p q^T: open rectangle fiber, boundary endpoints,
     and out-of-box real solution b* preserving e^T b* = P(W=1, T=1).
   - Full-rank 2x2 C: singleton fiber (ker(C^T) = ker(C) = {0}).
   - Rank-2 3x3 positive C: 2D open rectangle fiber (1D per leaf).
   - Rank-2 2x3 positive C: asymmetric fiber (unique b, 1D open segment for a).
3. Multi-state leaf remark (|W| = 3): row-stochastic nullspace slice vs unconstrained shift.
"""

from fractions import Fraction


def require(condition, message):
    if not condition:
        raise RuntimeError(f"VERIFICATION_FAILED: {message}")


def mat_T(M):
    m = len(M)
    n = len(M[0])
    return [[M[i][j] for i in range(m)] for j in range(n)]


def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def nullspace_basis(M):
    """Return an exact Fraction basis for ker(M) via Gauss-Jordan RREF."""
    m = len(M)
    n = len(M[0])
    A = [[Fraction(x) for x in row] for row in M]
    pivot_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        pivot_cols.append(c)
        r += 1
    free_cols = [c for c in range(n) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(pivot_cols):
            vec[pc] = -A[row_idx][fc]
        # Verify M * vec == 0
        mv = mat_vec(M, vec)
        require(all(val == 0 for val in mv), "nullspace vector failed M*v=0")
        basis.append(vec)
    return len(pivot_cols), basis


def make_binary_leaf_joint(C, b, a):
    """Build full joint P(X=x, W=w, Z=z, T=y) = C[x][z] * b_x^(w) * a_z^(y)."""
    m = len(C)
    n = len(C[0])
    require(len(b) == m and len(a) == n, "dimension mismatch in make_binary_leaf_joint")
    joint = {}
    for x in range(m):
        bw = (Fraction(1) - b[x], b[x])
        for z in range(n):
            ay = (Fraction(1) - a[z], a[z])
            for w in (0, 1):
                for y in (0, 1):
                    joint[(x, w, z, y)] = C[x][z] * bw[w] * ay[y]
    return joint


def marginal(joint, idxs):
    res = {}
    for key, val in joint.items():
        sub = tuple(key[i] for i in idxs)
        res[sub] = res.get(sub, Fraction(0)) + val
    return res


def open_interval_1d(v0, direction):
    """Exact open interval (lo, hi) of lambda where v0 + lambda * direction in (0, 1)^k."""
    lo = None
    hi = None
    for x0, d in zip(v0, direction):
        require(Fraction(0) < x0 < Fraction(1), "base point not in (0,1)^k")
        if d == 0:
            continue
        # 0 < x0 + lam * d < 1
        t0 = -x0 / d
        t1 = (Fraction(1) - x0) / d
        a_bound, b_bound = (t0, t1) if t0 < t1 else (t1, t0)
        lo = a_bound if lo is None else max(lo, a_bound)
        hi = b_bound if hi is None else min(hi, b_bound)
    require(lo is not None and hi is not None and lo < 0 < hi, "invalid 1D open interval")
    return lo, hi


def sample_open_interval(lo, hi, steps=5):
    """Return strictly interior rational points in (lo, hi)."""
    return [lo + Fraction(k, steps + 1) * (hi - lo) for k in range(1, steps + 1)]


def verify_uniform_family():
    C = [[Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(1, 4)]]
    # Reduced rationals in (0, 1) with denominator <= 10 (31 values -> 961 pairs)
    grid_vals = sorted({Fraction(p, q) for q in range(2, 11) for p in range(1, q)})
    require(Fraction(1, 3) in grid_vals and Fraction(1, 2) in grid_vals, "missing b1/b2")
    require(Fraction(1, 4) in grid_vals and Fraction(1, 3) in grid_vals, "missing a1/a2")

    ref_xz = {(x, z): Fraction(1, 4) for x in (0, 1) for z in (0, 1)}
    ref_zw = {(z, w): Fraction(1, 4) for z in (0, 1) for w in (0, 1)}
    ref_xt = {(x, y): Fraction(1, 4) for x in (0, 1) for y in (0, 1)}
    ref_wt = {(w, y): Fraction(1, 4) for w in (0, 1) for y in (0, 1)}

    seen_joints = set()
    pair_count = 0
    for t in grid_vals:
        b = [t, Fraction(1) - t]
        for s in grid_vals:
            a = [s, Fraction(1) - s]
            j = make_binary_leaf_joint(C, b, a)
            require(all(v > 0 for v in j.values()), f"non-positive cell at ({t}, {s})")
            require(sum(j.values()) == 1, f"unnormalized joint at ({t}, {s})")
            require(marginal(j, (0, 2)) == ref_xz, "P(X,Z) mismatch")
            require(marginal(j, (2, 1)) == ref_zw, "P(Z,W) mismatch")
            require(marginal(j, (0, 3)) == ref_xt, "P(X,T) mismatch")
            require(marginal(j, (1, 3)) == ref_wt, "P(W,T) mismatch")
            # Recover (t, s) directly from joint to confirm injectivity
            p_x0_w1 = marginal(j, (0, 1))[(0, 1)]
            p_x0 = marginal(j, (0,))[(0,)]
            p_z0_t1 = marginal(j, (2, 3))[(0, 1)]
            p_z0 = marginal(j, (2,))[(0,)]
            require(p_x0_w1 / p_x0 == t, "t recovery mismatch")
            require(p_z0_t1 / p_z0 == s, "s recovery mismatch")
            seen_joints.add(tuple(j[k] for k in sorted(j)))
            pair_count += 1

    require(len(seen_joints) == pair_count, "non-injective parameterization on grid")

    # Boundary check: t = 0 or s = 1 loses strict positivity
    for t_bad, s_bad in [(Fraction(0), Fraction(1, 2)), (Fraction(1, 2), Fraction(1))]:
        j_bad = make_binary_leaf_joint(C, [t_bad, Fraction(1) - t_bad], [s_bad, Fraction(1) - s_bad])
        require(any(v == 0 for v in j_bad.values()), "boundary point unexpectedly positive")

    # Off-affine-slice check: b = (1/3, 1/3) breaks P(Z,W) = 1/4
    j_off = make_binary_leaf_joint(C, [Fraction(1, 3), Fraction(1, 3)], [Fraction(1, 2), Fraction(1, 2)])
    require(marginal(j_off, (2, 1))[(0, 1)] == Fraction(1, 6), "off-slice marginal unexpected")
    require(marginal(j_off, (2, 1)) != ref_zw, "off-slice unexpectedly matched P(Z,W)")

    # Coupled-leaf breakdown: breaking W _|_ T | (X, Z) preserves all 3 supplied marginals
    # while shifting P(W=1, T=1) away from 1/4
    eps = Fraction(1, 32)
    j_coupled = {}
    for x in (0, 1):
        for w in (0, 1):
            for z in (0, 1):
                for y in (0, 1):
                    sign = Fraction(1) if ((w + y) % 2 == 0) else Fraction(-1)
                    j_coupled[(x, w, z, y)] = Fraction(1, 16) + sign * eps
    require(all(v > 0 for v in j_coupled.values()), "coupled-leaf joint not positive")
    require(sum(j_coupled.values()) == 1, "coupled-leaf joint not normalized")
    require(marginal(j_coupled, (0, 2)) == ref_xz, "coupled-leaf P(X,Z) mismatch")
    require(marginal(j_coupled, (2, 1)) == ref_zw, "coupled-leaf P(Z,W) mismatch")
    require(marginal(j_coupled, (0, 3)) == ref_xt, "coupled-leaf P(X,T) mismatch")
    require(marginal(j_coupled, (1, 3))[(1, 1)] == Fraction(3, 8), "coupled-leaf target shift unexpected")

    return len(grid_vals), pair_count


def verify_general_fiber_case(name, C, b0, a0, expected_rank, expected_dim_b, expected_dim_a):
    m = len(C)
    n = len(C[0])
    require(all(C[i][j] > 0 for i in range(m) for j in range(n)), f"{name}: C not strictly positive")
    require(sum(C[i][j] for i in range(m) for j in range(n)) == 1, f"{name}: C not normalized")
    rank_C, basis_a = nullspace_basis(C)
    rank_CT, basis_b = nullspace_basis(mat_T(C))
    require(rank_C == expected_rank and rank_CT == expected_rank, f"{name}: unexpected rank")
    require(len(basis_b) == expected_dim_b, f"{name}: unexpected dim ker(C^T)")
    require(len(basis_a) == expected_dim_a, f"{name}: unexpected dim ker(C)")

    j0 = make_binary_leaf_joint(C, b0, a0)
    require(all(v > 0 for v in j0.values()) and sum(j0.values()) == 1, f"{name}: invalid base joint")
    ref_xz = marginal(j0, (0, 2))
    ref_zw = marginal(j0, (2, 1))
    ref_xt = marginal(j0, (0, 3))
    ref_wt = marginal(j0, (1, 3))
    d_vec = mat_vec(mat_T(C), b0)
    e_vec = mat_vec(C, a0)
    target_11 = ref_wt[(1, 1)]
    require(dot(e_vec, b0) == target_11 and dot(a0, d_vec) == target_11, f"{name}: base recovery mismatch")

    b_samples = [b0]
    if len(basis_b) == 1:
        vb = basis_b[0]
        lo_b, hi_b = open_interval_1d(b0, vb)
        b_samples = [[b0[i] + lam * vb[i] for i in range(m)] for lam in sample_open_interval(lo_b, hi_b, steps=5)]
        # Verify endpoints leave (0,1)^m
        for end_lam in (lo_b, hi_b):
            b_end = [b0[i] + end_lam * vb[i] for i in range(m)]
            require(any(x == 0 or x == 1 for x in b_end), f"{name}: endpoint not on boundary of (0,1)^m")
        # Verify out-of-box real solution b* still satisfies Theorem 2 equation e^T b* = P(W=1, T=1)
        lam_out = hi_b + Fraction(1)
        b_out = [b0[i] + lam_out * vb[i] for i in range(m)]
        require(any(x <= 0 or x >= 1 for x in b_out), f"{name}: out-of-box b* stayed inside (0,1)^m")
        require(mat_vec(mat_T(C), b_out) == d_vec, f"{name}: out-of-box C^T b* != d")
        require(dot(e_vec, b_out) == target_11, f"{name}: out-of-box e^T b* != P(W=1,T=1)")

    a_samples = [a0]
    if len(basis_a) == 1:
        va = basis_a[0]
        lo_a, hi_a = open_interval_1d(a0, va)
        a_samples = [[a0[j] + mu * va[j] for j in range(n)] for mu in sample_open_interval(lo_a, hi_a, steps=5)]
        for end_mu in (lo_a, hi_a):
            a_end = [a0[j] + end_mu * va[j] for j in range(n)]
            require(any(x == 0 or x == 1 for x in a_end), f"{name}: endpoint not on boundary of (0,1)^n")

    seen = set()
    for b in b_samples:
        for a in a_samples:
            j = make_binary_leaf_joint(C, b, a)
            require(all(v > 0 for v in j.values()) and sum(j.values()) == 1, f"{name}: sample not strictly positive")
            require(marginal(j, (0, 2)) == ref_xz, f"{name}: P(X,Z) changed")
            require(marginal(j, (2, 1)) == ref_zw, f"{name}: P(Z,W) changed")
            require(marginal(j, (0, 3)) == ref_xt, f"{name}: P(X,T) changed")
            require(marginal(j, (1, 3)) == ref_wt, f"{name}: P(W,T) changed")
            seen.add(tuple(j[k] for k in sorted(j)))

    require(len(seen) == len(b_samples) * len(a_samples), f"{name}: non-injective Cartesian product")
    return len(seen), target_11


def verify_multistate_leaf_remark():
    """Check |W|=3, |T|=2 on uniform 2x2 C: row-stochastic nullspace slice vs invalid shift."""
    C = [[Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(1, 4)]]
    B0 = [
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)],
    ]
    a0 = [Fraction(1, 4), Fraction(3, 4)]

    def make_joint_w3(B, a):
        joint = {}
        for x in (0, 1):
            for z in (0, 1):
                ay = (Fraction(1) - a[z], a[z])
                for w in (0, 1, 2):
                    for y in (0, 1):
                        joint[(x, w, z, y)] = C[x][z] * B[x][w] * ay[y]
        return joint

    j0 = make_joint_w3(B0, a0)
    ref_zw = marginal(j0, (2, 1))
    ref_wt = marginal(j0, (1, 3))

    # Valid perturbation: C^T * Delta = 0 (col sums 0) AND Delta * 1 = 0 (row sums 0)
    d0, d1 = Fraction(1, 12), Fraction(-1, 24)
    d2 = -(d0 + d1)
    Delta = [[d0, d1, d2], [-d0, -d1, -d2]]
    B1 = [[B0[x][w] + Delta[x][w] for w in range(3)] for x in range(2)]
    require(all(Fraction(0) < B1[x][w] < Fraction(1) for x in range(2) for w in range(3)), "B1 not in (0,1)")
    require(all(sum(B1[x]) == 1 for x in range(2)), "B1 not row-stochastic")
    j1 = make_joint_w3(B1, a0)
    require(all(v > 0 for v in j1.values()) and sum(j1.values()) == 1, "j1 invalid")
    require(marginal(j1, (2, 1)) == ref_zw, "B1 changed P(Z,W)")
    require(marginal(j1, (1, 3)) == ref_wt, "B1 changed P(W,T)")

    # Perturbing only column 0 by (1/12, -1/12) without adjusting columns 1,2 violates row sums
    B_bad = [[B0[x][w] + (Fraction(1, 12) if (x == 0 and w == 0) else (Fraction(-1, 12) if (x == 1 and w == 0) else Fraction(0))) for w in range(3)] for x in range(2)]
    require(sum(B_bad[0]) != 1 and sum(B_bad[1]) != 1, "B_bad unexpectedly row-stochastic")
    return True


def main():
    n_grid, n_uniform_pairs = verify_uniform_family()

    # Case A: Non-uniform rank-1 2x2 C = p q^T
    p = [Fraction(2, 5), Fraction(3, 5)]
    q = [Fraction(1, 3), Fraction(2, 3)]
    C_r1 = [[p[i] * q[j] for j in range(2)] for i in range(2)]
    n_r1, pwt_r1 = verify_general_fiber_case(
        "nonuniform_rank1_2x2", C_r1,
        [Fraction(1, 2), Fraction(1, 4)], [Fraction(3, 5), Fraction(2, 5)],
        expected_rank=1, expected_dim_b=1, expected_dim_a=1,
    )

    # Case B: Full-rank 2x2 C
    C_full = [[Fraction(2, 5), Fraction(1, 10)], [Fraction(1, 5), Fraction(3, 10)]]
    n_full, pwt_full = verify_general_fiber_case(
        "fullrank_2x2", C_full,
        [Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 4), Fraction(3, 4)],
        expected_rank=2, expected_dim_b=0, expected_dim_a=0,
    )

    # Case C: Rank-2 3x3 positive C
    C_3x3 = [
        [Fraction(1, 18), Fraction(2, 18), Fraction(1, 18)],
        [Fraction(2, 18), Fraction(1, 18), Fraction(2, 18)],
        [Fraction(3, 18), Fraction(3, 18), Fraction(3, 18)],
    ]
    n_3x3, pwt_3x3 = verify_general_fiber_case(
        "rank2_3x3", C_3x3,
        [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)],
        [Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)],
        expected_rank=2, expected_dim_b=1, expected_dim_a=1,
    )

    # Case D: Rank-2 2x3 positive C (asymmetric: unique b, 1D open segment for a)
    C_2x3 = [
        [Fraction(1, 12), Fraction(2, 12), Fraction(3, 12)],
        [Fraction(3, 12), Fraction(2, 12), Fraction(1, 12)],
    ]
    n_2x3, pwt_2x3 = verify_general_fiber_case(
        "rank2_2x3", C_2x3,
        [Fraction(1, 3), Fraction(2, 3)],
        [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)],
        expected_rank=2, expected_dim_b=0, expected_dim_a=1,
    )

    w3_ok = verify_multistate_leaf_remark()
    require(w3_ok, "multistate leaf remark failed")

    print(
        f"CONTINUOUS_FAMILY_PASS uniform_grid={n_grid}x{n_grid}={n_uniform_pairs} "
        f"nonuniform_r1={n_r1} (pwt={pwt_r1}) fullrank_2x2={n_full} (pwt={pwt_full}) "
        f"rank2_3x3={n_3x3} (pwt={pwt_3x3}) rank2_2x3={n_2x3} (pwt={pwt_2x3}) multistate_w3=OK"
    )


if __name__ == "__main__":
    main()
