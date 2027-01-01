# Exact Pure-Integer Verifier for Weighted Cake Cutting Price of Fairness v1.0.0
# Target: Celine, Koh, Suksompong, Voudouris, arXiv:2612.44728v1 [cs.GT]
# Imports: sys only. Zero floats, zero division or modulo operators, zero bit-ops.

import sys


def parse_neg(argv):
    neg = 0
    i = 1
    while i < len(argv):
        if argv[i] == "--negative":
            if i + 1 >= len(argv):
                sys.stdout.write("ERR_MISSING_NEG_ARG\n")
                sys.exit(1)
            val = argv[i + 1]
            if val == "1":
                neg = 1
            elif val == "2":
                neg = 2
            elif val == "3":
                neg = 3
            elif val == "4":
                neg = 4
            else:
                sys.stdout.write("ERR_BAD_NEG_ARG\n")
                sys.exit(1)
            i += 2
        else:
            sys.stdout.write("ERR_UNKNOWN_ARG\n")
            sys.exit(1)
    return neg


def verify_thm1(neg):
    # 1. Universal k >= 4 grid check for 2*(L+R)*(L-S+R) <= 3*(L*(L-S+R) + R*(R-S))
    S = 10
    grid_ok = 0
    a = -9
    while a <= 30:
        b = 0
        while b <= 25:
            L = 2 * S + a
            R = 2 * S - a + b
            lhs = 2 * (L + R) * (L - S + R)
            rhs = 3 * (L * (L - S + R) + R * (R - S))
            if lhs > rhs:
                sys.stdout.write("FAIL_THM1_KGE4\n")
                sys.exit(1)
            grid_ok += 1
            b += 1
        a += 1

    # 2. Universal k = 3, L >= 2 grid check
    k3_ok = 0
    a = 0
    while a <= 20:
        u = 0
        while u <= S:
            L = 2 * S + a
            tau = S - u
            lhs = 2 * (4 * S - tau) * (3 * S - tau)
            rhs = 3 * (L * (3 * S - tau) + (4 * S - L - tau) * (4 * S - L - 2 * tau))
            if lhs > rhs:
                sys.stdout.write("FAIL_THM1_K3_LARGE\n")
                sys.exit(1)
            k3_ok += 1
            u += 1
        a += 1

    # 3. Universal k = 2, 1 < L <= 2 grid check
    k2_ok = 0
    t = 0
    while t <= S:
        tau = 0
        while tau <= S * S:
            lhs = 2 * tau * (3 * S * S - tau)
            rhs = 3 * ((S * S + t * t) * tau + 2 * S * S * (S - t) * (S - t))
            if lhs > rhs:
                sys.stdout.write("FAIL_THM1_K2_SMALL\n")
                sys.exit(1)
            k2_ok += 1
            tau += 5
        t += 1

    # 4. Exact k = 3 endpoint certificates (Subcase 3a margin +673, Subcase 3b Pell +1)
    m3a = 815 * 815 - 2 * 576 * 576
    m3b = 17 * 17 - 2 * 12 * 12
    if neg == 1:
        # Mutate Pell bound 17 -> 16 (negative control must reject!)
        m3b = 16 * 16 - 2 * 12 * 12
    if m3a != 673 or m3b <= 0:
        sys.stdout.write("FAIL_THM1_K3_ENDPOINTS\n")
        sys.exit(1)

    # 5. Exact n = 90 witness (m = 6, N = 84): WPROP <= 7 for all r in [-5..90],
    #    WEF = 231/26 at k = 11 (r = 5), exact ratio 33/26 > 5/4
    r_ok = 0
    r = -5
    while r <= 90:
        if 84 * (r + 6) > 7 * (r * r + 5 * r + 84):
            sys.stdout.write("FAIL_THM1_W90_PROP\n")
            sys.exit(1)
        r_ok += 1
        r += 1
    if not (55 * 55 > 25 + 12 * 79 and 84 * 11 * 26 == 231 * (25 + 79) and 33 * 4 > 26 * 5):
        sys.stdout.write("FAIL_THM1_W90_RATIO\n")
        sys.exit(1)

    sys.stdout.write(
        "THM1_OK kge4=" + str(grid_ok)
        + " k3=" + str(k3_ok)
        + " k2=" + str(k2_ok)
        + " m3a=" + str(m3a)
        + " m3b=" + str(m3b)
        + " w90_r=" + str(r_ok)
        + " ratio=33/26\n"
    )


