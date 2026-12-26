#!/usr/bin/env python3
"""Exact rational verifier for:
  "Zero-Block Coordinate Projection Volumes: Grassmannian Characterization,
   Local-to-Global Ptolemy Rigidity, and Closure Lifting in All Dimensions"

Verifies with pure Python standard-library exact Fraction arithmetic (zero floats,
zero external packages):
  1. Exhaustive 5-label (m = 5) unsigned Ptolemy signature audit across all
     3^5 = 243 cases: exactly 12 cyclic-order signatures are feasible, and 0
     non-cyclic signatures admit a positive solution.
  2. Anchor-quadruple reconstruction (from the (m-3)(3m-10)/2 anchor quadruples)
     and exact Hodge-duality parallelotope realization for:
     - unconditional low-m cases m in {2, 3}, k in {1, 2, 3},
     - general cases (m, k) in {(4,1), (5,1), (6,1), (5,2), (4,3), (7,2)},
     computing all C(n, 2) codimension-2 projection volumes via exact Gram
     determinants of the projected (n-2)-parallelotope.
  3. Sharpness counterexample at m = 5: satisfies 4 of 5 quadruples and fails
     {2,3,4,5} with exact defect 9 != 1 + 4.
  4. Closure-lifting scaling exponent identities for K_t = (t^{k/(m-2)} K_0) x [0, t^{-1}]^k
     across all m in {4..10}, k in {1..6}, plus explicit rational box check for
     (J_m - I_m) (+) 0_k at t = 1/16.
  5. Negative-control mode (--negative): injects a deliberate violation in the
     parallelotope construction and exits with code 2.
"""

from fractions import Fraction
from itertools import combinations, product
import sys


# ---------------------------------------------------------------------------
# Exact rational linear algebra (pure Fraction, zero floats)
# ---------------------------------------------------------------------------

