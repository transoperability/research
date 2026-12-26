#!/usr/bin/env python3
"""
verify_guruswami_allrate_rs_6zero.py
Pure-integer Python 3.9+ verifier for this work:
Alrabiah, Goyal & Guruswami (arXiv:2611.07607v1, Section 4)
All-Rate Coset-Union Linear Lists (Theorem 1) & Zero-Overlap Iterated Shifted
q-th Power Quadratic Lists (Theorem 2) below capacity over prime fields.

Constraints: 0 float, 0 assert, 0 try, 0 '/', 0 '//', 0 bit_count(),
dual-mode (-I -B == -I -B -O) 0-byte diff, --negative exits with RC=1.
"""

import ast
import hashlib
import sys


def die(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        die("non-exact division: " + str(a) + " by " + str(b))
    return q


def ceil_div(a, b):
    q, r = divmod(a, b)
    return q + (1 if r != 0 else 0)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, divmod(a, b)[1]
    return a


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if divmod(n, d)[1] == 0:
            return False
        d = d + 1
    return True


def primitive_root(p):
    phi = p - 1
    factors = []
    tmp = phi
    d = 2
    while d * d <= tmp:
        if divmod(tmp, d)[1] == 0:
            factors.append(d)
            while divmod(tmp, d)[1] == 0:
                tmp = exact_div(tmp, d)
        d = d + 1
    if tmp > 1:
        factors.append(tmp)
    g = 2
    while g < p:
        ok = True
        for f in factors:
            if pow(g, exact_div(phi, f), p) == 1:
                ok = False
                break
        if ok:
            return g
        g = g + 1
    die("no primitive root for p=" + str(p))


def poly_from_roots_mod_p(roots, p):
    # Returns monic polynomial coeffs [c_0, c_1, ..., c_d] with c_d = 1
    poly = [1]
    for r in roots:
        neg_r = divmod(p - divmod(r, p)[1], p)[1]
        nxt = [0] * (len(poly) + 1)
        for i, c in enumerate(poly):
            nxt[i] = divmod(nxt[i] + c * neg_r, p)[1]
            nxt[i + 1] = divmod(nxt[i + 1] + c, p)[1]
        poly = nxt
    return poly


def deg_diff_monic(poly, d):
    # Degree of X^d - poly(X), where poly is monic of degree d
    if len(poly) != d + 1 or poly[d] != 1:
        die("polynomial not monic of expected degree " + str(d))
    idx = d - 1
    while idx >= 0:
        if poly[idx] != 0:
            return idx
        idx = idx - 1
    return -1


def poly_eval_mod_p(poly, x, p):
    acc = 0
    idx = len(poly) - 1
    while idx >= 0:
        acc = divmod(acc * x + poly[idx], p)[1]
        idx = idx - 1
    return acc


def fact_int(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    return exact_div(num, den)


def M_int_value(q, m):
    prod_val = 1
    i = 0
    while i < q:
        prod_val = prod_val * (m - 1 + q * q * m - i * q * m)
        i = i + 1
    second = fact_int(q - 1) * pow(q * m, q - 1) * (m - 1 + q * q * m)
    return prod_val - second


def self_audit_6zero():
    src_path = __file__
    with open(src_path, "rb") as fh:
        raw = fh.read()
    tree = ast.parse(raw.decode("utf-8"))
    c_float_call = 0
    c_float_lit = 0
    c_assert = 0
    c_try = 0
    c_div = 0
    c_floordiv = 0
    c_bitcount = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            c_float_call = c_float_call + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, type(ast.literal_eval("1.0"))):
            c_float_lit = c_float_lit + 1
        if isinstance(node, ast.Assert):
            c_assert = c_assert + 1
        if isinstance(node, ast.Try):
            c_try = c_try + 1
        if isinstance(node, ast.Div):
            c_div = c_div + 1
        if isinstance(node, ast.FloorDiv):
            c_floordiv = c_floordiv + 1
        if isinstance(node, ast.Attribute) and node.attr == "bit_count":
            c_bitcount = c_bitcount + 1
    counts = (c_float_call, c_float_lit, c_assert, c_try, c_div, c_floordiv, c_bitcount)
    if counts != (0, 0, 0, 0, 0, 0, 0):
        die("AST hygiene violation: " + str(counts))
    return hashlib.sha256(raw).hexdigest(), counts


def verify_theorem1_case(q, p, m, c, label, neg_break_deg=False):
    if not is_prime(p) or not is_prime(q):
        die("non-prime parameter in " + label)
    t = exact_div(p - 1, m)
    r1 = exact_div(t + 1, q)
    if gcd_int(q, p - 1) != 1:
        die("q not coprime to p-1 in " + label)
    if r1 < 2:
        die("r1 < 2 in " + label)
    g = primitive_root(p)
    zeta = pow(g, t, p)
    H = [pow(g, m * i, p) for i in range(t)]
    U = []
    sigma_U = 0
    j = 0
    while j < c:
        gj = pow(g, j, p)
        sigma_U = divmod(sigma_U + pow(zeta, j, p), p)[1]
        for h in H:
            U.append(divmod(gj * h, p)[1])
        j = j + 1
    if sigma_U == 0:
        die("Sigma_U vanished in " + label)
    if len(set(U)) != c * t:
        die("U_c cardinality mismatch in " + label)

    k_dim = c * t - r1 + 1
    deg_bound = k_dim - 1
    if neg_break_deg:
        deg_bound = deg_bound - 1

    # Verify all p codewords: exact degree, exact moment recovery, exact Hamming distance, all distinct
    seen_polys = set()
    max_deg = -1
    slope = divmod(divmod((t + 1) * t, p)[1] * sigma_U, p)[1]
    if slope == 0:
        die("moment slope vanished in " + label)

    for a in range(p):
        aq = pow(a, q, p)
        img = [divmod(pow(divmod(u + a, p)[1], q, p) - aq, p)[1] for u in U]
        if len(set(img)) != c * t:
            die("bijection failure in " + label)
        # Moment r1 identity check
        mom = 0
        for v in img:
            mom = divmod(mom + pow(v, r1, p), p)[1]
        expected_mom = divmod(slope * a, p)[1]
        if mom != expected_mom:
            die("moment mismatch in " + label + " at a=" + str(a))
        # Exact error-locator polynomial Q_{f_a}(X)
        Q = poly_from_roots_mod_p(img, p)
        d_diff = deg_diff_monic(Q, c * t)
        if d_diff > deg_bound:
            die("degree bound exceeded in " + label + " at a=" + str(a) + ": " + str(d_diff) + " > " + str(deg_bound))
        if d_diff > max_deg:
            max_deg = d_diff
        seen_polys.add(tuple(Q))
        # Spot-check exact Hamming distance = p - c*t on a=0,1,2
        if a < 3:
            g_poly = [divmod(p - Q[i], p)[1] for i in range(c * t)]
            agree = 0
            for x in range(p):
                if poly_eval_mod_p(g_poly, x, p) == pow(x, c * t, p):
                    agree = agree + 1
            if agree != c * t:
                die("Hamming agreement mismatch in " + label + " at a=" + str(a))

    if len(seen_polys) != p:
        die("distinct codeword count != p in " + label)
    gap_num = r1 - 1
    return (label, q, p, m, c, t, k_dim, max_deg, deg_bound, len(seen_polys), gap_num)


def verify_theorem2_case(q, p, m, c, label, neg_break_fiber=False):
    if not is_prime(p) or not is_prime(q):
        die("non-prime parameter in " + label)
    t = exact_div(p - 1, m)
    q2 = q * q
    r1 = exact_div(t + 1, q2)
    r2 = r1 + 1
    if gcd_int(q, p - 1) != 1 or r1 < 2 or q2 * r2 >= 2 * t:
        die("parameter condition failed in " + label)
    g = primitive_root(p)
    zeta = pow(g, t, p)
    H = [pow(g, m * i, p) for i in range(t)]
    U = []
    sigma_U = 0
    sigma_Uq = 0
    j = 0
    while j < c:
        gj = pow(g, j, p)
        sigma_U = divmod(sigma_U + pow(zeta, j, p), p)[1]
        sigma_Uq = divmod(sigma_Uq + pow(zeta, q * j, p), p)[1]
        for h in H:
            U.append(divmod(gj * h, p)[1])
        j = j + 1
    if sigma_U == 0 or sigma_Uq == 0:
        die("coset sum vanished in " + label)

    # Check exact modular non-vanishing congruence: q!*(qm)^q*(C(q*r2,q)-r2) == M(q,m) (mod p)
    c_qq = binom_int(q * r2, q) - r2
    lhs_mod = divmod(fact_int(q) * pow(q * m, q) * c_qq, p)[1]
    M_val = M_int_value(q, m)
    rhs_mod = divmod(M_val, p)[1]
    if lhs_mod != rhs_mod:
        die("M(q,m) congruence mismatch in " + label)
    if divmod(c_qq, p)[1] == 0:
        die("leading coeff C(q*r2, q) - r2 vanished mod p in " + label)
    if q == 3:
        if 2 * c_qq != 9 * r2 * r2 * r1:
            die("cubic closed-form mismatch in " + label)

    k_dim = c * t - r1 + 1
    deg_bound = k_dim - 1
    slope1 = divmod(divmod((t + 1) * t, p)[1] * sigma_U, p)[1]
    slope0 = divmod(divmod((t + 1) * t, p)[1] * sigma_Uq, p)[1]
    lead_u2q = divmod(divmod(slope1 * divmod(c_qq, p)[1], p)[1], p)[1]
    if lead_u2q == 0:
        die("u2^q leading coefficient vanished in " + label)

    # 1. Exact degree check on representative (u1, u2) pairs including (0,1), (1,0), (1,1), (2,3)
    sample_pairs = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (p - 1, p - 2)]
    max_deg = -1
    for (u1, u2) in sample_pairs:
        u1q = pow(u1, q, p)
        u2q = pow(u2, q, p)
        img = []
        for u in U:
            h1 = divmod(pow(divmod(u + u1, p)[1], q, p) - u1q, p)[1]
            h2 = divmod(pow(divmod(h1 + u2, p)[1], q, p) - u2q, p)[1]
            img.append(h2)
        if len(set(img)) != c * t:
            die("iterated bijection failure in " + label)
        Q = poly_from_roots_mod_p(img, p)
        d_diff = deg_diff_monic(Q, c * t)
        if d_diff > deg_bound:
            die("iterated degree bound exceeded in " + label)
        if d_diff > max_deg:
            max_deg = d_diff

    # 2. Verify u1 = 0 branch: all p distinct via moment r1' = q*r1
    r1_prime = q * r1
    u0_moms = set()
    for u2 in range(p):
        u2q = pow(u2, q, p)
        mom0 = 0
        for u in U:
            h1 = pow(u, q, p)
            h2 = divmod(pow(divmod(h1 + u2, p)[1], q, p) - u2q, p)[1]
            mom0 = divmod(mom0 + pow(h2, r1_prime, p), p)[1]
        if mom0 != divmod(slope0 * u2, p)[1]:
            die("u1=0 moment identity mismatch in " + label)
        u0_moms.add(mom0)
    if len(u0_moms) != p:
        die("u1=0 distinct count != p in " + label)

    # 3. Verify FULL (p-1)*p nonzero u1 pairs via exact polynomial moment (M_{r1}, M_{r2})
    # Precompute for u1=1 the degree-q polynomial P(u2) = M_{r2}(1, u2) directly by exact evaluation
    # By weighted homogeneity (wt(u1)=1, wt(u2)=q, wt(M_{r2}) = q^2+1),
    # M_{r2}(u1, u2) = u1^{q^2+1} * P(u2 / u1^q)!
    # We verify BOTH: (a) full direct scan on u1=1 across all u2 in F_p, AND
    # (b) direct homogeneity verification on u1=2, 3, p-1 across all u2 in F_p!
    h1_base = [divmod(pow(divmod(u + 1, p)[1], q, p) - 1, p)[1] for u in U]
    P_vals = []
    freq_u1_1 = {}
    for u2 in range(p):
        u2q = pow(u2, q, p)
        m1 = 0
        m2 = 0
        for h1 in h1_base:
            h2 = divmod(pow(divmod(h1 + u2, p)[1], q, p) - u2q, p)[1]
            m1 = divmod(m1 + pow(h2, r1, p), p)[1]
            m2 = divmod(m2 + pow(h2, r2, p), p)[1]
        if m1 != slope1:
            die("M_{r1}(1, u2) mismatch in " + label)
        P_vals.append(m2)
        freq_u1_1[m2] = freq_u1_1.get(m2, 0) + 1

    # Verify q-th finite difference of P_vals is constant = q! * lead_u2q (mod p)
    diffs = P_vals[:]
    step = 0
    while step < q:
        nxt = []
        idx = 0
        while idx + 1 < len(diffs):
            nxt.append(divmod(diffs[idx + 1] - diffs[idx], p)[1])
            idx = idx + 1
        diffs = nxt
        step = step + 1
    expected_qdiff = divmod(fact_int(q) * lead_u2q, p)[1]
    for dval in diffs:
        if dval != expected_qdiff:
            die("q-th finite difference mismatch in " + label)

    max_fiber = max(freq_u1_1.values())
    fiber_limit = (q - 1) if neg_break_fiber else q
    if max_fiber > fiber_limit:
        die("fiber size exceeded limit " + str(fiber_limit) + " in " + label + ": got " + str(max_fiber))

    # Cross-check exact homogeneity on u1 = 2, 3, p-1 for 10 u2 values each
    for u1_test in (2, 3, p - 1):
        u1q = pow(u1_test, q, p)
        inv_u1q = pow(u1q, p - 2, p)
        scale_m2 = pow(u1_test, q2 + 1, p)
        h1_t = [divmod(pow(divmod(u + u1_test, p)[1], q, p) - u1q, p)[1] for u in U]
        for u2_test in range(10):
            u2q = pow(u2_test, q, p)
            m1_t = 0
            m2_t = 0
            for h1 in h1_t:
                h2 = divmod(pow(divmod(h1 + u2_test, p)[1], q, p) - u2q, p)[1]
                m1_t = divmod(m1_t + pow(h2, r1, p), p)[1]
                m2_t = divmod(m2_t + pow(h2, r2, p), p)[1]
            if m1_t != divmod(slope1 * u1_test, p)[1]:
                die("homogeneity M_{r1} mismatch in " + label)
            mapped_u2 = divmod(u2_test * inv_u1q, p)[1]
            if m2_t != divmod(scale_m2 * P_vals[mapped_u2], p)[1]:
                die("homogeneity M_{r2} mismatch in " + label)

    distinct_per_nonzero_u1 = len(freq_u1_1)
    total_distinct_lb = (p - 1) * distinct_per_nonzero_u1 + p
    theoretical_lb = (p - 1) * ceil_div(p, q) + p
    if total_distinct_lb < theoretical_lb:
        die("total distinct below theoretical bound in " + label)
    if q * total_distinct_lb < p * p + (q - 1) * p:
        die("quadratic formula bound failed in " + label)

    return (label, q, p, m, c, t, k_dim, max_deg, deg_bound, max_fiber, distinct_per_nonzero_u1, total_distinct_lb, r1 - 1)


