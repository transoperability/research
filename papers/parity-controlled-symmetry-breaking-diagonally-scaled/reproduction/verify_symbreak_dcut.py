#!/usr/bin/env python3
"""
Exact 5-ZERO pure-rational verification for:
  "Parity-Controlled Symmetry Breaking in Diagonally Scaled Cut Cones"

Zero floating-point literals, zero float() calls, zero assert statements,
strict standard-library allow-list only (fractions, hashlib, json, sys).
"""

import hashlib
import json
import sys
from fractions import Fraction


def check(cond, msg):
    if not cond:
        sys.stderr.write("VERIFICATION_FAILURE: " + msg + "\n")
        sys.exit(1)


def build_M_p2(p, a, b):
    """Build the (p+2)x(p+2) S_p x S_2-invariant matrix M_{p,2}(a, b)."""
    n = p + 2
    M = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if i < p and j < p:
                M[i][j] = a
            elif i >= p and j >= p:
                M[i][j] = b
            else:
                M[i][j] = Fraction(1)
    return M


def exact_inertia_symmetric(mat):
    """Exact Sylvester inertia (n_pos, n_neg, n_zero) via rational congruence."""
    n = len(mat)
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    pos = 0
    neg = 0
    zero = 0
    k = 0
    while k < n:
        # Look for a nonzero diagonal entry from k..n-1
        piv = -1
        for i in range(k, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv != -1:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for r in range(n):
                    A[r][k], A[r][piv] = A[r][piv], A[r][k]
            d = A[k][k]
            if d > 0:
                pos += 1
            else:
                neg += 1
            col = [A[i][k] for i in range(n)]
            for i in range(k + 1, n):
                ci = col[i]
                if ci != 0:
                    factor = ci / d
                    for j in range(k + 1, n):
                        A[i][j] -= factor * col[j]
            for i in range(k + 1, n):
                A[i][k] = Fraction(0)
                A[k][i] = Fraction(0)
            k += 1
        else:
            # Look for a nonzero off-diagonal entry in the remaining submatrix
            found = None
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        found = (i, j)
                        break
                if found is not None:
                    break
            if found is None:
                zero += (n - k)
                break
            p1, p2 = found
            # Swap p1 -> k, p2 -> k+1
            if p1 != k:
                A[k], A[p1] = A[p1], A[k]
                for r in range(n):
                    A[r][k], A[r][p1] = A[r][p1], A[r][k]
            if p2 != k + 1:
                A[k + 1], A[p2] = A[p2], A[k + 1]
                for r in range(n):
                    A[r][k + 1], A[r][p2] = A[r][p2], A[r][k + 1]
            # 2x2 hyperbolic pivot [[0, e], [e, 0]] has inertia (1, 1, 0)
            e = A[k][k + 1]
            pos += 1
            neg += 1
            col0 = [A[i][k] for i in range(n)]
            col1 = [A[i][k + 1] for i in range(n)]
            for i in range(k + 2, n):
                u0 = col0[i] / e
                u1 = col1[i] / e
                for j in range(k + 2, n):
                    A[i][j] -= u1 * col0[j] + u0 * col1[j]
            for i in range(k + 2, n):
                A[i][k] = Fraction(0)
                A[k][i] = Fraction(0)
                A[i][k + 1] = Fraction(0)
                A[k + 1][i] = Fraction(0)
            k += 2
    return (pos, neg, zero)


def scale_congruence(M, d):
    """Compute D^{-1} M D^{-1} in exact rational arithmetic."""
    n = len(M)
    return [[M[i][j] / (d[i] * d[j]) for j in range(n)] for i in range(n)]


def verify_cut_decomposition(C, cut_terms):
    """Verify C == sum(w * delta(S)) with all w >= 0."""
    n = len(C)
    recon = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for w, S in cut_terms:
        check(w >= 0, "Negative cut weight")
        Sset = set(S)
        for i in range(n):
            for j in range(n):
                if (i in Sset) != (j in Sset):
                    recon[i][j] += w
    for i in range(n):
        for j in range(n):
            check(recon[i][j] == C[i][j], "Cut reconstruction mismatch at (%d,%d)" % (i, j))


def verify_theorem1_symmetric_threshold():
    """Verify exact parity dichotomy for DCUT_{p+2}^{sym} across p = 3..12."""
    even_cases = 0
    odd_feasible_cases = 0
    odd_obstruction_cases = 0
    for p in range(3, 13):
        lor_bound = Fraction(2 * p, p - 1)
        if p % 2 == 0:
            u_sym = lor_bound
        else:
            u_sym = Fraction(2 * (p + 1), p)
        # Check exact 2-type symmetric decomposition at t = b/2 for several (a, b) with ab <= u_sym
        for num_frac in [Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]:
            u = u_sym * num_frac
            a = Fraction(p, p - 1)
            b = u / a
            M = build_M_p2(p, a, b)
            n_pos, n_neg, n_zero = exact_inertia_symmetric(M)
            check(n_pos == 1, "Expected Lorentzian inertia for p=%d, u=%s" % (p, u))
            if u == lor_bound:
                check(n_zero == 1 and n_neg == p, "Expected boundary inertia (1,p,1) at p=%d" % p)
            else:
                check(n_zero == 0 and n_neg == p + 1, "Expected interior inertia (1,p+1,0) at p=%d" % p)

            # Symmetric scaling t = b/2: C = (a, 4/b, 2/b) = (4/b) * (lam * T_{(r,1)} + (1-lam) * T_{(0,1)})
            t = b / 2
            r = p // 2
            cA_r1 = Fraction(2 * r * (p - r), p * (p - 1))
            check(cA_r1 * Fraction(4) == u_sym, "Symmetrized cut T_{(r,1)} formula mismatch")
            lam = u / u_sym
            check(Fraction(0) <= lam <= Fraction(1), "Convex weight out of [0,1]")
            # Verify exact entries of (4/b) * (lam * T_{(r,1)} + (1-lam) * T_{(0,1)})
            cA = (Fraction(4) / b) * (lam * cA_r1)
            cB = (Fraction(4) / b) * Fraction(1)
            cAB = (Fraction(4) / b) * Fraction(1, 2)
            check(cA == a and cB == b / (t * t) and cAB == Fraction(1) / t, "2-type symmetric formula mismatch")
            if p % 2 == 0:
                even_cases += 1
            else:
                odd_feasible_cases += 1

        # For odd p = 2m+1, verify exact hypermetric obstruction on the entire gap (2(p+1)/p, 2p/(p-1)]
        if p % 2 == 1:
            m = (p - 1) // 2
            gap = lor_bound - u_sym
            check(gap == Fraction(2, p * (p - 1)), "Exact gap width mismatch")
            for frac_in_gap in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]:
                u = u_sym + gap * frac_in_gap
                a = Fraction(p, p - 1)
                b = u / a
                # Check Lorentzian inertia
                M = build_M_p2(p, a, b)
                n_pos, n_neg, n_zero = exact_inertia_symmetric(M)
                check(n_pos == 1, "Gap witness must be Lorentzian")
                # Check metric interval [b/2, 2/a] is nonempty (ab <= 4)
                t_lo = b / 2
                t_hi = Fraction(2) / a
                check(t_lo <= t_hi, "Symmetric metric interval must be nonempty")
                # Quadratic q(t) = C(p,2)*a*t^2 - 2*p*m*t + m^2*b = (p*m*a)*t^2 - 2*p*m*t + m^2*b
                # Since a*p*m > 0, q(t) is strictly convex. Its vertex is t_v = 1/a.
                # Note t_lo = b/2 = u/(2a) > (2(p+1)/p)/(2a) = (p+1)/(p*a) > 1/a = t_v!
                # Therefore q(t) is strictly increasing on [t_lo, infinity), so min_{t >= t_lo} q(t) = q(t_lo)!
                t_v = Fraction(1) / a
                check(t_lo > t_v, "Lower bound t_lo must exceed quadratic vertex t_v")
                q_lo = Fraction(p * (p - 1), 2) * a * t_lo * t_lo - Fraction(2 * p * m) * t_lo + Fraction(m * m) * b
                # Algebraic identity: q(b/2) = (p*m*b/4) * (u - 2(p+1)/p) * ... wait: let's check exact identity!
                # q(b/2) = (p*m/4)*(a*b^2) - p*m*b + m^2*b = (m*b/4)*(p*u - 4*p + 4*m) = (m*b/4)*(p*u - 2*(p+1))!
                expected_q_lo = Fraction(m, 4) * b * (p * u - Fraction(2 * (p + 1)))
                check(q_lo == expected_q_lo, "q(b/2) algebraic identity mismatch")
                check(q_lo > 0, "Expected strictly positive hypermetric violation at t_lo")
                odd_obstruction_cases += 1

    return {
        "even_cases": even_cases,
        "odd_feasible_cases": odd_feasible_cases,
        "odd_obstruction_cases": odd_obstruction_cases,
    }


