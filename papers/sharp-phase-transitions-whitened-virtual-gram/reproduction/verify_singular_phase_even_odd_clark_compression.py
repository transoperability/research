"""
Exact Rational Verification of Singular-Phase Even/Odd Decoupled Clark Compression
and Pure-Stdlib Sturm-Chain Phase-Inertia Certification.

Pure Python stdlib (fractions, sys) only: zero float, zero SymPy, zero random,
zero assert, deterministic across Python 3.9 and 3.14 under -I -B and -I -B -O.
"""

from fractions import Fraction
import sys


# ---------- Exact Integer Square-Root & Rational Polynomial Arithmetic ----------

def int_isqrt(n):
    if n < 0:
        raise ValueError("negative integer sqrt")
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def sqrt_interval(q, scale_exp=14):
    """Return exact rational interval (lo, hi) with lo^2 <= q <= hi^2 and hi - lo <= 10^-scale_exp."""
    if q < 0:
        raise ValueError("negative rational sqrt")
    if q == 0:
        return Fraction(0), Fraction(0)
    S = 10 ** scale_exp
    num = q.numerator * S * S
    den = q.denominator
    # floor(sqrt(num / den)) = isqrt(num // den)
    k_lo = int_isqrt(num // den)
    # Adjust k_lo so k_lo^2 * den <= num < (k_lo + 1)^2 * den
    while (k_lo + 1) * (k_lo + 1) * den <= num:
        k_lo += 1
    while k_lo * k_lo * den > num:
        k_lo -= 1
    lo = Fraction(k_lo, S)
    hi = lo if k_lo * k_lo * den == num else Fraction(k_lo + 1, S)
    return lo, hi


def atan_interval(x, terms=24):
    """Exact rational interval (lo, hi) enclosing arctan(x) for any rational x."""
    if x == 0:
        return Fraction(0), Fraction(0)
    if x < 0:
        lo, hi = atan_interval(-x, terms)
        return -hi, -lo
    # Range reduction: if x > 1, atan(x) = pi/2 - atan(1/x); if x > 1/2, use half-angle
    # Wait: use exact algebraic half-angle atan(x) = 2 * atan(x / (1 + sqrt(1 + x^2)))?
    # Better: use rational addition atan(x) = atan(1/2) + atan((x - 1/2)/(1 + x/2)) repeatedly
    # so every argument has |u| <= 1/2, where alternating Taylor series converges rapidly!
    if x > Fraction(1, 2):
        # Halve via atan(x) = atan(1) + atan((x-1)/(1+x)) if x > 1, else atan(1/2) + atan((2x-1)/(2+x))
        if x > 1:
            pi_lo, pi_hi = pi_interval()
            r_lo, r_hi = atan_interval(Fraction(1, 1) / x, terms)
            return pi_lo / 2 - r_hi, pi_hi / 2 - r_lo
        a_lo, a_hi = atan_small_interval(Fraction(1, 2), terms)
        rem = (x - Fraction(1, 2)) / (1 + x * Fraction(1, 2))
        b_lo, b_hi = atan_small_interval(rem, terms)
        return a_lo + b_lo, a_hi + b_hi
    return atan_small_interval(x, terms)


def atan_small_interval(x, terms=24):
    """Alternating Taylor series for 0 <= x <= 1/2: partial sum at even k is upper, odd k is lower."""
    if x == 0:
        return Fraction(0), Fraction(0)
    if x < 0:
        lo, hi = atan_small_interval(-x, terms)
        return -hi, -lo
    # Ensure terms is even so s_odd <= atan(x) <= s_even
    s = Fraction(0)
    x2 = x * x
    pw = x
    lo = Fraction(0)
    hi = Fraction(0)
    for k in range(terms):
        term = pw / (2 * k + 1)
        if k % 2 == 0:
            s += term
            hi = s
        else:
            s -= term
            lo = s
        pw *= x2
    return lo, hi


def pi_interval():
    """Exact rational Machin enclosure: pi = 16*atan(1/5) - 4*atan(1/239)."""
    a_lo, a_hi = atan_small_interval(Fraction(1, 5), 22)
    b_lo, b_hi = atan_small_interval(Fraction(1, 239), 12)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


def poly_trim(p):
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q if q else [Fraction(0)]


def poly_deg(p):
    p = poly_trim(p)
    if len(p) == 1 and p[0] == 0:
        return -1
    return len(p) - 1


def poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb != 0:
                res[i + j] += ca * cb
    return poly_trim(res)


def poly_divmod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    db = poly_deg(b)
    if db < 0:
        raise ZeroDivisionError("poly div by zero")
    rem = list(a)
    da = poly_deg(rem)
    if da < db:
        return [Fraction(0)], rem
    q = [Fraction(0)] * (da - db + 1)
    lb = b[db]
    for k in range(da - db, -1, -1):
        c = rem[k + db] / lb
        q[k] = c
        if c != 0:
            for j in range(db + 1):
                rem[k + j] -= c * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_gcd(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    while poly_deg(b) >= 0:
        _, r = poly_divmod(a, b)
        a, b = b, r
    if poly_deg(a) >= 0:
        lc = a[-1]
        a = [c / lc for c in a]
    return a


def poly_deriv(p):
    if len(p) <= 1:
        return [Fraction(0)]
    return poly_trim([p[i] * i for i in range(1, len(p))])


def poly_eval(p, x):
    val = Fraction(0)
    for c in reversed(p):
        val = val * x + c
    return val


def sturm_chain(p):
    """Exact square-free Sturm sequence over Q[w] (primitive normalized to keep denominators small)."""
    p = poly_trim(p)
    g = poly_gcd(p, poly_deriv(p))
    if poly_deg(g) > 0:
        p, _ = poly_divmod(p, g)
    chain = [p, poly_deriv(p)]
    while poly_deg(chain[-1]) > 0:
        _, r = poly_divmod(chain[-2], chain[-1])
        if poly_deg(r) < 0:
            break
        neg_r = [-c for c in r]
        # Scale by positive constant to clear denominator / keep small
        lc_abs = abs(neg_r[-1])
        if lc_abs != 0:
            neg_r = [c / lc_abs for c in neg_r]
        chain.append(neg_r)
    return chain


def sign_variations(vals):
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    cnt = 0
    for i in range(len(nz) - 1):
        if nz[i] * nz[i + 1] < 0:
            cnt += 1
    return cnt


def sturm_count_open(chain, lo, hi):
    """Exact count of real roots of chain[0] in (lo, hi] when lo, hi are not roots."""
    v_lo = sign_variations([poly_eval(f, lo) for f in chain])
    v_hi = sign_variations([poly_eval(f, hi) for f in chain])
    return v_lo - v_hi


def sturm_count_all_real(chain):
    """Exact count of all real roots of chain[0] on (-inf, +inf)."""
    vals_neg = []
    vals_pos = []
    for f in chain:
        d = poly_deg(f)
        lc = f[-1]
        vals_pos.append(lc)
        vals_neg.append(lc if d % 2 == 0 else -lc)
    return sign_variations(vals_neg) - sign_variations(vals_pos)


# ---------- Exact Symmetric LDL^T Inertia & Cauchy Kernel ----------

def F_rational(x, eps, delta):
    b = eps + eps * eps
    h = eps * eps + eps * eps * eps + delta * (eps ** 4)
    return (x * x * (x + eps * eps - 1)) / ((x * x + b * x + h) ** 2)


def build_K(xs, eps, delta):
    n = len(xs)
    fv = [F_rational(x, eps, delta) for x in xs]
    return [[(fv[i] + fv[j]) / (xs[i] + xs[j]) for j in range(n)] for i in range(n)]


def exact_inertia(M):
    n = len(M)
    A = [row[:] for row in M]
    pos = neg = zero = 0
    i = 0
    while i < n:
        piv = -1
        for k in range(i, n):
            if A[k][k] != 0:
                piv = k
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                for r in range(n):
                    A[r][i], A[r][piv] = A[r][piv], A[r][i]
            d = A[i][i]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    f = A[r][i] / d
                    for c in range(r, n):
                        v = A[r][c] - f * A[i][c]
                        A[r][c] = v
                        A[c][r] = v
            i += 1
        else:
            found = None
            for r in range(i, n):
                for c in range(r + 1, n):
                    if A[r][c] != 0:
                        found = (r, c)
                        break
                if found is not None:
                    break
            if found is None:
                zero += (n - i)
                break
            r, c = found
            for k in range(n):
                A[r][k] += A[c][k]
            for k in range(n):
                A[k][r] += A[k][c]
    return pos, neg, zero


def even_odd_monomial_blocks(xs, K):
    """Exact congruence M = C^T K C from partial fractions to monomials z^0..z^{n-1}."""
    n = len(xs)
    C = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        denom = Fraction(1)
        for j in range(n):
            if j != i:
                denom *= (xs[j] - xs[i])
        pw = Fraction(1)
        for k in range(n):
            C[i][k] = pw / denom
            pw *= (-xs[i])
    KC = [[sum(K[i][j] * C[j][k] for j in range(n)) for k in range(n)] for i in range(n)]
    M = [[sum(C[i][r] * KC[i][k] for i in range(n)) for k in range(n)] for r in range(n)]
    cross_nz = 0
    for r in range(n):
        for k in range(n):
            if (r + k) % 2 == 1 and M[r][k] != 0:
                cross_nz += 1
    ev_idx = [k for k in range(0, n, 2)]
    od_idx = [k for k in range(1, n, 2)]
    M_ev = [[M[r][c] for c in ev_idx] for r in ev_idx]
    M_od = [[M[r][c] for c in od_idx] for r in od_idx]
    return cross_nz, M_ev, M_od


def build_H_poly(xs, eps, delta):
    """H(z) = prod_i (z + x_i) * (z^2 + b*z + h)^2 in Q[z]."""
    b = eps + eps * eps
    h = eps * eps + eps * eps * eps + delta * (eps ** 4)
    H = [Fraction(1)]
    for x in xs:
        H = poly_mul(H, [x, Fraction(1)])
    D0 = [h, b, Fraction(1)]
    H = poly_mul(H, D0)
    H = poly_mul(H, D0)
    return H


def singular_phase_real_poly(H):
    """
    For monic real H(z) of degree M, the singular-phase equation Theta(i*w) = (-1)^M is
    H(-i*w) - (-1)^M H(i*w) = 0.
    For j = 0..M: (-i)^j - (-1)^M i^j = i^j * ((-1)^j - (-1)^M), which is nonzero iff j != M (mod 2).
    Dividing out the constant imaginary phase factor yields a real polynomial of degree M - 1:
      - If M is even: odd-index terms c_{2k+1} * (-1)^k * w^{2k+1} (has factor w; w=0 is a root!).
      - If M is odd:  even-index terms c_{2k}   * (-1)^k * w^{2k}   (no root at w=0).
    """
    M = poly_deg(H)
    res = [Fraction(0)] * M
    if M % 2 == 0:
        for j in range(1, M, 2):
            k = (j - 1) // 2
            res[j] = H[j] * (1 if k % 2 == 0 else -1)
    else:
        for j in range(0, M, 2):
            k = j // 2
            res[j] = H[j] * (1 if k % 2 == 0 else -1)
    return poly_trim(res)


def alpha_i_phase_poly(H):
    """Phase polynomial for alpha = i: Re H(i*w) + Im H(i*w) = sum_j H_j * (-1)^(j // 2) * w^j."""
    return poly_trim([H[j] * (1 if (j // 2) % 2 == 0 else -1) for j in range(len(H))])


def negative_band_endpoints_t(eps, delta):
    """
    Exact rational intervals enclosing positive t = w^2 endpoints of E = {w : s(w) < 0}.
    Q(t) = A*t^2 + B*t + C where A = (eps+1)^2, B = (eps^2-1)*(b^2+2h) - 2bh, C = (1-eps^2)*h^2.
    Returns list of ((w_lo_l, w_lo_u), (w_hi_l, w_hi_u)) for positive half-bands in w > 0.
    """
    b = eps + eps * eps
    h = eps * eps + eps * eps * eps + delta * (eps ** 4)
    A = (eps + 1) ** 2
    B = (eps * eps - 1) * (b * b + 2 * h) - 2 * b * h
    C = (1 - eps * eps) * h * h
    disc = B * B - 4 * A * C
    sd_lo, sd_hi = sqrt_interval(disc, 14)
    if eps >= 1:
        if eps == 1:
            # Exact c = h
            c_lo, c_hi = h, h
        else:
            c_lo = (-B + sd_lo) / (2 * A)
            c_hi = (-B + sd_hi) / (2 * A)
        w_lo, _ = sqrt_interval(c_lo, 14)
        _, w_hi = sqrt_interval(c_hi, 14)
        return [((Fraction(0), Fraction(0)), (w_lo, w_hi))]
    else:
        tm_lo = (-B - sd_hi) / (2 * A)
        tm_hi = (-B - sd_lo) / (2 * A)
        tp_lo = (-B + sd_lo) / (2 * A)
        tp_hi = (-B + sd_hi) / (2 * A)
        w1_lo, _ = sqrt_interval(tm_lo, 14)
        _, w1_hi = sqrt_interval(tm_hi, 14)
        w2_lo, _ = sqrt_interval(tp_lo, 14)
        _, w2_hi = sqrt_interval(tp_hi, 14)
        return [((w1_lo, w1_hi), (w2_lo, w2_hi))]


def exact_positive_band_sturm_count(chain, bands):
    """
    Count strictly positive roots of chain[0] in the positive half-band(s) using exact Sturm sequences.
    Requires both inner and outer rational enclosures to agree so the root count is 100% certified.
    """
    total = 0
    for (a_lo, a_hi), (b_lo, b_hi) in bands:
        # Exclude w = 0 if a_lo == 0 by stepping to a small positive rational below the smallest root
        # Check outer (a_lo, b_hi) vs inner (a_hi, b_lo)
        if a_lo == 0:
            # Find eps_0 > 0 with 0 roots in (0, eps_0]
            eps0 = Fraction(1, 1000000)
            while poly_eval(chain[0], eps0) == 0 or sturm_count_open(chain, Fraction(0), eps0) > 0:
                eps0 /= 10
            c_in = sturm_count_open(chain, eps0, b_lo)
            c_out = sturm_count_open(chain, eps0, b_hi)
        else:
            c_in = sturm_count_open(chain, a_hi, b_lo)
            c_out = sturm_count_open(chain, a_lo, b_hi)
        if c_in != c_out:
            return None
        total += c_in
    return total


def harmonic_mass_interval(a, bp, bands):
    """Exact rational enclosure of (1/pi) * int_E a / (a^2 + (w - bp)^2) dw (both + and - bands)."""
    pi_lo, pi_hi = pi_interval()
    tot_lo = Fraction(0)
    tot_hi = Fraction(0)
    # Full E = positive bands U negative mirror bands
    full_bands = []
    for (al, ah), (bl, bh) in bands:
        full_bands.append(((al, ah), (bl, bh)))
        full_bands.append(((-bh, -bl), (-ah, -al)))
    for (wl_lo, wl_hi), (wh_lo, wh_hi) in full_bands:
        # atan((wh - bp)/a) - atan((wl - bp)/a)
        u1_lo, _ = atan_interval((wh_lo - bp) / a)
        _, u1_hi = atan_interval((wh_hi - bp) / a)
        u2_lo, _ = atan_interval((wl_lo - bp) / a)
        _, u2_hi = atan_interval((wl_hi - bp) / a)
        tot_lo += (u1_lo - u2_hi)
        tot_hi += (u1_hi - u2_lo)
    return tot_lo / pi_hi, tot_hi / pi_lo


def run_verification(negative_mode=False):
    passed = 0
    failed = 0

    def chk(cond, msg):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print("FAIL:", msg)

    # Constant subject to negative-control mutation
    EVEN_CODIM_BOUND = 1 if not negative_mode else 0
    PSD_THRESHOLD_T = Fraction(2, 1)

    # 1. Exact Even/Odd Decoupling + Pure-Stdlib Sturm Singular-Phase Certification
    # Covers two-crossing (eps=1/5, 1/2), critical (eps=1), single-crossing (eps=2),
    # and the multiplicity-4 repeated real pole (eps=3, delta=0: D(z)=(z+6)^4)!
    test_arrays = [
        [Fraction(2), Fraction(3), Fraction(4)],
        [Fraction(2), Fraction(5, 2), Fraction(3), Fraction(7, 2)],
        [Fraction(2) + Fraction(i, 3) for i in range(6)],
        [Fraction(2) + Fraction(i, 3) for i in range(7)],
        [Fraction(1, 2) + Fraction(i, 5) for i in range(6)],
        [Fraction(15) - Fraction(i, 100) for i in range(8)],
        [Fraction(15) - Fraction(i, 100) for i in range(9)],
    ]
    eps_list = [Fraction(1, 5), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)]

    max_ev_def = 0
    max_od_def_even = 0
    max_od_def_odd = 0
    sturm_cases = 0

    for eps in eps_list:
        for delta in (0, 1):
            bands = negative_band_endpoints_t(eps, delta)
            for xs in test_arrays:
                n = len(xs)
                M = n + 4
                K = build_K(xs, eps, delta)
                _, neg_K, zero_K = exact_inertia(K)
                cross_nz, M_ev, M_od = even_odd_monomial_blocks(xs, K)
                _, neg_ev, _ = exact_inertia(M_ev)
                _, neg_od, _ = exact_inertia(M_od)

                chk(cross_nz == 0, f"even/odd cross term nonzero at n={n} eps={eps} d={delta}")
                chk(neg_ev + neg_od == neg_K, f"block inertia sum mismatch at n={n} eps={eps} d={delta}")

                # Build exact singular-phase polynomial of degree M - 1
                H = build_H_poly(xs, eps, delta)
                P_sing = singular_phase_real_poly(H)
                chk(poly_deg(P_sing) == M - 1, f"singular phase deg mismatch {poly_deg(P_sing)} vs {M-1}")

                # Certify all M - 1 roots are real and simple via exact Sturm chain (ZERO SymPy!)
                chain = sturm_chain(P_sing)
                chk(poly_deg(chain[0]) == M - 1, f"repeated singular root at n={n} eps={eps} d={delta}")
                chk(sturm_count_all_real(chain) == M - 1, f"non-real singular root at n={n} eps={eps} d={delta}")

                if M % 2 == 0:
                    chk(poly_eval(P_sing, Fraction(0)) == 0, f"w=0 not root at even M={M}")
                else:
                    chk(poly_eval(P_sing, Fraction(0)) != 0, f"w=0 unexpected root at odd M={M}")

                j_pos = exact_positive_band_sturm_count(chain, bands)
                chk(j_pos is not None, f"sturm band enclosure ambiguity at n={n} eps={eps} d={delta}")
                if j_pos is not None:
                    ev_def = j_pos - neg_ev
                    od_def = j_pos - neg_od
                    chk(0 <= ev_def <= EVEN_CODIM_BOUND, f"ev_def={ev_def} out of [0,{EVEN_CODIM_BOUND}] at n={n} eps={eps} d={delta}")
                    if n % 2 == 0:
                        chk(0 <= od_def <= EVEN_CODIM_BOUND, f"even-n od_def={od_def} out of [0,{EVEN_CODIM_BOUND}]")
                        chk(2 * j_pos - 2 <= neg_K <= 2 * j_pos, f"even-n total window fail")
                        if od_def > max_od_def_even:
                            max_od_def_even = od_def
                    else:
                        chk(0 <= od_def <= 2, f"odd-n od_def={od_def} out of [0,2]")
                        chk(2 * j_pos - 3 <= neg_K <= 2 * j_pos, f"odd-n total window fail")
                        if od_def > max_od_def_odd:
                            max_od_def_odd = od_def
                    if ev_def > max_ev_def:
                        max_ev_def = ev_def
                    sturm_cases += 1

    # 2. Pure-Stdlib Exact Replay of Failure Witnesses (no SymPy!)
    # (a) n=15 clustered at 15, eps=1, delta=0,1: alpha=i gives J=3 while nu_-=1 (J != nu)
    xs15 = [Fraction(15) - Fraction(i, 1000) for i in range(15)]
    for delta in (0, 1):
        K15 = build_K(xs15, Fraction(1), delta)
        _, neg15, _ = exact_inertia(K15)
        chk(neg15 == 1, f"n=15 witness neg={neg15} expected 1")
        H15 = build_H_poly(xs15, Fraction(1), delta)
        Pi15 = alpha_i_phase_poly(H15)
        ci15 = sturm_chain(Pi15)
        chk(sturm_count_all_real(ci15) == 19, f"alpha=i root count != 19")
        # Negative band (-sqrt(h), sqrt(h)), h = 2 + delta
        h_val = Fraction(2 + delta)
        sh_lo, sh_hi = sqrt_interval(h_val, 14)
        j_in = sturm_count_open(ci15, -sh_lo, sh_lo)
        j_out = sturm_count_open(ci15, -sh_hi, sh_hi)
        chk(j_in == 3 and j_out == 3, f"alpha=i J={j_in}/{j_out} expected 3")
        # Compare with our singular phase alpha_* = -1: at delta=0 (T=2.8977 < 3), j_pos=1 (2*j_pos=2 < 3!);
        # at delta=1 (T=3.0978 > 3), j_pos=2 (2*j_pos=4), matching exact parity formula ceil((T-1)/2).
        Ps15 = singular_phase_real_poly(H15)
        cs15 = sturm_chain(Ps15)
        j_sing = exact_positive_band_sturm_count(cs15, [((Fraction(0), Fraction(0)), (sh_lo, sh_hi))])
        chk(j_sing == 1 + delta, f"singular phase n=15 d={delta} j_pos={j_sing} expected {1 + delta}")

    # (b) Two-crossing exact values at eps=1/5, delta=0: t = 0, h, 1
    e15 = Fraction(1, 5)
    b15 = e15 + e15 * e15
    h15 = e15 * e15 + e15 ** 3
    A15 = (e15 + 1) ** 2
    B15 = (e15 * e15 - 1) * (b15 * b15 + 2 * h15) - 2 * b15 * h15
    C15 = (1 - e15 * e15) * h15 * h15
    q0 = C15
    qh = A15 * h15 * h15 + B15 * h15 + C15
    q1 = A15 + B15 + C15
    chk(q0 == Fraction(864, 390625), f"q0={q0}")
    chk(qh == Fraction(-5184, 1953125), f"qh={qh}")
    chk(q1 == Fraction(496764, 390625), f"q1={q1}")

    # 3. Repeated-Pole Critical Point (eps=3, delta=0: D(z)=(z+6)^4) & PSD Threshold T < 2
    # At eps=3, delta=0: B_D in (1.24, 1.25) > 1 (so T < 1 is vacuous!), yet T < 2 certifies PSD!
    eps3 = Fraction(3, 1)
    bands3 = negative_band_endpoints_t(eps3, 0)
    # 4 repeated real poles at z = -6 (a = 6, bp = 0)
    m6_lo, m6_hi = harmonic_mass_interval(Fraction(6, 1), Fraction(0, 1), bands3)
    BD3_lo, BD3_hi = 4 * m6_lo, 4 * m6_hi
    chk(BD3_lo > Fraction(124, 100) and BD3_hi < Fraction(125, 100), f"BD3={BD3_lo}..{BD3_hi}")
    # Test 4 arrays with 1 < T < 2 at repeated pole eps=3, delta=0: ALL must have nu_-(K) == 0!
    psd_arrays = [
        [Fraction(10), Fraction(12), Fraction(14)],
        [Fraction(12), Fraction(14), Fraction(16), Fraction(18)],
        [Fraction(15) + Fraction(i, 1) for i in range(5)],
        [Fraction(20) + Fraction(i, 1) for i in range(6)],
    ]
    for xs in psd_arrays:
        sx_lo = Fraction(0)
        sx_hi = Fraction(0)
        for x in xs:
            ml, mh = harmonic_mass_interval(x, Fraction(0, 1), bands3)
            sx_lo += ml
            sx_hi += mh
        T_lo = sx_lo + BD3_lo
        T_hi = sx_hi + BD3_hi
        chk(T_lo > 1 and T_hi < PSD_THRESHOLD_T, f"T not in (1,2): {T_lo}..{T_hi}")
        K_psd = build_K(xs, eps3, 0)
        _, neg_psd, _ = exact_inertia(K_psd)
        chk(neg_psd == 0, f"PSD failed for T < 2 array n={len(xs)}")

    # 4. Exact Rational alpha_1(15; h=2) > 14961/250000 & Parity-Matched Universal Budgets
    pi_lo, pi_hi = pi_interval()
    s2_lo, s2_hi = sqrt_interval(Fraction(2, 1), 14)
    at_lo, at_hi = atan_interval(s2_lo / 15)
    alpha15_lo = (2 * at_lo) / pi_hi
    alpha15_hi = (2 * atan_interval(s2_hi / 15)[1]) / pi_lo
    target_lb = Fraction(14961, 250000)
    chk(alpha15_lo > target_lb, f"alpha15_lo <= 14961/250000")
    chk(alpha15_hi < Fraction(14962, 250000), f"alpha15_hi >= 14962/250000")

    budgets = [
        (1, 17), (2, 34), (4, 68), (8, 134),
        (16, 268), (32, 536), (64, 1070), (100, 1672), (1000, 16712),
    ]
    for k, N_star in budgets:
        chk(N_star % 2 == k % 2, f"parity mismatch k={k} N={N_star}")
        chk(N_star * alpha15_lo > k, f"budget N={N_star} fails for k={k}")
        chk((N_star - 2) * alpha15_hi < k, f"budget N={N_star} not minimal parity-matched for k={k}")

    chk(BD3_lo > Fraction(12408, 10000) and BD3_hi < Fraction(12409, 10000), f"BD3 out of (1.2408,1.2409)")
    print(f"STURM_EVEN_ODD_CASES={sturm_cases}")
    print(f"MAX_DEFICITS=ev:{max_ev_def},od_even:{max_od_def_even},od_odd:{max_od_def_odd}")
    print("REPEATED_POLE_E3_BD_BOUNDS=(12408/10000,12409/10000)")
    print(f"ALPHA1_15_LB_EXCEEDS=14961/250000")
    print("PARITY_BUDGETS=" + ",".join(f"{k}:{N}" for k, N in budgets))
    print(f"CHECKS_PASSED={passed} CHECKS_FAILED={failed}")
    if failed > 0:
        sys.exit(1)
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    neg_flag = "--negative" in sys.argv
    run_verification(negative_mode=neg_flag)
