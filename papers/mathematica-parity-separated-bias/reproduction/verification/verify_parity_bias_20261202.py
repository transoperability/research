"""Pure stdlib exact integer and Fraction verification for arXiv:2611.38934v1
Conjecture 10.1, Remark 10.2, and Conjecture 10.3(i).

Zero assert statements and zero floating-point comparisons.
"""

from fractions import Fraction
import json
import os
import sys
import time


PREC_DEN = 10**24


def round_lo(q: Fraction, den: int = PREC_DEN) -> Fraction:
    return Fraction((q.numerator * den) // q.denominator, den)


def round_hi(q: Fraction, den: int = PREC_DEN) -> Fraction:
    return Fraction((q.numerator * den + q.denominator - 1) // q.denominator, den)


def machin_pi_bounds(terms: int = 20):
    """Return exact rational (pi_lo, pi_hi) via Machin's formula."""
    def atan_bounds(inv_q: int):
        q = Fraction(1, inv_q)
        q2 = q * q
        s = Fraction(0, 1)
        p = q
        for k in range(terms):
            term = p / (2 * k + 1)
            if k % 2 == 0:
                s += term
            else:
                s -= term
            p *= q2
        rem = p / (2 * terms + 1)
        if terms % 2 == 0:
            return s, s + rem
        return s - rem, s

    a5_lo, a5_hi = atan_bounds(5)
    a239_lo, a239_hi = atan_bounds(239)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def rat_sqrt_bounds(val: Fraction, steps: int = 10):
    """Return exact rational (lo, hi) with lo^2 <= val <= hi^2 and lo > 0."""
    num, den = val.numerator, val.denominator
    shift = (num.bit_length() - den.bit_length()) // 2
    if shift >= 0:
        x = Fraction(1 << shift, 1)
    else:
        x = Fraction(1, 1 << (-shift))
    for _ in range(steps):
        x = round_hi((x + val / x) / 2)
    hi = round_hi(x if x * x >= val else (val / x if (val / x) * (val / x) >= val else x + Fraction(1, 10**18)))
    hi = round_hi((hi + val / hi) / 2)
    lo = round_lo(val / hi)
    if lo > hi:
        lo, hi = hi, lo
    return lo, hi


def rat_exp_bounds(x: Fraction, terms: int = 22):
    """Return exact rational (lo, hi) for exp(x) for x in [-100, 100]."""
    if x == 0:
        return Fraction(1, 1), Fraction(1, 1)
    if x < 0:
        pos_lo, pos_hi = rat_exp_bounds(-x, terms)
        return round_lo(Fraction(1, 1) / pos_hi), round_hi(Fraction(1, 1) / pos_lo)
    k = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        k += 1
    s = Fraction(1, 1)
    t = Fraction(1, 1)
    for n in range(1, terms + 1):
        t = t * y / n
        s += t
    rem = t * y / (terms + 1) / (Fraction(1, 1) - y / (terms + 2))
    lo, hi = round_lo(s), round_hi(s + rem)
    for _ in range(k):
        lo = round_lo(lo * lo)
        hi = round_hi(hi * hi)
    return lo, hi


def rat_sin_bounds(x: Fraction, terms: int = 12):
    """Exact alternating Taylor bracket for sin(x), valid for 0 <= x <= 2."""
    s = Fraction(0, 1)
    p = x
    fact = 1
    for k in range(terms):
        term = p / fact
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= x * x
        fact *= (2 * k + 2) * (2 * k + 3)
    rem = p / fact
    if terms % 2 == 0:
        return s, s + rem
    return s - rem, s


def rat_cos_bounds(x: Fraction, terms: int = 12):
    """Exact alternating Taylor bracket for cos(x), valid for 0 <= x <= 2."""
    s = Fraction(0, 1)
    p = Fraction(1, 1)
    fact = 1
    for k in range(terms):
        term = p / fact
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= x * x
        fact *= (2 * k + 1) * (2 * k + 2)
    rem = p / fact
    if terms % 2 == 0:
        return s, s + rem
    return s - rem, s


def rat_sinh_bounds(x: Fraction, terms: int = 10):
    """Exact Taylor bracket for sinh(x), 0 <= x <= 1."""
    s = Fraction(0, 1)
    p = x
    fact = 1
    for k in range(terms):
        s += p / fact
        p *= x * x
        fact *= (2 * k + 2) * (2 * k + 3)
    rem = (p / fact) / (Fraction(1, 1) - (x * x) / ((2 * terms + 2) * (2 * terms + 3)))
    return s, s + rem


def rat_cosh_bounds(x: Fraction, terms: int = 10):
    """Exact Taylor bracket for cosh(x), 0 <= x <= 1."""
    s = Fraction(0, 1)
    p = Fraction(1, 1)
    fact = 1
    for k in range(terms):
        s += p / fact
        p *= x * x
        fact *= (2 * k + 1) * (2 * k + 2)
    rem = (p / fact) / (Fraction(1, 1) - (x * x) / ((2 * terms + 1) * (2 * terms + 2)))
    return s, s + rem


def brute_partitions(n: int):
    res = []
    def rec(rem, mx, cur):
        if rem == 0:
            res.append(tuple(cur))
            return
        for x in range(min(rem, mx), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(n, n, [])
    return res


def in_q_family(parts, lo_par: int, hi_par: int, conv: str, allow_1: bool = False) -> bool:
    if (not allow_1) and (1 in parts):
        return False
    lo = [x for x in parts if x % 2 == lo_par]
    hi = [x for x in parts if x % 2 == hi_par]
    if conv == "A" and not lo:
        return False
    if lo and hi and max(lo) >= min(hi):
        return False
    # Distinct lower parts, unrestricted upper parts
    return len(lo) == len(set(lo))


def compute_dp_tables(max_n: int):
    half = max_n // 2
    p = [0] * (half + 1)
    p[0] = 1
    for part in range(1, half + 1):
        for s in range(part, half + 1):
            p[s] += p[s - part]

    po = [0] * (max_n + 1)
    po[0] = 1
    for part in range(1, max_n + 1, 2):
        for s in range(part, max_n + 1):
            po[s] += po[s - part]

    # Q_{ed}^{ou,(A)}(n)
    dp_even = [0] * (max_n + 1)
    dp_even[0] = 1
    qed_a = [0] * (max_n + 1)
    for t in range(2, max_n + 1):
        if t % 2 == 0:
            for s in range(t, max_n + 1):
                qed_a[s] += dp_even[s - t]
            for s in range(max_n, t - 1, -1):
                dp_even[s] += dp_even[s - t]
        else:
            for s in range(t, max_n + 1):
                qed_a[s] += qed_a[s - t]

    # Q_{od}^{eu,(A)}(n)
    dp_od = [0] * (max_n + 1)
    dp_od[0] = 1
    qod_a = [0] * (max_n + 1)
    for t in range(3, max_n + 1):
        if t % 2 == 1:
            for s in range(t, max_n + 1):
                qod_a[s] += dp_od[s - t]
            for s in range(max_n, t - 1, -1):
                dp_od[s] += dp_od[s - t]
        else:
            for s in range(t, max_n + 1):
                qod_a[s] += qod_a[s - t]

    qed_bw = [qed_a[n] + (po[n] - po[n - 1] if n >= 1 else 0) for n in range(max_n + 1)]
    qod_bw = [qod_a[n] + (p[n // 2] if n % 2 == 0 else 0) for n in range(max_n + 1)]
    return p, po, qed_a, qod_a, qed_bw, qod_bw


def verify_gf_identities(r_max: int, deg_max: int) -> bool:
    def div1m(arr, step):
        out = list(arr)
        for i in range(step, deg_max + 1):
            out[i] += out[i - step]
        return out

    def mul(a, b):
        out = [0] * (deg_max + 1)
        for i in range(deg_max + 1):
            if a[i]:
                for j in range(deg_max + 1 - i):
                    out[i + j] += a[i] * b[j]
        return out

    dist = [0] * (deg_max + 1)
    dist[0] = 1
    for j in range(1, deg_max + 1):
        for m in range(deg_max, j - 1, -1):
            dist[m] += dist[m - j]

    # Verify P_r(x) >= G_r(x) and ((1-x)(1-x^2)) divisor positivity for r = 1..r_max
    for r in range(1, r_max + 1):
        pr = [0] * (deg_max + 1)
        if 2 * r <= deg_max:
            pr[2 * r] = 1
        for s in range(1, r + 1):
            if 2 * s <= deg_max:
                pr = div1m(pr, 2 * s)
        pr = mul(pr, dist)

        br = [0] * (deg_max + 1)
        if 2 * r <= deg_max:
            br[2 * r] = 1
        pref = [0] * (deg_max + 1)
        pref[0] = 1
        for k in range(1, deg_max + 1):
            sh = (2 * r + 1) * k
            if sh <= deg_max:
                for m in range(deg_max + 1 - sh):
                    br[m + sh] += pref[m]
            for m in range(deg_max, k - 1, -1):
                pref[m] += pref[m - k]
        gr = [0] * (deg_max + 1)
        for m in range(deg_max + 1 - r):
            gr[m + r] = br[m]
        for s in range(1, 2 * r + 1):
            gr = div1m(gr, s)
        for m in range(deg_max + 1):
            if pr[m] < gr[m]:
                return False

        # Verify Cauchy q-binomial identity for r <= 3
        if r <= 3:
            lhs = [0] * (deg_max + 1)
            pref2 = [0] * (deg_max + 1)
            pref2[0] = 1
            for big_m in range(1, deg_max + 1):
                sh = (2 * r + 2) * big_m + r + 1
                if sh <= deg_max:
                    for m in range(deg_max + 1 - sh):
                        lhs[m + sh] += pref2[m]
                for m in range(deg_max, big_m - 1, -1):
                    pref2[m] += pref2[m - big_m]
            rhs = [0] * (deg_max + 1)
            for t in range(deg_max + 1):
                sh = (2 * r + 2) * (t + 1) + r + 1 + (t * (t + 1)) // 2
                if sh > deg_max:
                    break
                term = [0] * (deg_max + 1)
                term[sh] = 1
                for j in range(2 * r + 2, 2 * r + 2 + t + 1):
                    if j <= deg_max:
                        term = div1m(term, j)
                for m in range(deg_max + 1):
                    rhs[m] += term[m]
            if lhs != rhs:
                return False
    return True


def verify_analytic_tail_exact(m0: int = 2000, big_k: int = 12):
    """Evaluate the proposed normalized analytic bounds at a single cutoff."""
    D = 10**12
    pi_lo, pi_hi = machin_pi_bounds(16)
    pi_lo, pi_hi = round_lo(pi_lo, D), round_hi(pi_hi, D)
    s24m0_lo, s24m0_hi = rat_sqrt_bounds(Fraction(24 * m0, 1))
    s24m0_lo, s24m0_hi = round_lo(s24m0_lo, D), round_hi(s24m0_hi, D)
    u_lo = round_lo(pi_lo / s24m0_hi, D)
    u_hi = round_hi(pi_hi / s24m0_lo, D)  # ~ 0.01434

    # 1. Rademacher + Lehmer (N=2) expression for the lower factor of p(m)*e^{-pi*sqrt(2m/3)} * 4*sqrt(3)*m at m0:
    #    mu(m) = (pi/6)*sqrt(24m-1), pi*sqrt(2m/3) - mu(m) <= u_hi / 6.
    s_mu_lo, _ = rat_sqrt_bounds(Fraction(24 * m0 - 1, 1))
    s_mu_lo = round_lo(s_mu_lo, D)
    mu_lo = round_lo(pi_lo * s_mu_lo / 6, D)
    e_gap_lo, _ = rat_exp_bounds(round_lo(-u_hi / 6, D), terms=12)
    sq2_lo, sq2_hi = rat_sqrt_bounds(Fraction(2, 1))
    sq2_lo = round_lo(sq2_lo, D)
    _, sq3_hi = rat_sqrt_bounds(Fraction(3, 1))
    sq3_hi = round_hi(sq3_hi, D)
    _, exp_m_half_mu_hi = rat_exp_bounds(round_hi(-mu_lo / 2, D), terms=12)
    e_half_lo, _ = rat_exp_bounds(round_lo(mu_lo / 2, D), terms=12)
    rem_rel_hi = round_hi((4 * sq3_hi * m0) * (pi_hi * pi_hi * 8 / (mu_lo**3)) / e_half_lo, D)
    k2_rel_hi = round_hi(exp_m_half_mu_hi / sq2_lo, D)
    c_rad_lo = round_lo(e_gap_lo * (Fraction(1, 1) - Fraction(1, 1) / mu_lo - k2_rel_hi) - rem_rel_hi, D)
    if c_rad_lo <= Fraction(98, 100):
        return False, Fraction(0, 1), Fraction(0, 1)

    factor_u2_hi = round_hi(sq3_hi * pi_hi * pi_hi / (6 * c_rad_lo), D)

    # 2. Exact F_ed Cauchy circle bound on [0, 0.5*u], [0.5*u, 2u], [2u, pi] + k > 12 tail:
    _, sh1_rat = rat_sinh_bounds(u_hi, terms=6)
    sh1_ratio = round_hi(sh1_rat / u_hi, D)
    _, sh2_rat = rat_sinh_bounds(2 * u_hi, terms=6)
    sh2_ratio = round_hi(sh2_rat / (2 * u_hi), D)
    sin05_lo, _ = rat_sin_bounds(Fraction(1, 2) * u_hi, terms=6)
    sin05_ratio = round_lo(sin05_lo / (Fraction(1, 2) * u_hi), D)
    sin10_lo, _ = rat_sin_bounds(u_hi, terms=6)
    sin10_ratio = round_lo(sin10_lo / u_hi, D)
    c0_o_lo = round_lo(
        Fraction(1, 2) * (sin05_ratio**2) / (sh1_ratio * (sh1_ratio**2 + Fraction(1, 4)))
        + Fraction(1, 4) * (sin10_ratio**2) / (2 * sh2_ratio * (sh2_ratio**2 + Fraction(1, 4))),
        D,
    )
    _, sq_pi_c0_hi = rat_sqrt_bounds(round_hi(pi_hi / c0_o_lo, D))
    sq_pi_c0_hi = round_hi(sq_pi_c0_hi, D)
    _, sq_u_hi = rat_sqrt_bounds(u_hi)
    sq_u_hi = round_hi(sq_u_hi, D)
    ed_maj_rel = round_hi(sq_u_hi * Fraction(1, 2) * sq_pi_c0_hi + u_hi / (2 * c0_o_lo), D)
    dfac = 1
    p15 = round_hi(Fraction(3, 2) * u_hi, D)
    for k in range(1, big_k + 1):
        dfac *= (2 * k - 1)
        ed_maj_rel = round_hi(ed_maj_rel + (2**(k - 1)) * dfac * (p15**k) / (u_hi**2) * (u_hi * sq_u_hi * Fraction(1, 2) * sq_pi_c0_hi), D)

    sin15_lo, _ = rat_sin_bounds(Fraction(3, 2) * u_hi, terms=6)
    sin15_ratio = round_lo(sin15_lo / (Fraction(3, 2) * u_hi), D)
    _, sh3_rat = rat_sinh_bounds(3 * u_hi, terms=6)
    sh3_ratio = round_hi(sh3_rat / (3 * u_hi), D)
    C05_o_lo = Fraction(0, 1)
    for s, shr in [(1, sh1_ratio), (2, sh2_ratio), (3, sh3_ratio)]:
        num_s = (Fraction(s, 2) * sin15_ratio) ** 2
        den_s = 2 * s * (s * shr) * ((s * shr) ** 2 + Fraction(s * s, 4))
        C05_o_lo = round_lo(C05_o_lo + num_s / den_s, D)
    if C05_o_lo <= 2 * u_hi:
        return False, Fraction(0, 1), Fraction(0, 1)
    _, exp_m05_hi = rat_exp_bounds(round_hi(-C05_o_lo / u_hi, D), terms=12)
    dfac = 1
    fac_mid = 3 * u_hi
    for k in range(1, big_k + 1):
        dfac *= (2 * k - 1)
        term_k = round_hi(dfac * ((3 * u_hi) ** k), D)
        if term_k > (2**k):
            term_k = Fraction(2**k, 1)
        fac_mid = round_hi(fac_mid + (2**(k - 1)) * term_k, D)
    ed_mid_rel = round_hi(Fraction(3, 2) * u_hi * fac_mid * exp_m05_hi / (u_hi**2), D)

    sin20_lo, _ = rat_sin_bounds(2 * u_hi, terms=6)
    sin20_ratio = round_lo(sin20_lo / (2 * u_hi), D)
    C20_o_lo = round_lo(((2 * sin20_ratio) ** 2) / (2 * sh1_ratio * (sh1_ratio**2 + 4)), D)
    if C20_o_lo <= 2 * u_hi:
        return False, Fraction(0, 1), Fraction(0, 1)
    _, exp_m20_hi = rat_exp_bounds(round_hi(-C20_o_lo / u_hi, D), terms=12)
    min_fac = Fraction(2, 1) + sum(Fraction(2**(2 * k - 1), 1) for k in range(1, big_k + 1))
    ed_min_rel = round_hi(pi_hi * min_fac * exp_m20_hi / (u_hi**2), D)

    tail_o_const = Fraction(3, 1) * Fraction(10, 19)
    for j in range(1, big_k + 1):
        tail_o_const *= 2 * (2 * j + 1)
    ed_tail_rel = round_hi(tail_o_const * (u_hi**big_k) / (u_hi**2), D)

    ub_ed_rel = round_hi(factor_u2_hi * (ed_maj_rel + ed_mid_rel + ed_min_rel) / pi_lo + factor_u2_hi * ed_tail_rel, D)

    # 3. Exact F_od Cauchy circle bound on [0, pi/2] (doubled by phi = pi - theta for [pi/2, pi]):
    _, pe_pref_u_hi = rat_sqrt_bounds(round_hi(u_hi * Fraction(1000, 2718), D))
    pe_pref_u_hi = round_hi(pe_pref_u_hi, D)
    c0_e_lo = round_lo(
        Fraction(1, 2) * (sin05_ratio**2) / (sh1_ratio * (sh1_ratio**2 + Fraction(1, 4)))
        + Fraction(1, 4) * (sin10_ratio**2) / (2 * sh2_ratio * (sh2_ratio**2 + Fraction(1, 4))),
        D,
    )
    _, sq_pi_c0e_hi = rat_sqrt_bounds(round_hi(pi_hi / c0_e_lo, D))
    sq_pi_c0e_hi = round_hi(sq_pi_c0e_hi, D)
    od_maj_rel = Fraction(0, 1)
    fac_k = 1
    for k in range(1, big_k + 1):
        fac_k *= k
        od_maj_rel = round_hi(
            od_maj_rel + (2**(k - 1)) * (2**k) * fac_k * (p15**k) * (Fraction(1, 2) * u_hi * sq_u_hi * sq_pi_c0e_hi) / (u_hi**2),
            D,
        )

    sin10_2_ratio = sin10_ratio
    C05_e_lo = round_lo(
        (Fraction(1, 2) * sin05_ratio)**2 / (2 * sh1_ratio * (sh1_ratio**2 + Fraction(1, 4)))
        + (sin10_2_ratio**2) / (4 * (2 * sh2_ratio) * ((2 * sh2_ratio)**2 + 1)),
        D,
    )
    if C05_e_lo <= 2 * u_hi:
        return False, Fraction(0, 1), Fraction(0, 1)
    _, exp_m05e_hi = rat_exp_bounds(round_hi(-C05_e_lo / u_hi, D), terms=12)
    fac_k = 1
    fac_mid_od = Fraction(0, 1)
    for k in range(1, big_k + 1):
        fac_k *= k
        t_k = round_hi((2**k) * fac_k * ((3 * u_hi)**k), D)
        if t_k > 2**k:
            t_k = Fraction(2**k, 1)
        fac_mid_od = round_hi(fac_mid_od + (2**(k - 1)) * t_k, D)
    od_mid_rel = round_hi(Fraction(3, 2) * u_hi * fac_mid_od * exp_m05e_hi / (u_hi**2), D)

    C20_e_lo = round_lo(((2 * sin20_ratio)**2) / (2 * sh1_ratio * (sh1_ratio**2 + 4)), D)
    if C20_e_lo <= 2 * u_hi:
        return False, Fraction(0, 1), Fraction(0, 1)
    _, exp_m20e_hi = rat_exp_bounds(round_hi(-C20_e_lo / u_hi, D), terms=12)
    min_fac_od = sum(Fraction(2**(2 * k - 1), 1) for k in range(1, big_k + 1))
    od_min_rel = round_hi((pi_hi / 2) * min_fac_od * exp_m20e_hi / (u_hi**2), D)

    tail_od_const = Fraction(60, 19)
    for j in range(1, big_k + 1):
        tail_od_const *= 2 * (2 * j + 2)
    od_tail_rel = round_hi(tail_od_const * (u_hi**big_k) / (u_hi**2), D)

    ub_4od_rel = round_hi(4 * pe_pref_u_hi * factor_u2_hi * (2 * (od_maj_rel + od_mid_rel + od_min_rel) / pi_lo + od_tail_rel), D)

    ok_tail = (ub_ed_rel < Fraction(1, 1)) and (ub_4od_rel < Fraction(1, 1))
    return ok_tail, ub_ed_rel, ub_4od_rel


def main():
    t0 = time.time()
    wpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses", "witnesses_parity_bias_20261202.json")
    witness = json.load(open(wpath))

    # 1. POSCTRL: Match brute force (n=1..18) and Remark 10.2 exact table
    p, po, qed_a, qod_a, qed_bw, qod_bw = compute_dp_tables(4000)
    brute_ok = True
    for n in range(1, 19):
        ps = brute_partitions(n)
        b_ed_a = sum(1 for pt in ps if in_q_family(pt, 0, 1, "A", False))
        b_od_a = sum(1 for pt in ps if in_q_family(pt, 1, 0, "A", False))
        b_ed_bw = sum(1 for pt in ps if in_q_family(pt, 0, 1, "BW", False))
        b_od_bw = sum(1 for pt in ps if in_q_family(pt, 1, 0, "BW", False))
        if (b_ed_a, b_od_a, b_ed_bw, b_od_bw) != (qed_a[n], qod_a[n], qed_bw[n], qod_bw[n]):
            brute_ok = False
    rmk_tbl = witness["remark_10_2_reference_table"]
    tbl_ok = all(
        (qed_bw[int(k)] - qod_bw[int(k)] == v["B_BW"]) and (qed_a[int(k)] - qod_a[int(k)] == v["B_A"])
        for k, v in rmk_tbl.items()
    )

    # 2. Finite DP checks n <= 4000 (m <= 2000)
    c10_1_dp = all(qod_bw[n] > qed_bw[n] for n in range(8, 4001, 2))
    rmk10_2_dp = all(qed_bw[n] <= p[n // 2] for n in range(2, 4001, 2)) and all(qed_bw[n] < p[n // 2] for n in range(8, 4001, 2))
    c10_3_dp = all(p[n // 2] > 4 * qod_a[n] for n in range(2, 4001, 2))
    mono_ok = (
        all(qed_bw[2 * m] <= qed_bw[2 * (m + 1)] for m in range(2, 2000))
        and all(qod_a[2 * m] <= qod_a[2 * (m + 1)] for m in range(1, 2000))
    )

    # 3. Structural x-GF and Cauchy q-binomial checks
    gf_ok = verify_gf_identities(5, 35)

    # 4. Exact Fraction evaluation of the analytic expressions at m=2000
    tail_ok, ub_ed_rel, ub_4od_rel = verify_analytic_tail_exact(2000, 12)

    # 5. NEGCTRL (3 exact falsification checks without assert):
    # Neg1: unitary allowance changes count (allow_1=True differs at n=6)
    ps6 = brute_partitions(6)
    neg1 = (sum(1 for pt in ps6 if in_q_family(pt, 0, 1, "BW", True)) != qed_bw[6])
    # Neg2: boundary sharpness at n=6 (Conj 10.1 fails at n=6: B_BW(6) == 0, NOT < 0)
    neg2 = (not (qod_bw[6] > qed_bw[6]))
    # Neg3: wrong parity direction (reversed inequality fails for odd n=9)
    neg3 = (not (qod_bw[9] > qed_bw[9]))
    neg_cnt = int(neg1) + int(neg2) + int(neg3)
    pos_cnt = int(brute_ok and tbl_ok)

    all_pass = all([brute_ok, tbl_ok, c10_1_dp, rmk10_2_dp, c10_3_dp, mono_ok, gf_ok, tail_ok, neg_cnt == 3])
    dt = time.time() - t0
    if not all_pass:
        print(f"PARITY_BIAS_FAIL brute={brute_ok} tbl={tbl_ok} c1={c10_1_dp} r2={rmk10_2_dp} c3={c10_3_dp} mono={mono_ok} gf={gf_ok} tail={tail_ok} neg={neg_cnt}")
        return 1

    ed_num = -(-ub_ed_rel.numerator * 10000 // ub_ed_rel.denominator)
    od_num = -(-ub_4od_rel.numerator * 10000 // ub_4od_rel.denominator)
    print(
        f"PARITY_BIAS_PASS dp_max_n=4000 conj10_1_even=all(8..4000) rmk10_2=all(2..4000) "
        f"conj10_3_even=all(2..4000) cutoff_m2000_ed_le=0.{ed_num:04d} cutoff_m2000_4od_le=0.{od_num:04d} "
        f"gf_ident=1..5 posctrl={pos_cnt} negctrl={neg_cnt} time={dt:.2f}s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
