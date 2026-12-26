"""Exact integer-arithmetic verification of the quartic edge inequality on x = 0, y = Y^3, Y in [0, 1].

For each n in {5, ..., 100} union {200, 300} (98 values), we form the integer-coefficient
polynomial Phi_n(Y) = 4 D_n(Y)^2 A_n(Y) - (D_n(Y)^2 + A_n(Y) - B_n(Y))^2 of degree <= 12n
and expand the shifted reciprocal polynomial (1 + u)^(12n) Phi_n(1 / (1 + u)) = sum_k b_{n,k} u^k.
Nonnegativity of all b_{n,k}, together with A_n(Y) >= 0 and B_n(Y) >= 0 (weighted AM-GM),
proves D_n(Y) <= sqrt(A_n(Y)) + sqrt(B_n(Y)), i.e. sqrt(Q) + S_3 >= Delta_0, on all of Y in [0, 1].
Separately, at n = 68, Y = 61/62, Haegle's sextic P_68(0, (61/62)^3) < 0 while Phi_68(61/62) > 0.
"""

from math import comb


def h_int(n, a_num, a_den, b_num, b_den, c_num, c_den):
    """Exact integer-scaled evaluation of h(n, a, b, c) multiplied by (a_den^n * b_den^n * c_den^n)."""
    h_list = []
    hm = 0
    bp = 1
    cp = 1
    for m in range(n + 1):
        if m == 0:
            hm = 1
        else:
            hm = c_num * b_den * hm + cp * bp
        h_list.append(hm)
        bp *= b_num
        cp *= c_den
    cb_den = c_den * b_den
    total = 0
    ap_num = 1
    ap_den_rem = a_den ** n
    cb_pow = 1
    for i in range(n + 1):
        term = ap_num * ap_den_rem * h_list[n - i] * cb_pow
        total += term
        ap_num *= a_num
        if i < n:
            ap_den_rem //= a_den
            cb_pow *= cb_den
    return total


def check_algebraic_identity():
    """Verify D_n = N * Delta_0, A_n = N^2 * S_3^2, B_n = N^2 * Q at rational sample points."""
    samples = [(5, 3, 7), (17, 11, 13), (68, 61, 62)]
    for n, p0, q0 in samples:
        N = comb(n + 2, 2)
        y_num = p0 ** 3
        y_den = q0 ** 3
        h_yy1 = h_int(n, y_num, y_den, y_num, y_den, 1, 1)
        h_0y1 = h_int(n, 0, 1, y_num, y_den, 1, 1)
        d_int = sum((p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1))
        if d_int != h_0y1:
            return False, f"D identity mismatch at n={n}"
        a_int_scaled = sum((j + 1) * (p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1)) - N * (p0 ** (2 * n)) * (q0 ** n)
        a_h_scaled = h_yy1 - N * (p0 ** (2 * n)) * (q0 ** (4 * n))
        if a_int_scaled * (q0 ** (3 * n)) != a_h_scaled:
            return False, f"A identity mismatch at n={n}"
        h_yy0 = h_int(n, y_num, y_den, y_num, y_den, 0, 1)
        h_110 = h_int(n, 1, 1, 1, 1, 0, 1)
        h_00y = h_int(n, 0, 1, 0, 1, y_num, y_den)
        h_11y = h_int(n, 1, 1, 1, 1, y_num, y_den)
        q_h_scaled = h_yy0 * h_110 + h_00y * (h_11y - N * (p0 ** n) * (q0 ** (2 * n)))
        b_int_scaled = (p0 ** (3 * n)) * (
            ((n + 1) ** 2) * (q0 ** (3 * n))
            + sum((n + 1 - j) * (p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1))
            - N * (p0 ** n) * (q0 ** (2 * n))
        )
        if b_int_scaled != q_h_scaled:
            return False, f"B identity mismatch at n={n}"
    return True, "Algebraic identities D = N*Delta_0, A = N^2*S_3^2, B = N^2*Q verified"


def build_phi_poly(n):
    """Return integer coefficients [p_0, ..., p_{12n}] of Phi_n(Y)."""
    N = comb(n + 2, 2)
    A = [0] * (3 * n + 1)
    B = [0] * (6 * n + 1)
    D2 = [0] * (6 * n + 1)
    for i in range(n + 1):
        A[3 * i] += i + 1
        B[3 * n + 3 * i] += n + 1 - i
    A[2 * n] -= N
    B[3 * n] += (n + 1) ** 2
    B[4 * n] -= N
    for i in range(2 * n + 1):
        D2[3 * i] = 1 + min(i, 2 * n - i)
    R = [x - y for x, y in zip(D2, B)]
    for i, x in enumerate(A):
        R[i] += x
    P = [0] * (12 * n + 1)
    for i, x in enumerate(R):
        if x:
            for j, y in enumerate(R):
                P[i + j] -= x * y
    for i, x in enumerate(D2):
        if x:
            for j, y in enumerate(A):
                P[i + j] += 4 * x * y
    return P


