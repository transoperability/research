"""Verifier for the constant-piece certificate notes on arXiv:2611.06223v1 (pure Python, exact integers).

Target: Balkanski, Dutting, Fusco, Lattanzi, Norouzi-Fard, Svensson, Zadimoghaddam,
        "Consistent Submodular Maximization with Full Foresight" (arXiv:2611.06223v1).
Certifies:
  1. All 4 Pillar II auto-homogenized integer Bernstein certificates (Va <= 1/10 1-Hop Shortcut).
  2. All 4 Pillar III auto-homogenized integer Bernstein certificates (Step 1, Step 2 growth)
     plus Pillar III No-Go Ceiling polynomial identities.
  3. Exact rational Witness A (base profile; min of H_0 on [e_0, e_2] is 791/1080 at z = 17/27),
     Witness B (the scalar Pillar II inequality fails at Va = 11/100), and the Witness C numbers
     (a coverage function that is not a canonical profile).
  4. Deterministic FNV-1a 64-bit digest; the C program prints the same output.
The piece counts 4 / 7 / 8 of the chain argument are not computed here (see the Lean file).
No floating point, no assertions, no try/except; standard library sys only.
Run with no arguments; --negative 1..3 runs broken inputs that must exit 1.
"""

import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def fnv1a_update(h, val):
    mask = 18446744073709551615
    prime = 1099511628211
    u = val & mask
    idx = 0
    while idx < 8:
        b = (u >> (idx * 8)) & 255
        h = ((h ^ b) * prime) & mask
        idx += 1
    return h


# Sparse multivariate polynomial over exact Python int: dict[tuple[int,...], int]
def p_const(c):
    if c == 0:
        return {}
    return {(0, 0, 0, 0, 0): c}


def p_var(idx):
    e = [0, 0, 0, 0, 0]
    e[idx] = 1
    return {tuple(e): 1}


def p_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def p_neg(a):
    out = {}
    for k, v in a.items():
        out[k] = -v
    return out


def p_sub(a, b):
    return p_add(a, p_neg(b))


def p_scale(c, a):
    if c == 0:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = c * v
    return out


def p_mul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3], k1[4] + k2[4])
            nv = out.get(k, 0) + v1 * v2
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def build_pillar2(yl_n, yh_n, y_den):
    S = p_var(0)
    T = p_var(1)
    Z = p_var(2)
    Y = p_var(3)
    Y1 = p_var(4)
    K1 = p_add(p_add(S, T), Z)
    K2 = p_add(Y, Y1)
    M1 = p_scale(10, K1)
    M2 = p_scale(y_den, K2)
    M1_2 = p_mul(M1, M1)
    M2_2 = p_mul(M2, M2)
    u_10 = p_sub(M1, p_scale(2, S))
    y_01 = p_add(p_scale(yl_n, K2), p_scale(yh_n - yl_n, Y))
    one_20 = p_scale(4, M1_2)
    d_20 = p_mul(p_scale(4, S), p_sub(M1, S))
    Va_20 = p_mul(p_scale(4, p_add(S, T)), M1)
    u2_20 = p_mul(u_10, u_10)
    A_20 = p_sub(one_20, d_20)
    B_20 = p_scale(4, u2_20)
    lam_20 = p_add(Va_20, d_20)
    twoA_mlam_20 = p_sub(p_scale(2, A_20), lam_20)
    bq_20 = p_sub(p_sub(p_add(p_scale(3, twoA_mlam_20), p_scale(3, B_20)), lam_20), p_scale(3, d_20))
    cq_20 = p_scale(-9, B_20)
    RHS_21 = p_sub(
        p_mul(p_sub(p_sub(p_scale(5, M1_2), u2_20), p_mul(p_scale(2, u_10), M1)), M2),
        p_mul(p_scale(2, p_mul(u_10, y_01)), M1),
    )
    N_21 = p_sub(p_sub(p_scale(3, RHS_21), p_mul(lam_20, M2)), p_mul(p_scale(3, d_20), M2))
    del_22 = p_sub(p_mul(u2_20, M2_2), p_mul(u2_20, p_mul(y_01, y_01)))
    D_22 = p_add(del_22, p_mul(RHS_21, M2))
    aq_22 = p_neg(p_add(p_mul(twoA_mlam_20, M2_2), del_22))
    negP = p_neg(
        p_add(
            p_add(p_mul(aq_22, p_mul(N_21, N_21)), p_mul(p_mul(bq_20, M2), p_mul(N_21, D_22))),
            p_mul(cq_20, p_mul(D_22, D_22)),
        )
    )
    Pp = p_add(p_mul(p_scale(2, aq_22), N_21), p_mul(p_mul(bq_20, M2), D_22))
    disc_42 = p_sub(p_mul(p_mul(bq_20, bq_20), M2_2), p_mul(p_scale(4, aq_22), cq_20))
    twoPpSubDisc = p_sub(p_scale(2, Pp), p_mul(M2, disc_42))
    return negP, Pp, twoPpSubDisc


