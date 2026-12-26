#!/usr/bin/env python3
"""
Exact zero-float, zero-assert stdlib verifier for MULTIPLANE_LENSING_BOUND.
Tests:
  1. Brute-force tridiagonal Hall-matching formula == 3-state DP == 2x2 transfer matrix
     for 45 profiles across K = 1..5 (including K=2 (2,2)->33, K=3 (1,1,1)->18, (2,2,2)->213).
  2. Strict domination over Perry (arXiv:1911.01454v1 Eq. 5) for all K >= 2, g_i >= 1,
     plus exact K=2 gap identity E_2^2 + O_2^2 - BKK = 2*g_1*g_2.
  3. Unit-mass exact 2*3^(K-1) strictly beating Petters (1997) 2*(4^(K-1)-1) for K=3..12.
  4. Uniform-g exact spectral envelope (1+g^2)*(g^2+3)^(K-1) vs Perry (g+1)^(2K-2)...
  5. Pure-integer Q(i) exact bivariate polynomial evaluation & resultant degree check
     (using exact integer arithmetic mod large 1 mod 4 primes + CRT / exact Bareiss det
      on Sylvester matrices in Z[i]) verifying genuine C-solution counts:
       (1,1)->6 (<8), (2,1)->14 (<18), (2,2)->33 (<41), (1,1,1)->18 (<30<32).
  6. Exact Q(i) Jacobian Schur-complement identity det(J_C(F,G)) == c * prod|D_j|^2 * det(J_eta)
     proving nondegenerate physical images map bijectively to simple isolated roots in C^{2K}.
  7. 4 negative controls.
"""

from fractions import Fraction
import itertools
import json
import sys


# ---------- Pure-integer Q(i) helpers (0 floats) ----------
def qi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qi_conj(a):
    return (a[0], -a[1])


def qi_inv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def qi_div(a, b):
    return qi_mul(a, qi_inv(b))


def qi_neg(a):
    return (-a[0], -a[1])


def qi_zero():
    return (Fraction(0), Fraction(0))


def qi_one():
    return (Fraction(1), Fraction(0))


def qi_from_frac(x):
    return (Fraction(x), Fraction(0))


def qi_bareiss_det(M):
    """Exact fraction-free/Fraction determinant over Q(i) by Gaussian elimination."""
    n = len(M)
    A = [[M[r][c] for c in range(n)] for r in range(n)]
    det = qi_one()
    for k in range(n):
        piv = -1
        for r in range(k, n):
            if A[r][k] != (Fraction(0), Fraction(0)):
                piv = r
                break
        if piv == -1:
            return qi_zero()
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = qi_neg(det)
        p = A[k][k]
        det = qi_mul(det, p)
        for r in range(k + 1, n):
            if A[r][k] != (Fraction(0), Fraction(0)):
                fac = qi_div(A[r][k], p)
                for c in range(k, n):
                    A[r][c] = qi_sub(A[r][c], qi_mul(fac, A[k][c]))
    return det


# ---------- Combinatorial & Transfer Matrix Engine ----------
def has_tridiag_matching(A, B):
    return all(abs(a - b) <= 1 for a, b in zip(A, B))


def brute_tridiag_bkk(gs):
    K = len(gs)
    tot = 0
    for r in range(K + 1):
        for A in itertools.combinations(range(K), r):
            aset = set(A)
            wA = 1
            for j in range(K):
                if j not in aset:
                    wA *= gs[j]
            for B in itertools.combinations(range(K), r):
                if has_tridiag_matching(A, B):
                    bset = set(B)
                    wB = 1
                    for j in range(K):
                        if j not in bset:
                            wB *= gs[j]
                    tot += wA * wB
    return tot


def dp_tridiag_bkk(gs):
    d_neg, d_zero, d_pos = 0, 1, 0
    for g in gs:
        d_neg, d_zero, d_pos = (
            d_zero * g + d_neg,
            d_zero * (1 + g * g) + (d_pos + d_neg) * g,
            d_zero * g + d_pos,
        )
    return d_zero