def shift_reciprocal(p):
    """Compute coefficients b_k of (1+u)^d P(1/(1+u)) via Pascal recurrence."""
    out = p[::-1]
    deg = len(p) - 1
    for i in range(deg):
        for j in range(deg - 1, i - 1, -1):
            out[j] += out[j + 1]
    return out


def eval_homogeneous(p, a, b):
    """Evaluate sum_i p_i * a^i * b^(d - i) in exact integer arithmetic."""
    d = len(p) - 1
    return sum(x * pow(a, i) * pow(b, d - i) for i, x in enumerate(p) if x)


def check_n68_separation():
    """Verify at n=68, Y=61/62 that Haegle's sextic < 0 while Phi_68 > 0."""
    n = 68
    p0 = 61
    q0 = 62
    N = comb(n + 2, 2)
    d_scaled = sum((p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1))
    a_scaled = sum((j + 1) * (p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1)) - N * (p0 ** (2 * n)) * (q0 ** n)
    b_scaled = (p0 ** (3 * n)) * (
        ((n + 1) ** 2) * (q0 ** (3 * n))
        + sum((n + 1 - j) * (p0 ** (3 * j)) * (q0 ** (3 * (n - j))) for j in range(n + 1))
        - N * (p0 ** n) * (q0 ** (2 * n))
    )
    q3n = q0 ** (3 * n)
    t_scaled = d_scaled * (q3n + a_scaled) + 2 * a_scaled * q3n
    sextic_num = b_scaled * (t_scaled ** 2) - ((d_scaled ** 2 - a_scaled * q3n) ** 2) * ((q3n + a_scaled) ** 2)
    quartic_num = 4 * (d_scaled ** 2) * a_scaled * q3n - (d_scaled ** 2 + a_scaled * q3n - b_scaled) ** 2
    p68 = build_phi_poly(68)
    quartic_poly_num = eval_homogeneous(p68, p0, q0)
    ok = (sextic_num < 0) and (quartic_num > 0) and (quartic_num == quartic_poly_num)
    return ok, sextic_num, quartic_num


def main():
    id_ok, id_msg = check_algebraic_identity()
    if not id_ok:
        print("FAIL:", id_msg)
        return 1
    print("PASS:", id_msg)

    n_values = list(range(5, 101)) + [200, 300]
    total_coeffs = 0
    total_pos = 0
    total_neg = 0

    for n in n_values:
        p = build_phi_poly(n)
        b = shift_reciprocal(p)
        deg = 12 * n
        if len(b) != deg + 1 or sum(p) != 0 or b[0] != 0 or b[1] != 0 or b[2] <= 0 or min(b) != 0:
            print(f"FAIL: structural check failed at n={n}")
            return 1
        if eval_homogeneous(p, 2, 3) != eval_homogeneous(b, 1, 2) or eval_homogeneous(p, 1, 2) != sum(b):
            print(f"FAIL: homogeneous check failed at n={n}")
            return 1
        if n in (5, 68, 100):
            for k in (0, 1, 2, 10, deg // 2, deg):
                bk_direct = sum(p[i] * comb(deg - i, k) for i in range(deg + 1 - k))
                if bk_direct != b[k]:
                    print(f"FAIL: binomial cross-check mismatch at n={n}, k={k}")
                    return 1
        pos_cnt = sum(1 for x in b if x > 0)
        neg_cnt = sum(1 for x in b if x < 0)
        total_coeffs += len(b)
        total_pos += pos_cnt
        total_neg += neg_cnt
        if n in (5, 68, 100, 200, 300):
            print(f"n={n}: coeffs={len(b)} pos={pos_cnt} neg={neg_cnt} b2={b[2]}")

    print(f"PASS: 98 values certified on [0, 1]; total_coeffs={total_coeffs} pos={total_pos} neg={total_neg}")

    sep_ok, sextic_num, quartic_num = check_n68_separation()
    if not sep_ok:
        print("FAIL: n=68, Y=61/62 separation check failed")
        return 1
    print("PASS: n=68, Y=61/62 separation verified (sextic < 0, quartic > 0)")

    neg_b = shift_reciprocal([-x for x in build_phi_poly(5)])
    if min(neg_b) >= 0:
        print("FAIL: negative control (-Phi_5) unexpectedly passed")
        return 1
    print(f"PASS: negative control (-Phi_5) rejected (min_coeff={min(neg_b)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