def build_pillar3(va_k, va_x, tgt_k):
    X = p_var(0)
    W = p_var(1)
    U = p_var(2)
    K3 = p_add(p_add(X, W), U)
    M3 = p_scale(100, K3)
    d_n = p_scale(25, X)
    del_n = p_scale(25, W)
    Va_n = p_add(p_scale(va_k, K3), p_scale(va_x, X))
    tgt_n = p_scale(tgt_k, K3)
    A_n = p_sub(M3, d_n)
    B_n = p_sub(M3, p_scale(4, d_n))
    lam_n = p_add(Va_n, d_n)
    req_w = p_add(p_add(p_sub(tgt_n, Va_n), d_n), del_n)
    N_n = p_sub(p_sub(p_scale(3, req_w), lam_n), p_scale(3, d_n))
    D_n = p_add(del_n, req_w)
    twoA_mlam = p_sub(p_scale(2, A_n), lam_n)
    aq_n = p_neg(p_add(twoA_mlam, del_n))
    bq_n = p_sub(p_sub(p_add(p_scale(3, twoA_mlam), p_scale(3, B_n)), lam_n), p_scale(3, d_n))
    cq_n = p_scale(-9, B_n)
    negP = p_neg(
        p_add(
            p_add(p_mul(aq_n, p_mul(N_n, N_n)), p_mul(bq_n, p_mul(N_n, D_n))),
            p_mul(cq_n, p_mul(D_n, D_n)),
        )
    )
    Pp = p_add(p_mul(p_scale(2, aq_n), N_n), p_mul(bq_n, D_n))
    return negP, Pp


def audit_poly(name, poly, neg_mode, digest):
    if len(poly) == 0:
        fail(name + " is zero polynomial")
    keys = sorted(poly.keys())
    min_c = poly[keys[0]]
    max_c = poly[keys[0]]
    neg_cnt = 0
    for k in keys:
        c = poly[k]
        if c < min_c:
            min_c = c
        if c > max_c:
            max_c = c
        if c < 0:
            neg_cnt += 1
        digest = fnv1a_update(digest, k[0] * 10000 + k[1] * 1000 + k[2] * 100 + k[3] * 10 + k[4])
        digest = fnv1a_update(digest, c)
    if neg_cnt != 0:
        fail(name + " has negative Bernstein coeff: " + str(min_c))
    print("CERT %s terms=%d min=%d max=%d neg=0" % (name, len(keys), min_c, max_c))
    return digest