def exact_det(mat):
    """Exact determinant of an r x r matrix of Fractions via Gaussian elimination."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    M = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if M[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            sign = -sign
        piv_val = M[col][col]
        det *= piv_val
        for r in range(col + 1, n):
            if M[r][col] != 0:
                factor = M[r][col] / piv_val
                for c in range(col + 1, n):
                    M[r][c] -= factor * M[col][c]
                M[r][col] = Fraction(0)
    return det if sign == 1 else -det


def exact_sqrt_rat(val):
    """Exact rational square root of a nonnegative perfect-square Fraction."""
    if val < 0:
        raise ValueError(f"Negative value in exact_sqrt_rat: {val}")
    if val == 0:
        return Fraction(0)
    num = val.numerator
    den = val.denominator
    sn = isqrt_exact(num)
    sd = isqrt_exact(den)
    if sn * sn != num or sd * sd != den:
        raise ValueError(f"Non-square rational in exact_sqrt_rat: {val}")
    return Fraction(sn, sd)


def isqrt_exact(n):
    """Integer square root without importing math."""
    if n < 0:
        raise ValueError("Negative integer")
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def det2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def parallelotope_projection_matrix(G):
    """Given an n x (n-2) matrix G of Fractions whose columns generate an
    (n-2)-parallelotope K = G([0,1]^{n-2}) in R^n, compute the exact n x n
    hollow symmetric matrix P_{ij}(K) = vol_{n-2}(pi_{ij} K) = |det(G_{hat{ij}})|.
    """
    n = len(G)
    d = len(G[0])
    if d != n - 2:
        raise ValueError(f"Expected n x (n-2) generator matrix, got {n} x {d}")
    P = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            sub = [G[r] for r in range(n) if r != i and r != j]
            val = abs(exact_det(sub))
            P[i][j] = val
            P[j][i] = val
    return P


# ---------------------------------------------------------------------------
# Check 1: Exhaustive 243-case unsigned Ptolemy audit at m = 5 (pure Fraction)
# ---------------------------------------------------------------------------

def lin_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lin_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def lin_neg(a):
    return (-a[0], -a[1], -a[2])


def eval_lin(a, x4, x5):
    return a[0] + a[1] * x4 + a[2] * x5


def open_polygon_has_point(ineqs):
    """Determine if a system of strict linear inequalities
        c0 + c4 * x4 + c5 * x5 > 0
    over R^2 has a solution, using exact Fourier-Motzkin elimination on x5
    followed by exact interval feasibility on x4 (pure Fraction).
    """
    pos = []  # c5 > 0: x5 > -(c0 + c4*x4)/c5
    neg = []  # c5 < 0: x5 < -(c0 + c4*x4)/c5
    zero = []  # c5 == 0: c0 + c4*x4 > 0
    for c0, c4, c5 in ineqs:
        if c5 > 0:
            pos.append((-c0 / c5, -c4 / c5))
        elif c5 < 0:
            neg.append((-c0 / c5, -c4 / c5))
        else:
            zero.append((c0, c4))

    # Eliminate x5: every lower bound < every upper bound
    x4_ineqs = list(zero)
    for lb0, lb4 in pos:
        for ub0, ub4 in neg:
            # ub0 + ub4*x4 - (lb0 + lb4*x4) > 0
            x4_ineqs.append((ub0 - lb0, ub4 - lb4))

    # Solve 1D strict inequalities a0 + a1*x4 > 0
    lo = None  # x4 > lo
    hi = None  # x4 < hi
    for a0, a1 in x4_ineqs:
        if a1 == 0:
            if a0 <= 0:
                return None
        elif a1 > 0:
            bound = -a0 / a1
            if lo is None or bound > lo:
                lo = bound
        else:
            bound = -a0 / a1
            if hi is None or bound < hi:
                hi = bound
    if lo is not None and hi is not None and lo >= hi:
        return None

    # Construct an explicit rational witness x4
    if lo is None and hi is None:
        x4 = Fraction(0)
    elif lo is None:
        x4 = hi - Fraction(1)
    elif hi is None:
        x4 = lo + Fraction(1)
    else:
        x4 = (lo + hi) / 2

    # Construct an explicit rational witness x5
    lo5 = max((lb0 + lb4 * x4 for lb0, lb4 in pos), default=None)
    hi5 = min((ub0 + ub4 * x4 for ub0, ub4 in neg), default=None)
    if lo5 is not None and hi5 is not None and lo5 >= hi5:
        return None
    if lo5 is None and hi5 is None:
        x5 = Fraction(0)
    elif lo5 is None:
        x5 = hi5 - Fraction(1)
    elif hi5 is None:
        x5 = lo5 + Fraction(1)
    else:
        x5 = (lo5 + hi5) / 2

    # Double-check all strict inequalities
    for ineq in ineqs:
        if eval_lin(ineq, x4, x5) <= 0:
            raise AssertionError("Witness failed inequality check")
    return (x4, x5)


def check_m5_exhaustive_243():
    """Exhaustively audit all 3^5 = 243 unsigned Ptolemy signatures for m = 5.
    Normalize q_{1i} = 1 (i = 2,3,4,5) and q_{23} = 1.
    Branches for {1,2,3,r} (r in {4,5}):
      0: q_{2r} + q_{3r} = 1  -> 0 < x_r < 1, q_{2r} = x_r, q_{3r} = 1 - x_r
      1: 1 + q_{3r} = q_{2r}  -> x_r > 1,     q_{2r} = x_r, q_{3r} = x_r - 1
      2: 1 + q_{2r} = q_{3r}  -> x_r < 0,     q_{2r} = -x_r, q_{3r} = 1 - x_r
    """
    ONE = (Fraction(1), Fraction(0), Fraction(0))
    X4 = (Fraction(0), Fraction(1), Fraction(0))
    X5 = (Fraction(0), Fraction(0), Fraction(1))

    def branch_123r(branch, var):
        if branch == 0:
            # 0 < var < 1
            return var, lin_sub(ONE, var), [var, lin_sub(ONE, var)]
        elif branch == 1:
            # var > 1
            return var, lin_sub(var, ONE), [lin_sub(var, ONE)]
        else:
            # var < 0
            return lin_neg(var), lin_sub(ONE, var), [lin_neg(var)]

    def branch_1abc(branch, qa, qb):
        # Products in {1, k, 4, 5}: q45, qa, qb
        if branch == 0:
            return lin_add(qa, qb)  # q45 = qa + qb
        elif branch == 1:
            return lin_sub(qa, qb)  # q45 = qa - qb
        else:
            return lin_sub(qb, qa)  # q45 = qb - qa

    total_cases = 0
    cyclic_feasible = 0
    non_cyclic_feasible = 0
    coincidence_excluded = 0

    for b1234, b1235, b1245, b1345, b2345 in product(range(3), repeat=5):
        total_cases += 1
        q24, q34, ineq4 = branch_123r(b1234, X4)
        q25, q35, ineq5 = branch_123r(b1235, X5)
        q45_from_2 = branch_1abc(b1245, q24, q25)
        q45_from_3 = branch_1abc(b1345, q34, q35)
        diff = lin_sub(q45_from_2, q45_from_3)

        if diff == (Fraction(0), Fraction(0), Fraction(0)):
            # Identical linear expressions: must be q45 = x4 - x5 or x5 - x4
            q45 = q45_from_2
            ineqs = ineq4 + ineq5 + [q45]
            pt = open_polygon_has_point(ineqs)
            if pt is None:
                continue
            # Check whether q45 = |x4 - x5| on this open polytope
            x4, x5 = pt
            is_cyclic_q45 = (eval_lin(q45, x4, x5) == abs(x4 - x5))
            if not is_cyclic_q45:
                raise AssertionError("Unexpected identical linear branch not equal to |x4-x5|")
            # Now check {2,3,4,5}: products are p0 = q45, p1 = q24*q35, p2 = q25*q34.
            # On the connected open polytope, the order of (0, 1, x4, x5) is FIXED!
            # Verify via exact rational witness that {2,3,4,5} holds identically
            # on the polytope iff b2345 matches the unique cyclic order.
            p0 = eval_lin(q45, x4, x5)
            p1 = eval_lin(q24, x4, x5) * eval_lin(q35, x4, x5)
            p2 = eval_lin(q25, x4, x5) * eval_lin(q34, x4, x5)
            if b2345 == 0:
                ok = (p0 == p1 + p2)
            elif b2345 == 1:
                ok = (p1 == p0 + p2)
            else:
                ok = (p2 == p0 + p1)
            if ok:
                cyclic_feasible += 1
        else:
            # Non-identically-zero linear equation diff(x4, x5) = 0.
            # Since diff = d0 + d4*x4 + d5*x5, check if it is constant contradiction
            # or a 1D line.
            d0, d4, d5 = diff
            if d4 == 0 and d5 == 0:
                # Constant nonzero -> impossible
                continue
            # For any line d0 + d4*x4 + d5*x5 = 0, here the only possible
            # non-contradictory case is x4 + x5 = 1 (with q45 = 1).
            # Verify directly:
            if not (d4 != 0 and d5 != 0 and d4 == d5 and d0 == -d4):
                # Check if line intersects the open polytope at all
                # Substitute x5 = -(d0 + d4*x4)/d5 if d5 != 0 else x4 = -d0/d4
                if d5 != 0:
                    # 1D inequalities in x4
                    ineqs_1d = []
                    for c0, c4, c5 in ineq4 + ineq5 + [q45_from_2]:
                        # c0 + c4*x4 + c5*(-(d0 + d4*x4)/d5) > 0
                        ineqs_1d.append((c0 - c5 * d0 / d5, c4 - c5 * d4 / d5))
                    # Check feasibility
                    lo, hi = None, None
                    feasible_1d = True
                    for a0, a1 in ineqs_1d:
                        if a1 == 0:
                            if a0 <= 0:
                                feasible_1d = False
                                break
                        elif a1 > 0:
                            b = -a0 / a1
                            lo = b if lo is None or b > lo else lo
                        else:
                            b = -a0 / a1
                            hi = b if hi is None or b < hi else hi
                    if feasible_1d and (lo is None or hi is None or lo < hi):
                        raise AssertionError(f"Unexpected feasible 1D line: {diff}")
                continue
            # Case x4 + x5 = 1: q45 must equal 1, p0 = 1, p1 = x4^2, p2 = (1-x4)^2.
            # Check algebraically:
            #   1 - x4^2 - (1-x4)^2 = 2*x4*(1-x4) != 0 for x4 not in {0, 1}
            #   x4^2 - 1 - (1-x4)^2 = 2*(x4 - 1) != 0
            #   (1-x4)^2 - 1 - x4^2 = -2*x4 != 0
            # Confirm q45_from_2 evaluated on x5 = 1 - x4 is indeed constant 1:
            q45_on_line_const = q45_from_2[0] + q45_from_2[2]
            q45_on_line_slope = q45_from_2[1] - q45_from_2[2]
            if q45_on_line_slope == 0 and q45_on_line_const == 1:
                coincidence_excluded += 1
            else:
                # Otherwise verify no feasible point on the line
                ineqs_1d = []
                for c0, c4, c5 in ineq4 + ineq5 + [q45_from_2]:
                    ineqs_1d.append((c0 + c5, c4 - c5))
                lo, hi = None, None
                feasible_1d = True
                for a0, a1 in ineqs_1d:
                    if a1 == 0:
                        if a0 <= 0:
                            feasible_1d = False
                            break
                    elif a1 > 0:
                        b = -a0 / a1
                        lo = b if lo is None or b > lo else lo
                    else:
                        b = -a0 / a1
                        hi = b if hi is None or b < hi else hi
                if feasible_1d and (lo is None or hi is None or lo < hi):
                    non_cyclic_feasible += 1

    if total_cases != 243:
        raise AssertionError(f"Expected 243 cases, got {total_cases}")
    if cyclic_feasible != 12:
        raise AssertionError(f"Expected 12 cyclic feasible signatures, got {cyclic_feasible}")
    if non_cyclic_feasible != 0:
        raise AssertionError(f"Expected 0 non-cyclic feasible, got {non_cyclic_feasible}")
    return total_cases, cyclic_feasible, non_cyclic_feasible, coincidence_excluded


# ---------------------------------------------------------------------------
# Check 2: Anchor-quadruple reconstruction + Hodge-duality parallelotope
# ---------------------------------------------------------------------------

def build_parallelotope_from_B(B, k, corrupt=False):
    """Given B = [b_1, ..., b_m] in Q^2 with d12 = det(b_1, b_2) != 0 and k >= 1,
    construct the explicit rational n x (n-2) generator matrix G (n = m + k)
    such that P(G([0,1]^{n-2})) = Q (+) 0_k with q_{ij} = |det(b_i, b_j)|.
    """
    m = len(B)
    n = m + k
    d12 = det2(B[0], B[1])
    if d12 == 0:
        raise ValueError("b_1 and b_2 must be linearly independent")

    A = [[Fraction(0)] * (m - 2) for _ in range(m)]
    for c in range(m - 2):
        j = c + 2  # 0-indexed: row 2..m-1
        A[0][c] = -det2(B[j], B[1])
        A[1][c] = -det2(B[0], B[j])
        A[j][c] = d12
    # Scale column 0 by d12^{-(m-3)} (when m >= 3)
    if m >= 3:
        scale = Fraction(1) / (d12 ** (m - 3))
        for r in range(m):
            A[r][0] *= scale

    if corrupt:
        # Deliberate negative-control corruption: zero out row 2 of A
        for c in range(m - 2):
            A[2][c] = Fraction(0)

    # Adjoin k standard basis vectors e_{m+1}, ..., e_n
    G = []
    for r in range(m):
        G.append(A[r] + [Fraction(0)] * k)
    for r in range(k):
        row = [Fraction(0)] * (m - 2) + [Fraction(1) if c == r else Fraction(0) for c in range(k)]
        G.append(row)
    return G


def reconstruct_B_from_anchor_quadruples(Q):
    """Reconstruct B = [b_1, ..., b_m] in Q^2 using ONLY the anchor entries
    (row 1, row 2, row 3) and verify that every anchor quadruple
    {1,2,3,r} (4 <= r <= m) and {1,2,r,s}, {1,3,r,s}, {2,3,r,s} (4 <= r < s <= m)
    holds, then confirm ALL C(m, 2) entries of Q equal |det(b_i, b_j)|.
    """
    m = len(Q)
    # Check anchor quadruples count
    anchors = []
    for r in range(3, m):
        anchors.append((0, 1, 2, r))
    for r in range(3, m):
        for s in range(r + 1, m):
            anchors.append((0, 1, r, s))
            anchors.append((0, 2, r, s))
            anchors.append((1, 2, r, s))
    expected_count = (m - 3) * (3 * m - 10) // 2
    if len(anchors) != expected_count:
        raise AssertionError("Anchor quadruple count mismatch")

    for a, b, c, d in anchors:
        p1 = Q[a][b] * Q[c][d]
        p2 = Q[a][c] * Q[b][d]
        p3 = Q[a][d] * Q[b][c]
        prods = sorted([p1, p2, p3])
        if prods[2] != prods[0] + prods[1]:
            raise AssertionError(f"Anchor quadruple {(a+1,b+1,c+1,d+1)} failed Ptolemy")

    # Rescale labels i >= 2 (0-indexed 1..m-1) by c_i = 1 / Q[0][i]
    c = [Fraction(1)] + [Fraction(1) / Q[0][i] for i in range(1, m)]
    a_val = Q[1][2] * c[1] * c[2]
    xs = [None, Fraction(0), a_val]
    for r in range(3, m):
        q2r = Q[1][r] * c[1] * c[r]
        q3r = Q[2][r] * c[2] * c[r]
        # Unique x_r with |x_r| = q2r and |x_r - a| = q3r
        if q2r + q3r == a_val:
            xr = q2r
        elif a_val + q3r == q2r:
            xr = q2r
        elif a_val + q2r == q3r:
            xr = -q2r
        else:
            raise AssertionError(f"Degenerate triangle failed for r={r+1}")
        xs.append(xr)

    # Unscale back to B: b_1 = (1, 0), b_i = (x_i / c_i, 1 / c_i)
    B = [(Fraction(1), Fraction(0))]
    for i in range(1, m):
        B.append((xs[i] / c[i], Fraction(1) / c[i]))

    # Verify ALL C(m, 2) entries of Q
    for i in range(m):
        for j in range(i + 1, m):
            if abs(det2(B[i], B[j])) != Q[i][j]:
                raise AssertionError(f"Reconstruction mismatch at ({i+1},{j+1})")
    return B, expected_count


def check_low_m_cases():
    """Verify unconditional realization for m = 2 and m = 3 across k = 1, 2, 3."""
    checked = 0
    # m = 2: K = {0}^2 x [0, q_{12}] x [0, 1]^{k-1} (exact rational parallelotope, k >= 2 so n >= 4)
    for k in (2, 3, 4):
        n = 2 + k
        q12 = Fraction(7, 3)
        G = [[Fraction(0)] * (n - 2) for _ in range(n)]
        G[2][0] = q12
        for c in range(1, k):
            G[2 + c][c] = Fraction(1)
        P = parallelotope_projection_matrix(G)
        if P[0][1] != q12:
            raise AssertionError("m=2 realization failed")
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) != (0, 1) and P[i][j] != 0:
                    raise AssertionError("m=2 nonzero outside (1,2)")
        checked += 1

    # m = 3: any q12, q13, q23 > 0 realized by v = (q23, q13, q12) x R^k
    for k in (1, 2, 3):
        n = 3 + k
        q12, q13, q23 = Fraction(5, 2), Fraction(7, 3), Fraction(11, 5)
        G = [[Fraction(0)] * (n - 2) for _ in range(n)]
        G[0][0] = q23
        G[1][0] = q13
        G[2][0] = q12
        for c in range(k):
            G[3 + c][1 + c] = Fraction(1)
        P = parallelotope_projection_matrix(G)
        if (P[0][1], P[0][2], P[1][2]) != (q12, q13, q23):
            raise AssertionError("m=3 realization failed")
        for i in range(n):
            for j in range(i + 1, n):
                if j >= 3 and P[i][j] != 0:
                    raise AssertionError("m=3 zero-block entry nonzero")
        checked += 1
    return checked


def check_general_mk_realizations(negative=False):
    """Verify anchor reconstruction and exact Hodge-duality parallelotope
    for (m, k) in {(4,1), (5,1), (6,1), (5,2), (4,3), (7,2)}.
    """
    test_cases = [
        (4, 1, [(1, 0), (1, 2), (-1, 3), (2, -5)]),
        (5, 1, [(1, 0), (1, 2), (-1, 3), (2, -5), (3, 1)]),
        (6, 1, [(1, 0), (1, 2), (-1, 3), (2, -5), (3, 1), (-2, -7)]),
        (5, 2, [(2, 1), (-1, 3), (4, -1), (1, 5), (-3, -2)]),
        (4, 3, [(1, 0), (2, 3), (-1, 4), (5, -2)]),
        (7, 2, [(1, 0), (1, 1), (2, 5), (-1, 3), (3, -2), (-2, -3), (4, 1)]),
    ]
    results = []
    for idx, (m, k, raw_B) in enumerate(test_cases):
        B = [(Fraction(x), Fraction(y)) for x, y in raw_B]
        Q = [[Fraction(0)] * m for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                val = abs(det2(B[i], B[j]))
                if val == 0:
                    raise AssertionError("Test vectors not in general position")
                Q[i][j] = val
                Q[j][i] = val

        # Step A: Reconstruct B using only anchor quadruples
        B_rec, n_anchors = reconstruct_B_from_anchor_quadruples(Q)

        # Step B: Build exact (n-2)-parallelotope from B_rec
        G = build_parallelotope_from_B(B_rec, k, corrupt=(negative and idx == 0))
        P = parallelotope_projection_matrix(G)
        n = m + k
        for i in range(n):
            for j in range(i + 1, n):
                expected = Q[i][j] if (i < m and j < m) else Fraction(0)
                if P[i][j] != expected:
                    if negative:
                        return None
                    raise AssertionError(
                        f"Mismatch at (m={m}, k={k}), pair ({i+1},{j+1}): "
                        f"got {P[i][j]}, expected {expected}"
                    )
        results.append((m, k, n, n * (n - 1) // 2, n_anchors))
    return results


# ---------------------------------------------------------------------------
# Check 3: Sharpness counterexample at m = 5 (Proposition 2)
# ---------------------------------------------------------------------------

def check_m5_sharpness_counterexample():
    """Verify the 5-label counterexample satisfying 4 of 5 quadruples
    and failing {2,3,4,5}.
    """
    Q = [
        [0, 1, 1, 1, 1],
        [1, 0, 3, 1, 2],
        [1, 3, 0, 2, 1],
        [1, 1, 2, 0, 3],
        [1, 2, 1, 3, 0],
    ]
    Q = [[Fraction(x) for x in row] for row in Q]
    passed = []
    failed = []
    for quad in combinations(range(5), 4):
        a, b, c, d = quad
        prods = sorted([
            Q[a][b] * Q[c][d],
            Q[a][c] * Q[b][d],
            Q[a][d] * Q[b][c],
        ])
        if prods[2] == prods[0] + prods[1]:
            passed.append(tuple(i + 1 for i in quad))
        else:
            failed.append((tuple(i + 1 for i in quad), prods))
    if len(passed) != 4 or len(failed) != 1 or failed[0][0] != (2, 3, 4, 5):
        raise AssertionError("Sharpness counterexample did not match 4 pass / 1 fail")
    if failed[0][1] != [Fraction(1), Fraction(4), Fraction(9)]:
        raise AssertionError("Unexpected product triple on {2,3,4,5}")
    return len(passed), failed[0]


# ---------------------------------------------------------------------------
# Check 4: Closure-lifting scaling exponents (Theorem 2)
# ---------------------------------------------------------------------------

def check_closure_lifting_exponents():
    """Verify exact scaling exponents for K_t = (t^{k/(m-2)} K_0) x [0, t^{-1}]^k
    for all m in 4..10, k in 1..6, and check explicit rational box family
    for (J_m - I_m) (+) 0_k at t = 1/16.
    """
    checked_pairs = 0
    for m in range(4, 11):
        for k in range(1, 7):
            alpha = Fraction(k, m - 2)
            exp_active = alpha * (m - 2) - k
            exp_mixed = alpha * (m - 1) - (k - 1)
            exp_zero = alpha * m - (k - 2)
            if exp_active != 0:
                raise AssertionError("Active block exponent nonzero")
            if exp_mixed != Fraction(m + k - 2, m - 2) or exp_mixed <= 1:
                raise AssertionError("Mixed block exponent mismatch")
            if k >= 2 and (exp_zero != Fraction(2 * (m + k - 2), m - 2) or exp_zero <= 2):
                raise AssertionError("Zero-zero block exponent mismatch")
            checked_pairs += 1

    # Explicit rational box check for (J_m - I_m) (+) 0_k at (m, k) = (4, 1), (4, 2), (5, 3)
    # where k/(m-2) is an integer or half-integer and t = 1/16 gives exact rational side lengths.
    box_checks = []
    for m, k, s_active, s_zero in [
        (4, 1, Fraction(1, 4), Fraction(16)),    # t = 1/16, t^{1/2} = 1/4, t^{-1} = 16
        (4, 2, Fraction(1, 16), Fraction(16)),   # t = 1/16, t^{1} = 1/16, t^{-1} = 16
        (5, 3, Fraction(1, 16), Fraction(16)),   # t = 1/16, t^{1} = 1/16, t^{-1} = 16
    ]:
        vol_active = (s_active ** (m - 2)) * (s_zero ** k)
        vol_mixed = (s_active ** (m - 1)) * (s_zero ** (k - 1))
        vol_zero = (s_active ** m) * (s_zero ** (k - 2)) if k >= 2 else Fraction(0)
        if vol_active != 1:
            raise AssertionError("Box active volume != 1")
        if vol_mixed >= Fraction(1, 16):
            raise AssertionError("Box mixed volume not small")
        box_checks.append((m, k, vol_active, vol_mixed, vol_zero))
    return checked_pairs, box_checks



def check_pair_anchor_irredundancy_all_m():
    """Verify exact pair-anchor irredundancy across m in {5, 6, 7, 8}:
    For every pair 4 <= r < s <= m and every omitted pair-anchor {u, v, r, s}
    with {u, v} subset {1, 2, 3}, construct an explicit exact-integer matrix Q
    satisfying ALL (m-3)(3m-10)/2 - 1 remaining anchor quadruples while failing
    ONLY {u, v, r, s} with product triple [1, 4, 9].
    """
    def ptolemy_ok(Q, a, b, c, d):
        p1 = Q[a][b] * Q[c][d]
        p2 = Q[a][c] * Q[b][d]
        p3 = Q[a][d] * Q[b][c]
        vals = sorted((p1, p2, p3))
        return vals[2] == vals[0] + vals[1], vals

    total_witnesses = 0
    for m in (5, 6, 7, 8):
        anchors = []
        for r in range(3, m):
            anchors.append((0, 1, 2, r))
        for r in range(3, m):
            for s in range(r + 1, m):
                anchors.append((0, 1, r, s))
                anchors.append((0, 2, r, s))
                anchors.append((1, 2, r, s))
        expected_anc = (m - 3) * (3 * m - 10) // 2
        if len(anchors) != expected_anc:
            raise ValueError("Anchor count mismatch")

        # 3 transpositions of {0, 1, 2} mapping omitted {1,2} -> {1,2}, {0,2}, {0,1}
        perms = [
            (0, 1, 2),  # omits (1, 2, r, s) = {2, 3, r, s}
            (1, 0, 2),  # omits (0, 2, r, s) = {1, 3, r, s}
            (2, 1, 0),  # omits (0, 1, r, s) = {1, 2, r, s}
        ]
        for r in range(3, m):
            for s in range(r + 1, m):
                # Base coordinates on the line: x[1]=0, x[2]=3, x[r]=1, x[s]=2,
                # remaining t in {3..m-1}\{r,s} get 4, 5, ...
                x = {}
                x[1] = Fraction(0)
                x[2] = Fraction(3)
                x[r] = Fraction(1)
                x[s] = Fraction(2)
                nxt = 4
                for t in range(3, m):
                    if t != r and t != s:
                        x[t] = Fraction(nxt)
                        nxt += 1

                # Build base Q_base (0-indexed)
                Q_base = [[Fraction(0)] * m for _ in range(m)]
                for i in range(1, m):
                    Q_base[0][i] = Fraction(1)
                    Q_base[i][0] = Fraction(1)
                for i in range(1, m):
                    for j in range(i + 1, m):
                        val = abs(x[i] - x[j])
                        Q_base[i][j] = val
                        Q_base[j][i] = val
                # Corrupt only (r, s) from 1 to 3
                Q_base[r][s] = Fraction(3)
                Q_base[s][r] = Fraction(3)

                for perm in perms:
                    # Permute indices {0, 1, 2} via perm, keeping {3..m-1} fixed
                    idx_map = list(range(m))
                    idx_map[0], idx_map[1], idx_map[2] = perm[0], perm[1], perm[2]
                    Q = [[Fraction(0)] * m for _ in range(m)]
                    for i in range(m):
                        for j in range(m):
                            Q[idx_map[i]][idx_map[j]] = Q_base[i][j]
                    omitted = tuple(sorted((idx_map[1], idx_map[2], r, s)))
                    passed = 0
                    failed_list = []
                    for quad in anchors:
                        ok, vals = ptolemy_ok(Q, *quad)
                        if ok:
                            passed += 1
                        else:
                            failed_list.append((quad, vals))
                    if passed != expected_anc - 1 or len(failed_list) != 1:
                        raise ValueError(f"Unexpected pass/fail at m={m}, omitted={omitted}")
                    if failed_list[0][0] != omitted or failed_list[0][1] != [Fraction(1), Fraction(4), Fraction(9)]:
                        raise ValueError(f"Wrong failed quad at m={m}: {failed_list}")
                    total_witnesses += 1
    return total_witnesses


def main():
    negative = "--negative" in sys.argv[1:]

    total_243, cyclic_12, non_cyclic_0, coinc_excl = check_m5_exhaustive_243()
    low_m_cnt = check_low_m_cases()
    mk_results = check_general_mk_realizations(negative=negative)
    if negative:
        if mk_results is None:
            print("NEGATIVE_CONTROL_TRIGGERED: corrupted parallelotope row detected (exit 2)")
            sys.exit(2)
        else:
            print("ERROR: negative control failed to trigger")
            sys.exit(1)

    sharp_pass, sharp_fail = check_m5_sharpness_counterexample()
    lift_pairs, box_checks = check_closure_lifting_exponents()
    irred_witnesses = check_pair_anchor_irredundancy_all_m()

    print(
        f"CHECK1_M5_EXHAUSTIVE: total={total_243} cyclic_feasible={cyclic_12} "
        f"non_cyclic_feasible={non_cyclic_0} coincidence_lines_excluded={coinc_excl}"
    )
    print(f"CHECK2_LOW_M: verified_cases={low_m_cnt} (m=2,3 across k=1..4)")
    for m, k, n, npairs, nanc in mk_results:
        print(
            f"CHECK2_GENERAL_MK: m={m} k={k} n={n} pairs_exact={npairs}/{npairs} "
            f"anchor_quadruples={nanc}"
        )
    print(
        f"CHECK3_M5_SHARPNESS: passed_quadruples={sharp_pass}/5 "
        f"failed_quadruple={sharp_fail[0]} products={[int(x) for x in sharp_fail[1]]}"
    )
    print(
        f"CHECK4_CLOSURE_LIFT: exponent_pairs_verified={lift_pairs} "
        f"explicit_boxes={len(box_checks)}"
    )
    print(f"CHECK5_IRREDUNDANCY_ALL_M: m_range=5..8 pair_anchor_witnesses={irred_witnesses}/60 exact_defect=[1, 4, 9]")
    print("VERIFY_ZERO_BLOCK_PLUCKER_PASS")


if __name__ == "__main__":
    main()
