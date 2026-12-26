#!/usr/bin/env python3
"""
Exact integer / Fraction verifier for:
Reversal-shift symmetry and palindromic returns for rich-word projections onto even alphabets.

Pure stdlib (collections, fractions); zero floating-point arithmetic; zero assert statements.
"""

from collections import defaultdict
from fractions import Fraction


def phi_step(m, w):
    out = []
    for c in w:
        if c < m - 1:
            out.append(0)
            out.append(c + 1)
        else:
            out.append(0)
            out.append(m - 1)
            out.append(m - 1)
    return out


def make_pi_even(d):
    k = d // 2
    m = 2 * d - 1
    s = d - 1

    def s_word(w):
        return [(c + k) % d for c in reversed(w)]

    pi = {0: [0]}
    for r in range(1, k):
        pi[2 * r - 1] = [0, r]
        pi[2 * r] = [0, r, r]
    pi[d - 1] = [0, k]
    cur = [0]
    for n in range(1, s + 1):
        img = []
        for c in cur:
            img.extend(pi[c])
        pi[s + n] = pi[s + n - 1] + s_word(img)
        cur = phi_step(m, cur)
    return pi


def apply_pi(pi, w):
    out = []
    for c in w:
        out.extend(pi[c])
    return out


def make_M(m):
    M = [[0] * m for _ in range(m)]
    for j in range(m):
        M[0][j] = 1
        if j < m - 1:
            M[j + 1][j] = 1
        else:
            M[m - 1][j] = 2
    return M


def mat_mul_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def vec_mat_mul(v, M):
    m = len(M)
    return [sum(v[i] * M[i][j] for i in range(m)) for j in range(m)]


def solve_3m(m, v):
    a = [Fraction(0)] * m
    b = [Fraction(0)] * m
    a[0] = Fraction(1)
    b[0] = Fraction(0)
    for i in range(1, m - 1):
        a[i] = a[i - 1] / 3
        b[i] = (Fraction(v[i]) + b[i - 1]) / 3
    a[m - 1] = a[m - 2]
    b[m - 1] = Fraction(v[m - 1]) + b[m - 2]
    x0 = (Fraction(v[0]) + sum(b)) / (3 - sum(a))
    return [a[i] * x0 + b[i] for i in range(m)]


def exact_c_sandwich(d):
    """Return exact rational bounds (c_L, c_U) such that c_L < (lam-2)/(3-lam) < c_U."""
    t = Fraction(1, 1 << (d - 1))
    eps_l0 = t * (1 - Fraction(d - 1, 1) * t / 2)
    eps_u = t / ((1 + eps_l0 / 2) ** (d - 1))
    eps_l = t / ((1 + eps_u / 2) ** (d - 1))
    return eps_l / (1 - eps_l), eps_u / (1 - eps_u)


def check_prop74_0free(d):
    m = 2 * d - 1
    pi = make_pi_even(d)
    blocks = {tuple(pi[j][1:]) for j in range(1, m)}
    lext = defaultdict(set)
    rext = defaultdict(set)
    bext = defaultdict(set)
    all_factors = set()
    for blk in blocks:
        wb = (0,) + blk + (0,)
        for i in range(len(wb)):
            for j in range(i + 1, len(wb) + 1):
                f = wb[i:j]
                if 0 not in f:
                    all_factors.add(f)
                    if i > 0:
                        lext[f].add((wb[i - 1],) + f)
                    if j < len(wb):
                        rext[f].add(f + (wb[j],))
                    if i > 0 and j < len(wb):
                        bext[f].add((wb[i - 1],) + f + (wb[j],))
    bs_count = 0
    fails = 0
    for f in all_factors:
        if len(lext[f]) >= 2 and len(rext[f]) >= 2:
            bs_count += 1
            bval = len(bext[f]) - len(lext[f]) - len(rext[f]) + 1
            if f != f[::-1]:
                if bval != 0:
                    fails += 1
            else:
                pext = [w for w in bext[f] if w == w[::-1]]
                if bval != len(pext) - 1:
                    fails += 1
    return bs_count, fails


def check_empty_factor_prop74(d):
    m = 2 * d - 1
    s = d - 1
    L = 2 * s
    pi = make_pi_even(d)
    u = [0]
    for _ in range(L + 2):
        u = phi_step(m, u)
    z = apply_pi(pi, u)
    bigrams = set((z[i], z[i + 1]) for i in range(len(z) - 1))
    lefts = set(b[0] for b in bigrams)
    rights = set(b[1] for b in bigrams)
    pal_ext = [b for b in bigrams if b[0] == b[1]]
    b_empty = len(bigrams) - len(lefts) - len(rights) + 1
    return (
        len(bigrams) == 3 * d - 2
        and len(lefts) == d
        and len(rights) == d
        and len(pal_ext) == d
        and b_empty == d - 1
        and b_empty == len(pal_ext) - 1
    )