def run_all(neg_mode):
    digest = 14695981039346656037

    # 1. Pillar II: 4 auto-homogenized certificates on Va <= 1/10 (or Va <= 11/100 under --negative 1)
    if neg_mode == 1:
        # Negative test 1: relax Va threshold from 1/10 to 11/100 -> must detect negative Bernstein coeff!
        S = p_var(0); T = p_var(1); Z = p_var(2); Y = p_var(3); Y1 = p_var(4)
        K1 = p_add(p_add(S, T), Z); K2 = p_add(Y, Y1)
        M1 = p_scale(100, K1); M2 = p_scale(3, K2)
        M1_2 = p_mul(M1, M1); M2_2 = p_mul(M2, M2)
        s_sc = p_scale(11, S); t_sc = p_scale(11, T)
        u_10 = p_sub(M1, p_scale(2, s_sc))
        y_01 = p_add(p_scale(2, K2), Y)
        one_20 = p_scale(4, M1_2)
        d_20 = p_mul(p_scale(4, s_sc), p_sub(M1, s_sc))
        Va_20 = p_mul(p_scale(4, p_add(s_sc, t_sc)), M1)
        u2_20 = p_mul(u_10, u_10)
        A_20 = p_sub(one_20, d_20); B_20 = p_scale(4, u2_20); lam_20 = p_add(Va_20, d_20)
        twoA_mlam_20 = p_sub(p_scale(2, A_20), lam_20)
        bq_20 = p_sub(p_sub(p_add(p_scale(3, twoA_mlam_20), p_scale(3, B_20)), lam_20), p_scale(3, d_20))
        cq_20 = p_scale(-9, B_20)
        RHS_21 = p_sub(
            p_mul(p_sub(p_sub(p_scale(5, M1_2), u2_20), p_mul(p_scale(2, u_10), M1)), M2),
            p_mul(p_scale(2, p_mul(u_10, y_01)), M1),
        )
        N_21 = p_sub(p_sub(p_scale(3, RHS_21), p_mul(lam_20, M2)), p_mul(p_scale(3, d_20), M2))
        del_22 = p_sub(p_mul(u2_20, M2_2), p_mul(u2_20, p_mul(y_01, y_01)))
        D_22 = p_add(del_22, p_mul(RHS_21, M2))
        aq_22 = p_neg(p_add(p_mul(twoA_mlam_20, M2_2), del_22))
        negP_bad = p_neg(
            p_add(
                p_add(p_mul(aq_22, p_mul(N_21, N_21)), p_mul(p_mul(bq_20, M2), p_mul(N_21, D_22))),
                p_mul(cq_20, p_mul(D_22, D_22)),
            )
        )
        audit_poly("II_1b_NEG1_Va11", negP_bad, neg_mode, digest)

    p2_lo_P, _, _ = build_pillar2(0, 2, 3)
    p2_hi_P, _, _ = build_pillar2(2, 3, 3)
    _, p2_hi_Pp, _ = build_pillar2(1, 4, 4)
    _, _, p2_lo_2PpD = build_pillar2(0, 1, 4)

    digest = audit_poly("II_1a_negP_y0_23", p2_lo_P, neg_mode, digest)
    digest = audit_poly("II_1b_negP_y23_1", p2_hi_P, neg_mode, digest)
    digest = audit_poly("II_2a_Pp_y14_1", p2_hi_Pp, neg_mode, digest)
    digest = audit_poly("II_2b_2PpSubDisc_y0_14", p2_lo_2PpD, neg_mode, digest)

    # 2. Pillar III: Step 1 & Step 2 certificates (under --negative 2, push Step 1 target from 17/100 to 18/100!)
    s1_tgt = 18 if neg_mode == 2 else 17
    p3_s1_P, p3_s1_Pp = build_pillar3(10, 0, s1_tgt)
    p3_s2_P, p3_s2_Pp = build_pillar3(17, 25, 30)

    digest = audit_poly("III_1a_step1_negP", p3_s1_P, neg_mode, digest)
    digest = audit_poly("III_1b_step1_Pp", p3_s1_Pp, neg_mode, digest)
    digest = audit_poly("III_2a_step2_negP", p3_s2_P, neg_mode, digest)
    digest = audit_poly("III_2b_step2_Pp", p3_s2_Pp, neg_mode, digest)

    # 3. Pillar III No-Go Ceiling exact discriminant check across 0 <= d <= 41/200 (scale M = 200)
    # disc(Va=3/10+d, d) = 4*(6625*d^2 - 1590*M*d - 9*M^2) < 0 on d in [0, 41] (at M = 200)
    M_nogo = 200
    d_max_nogo = 50 if neg_mode == 3 else 41
    max_disc = -1000000000000
    for dd in range(0, d_max_nogo + 1):
        val = 6625 * dd * dd - 1590 * M_nogo * dd - 9 * M_nogo * M_nogo
        if val > max_disc:
            max_disc = val
        if val >= 0:
            fail("Pillar III No-Go discriminant nonnegative at d=" + str(dd))
    # Case B: for 42 <= d <= 49 (M = 200), check 30*Va + 170*d > 50*M when 10*Va >= 3*M + 10*d
    for dd in range(42, 50):
        lhs = 9 * M_nogo + 200 * dd
        rhs = 50 * M_nogo
        if lhs <= rhs:
            fail("Pillar III Case B failed at d=" + str(dd))
    digest = fnv1a_update(digest, max_disc)
    print("NOGO_CEILING M=200 d_cut=41 max_disc=%d caseB_range=42..49 PASS" % max_disc)

    # 4. Witness A (5-atom denom-40 strict canonical profile, m=2)
    M = 40
    a0 = 3; b1 = 23; b01 = 10; c02 = 27; c12 = 6
    g0 = a0 + b01 + c02
    g1 = b1 + b01 + c12
    g2 = c02 + c12
    lam1 = a0
    lam2 = a0 + b1 + b01
    r01 = b01 + c02; r02 = c02; r12 = c12
    if not (g0 == 40 and g1 == 39 and g2 == 33 and lam1 == 3 and lam2 == 36):
        fail("Witness A base params")
    if not (3 * M < 4 * g2 and g2 <= g1 and g1 < M and lam1 < 3 * g1 and lam2 < 3 * g2):
        fail("Witness A canonical strict active")
    if not (r01 <= g1 and r02 <= g2 and r12 <= g2):
        fail("Witness A residual monotonicity")
    del01 = g0 - g1; w01 = g1 - r01; v01 = lam1 + g1 - g0
    if not (4 * w01 - v01 == 2 * (del01 + w01) and 2 * v01 < M and M - 2 * (g0 - g2) - r02 < 0):
        fail("Witness A relay 0->1")
    d1 = M - g1; D1 = 3 * d1; B1 = 4 * g1 - 3 * M
    del12 = g1 - g2; w12 = g2 - r12; v12 = lam2 + g2 - g1
    if not (11 * (4 * w12 - v12 - D1) == 25 * (del12 + w12) and 25 * v12 < 50 * g1 - 33 * B1):
        fail("Witness A relay 1->2")
    # Edge [e0, e2] at stage 0: H0(z) = 1 - (M-g2)/M z - r02/M z(1-z); vertex z = 17/27
    # (2 r02 z = M - g2 + r02), where H0 = 791/1080 < 810/1080 = 3/4
    if not (2 * r02 * 17 == (M - g2 + r02) * 27):
        fail("Witness A minimiser of H0 on [e0,e2] is not z=17/27")
    h0_num = M * 27 * 27 - (M - g2) * 17 * 27 - r02 * 17 * 10
    h0_den = M * 27 * 27
    if not (1080 * h0_num == 791 * h0_den):
        fail("Witness A min H0 on [e0,e2] is not 791/1080")
    if not (4 * h0_num < 3 * h0_den):
        fail("Witness A [e0,e2] must be unsafe")
    digest = fnv1a_update(digest, h0_num)
    print("WITNESS_A g=(40,39,33)/40 q0=2 q1=25/11 e02_min=791/1080<3/4 at z=17/27 PASS")

    # 5. Witness B (scalar Pillar II inequality fails at Va = 11/100; not a profile)
    Mb = 40000; Vab = 4400; db = 3916; delb = 2363
    Ab = Mb - db; Bb = Mb - 4 * db; lamb = Vab + db; RHSb = 16116
    qnb = 153; qdb = 100
    w_num = qnb * delb + (lamb + 3 * db) * qdb
    w_den = 3 * qdb - qnb
    if not (db * Mb == Vab * (Mb - Vab) and 4 * Mb * db == Mb * Mb - 31200 * 31200):
        fail("Witness B strong credit")
    if not (4 * Mb * (db + delb) == Mb * Mb - 24400 * 24400):
        fail("Witness B v param")
    if not (4 * Mb * RHSb == 5 * Mb * Mb - 31200 * 31200 - 2 * Mb * 31200 - 2 * Mb * 24400):
        fail("Witness B RHS")
    if not ((lamb * w_den + w_num) * qnb < (2 * Ab * qnb - 3 * Bb * qdb) * w_den):
        fail("Witness B vs < theta")
    if not (w_num <= (Ab - delb) * w_den and w_num < RHSb * w_den):
        fail("Witness B r_a(s) >= 0 and w < RHS")
    digest = fnv1a_update(digest, w_num)
    digest = fnv1a_update(digest, RHSb * w_den)
    print("WITNESS_B Va=11/100 q=153/100 w_num=%d < RHS*den=%d (gap=%d) PASS" % (w_num, RHSb * w_den, w_num - RHSb * w_den))

    # 6. Witness C (6-atom 4-set coverage function; not a canonical profile)
    Mc = 4; g0c = 4; g1c = 3; g2c = 3; g3c = 3
    o01 = 1; o12 = 0; o23 = 0; o02 = 2; o03 = 2; o13 = 2
    if not ((Mc - g1c + o01) * (Mc - g1c + o01) <= Mc * o01 and o12 == 0 and o23 == 0):
        fail("Witness C safe chain")
    e02_v = g0c * 16 - (g0c - g2c) * 12 - o02 * 3
    e03_v = g0c * 16 - (g0c - g3c) * 12 - o03 * 3
    e13_v = g1c * 4 - (g1c - g3c) * 2 - o13 * 1
    if not (4 * e02_v < 3 * Mc * 16 and 4 * e03_v < 3 * Mc * 16 and 4 * e13_v < 3 * Mc * 4):
        fail("Witness C unsafe shortcuts")
    digest = fnv1a_update(digest, e02_v * 1000 + e13_v)
    print("WITNESS_C 4set_safe_chain e02=%d/64 e03=%d/64 e13=%d/16 (<3/4) PASS" % (e02_v, e03_v, e13_v))

    print("FNV1A_64=%016x" % digest)
    print("ALL_CHECKS_PASS")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3"):
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_clairvoyant_const_cert.py [--negative 1|2|3]\n")
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
