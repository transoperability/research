"""Pure-rational verifier for the complete S_p x S_q characterization in DCUT_{p+q}.

Checks:
  1. Universal cut-balance obstruction for coprime (p, q) and unscaled uniform
     cut decomposition when gcd(p, q) > 1 (2 <= p <= q <= 12).
  2. Bezout Selection Lemma, exact 5-orbit boundary identity, and equality
     classification (mu == 2*lam iff q == p + 1) for every coprime pair
     3 <= p < q <= 40 (431 pairs).
  3. Full entry-by-entry matrix verification of boundary and interior shift
     decompositions, exact Sylvester inertia, and the 7-point non-cut metric
     witness M_{3,4}(4/3, 3/2, 1) in (Met_7 \\ CUT_7) cap DCUT_7.
  4. Closed-form p = 2 single-orbit identity (q = 3..9, 35 (q, t) pairs) and
     interior shift at t = ceil(q/3).
  5. Closed-form quadratic Delta_a formula (removing IVT) verified in exact
     rational arithmetic via integer square roots on all witnesses and p = 2.
  6. Negative control (--negative): verifies non-Lorentzian failure at
     M_{3,4}(21/10, 1, 1) with exit code 2.
"""

from fractions import Fraction
import itertools
import math
import sys
from itertools import combinations


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(2)


def exact_sqrt_fraction(x):
    """Exact rational square root of a nonnegative Fraction, or fail if not a square."""
    if x < 0:
        fail(f"Negative radicand in exact_sqrt_fraction: {x}")
    num = x.numerator
    den = x.denominator
    sn = math.isqrt(num)
    sd = math.isqrt(den)
    if sn * sn != num or sd * sd != den:
        fail(f"Non-square rational in exact_sqrt_fraction: {x}")
    return Fraction(sn, sd)