def verify_theorem2_symbreak_rescue():
    """Verify universal (p+1)-cut symmetry-breaking rescue for all p = 3..12."""
    rescue_cases = 0
    boundary_p_cut_cases = 0
    for p in range(3, 13):
        lor_bound = Fraction(2 * p, p - 1)
        # Test interior and boundary points in (2, lor_bound]
        test_u = [
            Fraction(2) + (lor_bound - Fraction(2)) * Fraction(1, 3),
            Fraction(2) + (lor_bound - Fraction(2)) * Fraction(2, 3),
            lor_bound,
        ]
        for u in test_u:
            for a in [Fraction(p, p - 1), Fraction(3, 2)]:
                b = u / a
                M = build_M_p2(p, a, b)
                t1 = Fraction(2) / a
                t2 = b - t1
                check(t1 > 0 and t2 > 0, "Positive scaling weights required")
                d = [Fraction(1) for _ in range(p)] + [t1, t2]
                C = scale_congruence(M, d)
                w1 = a / 2
                w2 = a * (Fraction(2 * p) - Fraction(p - 1) * u) / (Fraction(2) * (u - Fraction(2)))
                check(w1 > 0 and w2 >= 0, "Cut weights must be nonnegative")
                cut_terms = [(w1, [k, p + 1]) for k in range(p)]
                if w2 > 0:
                    cut_terms.append((w2, [p + 1]))
                else:
                    boundary_p_cut_cases += 1
                verify_cut_decomposition(C, cut_terms)
                rescue_cases += 1
    return {
        "rescue_cases": rescue_cases,
        "boundary_p_cut_cases": boundary_p_cut_cases,
    }


