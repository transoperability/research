# Standalone Pure-Integer Verifier — Even-Moment Residues of Catalan Triangle Moments
# Target: Pedro J. Miana, Tony Newton, and Natalia Romero (arXiv:2612.48243v1, math.CO, math.NT)
# "Exact Rational Representations of Catalan Triangle Moments"
#
# Imports: sys only; pure integer rational arithmetic (no floating-point).

import sys


def iabs(x):
    if x < 0:
        return -x
    return x


def igcd(a, b):
    a = iabs(a)
    b = iabs(b)
    while b != 0:
        a, b = b, a % b
    return a


def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    g1 = igcd(a[0], b[1])
    g2 = igcd(b[0], a[1])
    return rat_norm((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))


def rat_div(a, b):
    if b[0] == 0:
        raise ValueError("zero denominator")
    return rat_mul(a, (b[1], b[0]))


def rat_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_pow(a, e):
    res = (1, 1)
    i = 0
    while i < e:
        res = rat_mul(res, a)
        i = i + 1
    return res


def build_comb(N):
    C = []
    i = 0
    while i <= N:
        row = [0] * (N + 1)
        row[0] = 1
        j = 1
        while j <= i:
            row[j] = C[i - 1][j - 1] + C[i - 1][j]
            j = j + 1
        C.append(row)
        i = i + 1
    return C


def build_fact(N):
    F = [1] * (N + 1)
    i = 1
    while i <= N:
        F[i] = F[i - 1] * i
        i = i + 1
    return F


def build_dfact(N):
    # dfact[k] = (2k - 1)!! for k >= 1, dfact[0] = 1
    D = [1] * (N + 1)
    k = 1
    while k <= N:
        D[k] = (2 * k - 1) * D[k - 1]
        k = k + 1
    return D


def build_alpha(MMAX):
    A = []
    m = 0
    while m <= MMAX:
        A.append([0] * (MMAX + 1))
        m = m + 1
    A[0][0] = 1
    m = 1
    while m <= MMAX:
        k = 1
        while k <= m:
            A[m][k] = k * k * A[m - 1][k] + A[m - 1][k - 1]
            k = k + 1
        m = m + 1
    return A


def build_euler_even(Smax, C):
    E = [0] * (Smax + 1)
    E[0] = 1
    s = 1
    while s <= Smax:
        tot = 0
        k = 0
        while k < s:
            tot = tot + C[2 * s][2 * k] * E[k]
            k = k + 1
        E[s] = -tot
        s = s + 1
    return E


def build_bernoulli(N, C):
    B = [(0, 1)] * (N + 1)
    B[0] = (1, 1)
    m = 1
    while m <= N:
        s = (0, 1)
        k = 0
        while k < m:
            s = rat_add(s, rat_mul((C[m + 1][k], 1), B[k]))
            k = k + 1
        B[m] = rat_div((-s[0], s[1]), (m + 1, 1))
        m = m + 1
    return B


def bernoulli_poly(n, x, B, C):
    s = (0, 1)
    k = 0
    while k <= n:
        term = rat_mul(rat_mul((C[n][k], 1), B[k]), rat_pow(x, n - k))
        s = rat_add(s, term)
        k = k + 1
    return s


def build_universal_g(N, E):
    Lp = [(0, 1)] * (N + 1)
    Lm = [(0, 1)] * (N + 1)
    s = 1
    p4 = 16
    while s <= N:
        Lp[s] = rat_norm(E[s], 2 * s * p4)
        Lm[s] = (-Lp[s][0], Lp[s][1])
        p4 = p4 * 16
        s = s + 1
    gp = [(0, 1)] * (N + 1)
    gm = [(0, 1)] * (N + 1)
    gp[0] = (1, 1)
    gm[0] = (1, 1)
    n = 1
    while n <= N:
        sp = (0, 1)
        sm = (0, 1)
        s = 1
        while s <= n:
            sp = rat_add(sp, rat_mul(rat_mul((s, 1), Lp[s]), gp[n - s]))
            sm = rat_add(sm, rat_mul(rat_mul((s, 1), Lm[s]), gm[n - s]))
            s = s + 1
        gp[n] = rat_div(sp, (n, 1))
        gm[n] = rat_div(sm, (n, 1))
        n = n + 1
    return gp, gm


def falling_rat(x, k):
    res = (1, 1)
    i = 0
    while i < k:
        res = rat_mul(res, rat_sub(x, (i, 1)))
        i = i + 1
    return res