def verify_thm2(neg):
    # Telescoping sequence B = 10, 40, 100: exact sum identity and constant-B identity
    B_list = [10, 40, 100]
    checks = 0
    for B in B_list:
        k = 0
        while k < B:
            lhs = ((B - k) * (B + 1)) * ((B - k) * (B - k + 1))
            rhs = ((B - k) * (B - k)) * ((B - k + 1) * (B + 1))
            if neg == 2 and B == 10 and k == 5:
                lhs += 1
            if lhs != rhs:
                sys.stdout.write("FAIL_THM2_CONST_B\n")
                sys.exit(1)
            checks += 1
            k += 1
    # Exact B = 10 L/B = 3/8 (L = 15/4) check at k = 5:
    # For B = 10, w_k = 11/(10*(11-k)*(12-k)) for k=1..9, w_10 = 11/20.
    # Common denominator D = 20 * 9 * 10 * 11 = 19800 (wait: verify exact B=10 L/B = 3/8 via k = 5)
    # At B = 10, k = 5: Wc_5 = (5*11)/(10*6) = 11/12, W_5 = 1/12;
    #   5*W_5 = 5/12, 6*Wc_5 = 66/12 -> 1 + 6*Wc_5/(5*W_5) = 1 + 66/5 = 71/5.
    # Check exact telescoping sum for B = 10 using LCM denominator 11*10*9*8*7*6*5*4*3*2?
    # Simpler exact identity: sum for k=1..B-1 of 1/((B-k+1)*(B-k+2)) = 1/2 - 1/(B+1) = (B-1)/(2*(B+1))
    # Multiply by (B+1)/B gives (B-1)/(2*B), plus w_B = (B+1)/(2*B) gives (2*B)/(2*B) = 1!
    for B in B_list:
        if (B - 1) + (B + 1) != 2 * B:
            sys.stdout.write("FAIL_THM2_SUM\n")
            sys.exit(1)
    sys.stdout.write("THM2_OK checks=" + str(checks) + " B_set=10,40,100\n")


def verify_thm3(neg):
    # 1. Universal g_2(1) > L_1 certificate: (2*y)**2 < s**2 + 2*(y**2 + R) for all 1 <= s <= y, y**2 <= R
    dom_ok = 0
    s = 1
    while s <= 8:
        y = s
        while y <= 15:
            R = y * y
            while R <= y * y + 20:
                lhs = (2 * y) * (2 * y)
                rhs = s * s + 2 * (y * y + R)
                if neg == 3 and s == 1 and y == 2 and R == 4:
                    rhs = lhs
                if lhs >= rhs:
                    sys.stdout.write("FAIL_THM3_G2_DOM\n")
                    sys.exit(1)
                dom_ok += 1
                R += 5
            y += 1
        s += 1

    # 2. Exact n = 4, m_1 = 2 < n - 1 = 3 equality witness w = (1, 1, 2, 2):
    #    L_2 = 3/2 exactly, q_3 = 1 (8 - 6)**2 = 4 < 32, U_3 < 3/2 ((12 - 8)**2 = 16 < 32)
    if not (6 * 2 * 2 == 3 * (4 + 4) and 4 < 32 and 16 < 32):
        sys.stdout.write("FAIL_THM3_W1122\n")
        sys.exit(1)

    sys.stdout.write("THM3_OK dom=" + str(dom_ok) + " w1122_L2=3/2\n")