def verify_theorem3_spherical_norm_deficit():
    """Verify 2 H_b(D^{-1} S D^{-1}) = (sum b_i x_i)^2 - ||sum b_i x_i e_i||^2 over Q."""
    norm_cases = 0
    for p in [3, 5, 7, 9, 11]:
        m = (p - 1) // 2
        # Gram matrix G of generalized p-bipyramid:
        # G_ii = 1; G_ij = -1/(p-1) for i != j in A; G_{p,p+1} = -1; G_{A,B} = 0.
        n = p + 2
        G = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            G[i][i] = Fraction(1)
        for i in range(p):
            for j in range(p):
                if i != j:
                    G[i][j] = Fraction(-1, p - 1)
        G[p][p + 1] = Fraction(-1)
        G[p + 1][p] = Fraction(-1)
        # S_ij = 1 - G_ij is exactly M_{p,2}(p/(p-1), 2)
        S = [[Fraction(1) - G[i][j] for j in range(n)] for i in range(n)]
        M_ref = build_M_p2(p, Fraction(p, p - 1), Fraction(2))
        check(S == M_ref, "Spherical bipyramid matrix mismatch at p=%d" % p)

        b_vec = [Fraction(1) for _ in range(p)] + [Fraction(-m), Fraction(-m)]
        check(sum(b_vec) == Fraction(1), "Hypermetric sum must equal 1")

        # Test both symmetric x = (1,..,1, 1, 1) and symmetry-breaking x = (1,..,1, a/2, 1/(b - 2/a))
        a = Fraction(p, p - 1)
        b_val = Fraction(2)
        x_sym = [Fraction(1) for _ in range(n)]
        x_sb = [Fraction(1) for _ in range(p)] + [a / 2, Fraction(1) / (b_val - Fraction(2) / a)]

        for label, x in [("sym", x_sym), ("sb", x_sb)]:
            # Compute 2 H_b(D^{-1} S D^{-1}) directly = sum_{i,j} b_i b_j x_i x_j S_ij
            lhs = Fraction(0)
            for i in range(n):
                for j in range(n):
                    lhs += b_vec[i] * b_vec[j] * x[i] * x[j] * S[i][j]
            # Compute (sum b_i x_i)^2 - (b*x)^T G (b*x)
            bx = [b_vec[i] * x[i] for i in range(n)]
            s_bx = sum(bx)
            norm_sq = Fraction(0)
            for i in range(n):
                for j in range(n):
                    norm_sq += bx[i] * bx[j] * G[i][j]
            rhs = s_bx * s_bx - norm_sq
            check(lhs == rhs, "Spherical norm-deficit identity mismatch at p=%d (%s)" % (p, label))
            if label == "sym":
                check(norm_sq == Fraction(0) and lhs == Fraction(1), "Symmetric bipyramid norm must vanish with 2H_b=1")
            else:
                check(norm_sq > Fraction(0) and lhs <= Fraction(0), "Symmetry-breaking bipyramid must achieve 2H_b <= 0")
                if p == 3:
                    check(lhs == Fraction(0), "At p=3 symmetry-breaking bipyramid hits exact facet 2H_b=0")
                else:
                    check(lhs < Fraction(0), "At odd p>=5 symmetry-breaking bipyramid achieves strict 2H_b<0")
            norm_cases += 1
    return {"norm_cases": norm_cases}


def main():
    r1 = verify_theorem1_symmetric_threshold()
    r2 = verify_theorem2_symbreak_rescue()
    r3 = verify_theorem3_spherical_norm_deficit()
    summary = {
        "theorem1_parity_dichotomy": r1,
        "theorem2_symbreak_rescue": r2,
        "theorem3_spherical_norm_deficit": r3,
        "status": "ALL_CERTIFIED_EXACT_5ZERO",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("SUMMARY=" + payload)
    print("VERIFICATION_SHA256=" + digest)


if __name__ == "__main__":
    main()