def check1_bernoulli_stirling_identity(neg_mode, A, F, D, B, C, gp, gm):
    # Verify exact 3-way identity for ALL 1 <= j <= 4 and j <= m <= 10 (34 pairs):
    # (1) Miana-Newton-Romero eq:even-residue finite sum rho_{m,j}
    # (2) P_j * [t**(m-j)] exp(sum 4*B_{2s+1}(x_j+1)/(2s(2s+1)) t**s)
    # (3) P_j * [t**(m-j)] (R_j(t) * G_{(-1)**(j+1)}(t))
    # Plus exact match to counterexample rho_{10,1} = -21925807608900525 / 288230376151711744.
    checks = 0
    j = 1
    while j <= 4:
        xj = rat_norm(2 * j + 1, 4)
        Rmax = 10 - j
        # (2) Bernoulli-Stirling exponential series
        L = [(0, 1)] * (Rmax + 1)
        s = 1
        while s <= Rmax:
            bp = bernoulli_poly(2 * s + 1, rat_add(xj, (1, 1)), B, C)
            L[s] = rat_div(rat_mul((4, 1), bp), (2 * s * (2 * s + 1), 1))
            s = s + 1
        Eser = [(0, 1)] * (Rmax + 1)
        Eser[0] = (1, 1)
        n = 1
        while n <= Rmax:
            acc = (0, 1)
            s = 1
            while s <= n:
                acc = rat_add(acc, rat_mul(rat_mul((s, 1), L[s]), Eser[n - s]))
                s = s + 1
            Eser[n] = rat_div(acc, (n, 1))
            n = n + 1

        # (3) Euler-number factorization R_j(t) * G_pm(t)
        q = [(0, 1)] * (Rmax + 1)
        q[0] = (1, 1)
        if j % 2 == 1:
            a = (j + 1) // 2
            g = gp
            l = 0
            while l < a:
                c = rat_norm(4 * l + 3, 4)
                c2 = rat_mul(c, c)
                rep = 0
                while rep < 2:
                    n = 1
                    while n <= Rmax:
                        q[n] = rat_add(q[n], rat_mul(c2, q[n - 1]))
                        n = n + 1
                    rep = rep + 1
                l = l + 1
        else:
            a = j // 2
            g = gm
            l = 0
            while l <= a:
                c = rat_norm(4 * l + 1, 4)
                c2 = rat_mul(c, c)
                rep = 0
                while rep < 2:
                    n = 1
                    while n <= Rmax:
                        q[n] = rat_add(q[n], rat_mul(c2, q[n - 1]))
                        n = n + 1
                    rep = rep + 1
                l = l + 1
        Fser = [(0, 1)] * (Rmax + 1)
        n = 0
        while n <= Rmax:
            acc = (0, 1)
            k = 0
            while k <= n:
                acc = rat_add(acc, rat_mul(q[k], g[n - k]))
                k = k + 1
            Fser[n] = acc
            n = n + 1

        # Prefactor P_j = ((4*xj - 1)/xj**2) * ((2j+1)!!)**4 / (2**(4j+6) * (2j+1)!)
        df = D[j + 1]
        df4 = df * df * df * df
        p2 = 1
        i = 0
        while i < 4 * j + 6:
            p2 = p2 * 2
            i = i + 1
        Pj = rat_mul(
            rat_div(rat_sub(rat_mul((4, 1), xj), (1, 1)), rat_mul(xj, xj)),
            rat_norm(df4, p2 * F[2 * j + 1]),
        )

        r = 0
        while r <= Rmax:
            m = j + r
            # Direct Miana-Newton-Romero sum (1)
            p2m = 1
            i = 0
            while i < 2 * m + 4:
                p2m = p2m * 2
                i = i + 1
            pref = rat_div(
                rat_sub(rat_mul((4, 1), xj), (1, 1)),
                rat_mul((p2m, 1), rat_mul(xj, xj)),
            )
            tot = (0, 1)
            k = j + 1
            p2k = 1
            i = 0
            while i < j:
                p2k = p2k * 2
                i = i + 1
            while k <= m + 1:
                ff = falling_rat(rat_mul((2, 1), xj), k)
                ff2 = rat_mul(ff, ff)
                num_int = D[k] * A[m + 1][k]
                if (k - j - 1) % 2 == 1:
                    num_int = -num_int
                den_int = p2k * F[j] * F[k - j - 1]
                tot = rat_add(tot, rat_mul(rat_norm(num_int, den_int), ff2))
                p2k = p2k * 2
                k = k + 1
            rho_direct = rat_mul(pref, tot)
            rho_bern = rat_mul(Pj, Eser[r])
            rho_fact = rat_mul(Pj, Fser[r])
            if not (rat_eq(rho_direct, rho_bern) and rat_eq(rho_direct, rho_fact)):
                return (False, "CHECK1_FAIL_IDENTITY")
            if j == 1 and m == 10:
                target = rat_norm(-21925807608900525, 288230376151711744)
                if neg_mode == 1:
                    # Negative control 1: falsely claim rho_{10,1} > 0
                    if rho_direct[0] < 0:
                        return (False, "NEG1_CAUGHT_RHO10_1_NEGATIVE")
                if not rat_eq(rho_direct, target):
                    return (False, "CHECK1_FAIL_COUNTEREX")
            checks = checks + 1
            r = r + 1
        j = j + 1

    return (True, "CHECK1_BERNOULLI_STIRLING_IDENTITY PASS pairs=%d" % checks)