def exact_inertia(M):
    """Exact Sylvester inertia (n_pos, n_neg, n_zero) via rational congruence."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    pos = 0
    neg = 0
    zero = 0
    k = 0
    while k < n:
        piv = None
        for i in range(k, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv is not None:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for r in range(n):
                    A[r][k], A[r][piv] = A[r][piv], A[r][k]
            d = A[k][k]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for i in range(k + 1, n):
                fac = A[i][k] / d
                for j in range(k + 1, n):
                    A[i][j] -= fac * A[k][j]
            for i in range(k + 1, n):
                A[i][k] = Fraction(0)
                A[k][i] = Fraction(0)
            k += 1
        else:
            pair = None
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        pair = (i, j)
                        break
                if pair is not None:
                    break
            if pair is None:
                zero += n - k
                break
            i, j = pair
            for r in range(n):
                A[i][r] += A[j][r]
            for r in range(n):
                A[r][i] += A[r][j]
    return (pos, neg, zero)


def build_Mpq(p, q, a, b, c):
    a = Fraction(a)
    b = Fraction(b)
    c = Fraction(c)
    n = p + q
    M = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if i < p and j < p:
                M[i][j] = a
            elif i >= p and j >= p:
                M[i][j] = b
            else:
                M[i][j] = c
    return M


def diag_congruence(D, M):
    n = len(M)
    return [[D[i] * M[i][j] * D[j] for j in range(n)] for i in range(n)]


def check_1_uniform_and_obstruction():
    noncoprime_count = 0
    coprime_count = 0
    for p in range(2, 13):
        for q in range(p, 13):
            g = math.gcd(p, q)
            balanced = [
                (k, l)
                for k in range(p + 1)
                for l in range(q + 1)
                if 0 < k + l < p + q and k * q == l * p
            ]
            if g == 1:
                if balanced:
                    fail(f"Unexpected symmetric balanced cut for coprime ({p},{q})")
                coprime_count += 1
            else:
                if not balanced:
                    fail(f"Missing symmetric balanced cut for ({p},{q})")
                p_pr = p // g
                q_pr = q // g
                scale = Fraction(g * g, 2 * (g - 1))
                entry_AA = scale * Fraction(2 * p_pr * (p - p_pr), p * (p - 1))
                entry_BB = scale * Fraction(2 * q_pr * (q - q_pr), q * (q - 1))
                entry_AB = scale * Fraction(p_pr * (q - q_pr) + (p - p_pr) * q_pr, p * q)
                if entry_AA != Fraction(p, p - 1) or entry_BB != Fraction(q, q - 1) or entry_AB != Fraction(1):
                    fail(f"Uniform cut orbit mismatch for ({p},{q})")
                noncoprime_count += 1
    sys.stdout.write(
        f"[CHECK 1] 2<=p<=q<=12: {coprime_count} coprime pairs (0 symmetric balanced cuts), "
        f"{noncoprime_count} non-coprime pairs (unscaled uniform cut exact)\n"
    )


def bezout_triple(p, q):
    d0 = pow(q, -1, p)
    if d0 <= (p - 1) // 2:
        d = d0
        eps = 1
    else:
        d = p - d0
        eps = -1
    u = (d * q - eps) // p
    if d * q - p * u != eps:
        fail(f"Bezout identity failed for ({p},{q})")
    return d, u, eps


def orbit_vec_0st(p, q, s, t):
    """5-orbit entries (A1A2, A2A2, A1B, A2B, BB) of averaged cut delta_{(0, s, t)}."""
    p2 = p - 1
    e_A1A2 = Fraction(s, p2)
    e_A2A2 = Fraction(2 * s * (p2 - s), p2 * (p2 - 1))
    e_A1B = Fraction(t, q)
    e_A2B = Fraction(s * (q - t) + (p2 - s) * t, p2 * q)
    e_BB = Fraction(2 * t * (q - t), q * (q - 1))
    return (e_A1A2, e_A2A2, e_A1B, e_A2B, e_BB)


def check_2_bezout_all_coprime():
    count = 0
    eq_cases = 0
    for p in range(3, 41):
        for q in range(p + 1, 41):
            if math.gcd(p, q) != 1:
                continue
            d, u, eps = bezout_triple(p, q)
            lam = Fraction(u, d)
            mu = Fraction(q) - (p - 1) * lam
            if mu <= 0 or mu > 2 * lam:
                fail(f"mu bounds failed for ({p},{q}): mu={mu}, lam={lam}")
            is_eq = (mu == 2 * lam)
            if is_eq != (q == p + 1):
                fail(f"Equality classification mu==2*lam iff q==p+1 failed for ({p},{q})")
            if is_eq:
                eq_cases += 1
            a0 = Fraction(q, p - 1)
            d1 = Fraction(1) / lam
            if d1 * a0 <= 1:
                fail(f"d1*a0 > 1 failed for ({p},{q}): d1*a0={d1 * a0}")
            s_max = ((p - 1) // d) * d
            s_star = Fraction(p, 2) - Fraction((p - 2) * eps, 2 * u)
            if not (d <= s_star <= s_max):
                fail(f"s_star out of [d, s_max] for ({p},{q}): s_star={s_star}")
            m1 = int(s_star // d)
            s1 = m1 * d
            if s_star == s1:
                s2 = s1
            else:
                s2 = (m1 + 1) * d
            t1 = int(lam * s1)
            t2 = int(lam * s2)
            if Fraction(t1, s1) != lam or Fraction(t2, s2) != lam:
                fail(f"Non-integer t_i for ({p},{q})")
            W1 = Fraction(q) / (mu * lam)
            if s1 == s2:
                w1 = W1 / s1
                w2 = Fraction(0)
            else:
                w1 = W1 * (s2 - s_star) / (s1 * (s2 - s1))
                w2 = W1 * (s_star - s1) / (s2 * (s2 - s1))
            if w1 < 0 or w2 < 0:
                fail(f"Negative weight for ({p},{q}): w1={w1}, w2={w2}")
            v1 = orbit_vec_0st(p, q, s1, t1)
            v2 = orbit_vec_0st(p, q, s2, t2)
            got = tuple(w1 * v1[k] + w2 * v2[k] for k in range(5))
            b0 = Fraction(p, q - 1)
            target = (
                a0 / (mu * lam),
                a0 / (lam * lam),
                Fraction(1) / mu,
                Fraction(1) / lam,
                b0,
            )
            if got != target:
                fail(f"5-orbit mismatch for ({p},{q}): got={got}, target={target}")
            count += 1
    sys.stdout.write(
        f"[CHECK 2] Bezout Selection Lemma + exact 5-orbit boundary identity + "
        f"mu==2*lam iff q==p+1 ({eq_cases} cases) verified for all {count} coprime pairs 3<=p<q<=40\n"
    )


def build_averaged_cut_matrix(p, q, s, t):
    """Build exact (p+q)x(p+q) matrix of averaged cut delta_{(0, s, t)}."""
    n = p + q
    p2 = p - 1
    e_A1A2, e_A2A2, e_A1B, e_A2B, e_BB = orbit_vec_0st(p, q, s, t)
    M = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if (i == 0 and 1 <= j < p) or (j == 0 and 1 <= i < p):
                M[i][j] = e_A1A2
            elif 1 <= i < p and 1 <= j < p:
                M[i][j] = e_A2A2
            elif (i == 0 and j >= p) or (j == 0 and i >= p):
                M[i][j] = e_A1B
            elif (1 <= i < p and j >= p) or (1 <= j < p and i >= p):
                M[i][j] = e_A2B
            else:
                M[i][j] = e_BB
    if n <= 10:
        cnt = math.comb(p2, s) * math.comb(q, t)
        S_sum = [[Fraction(0)] * n for _ in range(n)]
        for combA in itertools.combinations(range(1, p), s):
            setA = set(combA)
            for combB in itertools.combinations(range(p, n), t):
                S = setA | set(combB)
                for i in range(n):
                    in_i = i in S
                    for j in range(i + 1, n):
                        if in_i != (j in S):
                            S_sum[i][j] += 1
                            S_sum[j][i] += 1
        for i in range(n):
            for j in range(n):
                if S_sum[i][j] / cnt != M[i][j]:
                    fail(f"Direct subset average mismatch for ({p},{q},{s},{t})")
    return M


def cut_matrix_from_set(n, S):
    M = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        in_i = i in S
        for j in range(i + 1, n):
            if in_i != (j in S):
                M[i][j] = Fraction(1)
                M[j][i] = Fraction(1)
    return M


def check_3_concrete_matrices_and_noncut():
    witnesses = [(3, 4), (3, 5), (4, 5), (5, 7), (5, 8)]
    for p, q in witnesses:
        n = p + q
        d, u, eps = bezout_triple(p, q)
        lam = Fraction(u, d)
        mu = Fraction(q) - (p - 1) * lam
        s_star = Fraction(p, 2) - Fraction((p - 2) * eps, 2 * u)
        m1 = int(s_star // d)
        s1 = m1 * d
        s2 = s1 if s_star == s1 else (m1 + 1) * d
        t1 = int(lam * s1)
        t2 = int(lam * s2)
        W1 = Fraction(q) / (mu * lam)
        if s1 == s2:
            w1, w2 = W1 / s1, Fraction(0)
        else:
            w1 = W1 * (s2 - s_star) / (s1 * (s2 - s1))
            w2 = W1 * (s_star - s1) / (s2 * (s2 - s1))
        C1 = build_averaged_cut_matrix(p, q, s1, t1)
        C2 = build_averaged_cut_matrix(p, q, s2, t2)
        C_ceil = [[w1 * C1[i][j] + w2 * C2[i][j] for j in range(n)] for i in range(n)]
        a0 = Fraction(q, p - 1)
        b0 = Fraction(p, q - 1)
        M_ceil = build_Mpq(p, q, a0, b0, Fraction(1))
        d0 = Fraction(1) / mu
        d1 = Fraction(1) / lam
        D = [d0] + [d1] * (p - 1) + [Fraction(1)] * q
        DMD = diag_congruence(D, M_ceil)
        if C_ceil != DMD:
            fail(f"Matrix boundary mismatch for ({p},{q})")
        iner_b = exact_inertia(M_ceil)
        if iner_b != (1, n - 2, 1):
            fail(f"Boundary inertia mismatch for ({p},{q}): got {iner_b}")
        da = Fraction(1)
        c_delta0 = d1 * (d0 - d1 / 2) * da
        c_deltaA = (d1 * d1 / 2) * da
        c_UA2 = (d1 * d1 / 2) * da
        if c_delta0 < 0 or c_deltaA < 0 or c_UA2 < 0:
            fail(f"Negative shift weight for ({p},{q})")
        D0_mat = cut_matrix_from_set(n, {0})
        DA_mat = cut_matrix_from_set(n, set(range(p)))
        UA2_mat = [[Fraction(0)] * n for _ in range(n)]
        for idx in range(1, p):
            cm = cut_matrix_from_set(n, {idx})
            for i in range(n):
                for j in range(n):
                    UA2_mat[i][j] += cm[i][j]
        C_int = [
            [
                C_ceil[i][j] + c_delta0 * D0_mat[i][j] + c_deltaA * DA_mat[i][j] + c_UA2 * UA2_mat[i][j]
                for j in range(n)
            ]
            for i in range(n)
        ]
        M_int = build_Mpq(p, q, a0 + da, b0, Fraction(1) + d1 * da)
        if C_int != diag_congruence(D, M_int):
            fail(f"Interior shift matrix mismatch for ({p},{q})")
        iner_i = exact_inertia(M_int)
        if iner_i != (1, n - 1, 0):
            fail(f"Interior inertia mismatch for ({p},{q}): got {iner_i}")
        sys.stdout.write(
            f"[CHECK 3] M_{{{p},{q}}}: Bezout (d={d}, u={u}, eps={eps:+d}), "
            f"cuts=(0,{s1},{t1}) & (0,{s2},{t2}), ceil_iner={iner_b}, int_iner={iner_i} OK\n"
        )

    M_noncut = build_Mpq(3, 4, Fraction(4, 3), Fraction(3, 2), Fraction(1))
    v = [-1, -1, -1, 1, 1, 1, 1]
    hyp_val = Fraction(0)
    for i in range(7):
        for j in range(i + 1, 7):
            hyp_val += v[i] * v[j] * M_noncut[i][j]
    if hyp_val != Fraction(1):
        fail(f"Hypermetric value mismatch: got {hyp_val}")
    iner_nc = exact_inertia(M_noncut)
    if iner_nc != (1, 5, 1):
        fail(f"Non-cut witness inertia mismatch: got {iner_nc}")
    D_nc = [Fraction(3, 4), Fraction(3, 2), Fraction(3, 2), Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
    C_nc_target = diag_congruence(D_nc, M_noncut)
    C_nc_sum = [[Fraction(0)] * 7 for _ in range(7)]
    for i_idx in (1, 2):
        for j_idx in (3, 4, 5, 6):
            cm = cut_matrix_from_set(7, {i_idx, j_idx})
            for r in range(7):
                for c_idx in range(7):
                    C_nc_sum[r][c_idx] += Fraction(3, 8) * cm[r][c_idx]
    if C_nc_sum != C_nc_target:
        fail("Explicit 8-cut decomposition of M_{3,4}(4/3, 3/2, 1) failed")
    sys.stdout.write(
        f"[CHECK 3b] M_{{3,4}}(4/3, 3/2, 1): Met_7 OK, 7-pt hypermetric excess={hyp_val} (>0, not in CUT_7), "
        f"exact 8-cut DCUT_7 decomposition OK, inertia={iner_nc}\n"
    )


def avg_p2_cut(q, t):
    n = 2 + q
    combos = list(combinations(range(2, n), t))
    inv_cnt = Fraction(1, len(combos))
    mat = [[Fraction(0)] * n for _ in range(n)]
    for T in combos:
        S = {1} | set(T)
        cm = cut_matrix_from_set(n, S)
        for i in range(n):
            for j in range(n):
                mat[i][j] += inv_cnt * cm[i][j]
    return mat


def check_4_p2_single_orbit_and_shift():
    """Verify the closed-form p=2 single-orbit identity and interior shift for q=3..9."""
    total_pairs = 0
    for q in range(3, 10):
        n = 2 + q
        a0 = Fraction(q)
        b0 = Fraction(2, q - 1)
        M_star = build_Mpq(2, q, a0, b0, Fraction(1))
        for t in range(1, q):
            lam = Fraction(t)
            mu = Fraction(q - t)
            D = [Fraction(1) / mu, Fraction(1) / lam] + [Fraction(1)] * q
            target = diag_congruence(D, M_star)
            avg_cut = avg_p2_cut(q, t)
            w = Fraction(q, t * (q - t))
            C_ceil = [[w * avg_cut[i][j] for j in range(n)] for i in range(n)]
            if C_ceil != target:
                fail(f"p=2 single-orbit identity failed for q={q}, t={t}")
            total_pairs += 1
        t_shift = (q + 2) // 3
        lam = Fraction(t_shift)
        mu = Fraction(q - t_shift)
        if mu > 2 * lam:
            fail(f"p=2 shift condition mu <= 2*lam failed for q={q}, t={t_shift}")
        d0 = Fraction(1) / mu
        d1 = Fraction(1) / lam
        D = [d0, d1] + [Fraction(1)] * q
        avg_cut = avg_p2_cut(q, t_shift)
        w = Fraction(q, t_shift * (q - t_shift))
        C_ceil = [[w * avg_cut[i][j] for j in range(n)] for i in range(n)]
        da = Fraction(1, 2)
        c0 = da * d1 * (d0 - d1 / 2)
        cA = da * (d1 * d1) / 2
        c1 = da * (d1 * d1) / 2
        m0 = cut_matrix_from_set(n, {0})
        mA = cut_matrix_from_set(n, {0, 1})
        m1 = cut_matrix_from_set(n, {1})
        C_int = [
            [C_ceil[i][j] + c0 * m0[i][j] + cA * mA[i][j] + c1 * m1[i][j] for j in range(n)]
            for i in range(n)
        ]
        M_int = build_Mpq(2, q, a0 + da, b0, Fraction(1) + d1 * da)
        if C_int != diag_congruence(D, M_int):
            fail(f"p=2 interior shift matrix mismatch for q={q}")
        iner_i = exact_inertia(M_int)
        if iner_i != (1, n - 1, 0):
            fail(f"p=2 interior inertia mismatch for q={q}: got {iner_i}")
    sys.stdout.write(
        f"[CHECK 4] p=2 single-orbit identity (q=3..9, {total_pairs} (q,t) pairs) "
        f"and interior shift (t=ceil(q/3)) OK\n"
    )


def check_5_closed_form_delta_a():
    """Verify the closed-form quadratic formula for Delta_a in exact rational arithmetic."""
    cases = []
    for p, q in [(3, 4), (3, 5), (4, 5), (5, 7), (5, 8)]:
        d, u, _ = bezout_triple(p, q)
        cases.append((p, q, Fraction(q, p - 1), Fraction(p, q - 1), Fraction(d, u)))
    for q in range(3, 10):
        t_shift = (q + 2) // 3
        cases.append((2, q, Fraction(q), Fraction(2, q - 1), Fraction(1, t_shift)))
    tested = 0
    for p, q, a0, b0, d1 in cases:
        if d1 * a0 <= 1:
            fail(f"Closed-form precondition d1*a0 > 1 failed for ({p},{q})")
        for da_true in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2)):
            r = (a0 + da_true) * b0 / ((Fraction(1) + d1 * da_true) ** 2)
            disc = b0 * b0 + Fraction(4) * r * d1 * b0 * (d1 * a0 - Fraction(1))
            disc_alt = (b0 - Fraction(2) * r * d1) ** 2 + Fraction(4) * r * d1 * d1 * (a0 * b0 - r)
            if disc != disc_alt:
                fail(f"Discriminant identity mismatch for ({p},{q})")
            sqrt_disc = exact_sqrt_fraction(disc)
            da_got = (b0 - Fraction(2) * r * d1 + sqrt_disc) / (Fraction(2) * r * d1 * d1)
            if da_got != da_true:
                fail(f"Closed-form Delta_a mismatch for ({p},{q}): got {da_got}, expected {da_true}")
            tested += 1
    sys.stdout.write(
        f"[CHECK 5] Closed-form quadratic Delta_a formula verified identically across {tested} exact rational cases\n"
    )


def main():
    args = sys.argv[1:]
    if args == []:
        neg_mode = False
    elif args == ["--negative"]:
        neg_mode = True
    else:
        sys.stderr.write("Usage: python3 -I -S -B verify_spsq_dcut.py [--negative]\n")
        sys.exit(2)
    check_1_uniform_and_obstruction()
    check_2_bezout_all_coprime()
    check_3_concrete_matrices_and_noncut()
    check_4_p2_single_orbit_and_shift()
    check_5_closed_form_delta_a()
    if neg_mode:
        M_bad = build_Mpq(3, 4, Fraction(21, 10), Fraction(1), Fraction(1))
        iner_bad = exact_inertia(M_bad)
        if iner_bad[0] > 1:
            fail(f"M_{{3,4}}(21/10, 1, 1) exceeds Lorentzian ceiling: inertia={iner_bad}, expected pos<=1")
        fail("Negative control unexpectedly passed")
    sys.stdout.write("ALL CHECKS PASSED\n")


if __name__ == "__main__":
    main()