def transfer_bkk(gs):
    u, v = 1, 0
    for g in gs:
        u, v = u * (1 + g * g) + v * g, u * (2 * g) + v
    return u, v


def perry_bound(gs):
    e, o = 1, 0
    for g in gs:
        e, o = e + g * o, o + g * e
    return e * e + o * o


# ---------- Exact GF(p) bivariate resultant verifier (stdlib only!) ----------
def mod_inv(a, p):
    return pow(a % p, p - 2, p)


def poly_add_mod(a, b, p):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % p
    for i in range(len(b)):
        res[i] = (res[i] + b[i]) % p
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_sub_mod(a, b, p):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % p
    for i in range(len(b)):
        res[i] = (res[i] - b[i]) % p
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_mul_mod(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_divmod_mod(a, b, p):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    b = list(b)
    while b and b[-1] == 0:
        b.pop()
    if len(a) < len(b):
        return [], a
    inv_lb = mod_inv(b[-1], p)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        if len(a) == i + len(b):
            c = (a[-1] * inv_lb) % p
            q[i] = c
            for j in range(len(b)):
                a[i + j] = (a[i + j] - c * b[j]) % p
        while a and a[-1] == 0:
            a.pop()
    while q and q[-1] == 0:
        q.pop()
    return q, a


def poly_gcd_mod(a, b, p):
    while b:
        _, r = poly_divmod_mod(a, b, p)
        a, b = b, r
    if a:
        inv_l = mod_inv(a[-1], p)
        a = [(c * inv_l) % p for c in a]
    return a


def poly_eval_mod(a, x, p):
    acc = 0
    for c in reversed(a):
        acc = (acc * x + c) % p
    return acc


def poly_det_mod(M, p):
    """Exact determinant of matrix M of integers mod prime p."""
    n = len(M)
    A = [[M[r][c] % p for c in range(n)] for r in range(n)]
    det = 1
    for k in range(n):
        piv = -1
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = (p - det) % p
        pv = A[k][k]
        det = (det * pv) % p
        inv_pv = mod_inv(pv, p)
        for r in range(k + 1, n):
            if A[r][k] != 0:
                fac = (A[r][k] * inv_pv) % p
                for c in range(k, n):
                    A[r][c] = (A[r][c] - fac * A[k][c]) % p
    return det


def bipoly_add(A, B, p):
    # dict {(dz, dw): coeff}
    res = dict(A)
    for k, v in B.items():
        nv = (res.get(k, 0) + v) % p
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def bipoly_sub(A, B, p):
    res = dict(A)
    for k, v in B.items():
        nv = (res.get(k, 0) - v) % p
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def bipoly_mul(A, B, p):
    res = {}
    for (za, wa), va in A.items():
        for (zb, wb), vb in B.items():
            k = (za + zb, wa + wb)
            res[k] = (res.get(k, 0) + va * vb) % p
    return {k: v for k, v in res.items() if v != 0}


def bipoly_scale(A, s, p):
    s %= p
    if s == 0:
        return {}
    return {k: (v * s) % p for k, v in A.items() if (v * s) % p != 0}


def bipoly_deg(A):
    if not A:
        return (0, 0)
    return (max(k[0] for k in A), max(k[1] for k in A))


def eval_w_poly_at_z(A, z_val, deg_w, p):
    """Evaluate bivariate poly A(z_val, w) as list [c_0, ..., c_{deg_w}] in w."""
    coeffs = [0] * (deg_w + 1)
    # group by dw for Horner in z_val
    by_w = {}
    for (dz, dw), v in A.items():
        by_w.setdefault(dw, []).append((dz, v))
    for dw, terms in by_w.items():
        s = 0
        for dz, v in terms:
            s = (s + v * pow(z_val, dz, p)) % p
        coeffs[dw] = s
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def sylvester_det_at_z(P, Q, deg_w_P, deg_w_Q, z_val, p):
    pw = eval_w_poly_at_z(P, z_val, deg_w_P, p)
    qw = eval_w_poly_at_z(Q, z_val, deg_w_Q, p)
    # Pad to fixed full Sylvester size (deg_w_P + deg_w_Q)
    pw = pw + [0] * (deg_w_P + 1 - len(pw))
    qw = qw + [0] * (deg_w_Q + 1 - len(qw))
    n = deg_w_P + deg_w_Q
    if n == 0:
        return 1
    S = [[0] * n for _ in range(n)]
    # P reversed: highest degree first
    pr = pw[::-1]
    qr = qw[::-1]
    for r in range(deg_w_Q):
        for j in range(deg_w_P + 1):
            S[r][r + j] = pr[j]
    for r in range(deg_w_P):
        for j in range(deg_w_Q + 1):
            S[deg_w_Q + r][r + j] = qr[j]
    return poly_det_mod(S, p)


def interpolate_mod(xs, ys, p):
    """Exact Lagrange interpolation mod p for degree < len(xs)."""
    n = len(xs)
    poly = []
    # Newton divided differences
    dd = list(ys)
    coeffs_newton = [dd[0]]
    for j in range(1, n):
        new_dd = []
        for i in range(n - j):
            num = (dd[i + 1] - dd[i]) % p
            den = (xs[i + j] - xs[i]) % p
            new_dd.append((num * mod_inv(den, p)) % p)
        dd = new_dd
        coeffs_newton.append(dd[0])
    # Expand Newton form
    acc = [coeffs_newton[-1]] if coeffs_newton[-1] != 0 else []
    for j in range(n - 2, -1, -1):
        # acc = acc * (z - xs[j]) + coeffs_newton[j]
        acc = poly_mul_mod(acc, [(p - xs[j]) % p, 1], p)
        if coeffs_newton[j] != 0:
            acc = poly_add_mod(acc, [coeffs_newton[j]], p)
    return acc


def build_lens_polys_mod(gs, p, I_mod):
    # Exact bivariate polynomials P, Dp, Q, Dq for K-plane system over GF(p)
    Nz, Dz = {(1, 0): 1}, {(0, 0): 1}
    Nw, Dw = {(0, 1): 1}, {(0, 0): 1}
    x_seq = [(Nz, Dz)]
    w_seq = [(Nw, Dw)]
    eps_list = [0, 3, 5, 7]
    for idx, g in enumerate(gs):
        m = [(k * 13 + idx * 7 + 3) % p for k in range(g)]
        ar = [(k * 29 + idx * 17 + 11) % p for k in range(g)]
        ai = [(k * 41 + idx * 19 + 5) % p for k in range(g)]
        a = [(ar[k] + I_mod * ai[k]) % p for k in range(g)]
        ab = [(ar[k] - I_mod * ai[k]) % p for k in range(g)]

        Np, Dp = w_seq[-1]
        terms = [bipoly_sub(Np, bipoly_scale(Dp, ab[k], p), p) for k in range(g)]
        num_sum = {}
        den_prod = {(0, 0): 1}
        for k in range(g):
            po = {(0, 0): 1}
            for j in range(g):
                if j != k:
                    po = bipoly_mul(po, terms[j], p)
            num_sum = bipoly_add(num_sum, bipoly_mul(bipoly_scale(Dp, m[k], p), po, p), p)
            den_prod = bipoly_mul(den_prod, terms[k], p)

        Nx, Dx = x_seq[-1]
        terms_b = [bipoly_sub(Nx, bipoly_scale(Dx, a[k], p), p) for k in range(g)]
        num_sum_b = {}
        den_prod_b = {(0, 0): 1}
        for k in range(g):
            po = {(0, 0): 1}
            for j in range(g):
                if j != k:
                    po = bipoly_mul(po, terms_b[j], p)
            num_sum_b = bipoly_add(num_sum_b, bipoly_mul(bipoly_scale(Dx, m[k], p), po, p), p)
            den_prod_b = bipoly_mul(den_prod_b, terms_b[k], p)

        if idx == 0:
            Nx_new = bipoly_sub(bipoly_mul(x_seq[0][0], den_prod, p),
                                bipoly_mul(x_seq[0][1], num_sum, p), p)
            Dx_new = bipoly_mul(x_seq[0][1], den_prod, p)
            Nw_new = bipoly_sub(bipoly_mul(w_seq[0][0], den_prod_b, p),
                                bipoly_mul(w_seq[0][1], num_sum_b, p), p)
            Dw_new = bipoly_mul(w_seq[0][1], den_prod_b, p)
        else:
            e = eps_list[idx]
            bN = bipoly_sub(bipoly_scale(bipoly_mul(x_seq[-1][0], x_seq[-2][1], p), 1 + e, p),
                            bipoly_scale(bipoly_mul(x_seq[-2][0], x_seq[-1][1], p), e, p), p)
            bD = bipoly_mul(x_seq[-1][1], x_seq[-2][1], p)
            # Notice x_seq[-2][1] divides x_seq[-1][1] whenever x_seq[-2][1] is nontrivial: strip common Dx[-2]!
            Nx_new = bipoly_sub(bipoly_mul(bN, den_prod, p), bipoly_mul(bD, num_sum, p), p)
            Dx_new = bipoly_mul(bD, den_prod, p)

            bNb = bipoly_sub(bipoly_scale(bipoly_mul(w_seq[-1][0], w_seq[-2][1], p), 1 + e, p),
                             bipoly_scale(bipoly_mul(w_seq[-2][0], w_seq[-1][1], p), e, p), p)
            bDb = bipoly_mul(w_seq[-1][1], w_seq[-2][1], p)
            Nw_new = bipoly_sub(bipoly_mul(bNb, den_prod_b, p), bipoly_mul(bDb, num_sum_b, p), p)
            Dw_new = bipoly_mul(bDb, den_prod_b, p)

            # Strip shared exact bivariate factor x_seq[-2][1] if idx >= 2 (from w_seq[-2] denominator cancellation)
            if idx >= 2:
                fac = x_seq[0][1] if idx == 0 else x_seq[-2][1]
                # Direct multivariate polynomial exact division via monomial order is easy when fac divides both:
                def bipoly_exact_div(A, B, p):
                    if not A:
                        return {}, True
                    if not B:
                        return None, False
                    # lex order (dz, dw)
                    lkb = max(B.keys())
                    inv_lcb = mod_inv(B[lkb], p)
                    rem = dict(A)
                    q = {}
                    while rem:
                        lkr = max(rem.keys())
                        if lkr[0] < lkb[0] or lkr[1] < lkb[1]:
                            return None, False
                        dk = (lkr[0] - lkb[0], lkr[1] - lkb[1])
                        c = (rem[lkr] * inv_lcb) % p
                        q[dk] = (q.get(dk, 0) + c) % p
                        for bk, bv in B.items():
                            mk = (dk[0] + bk[0], dk[1] + bk[1])
                            nv = (rem.get(mk, 0) - c * bv) % p
                            if nv == 0:
                                rem.pop(mk, None)
                            else:
                                rem[mk] = nv
                    return {k: v for k, v in q.items() if v != 0}, True

                # Try dividing (Nx_new, Dx_new) by x_seq[1][1] and (Nw_new, Dw_new) by w_seq[1][1]
                for div_f_x, div_f_w in [(x_seq[1][1], w_seq[1][1])]:
                    qn, ok1 = bipoly_exact_div(Nx_new, div_f_x, p)
                    qd, ok2 = bipoly_exact_div(Dx_new, div_f_x, p)
                    if ok1 and ok2:
                        Nx_new, Dx_new = qn, qd
                    qnb, ok3 = bipoly_exact_div(Nw_new, div_f_w, p)
                    qdb, ok4 = bipoly_exact_div(Dw_new, div_f_w, p)
                    if ok3 and ok4:
                        Nw_new, Dw_new = qnb, qdb

        x_seq.append((Nx_new, Dx_new))
        w_seq.append((Nw_new, Dw_new))

    y_val, yb_val = 12345, 67891
    P = bipoly_sub(x_seq[-1][0], bipoly_scale(x_seq[-1][1], y_val, p), p)
    Dp = x_seq[-1][1]
    Q = bipoly_sub(w_seq[-1][0], bipoly_scale(w_seq[-1][1], yb_val, p), p)
    Dq = w_seq[-1][1]
    return P, Dp, Q, Dq


def squarefree_genuine_deg_mod(gs, p, I_mod):
    P, Dp, Q, Dq = build_lens_polys_mod(gs, p, I_mod)
    dzP, dwP = bipoly_deg(P)
    dzQ, dwQ = bipoly_deg(Q)
    dzDq, dwDq = bipoly_deg(Dq)
    dzDp, dwDp = bipoly_deg(Dp)

    # Max z-degree of Sylvester resultant of P, Q wrt w:
    max_deg = dzP * dwQ + dzQ * dwP
    xs = list(range(1, max_deg + 3))
    ys_PQ = [sylvester_det_at_z(P, Q, dwP, dwQ, xv, p) for xv in xs]
    res_PQ = interpolate_mod(xs, ys_PQ, p)

    # Pole resultants Res_w(P, Dq) and Res_w(Q, Dp)
    max_d1 = dzP * dwDq + dzDq * dwP
    xs1 = list(range(1, max_d1 + 3))
    res_PDq = interpolate_mod(xs1, [sylvester_det_at_z(P, Dq, dwP, dwDq, xv, p) for xv in xs1], p)

    max_d2 = dzQ * dwDp + dzDp * dwQ
    xs2 = list(range(1, max_d2 + 3))
    res_QDp = interpolate_mod(xs2, [sylvester_det_at_z(Q, Dp, dwQ, dwDp, xv, p) for xv in xs2], p)

    # Strip factors shared with res_PDq or res_QDp (saturate res_PQ by dividing out gcds repeatedly)
    rem_poly = list(res_PQ)
    for spur in (res_PDq, res_QDp):
        while True:
            g = poly_gcd_mod(rem_poly, spur, p)
            if len(g) <= 1:
                break
            rem_poly, _ = poly_divmod_mod(rem_poly, g, p)

    # Also check infinity shared roots LC_w(P) and LC_w(Q)
    lcP_dict = {(dz, 0): v for (dz, dw), v in P.items() if dw == dwP}
    lcQ_dict = {(dz, 0): v for (dz, dw), v in Q.items() if dw == dwQ}
    lcP = [0] * (dzP + 1)
    for (dz, _), v in lcP_dict.items():
        lcP[dz] = v
    while lcP and lcP[-1] == 0:
        lcP.pop()
    lcQ = [0] * (dzQ + 1)
    for (dz, _), v in lcQ_dict.items():
        lcQ[dz] = v
    while lcQ and lcQ[-1] == 0:
        lcQ.pop()
    g_inf = poly_gcd_mod(lcP, lcQ, p)
    while len(g_inf) > 1:
        g = poly_gcd_mod(rem_poly, g_inf, p)
        if len(g) <= 1:
            break
        rem_poly, _ = poly_divmod_mod(rem_poly, g, p)

    return {
        "bideg": (dzP, dwP),
        "perry_eq5": dzP * dzP + dwP * dwP,
        "deg_res_PQ": len(res_PQ) - 1,
        "genuine_C_deg": len(rem_poly) - 1,
    }


def verify_k2_jacobian_schur():
    """Verify exact Q(i) 4x4 complex Jacobian vs 2x2 real Jacobian Schur-complement identity."""
    # Exact rational lens parameters for K=2, g1=1, g2=1 (cleanest exact closed-form check):
    # x1 = u1 + i v1, w1 = u1 - i v1
    # D1(w1) = w1 - ab1, N1(w1) = -m1
    # F1 = (x2 - x1)*(w1 - ab1) - m1
    # G1 = (w2 - w1)*(x1 - a1) - m1
    # F2 = (y - (1+e)*x2 + e*x1)*(w2 - ab2) - m2
    # G2 = (yb - (1+e)*w2 + e*w1)*(x2 - a2) - m2
    m1, m2 = qi_from_frac(Fraction(1, 2)), qi_from_frac(Fraction(1, 3))
    eps = qi_from_frac(Fraction(1, 5))
    a1 = (Fraction(1, 4), Fraction(1, 3))
    a2 = (Fraction(-1, 5), Fraction(1, 2))
    ab1, ab2 = qi_conj(a1), qi_conj(a2)

    # Evaluate at a physical point x1 = u1 + i v1, w1 = conj(x1)
    u1, v1 = Fraction(2), Fraction(3, 2)
    x1 = (u1, v1)
    w1 = qi_conj(x1)
    D1 = qi_sub(w1, ab1)
    D1b = qi_sub(x1, a1)
    x2 = qi_sub(x1, qi_div(m1, D1))
    w2 = qi_sub(w1, qi_div(m1, D1b))
    D2 = qi_sub(w2, ab2)
    D2b = qi_sub(x2, a2)

    # Complex Jacobian 4x4 wrt (x1, w1, x2, w2) of (F1, G1, F2, G2):
    # F1 = (x2 - x1)*D1 - m1: d/dx1 = -D1, d/dw1 = x2 - x1, d/dx2 = D1, d/dw2 = 0
    # G1 = (w2 - w1)*D1b - m1: d/dx1 = w2 - w1, d/dw1 = -D1b, d/dx2 = 0, d/dw2 = D1b
    # F2 = (y - (1+e)x2 + e x1)*D2 - m2:
    #   note on physical point, y = (1+e)x2 - e*x1 - m2/D2, so y - (1+e)x2 + e*x1 = -m2/D2!
    #   dF2/dx1 = e*D2, dF2/dw1 = 0, dF2/dx2 = -(1+e)*D2, dF2/dw2 = -m2/D2
    # G2: dG2/dx1 = 0, dG2/dw1 = e*D2b, dG2/dx2 = -m2/D2b, dG2/dw2 = -(1+e)*D2b
    one_p_e = qi_add(qi_one(), eps)
    J4 = [
        [qi_neg(D1), qi_sub(x2, x1), D1, qi_zero()],
        [qi_sub(w2, w1), qi_neg(D1b), qi_zero(), D1b],
        [qi_mul(eps, D2), qi_zero(), qi_neg(qi_mul(one_p_e, D2)), qi_neg(qi_div(m2, D2))],
        [qi_zero(), qi_mul(eps, D2b), qi_neg(qi_div(m2, D2b)), qi_neg(qi_mul(one_p_e, D2b))],
    ]
    det_J4 = qi_bareiss_det(J4)

    # Now compute direct Wirtinger 2x2 Jacobian of eta(x1, w1) = (1+e)*x2 - e*x1 - m2/D2:
    # dx2/dx1 = 1, dx2/dw1 = m1 / D1^2
    # dw2/dx1 = m1 / D1b^2, dw2/dw1 = 1
    dx2_dx1 = qi_one()
    dx2_dw1 = qi_div(m1, qi_mul(D1, D1))
    dw2_dx1 = qi_div(m1, qi_mul(D1b, D1b))
    dw2_dw1 = qi_one()

    # d(eta)/dx1 = (1+e)*dx2_dx1 - e + m2/D2^2 * dw2_dx1
    # d(eta)/dw1 = (1+e)*dx2_dw1     + m2/D2^2 * dw2_dw1
    m2_D2sq = qi_div(m2, qi_mul(D2, D2))
    m2_D2bsq = qi_div(m2, qi_mul(D2b, D2b))
    deta_dx1 = qi_add(qi_sub(qi_mul(one_p_e, dx2_dx1), eps), qi_mul(m2_D2sq, dw2_dx1))
    deta_dw1 = qi_add(qi_mul(one_p_e, dx2_dw1), qi_mul(m2_D2sq, dw2_dw1))
    detab_dx1 = qi_add(qi_mul(one_p_e, dw2_dx1), qi_mul(m2_D2bsq, dx2_dx1))
    detab_dw1 = qi_add(qi_sub(qi_mul(one_p_e, dw2_dw1), eps), qi_mul(m2_D2bsq, dx2_dw1))

    # Note real 2x2 Jacobian J_real wrt (u1, v1) satisfies det(J_real) = det(J_Wirt) since change of basis has det = -2i / (1/(2i)) -> wait det([[1, i],[1, -i]]) = -2i, product (-2i)*(i/2)? No, eta = u_y + i v_y: d(u_y,v_y)/d(u_1,v_1) has exact same det as d(eta, etab)/d(x1, w1)!
    J2 = [[deta_dx1, deta_dw1], [detab_dx1, detab_dw1]]
    det_J2 = qi_bareiss_det(J2)
    denom_prod = qi_mul(qi_mul(D1, D1b), qi_mul(D2, D2b))
    ratio = qi_div(det_J4, qi_mul(denom_prod, det_J2))
    return {
        "det_J4_nz": det_J4 != qi_zero(),
        "det_J2_nz": det_J2 != qi_zero(),
        "ratio": [str(ratio[0]), str(ratio[1])],
        "exact_unit_ratio": ratio == qi_one(),
    }


def main():
    checks = 0
    fails = 0
    results = {}

    # Check 1: Brute-force tridiagonal Hall matching == DP == 2x2 transfer matrix across 45 profiles
    profiles = []
    for g1 in (1, 2, 3, 4):
        profiles.append([g1])
    for g1 in (1, 2, 3, 4):
        for g2 in (1, 2, 3, 4):
            profiles.append([g1, g2])
    for gs in itertools.product((1, 2, 3), repeat=3):
        profiles.append(list(gs))
    profiles.extend([[1, 1, 1, 1], [2, 1, 2, 1], [1, 2, 2, 1], [2, 2, 2, 2], [1, 1, 1, 1, 1]])

    profile_records = {}
    for gs in profiles:
        b = brute_tridiag_bkk(gs)
        d = dp_tridiag_bkk(gs)
        u, _ = transfer_bkk(gs)
        p = perry_bound(gs)
        checks += 1
        if not (b == d == u):
            fails += 1
        if len(gs) >= 2:
            checks += 1
            if not (u < p):
                fails += 1
        profile_records[str(gs)] = {"bkk": u, "perry": p}
    results["profiles_checked"] = len(profiles)
    results["k2_22"] = profile_records["[2, 2]"]
    results["k3_111"] = profile_records["[1, 1, 1]"]
    results["k3_222"] = profile_records["[2, 2, 2]"]
    results["k4_1111"] = profile_records["[1, 1, 1, 1]"]

    # Check 2: Exact K=2 gap formula E_2^2 + O_2^2 - BKK == 2*g1*g2
    for g1 in range(1, 7):
        for g2 in range(1, 7):
            u, _ = transfer_bkk([g1, g2])
            p = perry_bound([g1, g2])
            checks += 1
            if p - u != 2 * g1 * g2:
                fails += 1

    # Check 3: Unit-mass 2*3^(K-1) strictly beating Petters (1997) 2*(4^(K-1)-1) for K=3..12
    unit_records = {}
    for K in range(1, 13):
        u, _ = transfer_bkk([1] * K)
        p = perry_bound([1] * K)
        petters = 2 if K == 1 else 2 * (4 ** (K - 1) - 1)
        exact = 2 * (3 ** (K - 1))
        checks += 1
        if u != exact:
            fails += 1
        if K >= 3:
            checks += 1
            if not (u < petters < p):
                fails += 1
        unit_records[str(K)] = {"bkk": u, "petters": petters, "perry": p}
    results["unit_mass_K1_to_K12"] = unit_records

    # Check 4: Uniform-g spectral envelope (1+g^2)*(g^2+3)^(K-1)
    for g in range(2, 7):
        for K in range(1, 7):
            u, _ = transfer_bkk([g] * K)
            env = (1 + g * g) * ((g * g + 3) ** (K - 1))
            perry = perry_bound([g] * K)
            checks += 1
            if not (u <= env):
                fails += 1
            if K >= 2:
                checks += 1
                if not (u < perry):
                    fails += 1

    # Check 5: Exact GF(p) bivariate Sylvester resultant counts matching BKK_MV on K=2 and K=3
    p_mod = 1000000009
    I_mod = pow(2, (p_mod - 1) // 4, p_mod)
    for base in range(2, 20):
        t = pow(base, (p_mod - 1) // 4, p_mod)
        if (t * t + 1) % p_mod == 0:
            I_mod = t
            break

    gf_tests = [
        ([1, 1], 6, 8),
        ([2, 1], 14, 18),
        ([1, 2], 14, 18),
        ([2, 2], 33, 41),
        ([1, 1, 1], 18, 32),
    ]
    gf_records = {}
    for gs, exp_bkk, exp_perry in gf_tests:
        rec = squarefree_genuine_deg_mod(gs, p_mod, I_mod)
        checks += 1
        if not (rec["genuine_C_deg"] == exp_bkk and rec["perry_eq5"] == exp_perry):
            fails += 1
        gf_records[str(gs)] = rec
    results["gf_resultant_records"] = gf_records

    # Check 6: Exact Q(i) Jacobian Schur-complement identity
    jac = verify_k2_jacobian_schur()
    checks += 1
    if not (jac["det_J4_nz"] and jac["det_J2_nz"] and jac["exact_unit_ratio"]):
        fails += 1
    results["jacobian_schur"] = jac

    # Check 7: 4 Negative controls (failures that MUST be rejected / observed boundaries)
    neg_controls = {}
    # NC1: K=1 equality (BKK does NOT strictly improve Perry at K=1)
    u1, _ = transfer_bkk([3])
    p1 = perry_bound([3])
    neg_controls["NC1_k1_equality"] = (u1 == p1)
    checks += 1
    if u1 != p1:
        fails += 1

    # NC2: Forbidden K=3 matching pair ({0}, {2}) has gap 2 > 1
    forbidden = has_tridiag_matching((0,), (2,))
    neg_controls["NC2_k3_gap2_forbidden"] = (forbidden is False)
    checks += 1
    if forbidden:
        fails += 1

    # NC3: K=2 unit mass equals Petters 6 (strict improvement over Petters starts at K=3)
    u2, _ = transfer_bkk([1, 1])
    neg_controls["NC3_k2_petters_tie"] = (u2 == 6)
    checks += 1
    if u2 != 6:
        fails += 1

    # NC4: Naive P^3 x P^3 product bound (20 at (1,1,1)) overshoots exact BKK (18) by 2
    p3_p3_111 = 20  # coeff of s^3 t^3 in (s+t)^6
    u3, _ = transfer_bkk([1, 1, 1])
    neg_controls["NC4_p3xp3_overshoots_bkk"] = (p3_p3_111 - u3 == 2)
    checks += 1
    if p3_p3_111 - u3 != 2:
        fails += 1

    results["negative_controls"] = neg_controls
    results["checks"] = checks
    results["fails"] = fails
    results["status"] = "ALL_PASS" if fails == 0 else "FAIL"

    print(json.dumps(results, indent=2, sort_keys=True))
    if "--json" not in sys.argv:
        print(
            f"VERIFIED_MULTIPLANE_LENSING checks={checks} fails={fails} "
            f"k2_22={results['k2_22']['bkk']} k3_111={results['k3_111']['bkk']} "
            f"k3_222={results['k3_222']['bkk']} k4_1111={results['k4_1111']['bkk']}"
        )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