def count_palindromic_substrings(w):
    n = len(w)
    pals = set()
    for c in range(n):
        l = r = c
        while l >= 0 and r < n and w[l] == w[r]:
            pals.add(w[l : r + 1])
            l -= 1
            r += 1
        l, r = c, c + 1
        while l >= 0 and r < n and w[l] == w[r]:
            pals.add(w[l : r + 1])
            l -= 1
            r += 1
    return len(pals)


def max_rational_exponent_prefix(w, max_p=350):
    n = len(w)
    best = Fraction(0)
    for p in range(1, min(max_p, n // 2) + 1):
        run = 0
        for i in range(n - p):
            if w[i] == w[i + p]:
                run += 1
                exp = Fraction(p + run, p)
                if exp > best:
                    best = exp
            else:
                run = 0
    return best


def run_all():
    pass_cnt = 0
    fail_cnt = 0

    def record(ok, label):
        nonlocal pass_cnt, fail_cnt
        if ok:
            pass_cnt += 1
        else:
            fail_cnt += 1
            print(f"FAIL: {label}")

    # 1. Baseline match: Theorems 1.2 & 1.5 (d=2 pi_1 and d=4 pi_1)
    pi2 = make_pi_even(2)
    record(
        pi2[0] == [0] and pi2[1] == [0, 1] and pi2[2] == [0, 1, 1],
        "baseline_d2_thm12",
    )
    pi4 = make_pi_even(4)
    expected_pi4 = {
        0: [0],
        1: [0, 1],
        2: [0, 1, 1],
        3: [0, 2],
        4: [0, 2, 2],
        5: [0, 2, 2, 3, 2, 2],
        6: [0, 2, 2, 3, 2, 2, 3, 3, 2, 2, 3, 2, 2],
    }
    record(pi4 == expected_pi4, "baseline_d4_thm15")

    # 2. Inductive decomposition, P_n recurrence, P_ret, symmetry for d=2..12; Prop 7.4 for d=4..10
    for d in [2, 4, 6, 8, 10, 12]:
        k = d // 2
        m = 2 * d - 1
        s = d - 1
        L = 2 * s
        pi = make_pi_even(d)

        def s_word(w):
            return [(c + k) % d for c in reversed(w)]

        # 2a. Source iterate decomposition phi_m^t(0) = phi_m^{t-1}(0)...phi_m^0(0) t (1 <= t <= L)
        iterates = [[0]]
        decomp_ok = True
        for t in range(1, L + 1):
            iterates.append(phi_step(m, iterates[-1]))
            expected = []
            for u in range(t - 1, -1, -1):
                expected.extend(iterates[u])
            expected.append(t)
            if iterates[t] != expected:
                decomp_ok = False
                break
        record(decomp_ok, f"iterate_decomp_d{d}")

        # 2b. Palindromic-tail recurrence P_1 = [k,k], P_n = P_{n-1} S(p_{n-1}) P_{n-1} (2 <= n <= s)
        pn_ok = (pi[s + 1] == [0, k, k])
        P = [k, k]
        for n in range(2, s + 1):
            p_prev = pi[n - 1][1:]
            P = P + s_word(p_prev) + P
            if pi[s + n] != [0] + P:
                pn_ok = False
                break
        record(pn_ok, f"pn_recurrence_d{d}")
        record(len(pi[L]) == (10 * (4 ** (k - 1)) - 1) // 3, f"max_image_len_d{d}")

        # 2c. P_ret with marker 0
        imgs = [tuple(pi[j]) for j in range(m)]
        pret_ok = (len(set(imgs)) == m) and (pi[0] == [0]) and all(
            pi[j][0] == 0 and (0 not in pi[j][1:]) and pi[j][1:] == pi[j][1:][::-1]
            for j in range(1, m)
        )
        record(pret_ok, f"pret_d{d}")

        # 2d. Symmetry identity S(pi_d(phi_m^n(L))) = pi_d(phi_m^{n+s}(0)) (0 <= n <= s)
        eq6_ok = True
        for n in range(s + 1):
            wL = [L]
            for _ in range(n):
                wL = phi_step(m, wL)
            wR = [0]
            for _ in range(n + s):
                wR = phi_step(m, wR)
            if s_word(apply_pi(pi, wL)) != apply_pi(pi, wR):
                eq6_ok = False
                break
        record(eq6_ok, f"eq6_d{d}")

        if 4 <= d <= 10:
            bs_cnt, p74_fails = check_prop74_0free(d)
            record(bs_cnt == 7 * k - 6 and p74_fails == 0, f"prop74_0free_d{d}")
            record(check_empty_factor_prop74(d), f"prop74_empty_d{d}")

    # 2e. Extended all-order symmetry (0 <= n <= s+3), auxiliary identities, and S-fixed factors (d=2,4,6,8)
    for d in [2, 4, 6, 8]:
        k = d // 2
        m = 2 * d - 1
        s = d - 1
        L = 2 * s
        pi = make_pi_even(d)

        def s_word(w):
            return [(c + k) % d for c in reversed(w)]

        X = [apply_pi(pi, [0])]
        Y = [apply_pi(pi, [L])]
        phi_0 = [0]
        phi_L = [L]
        for _ in range(2 * s + 3):
            phi_0 = phi_step(m, phi_0)
            phi_L = phi_step(m, phi_L)
            X.append(apply_pi(pi, phi_0))
            Y.append(apply_pi(pi, phi_L))

        sym_ext_ok = all(s_word(Y[n]) == X[n + s] for n in range(s + 4))
        y_rec_ok = all(Y[j + 1] == X[j] + Y[j] + Y[j] for j in range(s + 3))
        x_rec_ok = all(
            X[t] == sum([X[u] for u in range(t - 1, t - L - 1, -1)], []) + Y[t - L]
            for t in range(L, 2 * s + 4)
        )
        record(sym_ext_ok and y_rec_ok and x_rec_ok, f"all_order_sym_ext_d{d}")

        n_idx = next(n for n in range(len(X)) if len(X[n]) >= 40)
        s_fixed_ok = all(
            s_word(Y[n_idx][-t:] + X[n_idx][:t]) == (Y[n_idx][-t:] + X[n_idx][:t])
            and (Y[n_idx][-t:] + X[n_idx][:t])[::-1] != (Y[n_idx][-t:] + X[n_idx][:t])
            for t in range(1, 41)
        )
        record(s_fixed_ok, f"sfixed_even_len_d{d}")

    # 3. Prefix richness and sub-E* check (period p <= 300) for d=4, 6, 8
    for d in [4, 6, 8]:
        m = 2 * d - 1
        pi = make_pi_even(d)
        u = [0]
        while len(u) < 2500:
            u = phi_step(m, u)
        z = tuple(apply_pi(pi, u[:900]))[:2000]
        npals = count_palindromic_substrings(z)
        max_exp = max_rational_exponent_prefix(z, max_p=300)
        c_L, c_U = exact_c_sandwich(d)
        record(npals == len(z) and max_exp < 2 + c_L, f"prefix_rich_exp_d{d}")

    # 4. Exact length-row annihilator h^T (M^s (M - 2I) - I) == 0, closed forms, and margins for d=4..20
    for d in range(4, 22, 2):
        k = d // 2
        m = 2 * d - 1
        s = d - 1
        L = 2 * s
        q = [(5 * (1 << j) + ((-1) ** j)) // 3 - (1 if j == 0 else 0) for j in range(d)]

        if d <= 12:
            pi = make_pi_even(d)
            h_int = [len(pi[j]) for j in range(m)]
        else:
            h_int = [1] + [2, 3] * (k - 1) + [2]
            for i in range(1, s + 1):
                h_int.append(2 + sum(q[:i]))

        M = make_M(m)
        v = [h_int[0] + (h_int[j + 1] if j < m - 1 else 2 * h_int[m - 1]) - 2 * h_int[j] for j in range(m)]
        for _ in range(s):
            v = vec_mat_mul(v, M)
        record(v == h_int, f"length_row_annihilator_d{d}")

        a = [Fraction(q[s])]
        for t in range(s):
            a.append(2 * a[-1] + q[t])
        while len(a) <= L + 1:
            a.append(2 * a[-1] + a[-d])
        a_closed_ok = all(
            a[i] == (Fraction(1 << i) * (Fraction(5, 3) * (1 << s) + Fraction(5 * i, 6) - Fraction(13, 18)) - Fraction((-1) ** i, 9))
            for i in range(1, s + 1)
        )
        record(a_closed_ok, f"a_closedform_d{d}")

        b0 = Fraction(17 * (3 ** s) - 3, 12 * (3 ** s - 1))
        b = [b0]
        for t in range(L):
            b.append(3 * b[-1] - (a[t + 1] - 2 * a[t]))
        b_closed_ok = all(
            b[i] == (Fraction(5, 3) * (1 << i) + Fraction((-1) ** i, 12) + Fraction(7 * (3 ** i), 6 * (3 ** s - 1)))
            for i in range(1, s + 1)
        ) and all(b[s + i] - b[i] == a[i] for i in range(s + 1))
        record(b_closed_ok, f"b_closedform_d{d}")

        if d <= 12:
            h_frac = [Fraction(x) for x in h_int]
            y = [0] * m
            y[L] = 1
            mat_b_ok = True
            for t in range(d):
                u_sol = solve_3m(m, y)
                mu = [sum(M[i][j] * u_sol[j] for j in range(m)) - 2 * u_sol[i] for i in range(m)]
                bn_mat = sum(h_frac[i] * mu[i] for i in range(m))
                an_mat = sum(h_frac[i] * y[i] for i in range(m))
                if bn_mat != b[t] or an_mat != a[t]:
                    mat_b_ok = False
                    break
                y = mat_mul_vec(M, y)
            record(mat_b_ok, f"mat_closedform_d{d}")

        deltas = [Fraction(1 if i < s else 2 * h_int[i] - 1) for i in range(L)]
        g = []
        pref_q = Fraction(0)
        for i in range(L):
            g.append(b[i] - pref_q - deltas[i])
            pref_q += a[i + 1] - 2 * a[i]
        g0_formula = Fraction(5 * (3 ** s) + 9, 12 * (3 ** s - 1))
        ineq2_ok = (
            (g[:s] == g[s:])
            and (min(g) == g[0] == g0_formula)
            and (Fraction(5, 12) < g0_formula <= Fraction(6, 13))
            and all(g[i] >= Fraction(5, 4) for i in range(1, s))
        )
        record(ineq2_ok, f"ineq2_d{d}")

        c_L, c_U = exact_c_sandwich(d)
        lam_L = (2 + 3 * c_L) / (1 + c_L)
        lam_U = (2 + 3 * c_U) / (1 + c_U)
        lam_ok = (lam_L ** s) * (lam_L - 2) < 1 and (lam_U ** s) * (lam_U - 2) > 1
        record(lam_ok, f"lam_sandwich_d{d}")

        max_z_up = max(b[t] - c_L * a[t] for t in range(s))
        min_z_lo = min(b[t] - c_U * a[t] for t in range(s))
        record(max_z_up < Fraction(5, 12) and min_z_lo > Fraction(-5, 12), f"ineq1_sandwich_d{d}")

        contraction_bound = (3 - lam_L) / (lam_L - 1)
        record(contraction_bound < 1, f"contraction_d{d}")

    # 5. Four explicit counterexample checks
    pi6_bad = make_pi_even(6)
    pi6_bad[10] = pi6_bad[10][:-1] + [0]

    def s6_word(w):
        return [(c + 3) % 6 for c in reversed(w)]

    eq6_bad = (s6_word(pi6_bad[10]) == apply_pi(pi6_bad, [0, 1, 0, 2, 0, 1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 4]))
    record(not eq6_bad, "counterexample1_broken_S_d6")

    lam_u9 = Fraction(206, 100)
    lam_ok9 = (lam_u9 ** 8) * (lam_u9 - 2) > 1
    e_bound9 = 1 + Fraction(1, 3 - lam_u9)
    record(lam_ok9 and e_bound9 < Fraction(9, 4), "counterexample2_naive_odd_d5_fails_9_4")

    pi4_bad = make_pi_even(4)
    pi4_bad[4] = [0, 2, 1]
    pret_bad = all(pi4_bad[j][0] == 0 and pi4_bad[j][1:] == pi4_bad[j][1:][::-1] for j in range(1, 7))
    record(not pret_bad, "counterexample3_nonpal_pret_d4")

    # Mutated length row at d=6 fails annihilator
    h6_mut = [len(make_pi_even(6)[j]) for j in range(11)]
    h6_mut[-1] += 1
    M6 = make_M(11)
    v6 = [h6_mut[0] + (h6_mut[j + 1] if j < 10 else 2 * h6_mut[10]) - 2 * h6_mut[j] for j in range(11)]
    for _ in range(5):
        v6 = vec_mat_mul(v6, M6)
    record(v6 != h6_mut, "counterexample4_mutated_length_row_d6")

    print(
        f"LINGUA_RICH_EVEN_PASS checks={pass_cnt} fails={fail_cnt} "
        f"even_d=2,4..20 matrix_d=4..12 prop74_d=4..10 prefix_d=4,6,8 "
        f"baseline=2 counterexamples=4"
    )
    return 0 if fail_cnt == 0 else 1


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        raise SystemExit(2)
    raise SystemExit(run_all())