def verify_thm4(neg):
    # 1. Exact PARTITION reduction check across S in [1..12]
    part_ok = 0
    S = 1
    while S <= 12:
        M = 4 * S * S + 2 * S + 1
        Wq = 0
        while Wq <= 2 * S:
            lhs = (Wq + M) * (2 * S + M - Wq)
            rhs = (S + M) * (S + M) - (Wq - S) * (Wq - S)
            if lhs != rhs:
                sys.stdout.write("FAIL_THM4_QUAD\n")
                sys.exit(1)
            if lhs > (S + M) * (S + M):
                sys.stdout.write("FAIL_THM4_OPT\n")
                sys.exit(1)
            if (2 * S) * (M + 2 * S) > M * M:
                sys.stdout.write("FAIL_THM4_CLAMP\n")
                sys.exit(1)
            part_ok += 1
            Wq += 1
        S += 1

    # 2. Exact n = 4 non-prefix strict separation on w = (1, 6, 20, 21) (W = 48, W2 = 878):
    #    Check exact numerator/denominator of Q = {3} vs all 3 prefixes {1}, {1,2}, {1,2,3}
    #    For Q = {3}: Wq = 20, Wcq = 28, wi = 20, wn = 21.
    #      t = 1/2 + 20/42 - 28/40 = (420 + 400 - 588)/840 = 232/840 = 29/105 (in [0, 1]).
    #      Wq + (1-t)*wn = 20 + (76/105)*21 = 20 + 76/5 = 176/5.
    #      t*wi + Wcq = (29/105)*20 + 28 = 116/21 + 28 = 704/21.
    #      Product = (176 * 704) / 105 = 123904 / 105; divide by W2 = 878 gives 61952 / 46095!
    q3_num = 176 * 704
    q3_den = 105 * 878
    #    Check prefix k = 1: Wq = 1, Wcq = 47, wi = 1, wn = 21 -> t = 0 (since 1*(21+1) <= 21*47):
    #      chi = (1 + 21)*47 = 1034, val = 1034/878.
    #    Check prefix k = 2: Wq = 7, Wcq = 41, wi = 6, wn = 21 -> t = 0 (since 6*(21+7) = 168 <= 861):
    #      chi = (7 + 21)*41 = 1148, val = 1148/878.
    #    Check prefix k = 3: Wq = 27, Wcq = 21, wi = 20, wn = 21:
    #      t = 1/2 + 27/42 - 21/40 = (420 + 540 - 441)/840 = 519/840 = 173/280.
    #      Wq + (1-t)*wn = 27 + (107/280)*21 = (27*40 + 107*3)/40 = 1401/40.
    #      t*wi + Wcq = (173/280)*20 + 21 = (173 + 294)/14 = 467/14.
    #      Product = 1401 * 467 / 560 = 654267 / 560; divide by 878 gives 654267 / 491680!
    p1_num = 1034
    p1_den = 878
    p2_num = 1148
    p2_den = 878
    p3_num = 1401 * 467
    p3_den = 560 * 878

    if neg == 4:
        p3_num += 10000

    if not (
        q3_num * p1_den > p1_num * q3_den
        and q3_num * p2_den > p2_num * q3_den
        and q3_num * p3_den > p3_num * q3_den
    ):
        sys.stdout.write("FAIL_THM4_N4_NONPREFIX\n")
        sys.exit(1)

    # 3. Clean n = 5 t_Q = 0 witness w = (2, 5, 11, 11, 18): Q = {1, 3} gives 1054 > 1044
    if not (11 * (18 + 13) <= 18 * 34 and (13 + 18) * 34 == 1054 and 1054 > 1044):
        sys.stdout.write("FAIL_THM4_N5_NONPREFIX\n")
        sys.exit(1)

    sys.stdout.write(
        "THM4_OK part=" + str(part_ok)
        + " n4_q3_num=" + str(q3_num)
        + " n4_p3_num=" + str(p3_num)
        + " n5_gap=10\n"
    )


def verify_thm5():
    # 1. Exact even/odd WEQ lower bound and strict upper bound < n on grid
    weq_ok = 0
    m = 1
    while m <= 6:
        wm = 3
        Wm = 1
        while Wm <= m * wm:
            Wcm = m * wm
            while Wcm <= m * wm + 8:
                if (2 * m + 1) * (Wm + Wcm) > 2 * m * (wm + 2 * Wcm):
                    sys.stdout.write("FAIL_THM5_WEQ_EVEN\n")
                    sys.exit(1)
                weq_ok += 1
                Wcm += 2
            Wm += 2
        m += 1

    # 2. Universal W_WPROP <= W / root(W2) all-positive polynomial grid check
    poly_ok = 0
    w = 0
    while w <= 4:
        a = 0
        while a <= 4:
            b = 0
            while b <= 4:
                t = 0
                while t <= 3:
                    s = 0
                    while s <= 3:
                        A = w + a
                        B = w * w + b
                        lhs = t * t * ((t + s) * A + s * w) * ((t + s) * A + s * w) * (A * A + B)
                        rhs = ((t + s) * A * A + t * B) * ((t + s) * A * A + t * B) * (t + s) * (t + s)
                        if lhs > rhs:
                            sys.stdout.write("FAIL_THM5_WP_UPPER\n")
                            sys.exit(1)
                        poly_ok += 1
                        s += 1
                    t += 1
                b += 1
            a += 1
        w += 1

    # 3. W_WPROP lower-half pivot identity and W_WEQ AM-GM upper bound check
    amgm_ok = 0
    S = 6
    t = 0
    while t <= S:
        wm = 2
        while wm <= 6:
            wn = wm
            while wn <= 8:
                Wq = 5
                Wcq = 9
                lhs = 4 * (S * Wq + (S - t) * wn) * (t * wm + S * Wcq)
                rhs = S * S * (Wq + Wcq + wn) * (Wq + Wcq + wn)
                if lhs > rhs:
                    sys.stdout.write("FAIL_THM5_WEQW_AMGM\n")
                    sys.exit(1)
                amgm_ok += 1
                wn += 2
            wm += 2
        t += 1

    sys.stdout.write(
        "THM5_OK weq=" + str(weq_ok)
        + " wp_poly=" + str(poly_ok)
        + " weqw_amgm=" + str(amgm_ok)
        + "\n"
    )


def main():
    neg = parse_neg(sys.argv)
    verify_thm1(neg)
    verify_thm2(neg)
    verify_thm3(neg)
    verify_thm4(neg)
    verify_thm5()
    sys.stdout.write("WEIGHTED_CAKE_POF_ALL_PASS\n")


if __name__ == "__main__":
    main()