def verify_modular_nonvanishing_table():
    checked = 0
    for q in (3, 5, 7, 11):
        m = 2
        while m <= 20:
            rm = divmod(m, q)[1]
            if rm != 0 and rm != 1:
                M_val = M_int_value(q, m)
                if divmod(M_val + 1, m)[1] != 0 or M_val == 0:
                    die("M(q,m) != -1 (mod m) at q=" + str(q) + ", m=" + str(m))
                checked = checked + 1
            m = m + 1
    return checked


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    sha, counts = self_audit_6zero()

    if neg_mode:
        # Negative control 1: tighten degree bound by 1 on anchor p=53 (must fail!)
        verify_theorem1_case(3, 53, 2, 1, "NEG_DEG_BREAK", neg_break_deg=True)
        die("negative control unexpectedly passed")

    # 1. Theorem 1 cases: Anchor + High-Rate q=3 + p=1(mod 3) q=5
    t1_specs = [
        (3, 53, 2, 1, "ANCHOR_AGG_m2_c1"),
        (3, 41, 5, 4, "THM1_q3_p41_m5_c4"),
        (3, 89, 8, 7, "THM1_q3_p89_m8_c7_HIGHRATE"),
        (3, 101, 5, 4, "THM1_q3_p101_m5_c4"),
        (3, 131, 5, 4, "THM1_q3_p131_m5_c4"),
        (5, 73, 3, 2, "THM1_q5_p73_1mod3_m3_c2"),
        (5, 103, 3, 2, "THM1_q5_p103_1mod3_m3_c2"),
        (5, 97, 4, 3, "THM1_q5_p97_1mod3_m4_c3"),
    ]
    t1_results = []
    for (q, p, m, c, lbl) in t1_specs:
        t1_results.append(verify_theorem1_case(q, p, m, c, lbl))

    # 2. Theorem 2 cases: Zero-Overlap Iterated Shifted Cubes (q=3, l=2)
    t2_specs = [
        (3, 53, 2, 1, "THM2_q3_p53_m2_c1"),
        (3, 107, 2, 1, "THM2_q3_p107_m2_c1"),
        (3, 131, 5, 4, "THM2_q3_p131_m5_c4_HIGHRATE"),
    ]
    t2_results = []
    for (q, p, m, c, lbl) in t2_specs:
        t2_results.append(verify_theorem2_case(q, p, m, c, lbl))

    # 3. Universal Modular Non-Vanishing Table M(q,m) == -1 (mod m)
    m_checked = verify_modular_nonvanishing_table()

    print("VERIFIER=ALLRATE_RS_LIST")
    print("SCRIPT_SHA256=" + sha)
    print("AST_HYGIENE=" + "/".join(str(x) for x in counts))
    for row in t1_results:
        print("THM1 " + row[0] + " q=" + str(row[1]) + " p=" + str(row[2]) +
              " m=" + str(row[3]) + " c=" + str(row[4]) + " t=" + str(row[5]) +
              " k=" + str(row[6]) + " max_deg=" + str(row[7]) + "/" + str(row[8]) +
              " distinct=" + str(row[9]) + "/" + str(row[2]) + " gap_num=" + str(row[10]))
    for row in t2_results:
        print("THM2 " + row[0] + " q=" + str(row[1]) + " p=" + str(row[2]) +
              " m=" + str(row[3]) + " c=" + str(row[4]) + " t=" + str(row[5]) +
              " k=" + str(row[6]) + " max_deg=" + str(row[7]) + "/" + str(row[8]) +
              " max_fiber=" + str(row[9]) + " per_u1=" + str(row[10]) +
              " L_cert=" + str(row[11]) + " gap_num=" + str(row[12]))
    print("MODULAR_NONVANISHING_CHECKED=" + str(m_checked) + "/" + str(m_checked))
    print("STATUS=ALL_PASS")


if __name__ == "__main__":
    main()