def check2_universal_g_alternation(neg_mode, gp, gm):
    # Verify G_+(t) * G_-(t) == 1 through t**16 and exact sign alternation of gp[0..16], gm[1..16]
    N = 16
    alt_checks = 0
    inv_checks = 0
    n = 0
    while n <= N:
        if n % 2 == 0:
            if gp[n][0] <= 0:
                return (False, "CHECK2_FAIL_GP_SIGN")
        else:
            if gp[n][0] >= 0:
                return (False, "CHECK2_FAIL_GP_SIGN")
        if n == 0:
            if not rat_eq(gm[0], (1, 1)):
                return (False, "CHECK2_FAIL_GM0")
        elif n % 2 == 1:
            if gm[n][0] <= 0:
                return (False, "CHECK2_FAIL_GM_SIGN")
        else:
            if neg_mode == 2 and n == 2:
                # Negative control 2: falsely assert g_2_minus > 0
                if gm[n][0] < 0:
                    return (False, "NEG2_CAUGHT_GM2_NEGATIVE")
            if gm[n][0] >= 0:
                return (False, "CHECK2_FAIL_GM_SIGN")
        alt_checks = alt_checks + 1

        prod_n = (0, 1)
        k = 0
        while k <= n:
            prod_n = rat_add(prod_n, rat_mul(gp[k], gm[n - k]))
            k = k + 1
        expected = (1, 1) if n == 0 else (0, 1)
        if not rat_eq(prod_n, expected):
            return (False, "CHECK2_FAIL_INV")
        inv_checks = inv_checks + 1
        n = n + 1

    return (True, "CHECK2_UNIVERSAL_G_ALTERNATION PASS alt=%d inv=%d" % (alt_checks, inv_checks))


def check3_universal_positivity_band(neg_mode, E):
    # Verify exact integer L_s(j) > 0 for ALL 1 <= j <= 10 and ALL 1 <= s <= 4*j (220 checks),
    # certifying rho_{m,j} > 0 on the universal band j <= m <= 5*j.
    # Scaled by 4**(2s): (-1)**(j+1) * E_{2s} + 4 * sum_{0 <= k < x_j} (2*j + 1 - 4*k)**(2s) > 0.
    checks = 0
    j = 1
    while j <= 10:
        s = 1
        while s <= 4 * j:
            pole_sum = 0
            k = 0
            while 4 * k < 2 * j + 1:
                base = 2 * j + 1 - 4 * k
                # base**(2*s)
                pw = 1
                i = 0
                while i < 2 * s:
                    pw = pw * base
                    i = i + 1
                pole_sum = pole_sum + pw
                k = k + 1
            e_term = E[s]
            if (j + 1) % 2 == 1:
                e_term = -e_term
            val = e_term + 4 * pole_sum
            if neg_mode == 3 and j == 1 and s == 4:
                # Negative control 3: falsely claim L_4(1) <= 0
                if val > 0:
                    return (False, "NEG3_CAUGHT_POS_BAND")
            if val <= 0:
                return (False, "CHECK3_FAIL_LS")
            checks = checks + 1
            s = s + 1
        j = j + 1

    return (True, "CHECK3_UNIVERSAL_POSITIVITY_BAND PASS checks=%d" % checks)


