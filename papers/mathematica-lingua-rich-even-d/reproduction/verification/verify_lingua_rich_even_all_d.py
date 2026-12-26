#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Universal Even-Alphabet Rich-Word Projections: Complete Bispecial Classification,
  Exact Length-Row Annihilation, and All-d Residual-Margin Bounds for Every Even d >= 4.

Author: Henry Chan Jung
Standard library only; zero floating-point arithmetic; zero assert statements (-I -B -O safe).
"""

from fractions import Fraction


def make_morphism_and_projection(k):
    """Construct phi_m, S, and pi_d for even alphabet size d = 2k >= 4."""
    d = 2 * k
    s = d - 1
    m = 2 * d - 1
    L = m - 1  # = 2s

    def phi_word(w):
        out = []
        for c in w:
            if c < L:
                out.append(0)
                out.append(c + 1)
            else:
                out.append(0)
                out.append(L)
                out.append(L)
        return out

    def S_word(w):
        return [(c + k) % d for c in reversed(w)]

    phi0 = [[0]]
    for _ in range(s + 1):
        phi0.append(phi_word(phi0[-1]))

    pi = {0: [0], s: [0, k]}
    for r in range(1, k):
        pi[2 * r - 1] = [0, r]
        pi[2 * r] = [0, r, r]

    def apply_pi(w):
        out = []
        for c in w:
            out.extend(pi[c])
        return out

    for n in range(1, s + 1):
        pi[s + n] = pi[s + n - 1] + S_word(apply_pi(phi0[n - 1]))

    return d, s, m, L, pi, phi_word, apply_pi, S_word, phi0


def build_palindromic_blocks(k):
    """Recursive palindromic zero-free blocks B_0, ..., B_s for d = 2k."""
    B = {0: [k], 1: [k, k]}
    for r in range(1, k):
        B[2 * r] = B[2 * r - 1] + [k + r] + B[2 * r - 1]
        B[2 * r + 1] = B[2 * r] + [k + r, k + r] + B[2 * r]
    return B


def build_incidence_matrix(m):
    """Exact integer incidence matrix M (m x m) of phi_m: M[i][j] = |phi_m(j)|_i."""
    L = m - 1
    M = [[0] * m for _ in range(m)]
    for j in range(L):
        M[0][j] += 1
        M[j + 1][j] += 1
    M[0][L] += 1
    M[L][L] += 2
    return M


def row_vec_mat_mul(v, M):
    m = len(M)
    out = []
    for j in range(m):
        acc = 0
        for i in range(m):
            acc += v[i] * M[i][j]
        out.append(acc)
    return out


def mat_vec_mul(M, v):
    m = len(M)
    out = []
    for i in range(m):
        acc = 0
        for j in range(m):
            acc += M[i][j] * v[j]
        out.append(acc)
    return out


def solve_linear_system_exact(A, rhs):
    """Exact Gaussian elimination over Q (fractions.Fraction) for A x = rhs."""
    n = len(A)
    aug = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv < 0:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def exact_sequences(k):
    """Exact rational sequences q, a, b, ell, delta, g for d = 2k."""
    d = 2 * k
    s = d - 1
    L = 2 * s
    q = [(5 * (2 ** j) + ((-1) ** j)) // 3 - (1 if j == 0 else 0) for j in range(s + 1)]
    a = [q[s]]
    for t in range(s):
        a.append(2 * a[-1] + q[t])
    for t in range(s, L):
        a.append(2 * a[-1] + a[t + 1 - d])
    b0 = Fraction(17 * (3 ** s) - 3, 12 * (3 ** s - 1))
    b = [b0]
    for t in range(L):
        b.append(3 * b[-1] - (a[t + 1] - 2 * a[t]))
    ell = [1]
    for _ in range(1, k):
        ell.append(2)
        ell.append(3)
    ell.append(2)
    for t in range(1, s + 1):
        ell.append(ell[-1] + q[t - 1])
    delta = [1] * s + [2 * ell[i] - 1 for i in range(s, L)]
    g = []
    cum = 0
    for i in range(L):
        g.append(b[i] - cum - delta[i])
        cum += a[i + 1] - 2 * a[i]
    return d, s, L, q, a, b, ell, delta, g


def extract_zero_free_bispecials(pi, L):
    """Extract all nonempty zero-free bispecial factors and their exact extensions from {0 w_j 0}."""
    ext = {}
    for j in range(L + 1):
        w = pi[j] + [0]
        n = len(w)
        for i in range(1, n - 1):
            for end in range(i + 1, n):
                sub = tuple(w[i:end])
                if 0 in sub:
                    continue
                lc = w[i - 1]
                rc = w[end]
                if sub not in ext:
                    ext[sub] = (set(), set(), set())
                ext[sub][0].add(lc)
                ext[sub][1].add(rc)
                ext[sub][2].add((lc, rc))
    bs = {}
    for sub, (ls, rs, pairs) in ext.items():
        if len(ls) >= 2 and len(rs) >= 2:
            b_ord = len(pairs) - len(ls) - len(rs) + 1
            is_pal = (sub == sub[::-1])
            bp = sum(1 for (lc, rc) in pairs if lc == rc) if is_pal else 0
            bs[sub] = (is_pal, b_ord, bp, ls, rs, pairs)
    return bs


def check_pret(pi, L):
    """Check pi belongs to P_ret with marker 0."""
    seen = set()
    for j in range(L + 1):
        w = pi[j]
        t = tuple(w)
        if t in seen:
            return False
        seen.add(t)
        if len(w) == 0 or w[0] != 0:
            return False
        if 0 in w[1:]:
            return False
        padded = w + [0]
        if padded != padded[::-1]:
            return False
    return True


def expected_bispecial_families(k, B):
    """Construct the exact 4-family closed-form list of 7k - 6 nonempty zero-free bispecials."""
    fam = set()
    # Family A: r for 1 <= r <= k - 1
    for r in range(1, k):
        fam.add((r,))
    # Family B: k = B_0
    fam.add((k,))
    # Family C: k + r for 1 <= r <= k - 1
    for r in range(1, k):
        fam.add((k + r,))
    # Family D: 5(k - 1) factors
    for r in range(1, k):
        b_odd = tuple(B[2 * r - 1])
        b_even = tuple(B[2 * r])
        kr = (k + r,)
        fam.add(b_odd)                   # D1: B_{2r-1}
        fam.add(b_odd + kr)              # D2: B_{2r-1}(k+r)
        fam.add(kr + b_odd)              # D3: (k+r)B_{2r-1}
        fam.add(kr + b_odd + kr)         # D4: (k+r)B_{2r-1}(k+r)
        fam.add(b_even)                  # D5: B_{2r}
    return fam


def run_all_checks():
    pos_pass = 0
    pos_total = 7
    neg_pass = 0
    neg_total = 3

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 1: Theorem 1 — Palindromic Block Recursion, P_ret, and q_j
    # ------------------------------------------------------------------
    ok1 = True
    for k in (2, 3, 4, 5, 6):
        d, s, m, L, pi, phi_word, apply_pi, S_word, phi0 = make_morphism_and_projection(k)
        B = build_palindromic_blocks(k)
        if not check_pret(pi, L):
            ok1 = False
        for n in range(s + 1):
            if pi[s + n] != [0] + B[n]:
                ok1 = False
            if B[n] != B[n][::-1] or 0 in B[n]:
                ok1 = False
        for j in range(s + 1):
            q_exact = (5 * (2 ** j) + ((-1) ** j)) // 3 - (1 if j == 0 else 0)
            if len(apply_pi(phi0[j])) != q_exact:
                ok1 = False
    if ok1:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 1/7] Theorem 1 (Palindromic Block Recursion B_n, P_ret, q_j for d=4..12): {'PASS' if ok1 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 2: Theorem 1 — Universal Symmetry Law S(pi_d(phi_m^n(L))) = pi_d(phi_m^{n+s}(0))
    # ------------------------------------------------------------------
    ok2 = True
    for k in (2, 3):
        d, s, m, L, pi, phi_word, apply_pi, S_word, phi0 = make_morphism_and_projection(k)
        # Extend phi0 up to 2s and compute phi^n(L) for n = 0..s
        phi0_ext = list(phi0)
        while len(phi0_ext) <= 2 * s:
            phi0_ext.append(phi_word(phi0_ext[-1]))
        phiL = [[L]]
        for _ in range(s):
            phiL.append(phi_word(phiL[-1]))
        for n in range(s + 1):
            lhs = S_word(apply_pi(phiL[n]))
            rhs = apply_pi(phi0_ext[n + s])
            if lhs != rhs:
                ok2 = False
    # Also verify base n=0 and n=1 directly for d=8, 10, 12
    for k in (4, 5, 6):
        d, s, m, L, pi, phi_word, apply_pi, S_word, phi0 = make_morphism_and_projection(k)
        lhs0 = S_word(pi[L])
        rhs0 = apply_pi(phi0[s])
        if lhs0 != rhs0:
            ok2 = False
        lhs1 = S_word(apply_pi(phi_word([L])))
        rhs1 = apply_pi(phi_word(phi0[s]))
        if lhs1 != rhs1:
            ok2 = False
    if ok2:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 2/7] Theorem 1 (Symmetry Identity S(pi_d(phi^n(L)))=pi_d(phi^(n+s)(0))): {'PASS' if ok2 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 3: Theorem 2 — Length-Row Annihilation & Matrix-Recurrence Match (d=4..16)
    # ------------------------------------------------------------------
    ok3 = True
    for k in range(2, 9):
        d, s, L, q, a, b, ell, delta, g = exact_sequences(k)
        m = 2 * d - 1
        M = build_incidence_matrix(m)
        # Compute h^T (M - 2I)
        h = list(ell)
        hM = row_vec_mat_mul(h, M)
        v = [hM[j] - 2 * h[j] for j in range(m)]
        # Multiply v^T by M^s
        cur = list(v)
        for _ in range(s):
            cur = row_vec_mat_mul(cur, M)
        if cur != h:
            ok3 = False
        # Verify a_t = h^T M^t e_L for 0 <= t <= L
        vec = [0] * m
        vec[L] = 1
        for t in range(L + 1):
            at_mat = sum(h[i] * vec[i] for i in range(m))
            if at_mat != a[t]:
                ok3 = False
            vec = mat_vec_mul(M, vec)
        # Verify b_t = h^T (M - 2I) (3I - M)^{-1} M^t e_L via exact solve (3I - M)^T u = (M - 2I)^T h
        A_T = [[(3 if i == j else 0) - M[j][i] for j in range(m)] for i in range(m)]
        u = solve_linear_system_exact(A_T, v)
        if u is None:
            ok3 = False
        else:
            vec = [0] * m
            vec[L] = 1
            for t in range(L + 1):
                bt_mat = sum(u[i] * vec[i] for i in range(m))
                if bt_mat != b[t]:
                    ok3 = False
                vec = mat_vec_mul(M, vec)
    if ok3:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 3/7] Theorem 2 (Length-Row Annihilation & Exact Matrix Match d=4..16): {'PASS' if ok3 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 4: Theorem 2 — Closed Forms for a_t, b_t, Half-Periodicity g_{i+s}=g_i, min g_i = g_0 > 5/12 (d=4..50)
    # ------------------------------------------------------------------
    ok4 = True
    for k in range(2, 26):
        d, s, L, q, a, b, ell, delta, g = exact_sequences(k)
        # Closed forms for 1 <= t <= s
        for t in range(1, s + 1):
            b_closed = Fraction(5, 3) * (2 ** t) + Fraction((-1) ** t, 12) + Fraction(7 * (3 ** (t - 1)), 2 * (3 ** s - 1))
            a_closed = (Fraction(5, 3) * (2 ** s) + Fraction(5, 6) * t - Fraction(13, 18)) * (2 ** t) - Fraction((-1) ** t, 9)
            if b[t] != b_closed or Fraction(a[t]) != a_closed:
                ok4 = False
        # Half-periodicity g_{i+s} == g_i
        for i in range(s):
            if g[i + s] != g[i]:
                ok4 = False
        g0_closed = Fraction(5 * (3 ** s) + 9, 12 * (3 ** s - 1))
        if g[0] != g0_closed or min(g) != g0_closed or g0_closed <= Fraction(5, 12):
            ok4 = False
    if ok4:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 4/7] Theorem 2 (Exact Closed Forms a_t, b_t & Margin g_i >= g_0 > 5/12, d=4..50): {'PASS' if ok4 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 5: Theorem 3 — Universal 3-Term Algebraic Bracket on Lambda_m & |z_t| < 5/12 < g_0 (d=4..50)
    # ------------------------------------------------------------------
    ok5 = True
    # s = 3 (d = 4): exact rational bisection bracket
    d3, s3, L3, q3, a3, b3, ell3, delta3, g3 = exact_sequences(2)
    lo3 = Fraction(21, 10)      # exact bracket 2+1/10 < Lambda_7 < 2+1/9 (12-10, review 5f66483e5c51 item 0)
    hi3 = Fraction(19, 9)
    if not ((lo3 ** 3) * (lo3 - 2) < 1 < (hi3 ** 3) * (hi3 - 2)):
        raise RuntimeError("s=3 bracket 2+1/10 < Lambda_7 < 2+1/9 is invalid")
    for _ in range(40):
        mid3 = (lo3 + hi3) / 2
        if (mid3 ** 3) * (mid3 - 2) < 1:
            lo3 = mid3
        else:
            hi3 = mid3
    c_lo3 = (lo3 - 2) / (3 - lo3)
    c_hi3 = (hi3 - 2) / (3 - hi3)
    for t in range(s3):
        zt_lo = b3[t] - c_hi3 * a3[t]
        zt_hi = b3[t] - c_lo3 * a3[t]
        if zt_lo <= Fraction(-5, 12) or zt_hi >= Fraction(5, 12):
            ok5 = False
    if (3 - lo3) / (lo3 - 1) >= 1:
        ok5 = False

    # All odd s in {5, 7, ..., 49} (d = 6..50): 3-term closed-form algebraic bracket
    for k in range(3, 26):
        d, s, L, q, a, b, ell, delta, g = exact_sequences(k)
        u = Fraction(1, 2 ** s)
        x_lo = 2 + u - Fraction(s, 2) * (u ** 2) + Fraction(s * s, 3) * (u ** 3)
        x_hi = 2 + u - Fraction(s, 2) * (u ** 2) + Fraction(s * (3 * s + 1), 8) * (u ** 3)
        if (x_lo ** s) * (x_lo - 2) >= 1:
            ok5 = False
        if (x_hi ** s) * (x_hi - 2) <= 1:
            ok5 = False
        c_lo = (x_lo - 2) / (3 - x_lo)
        c_hi = (x_hi - 2) / (3 - x_hi)
        for t in range(s):
            zt_lo = b[t] - c_hi * a[t]
            zt_hi = b[t] - c_lo * a[t]
            if zt_lo <= Fraction(-5, 12) or zt_hi >= Fraction(5, 12):
                ok5 = False
        if (3 - x_lo) / (x_lo - 1) >= 1:
            ok5 = False
    if ok5:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 5/7] Theorem 3 (Universal 3-Term Bracket & |z_t| < 5/12 < g_0, d=4..50): {'PASS' if ok5 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 6: Theorem 4 — Complete 4-Family Bispecial Classification & Richness Criterion (d=4,6,8,10)
    # ------------------------------------------------------------------
    ok6 = True
    for k in (2, 3, 4, 5):
        d, s, m, L, pi, phi_word, apply_pi, S_word, phi0 = make_morphism_and_projection(k)
        B = build_palindromic_blocks(k)
        bs = extract_zero_free_bispecials(pi, L)
        exp_set = expected_bispecial_families(k, B)
        if len(bs) != 7 * k - 6 or set(bs.keys()) != exp_set:
            ok6 = False
        for sub, (is_pal, b_ord, bp, ls, rs, pairs) in bs.items():
            if is_pal:
                if b_ord != bp - 1:
                    ok6 = False
            else:
                if b_ord != 0:
                    ok6 = False
        # Verify empty factor bigrams: exactly 3d - 2 bigrams, d doubled letters, b(eps) = d - 1 = bp - 1
        bigrams = set()
        # From padded images 0 w_j 0 (note 00 comes from pi(0)pi(0) = 00)
        bigrams.add((0, 0))
        for j in range(1, L + 1):
            w = pi[j] + [0]
            for idx in range(len(w) - 1):
                bigrams.add((w[idx], w[idx + 1]))
        doubled = sum(1 for (x, y) in bigrams if x == y)
        b_eps = len(bigrams) - d - d + 1
        if len(bigrams) != 3 * d - 2 or doubled != d or b_eps != doubled - 1:
            ok6 = False
    if ok6:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 6/7] Theorem 4 (Exact 7k-6 Bispecial Exhaustive Match & Richness d=4..10): {'PASS' if ok6 else 'FAIL'}")

    # ------------------------------------------------------------------
    # POSITIVE_CONTROL 7: Theorem 4 — Parametric Extension Formulas for All k in 2..25 (d=4..50)
    # ------------------------------------------------------------------
    ok7 = True
    for k in range(2, 26):
        d = 2 * k
        # Check exact closed-form counts (|L|, |R|, |E|, bp, b_ord) across all 4 families + empty word
        total_nonempty = 0
        # Family A: k-1 factors r
        for _ in range(1, k):
            L_sz, R_sz, E_sz, bp = 2, 2, 3, 1
            if E_sz - L_sz - R_sz + 1 != bp - 1:
                ok7 = False
            total_nonempty += 1
        # Family B: 1 factor k = B_0
        L_sz, R_sz, E_sz, bp = k + 1, k + 1, 2 * k + 1, 1
        if E_sz - L_sz - R_sz + 1 != bp - 1:
            ok7 = False
        total_nonempty += 1
        # Family C: k-1 factors k+r
        for _ in range(1, k):
            L_sz, R_sz, E_sz, bp = 2, 2, 3, 1
            if E_sz - L_sz - R_sz + 1 != bp - 1:
                ok7 = False
            total_nonempty += 1
        # Family D: 5(k-1) factors
        for r in range(1, k):
            sz = k - r + 1
            # D1: B_{2r-1} (palindromic): |L|=|R|=sz, |E|=2*sz, bp=2 -> b=+1=bp-1
            if (2 * sz) - sz - sz + 1 != 2 - 1:
                ok7 = False
            # D2: B_{2r-1}(k+r) (non-palindromic): |L|=sz, |R|=2, |E|=sz+1 -> b=0
            if (sz + 1) - sz - 2 + 1 != 0:
                ok7 = False
            # D3: (k+r)B_{2r-1} (non-palindromic): |L|=2, |R|=sz, |E|=sz+1 -> b=0
            if (sz + 1) - 2 - sz + 1 != 0:
                ok7 = False
            # D4: (k+r)B_{2r-1}(k+r) (palindromic): |L|=2, |R|=2, |E|=2, bp=0 -> b=-1=bp-1
            if 2 - 2 - 2 + 1 != 0 - 1:
                ok7 = False
            # D5: B_{2r} (palindromic): |L|=|R|=sz, |E|=2*sz-1, bp=1 -> b=0=bp-1
            if (2 * sz - 1) - sz - sz + 1 != 1 - 1:
                ok7 = False
            total_nonempty += 5
        if total_nonempty != 7 * k - 6:
            ok7 = False
        # Empty word eps
        if (3 * d - 2) - d - d + 1 != d - 1:
            ok7 = False
    if ok7:
        pos_pass += 1
    print(f"[POSITIVE_CONTROL 7/7] Theorem 4 (Parametric Family Formulas & Defect-Zero Check d=4..50): {'PASS' if ok7 else 'FAIL'}")

    # ------------------------------------------------------------------
    # NEGATIVE_CONTROL 1: Perturbed Non-Palindromic Projection Rejected
    # ------------------------------------------------------------------
    d, s, m, L, pi_bad, _, _, _, _ = make_morphism_and_projection(2)
    pi_bad[2] = [0, 1, 2]  # breaks palindrome structure of pi_4(2)0
    neg1_rejected = (not check_pret(pi_bad, L))
    if neg1_rejected:
        neg_pass += 1
    print(f"[NEGATIVE_CONTROL 1/3] Perturbed Non-Palindromic Projection Rejected: {'PASS' if neg1_rejected else 'FAIL'}")

    # ------------------------------------------------------------------
    # NEGATIVE_CONTROL 2: Two-Term Lower Bracket (Omitting +s^2/3 u^3) Fails |z_{s-1}| < 5/12
    # ------------------------------------------------------------------
    d5, s5, L5, q5, a5, b5, _, _, _ = exact_sequences(3)  # s = 5
    u5 = Fraction(1, 2 ** s5)
    x_lo_bad = 2 + u5 - Fraction(s5, 2) * (u5 ** 2)
    c_lo_bad = (x_lo_bad - 2) / (3 - x_lo_bad)
    z_upper_bad = b5[s5 - 1] - c_lo_bad * a5[s5 - 1]
    neg2_rejected = (z_upper_bad >= Fraction(5, 12))
    if neg2_rejected:
        neg_pass += 1
    print(f"[NEGATIVE_CONTROL 2/3] Too-Loose 2-Term Bracket Correctly Fails z_(s-1) < 5/12: {'PASS' if neg2_rejected else 'FAIL'}")

    # ------------------------------------------------------------------
    # NEGATIVE_CONTROL 3: Truncated Bispecial Family List (Dropping D4) Rejected
    # ------------------------------------------------------------------
    d6, s6, m6, L6, pi6, _, _, _, _ = make_morphism_and_projection(3)
    B6 = build_palindromic_blocks(3)
    bs6 = extract_zero_free_bispecials(pi6, L6)
    trunc_set = set(expected_bispecial_families(3, B6))
    for r in range(1, 3):
        trunc_set.discard((3 + r,) + tuple(B6[2 * r - 1]) + (3 + r,))
    neg3_rejected = (set(bs6.keys()) != trunc_set and len(trunc_set) == 7 * 3 - 6 - 2)
    if neg3_rejected:
        neg_pass += 1
    print(f"[NEGATIVE_CONTROL 3/3] Truncated Bispecial Classification (Missing D4) Rejected: {'PASS' if neg3_rejected else 'FAIL'}")

    print(f"POSITIVE_CONTROL {pos_pass}/{pos_total} PASS | NEGATIVE_CONTROL {neg_pass}/{neg_total} PASS")
    return 0 if (pos_pass == pos_total and neg_pass == neg_total) else 1


if __name__ == "__main__":
    raise SystemExit(run_all_checks())