def check4_exact_sign_thresholds(neg_mode, A, F, D):
    # Exact pure-integer verification of the complete sign pattern and exact unique even
    # thresholds m*(j) = [10, 16, 20, 26, 32, 38, 44, 48, 54, 60] for j = 1..10, j <= m <= 65.
    expected_mstar = [0, 10, 16, 20, 26, 32, 38, 44, 48, 54, 60]
    total_pairs = 0
    j = 1
    while j <= 10:
        first_neg = -1
        m = j
        while m <= 65:
            Rmax = m - j
            tot = 0
            p8 = 1
            # Precompute 8**(Rmax - r) backwards or loop from r = Rmax down to 0
            r = Rmax
            while r >= 0:
                k = j + 1 + r
                df_r = D[r]
                num = df_r * df_r * D[k] * A[m + 1][k]
                scale = p8 * (F[Rmax] // F[r])
                term = num * scale
                if r % 2 == 1:
                    tot = tot - term
                else:
                    tot = tot + term
                p8 = p8 * 8
                r = r - 1
            if tot == 0:
                return (False, "CHECK4_FAIL_ZERO")
            is_pos = (tot > 0)
            if first_neg == -1 and not is_pos:
                first_neg = m
            if first_neg == -1:
                if not is_pos:
                    return (False, "CHECK4_FAIL_PRE")
            else:
                want_pos = (m % 2 == 1)
                if is_pos != want_pos:
                    return (False, "CHECK4_FAIL_ALT")
            total_pairs = total_pairs + 1
            m = m + 1
        if neg_mode == 4 and j == 3:
            # Negative control 4: falsely claim m*(3) == 22 (true value is 20)
            if first_neg != 22:
                return (False, "NEG4_CAUGHT_MSTAR_J3")
        if first_neg != expected_mstar[j]:
            return (False, "CHECK4_FAIL_MSTAR")
        j = j + 1

    return (True, "CHECK4_EXACT_SIGN_THRESHOLDS PASS pairs=%d j_max=10" % total_pairs)


def check5_pole_brackets_and_saddle(neg_mode):
    # Exact rational verification of ALL pole brackets for j = 1..5 at m = j + 1
    # (using 4*ln(2) > 277/100) plus universal j = 1 decay ratio and saddle jump (294/100)**4 > 74.
    (void_neg,) = (neg_mode,)
    bracket_checks = 0
    j = 1
    while j <= 5:
        m = j + 1
        k = 0
        while 4 * k < 2 * j + 1:
            # Exact upper bound on 2*(psi(j+3/2-k) - psi(k+1)) = 4*sum(i=0..j-k) 1/(2i+1) - 2*sum(i=1..k) 1/i - 4*ln(2)
            H_odd = (0, 1)
            i = 0
            while i <= j - k:
                H_odd = rat_add(H_odd, rat_norm(1, 2 * i + 1))
                i = i + 1
            H_k = (0, 1)
            i = 1
            while i <= k:
                H_k = rat_add(H_k, rat_norm(1, i))
                i = i + 1
            ub = rat_sub(rat_sub(rat_mul((4, 1), H_odd), rat_mul((2, 1), H_k)), rat_norm(277, 100))
            lhs = rat_norm(4 * (2 * m + 2), 2 * j + 1 - 4 * k)
            if not rat_lt(ub, lhs):
                return (False, "CHECK5_FAIL_BRACKET")
            bracket_checks = bracket_checks + 1
            k = k + 1
        j = j + 1

    # Check 8/(pi*e) < 1 and (294/100)**4 > 74
    if not (8 * 10000 < 314 * 271):
        return (False, "CHECK5_FAIL_BAND_BASE")
    if not (74 * 100000000 < 294 * 294 * 294 * 294):
        return (False, "CHECK5_FAIL_SADDLE_JUMP")

    return (True, "CHECK5_POLE_BRACKETS_AND_SADDLE PASS brackets=%d" % bracket_checks)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        return 1

    C = build_comb(82)
    F = build_fact(70)
    D = build_dfact(70)
    A = build_alpha(67)
    E = build_euler_even(40, C)
    B = build_bernoulli(24, C)
    gp, gm = build_universal_g(16, E)

    ok1, msg1 = check1_bernoulli_stirling_identity(neg_mode, A, F, D, B, C, gp, gm)
    sys.stdout.write(msg1 + "\n")
    if not ok1:
        return 1

    ok2, msg2 = check2_universal_g_alternation(neg_mode, gp, gm)
    sys.stdout.write(msg2 + "\n")
    if not ok2:
        return 1

    ok3, msg3 = check3_universal_positivity_band(neg_mode, E)
    sys.stdout.write(msg3 + "\n")
    if not ok3:
        return 1

    ok4, msg4 = check4_exact_sign_thresholds(neg_mode, A, F, D)
    sys.stdout.write(msg4 + "\n")
    if not ok4:
        return 1

    ok5, msg5 = check5_pole_brackets_and_saddle(neg_mode)
    sys.stdout.write(msg5 + "\n")
    if not ok5:
        return 1

    sys.stdout.write("ALL_CHECKS_PASS\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
