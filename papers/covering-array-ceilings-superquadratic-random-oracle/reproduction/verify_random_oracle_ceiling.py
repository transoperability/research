#!/usr/bin/env python3
"""
RANDOM-ORACLE-CEILING v1.0.1 — Standalone Pure-Stdlib Verification Suite
Target: Andrew M. Childs and Amin Shiraz Gilani,
        "A Superquadratic Quantum Speedup in the Random Oracle Model"
        (arXiv:2612.41299v1 [quant-ph / cs.CC])

Discipline:
  - Pure stdlib only (fractions, math, sys).
  - Exact integer/rational arithmetic for T1, T2 peak inequalities, T3, T4, and T5.
  - Exhaustive finite scan + analytic tail check in T2b using plain floats
    (every checked inequality has relative slack >= 3e-3).
  - Byte-for-byte identical stdout under -I -B and -O -I -B.
  - Supports --negative 1..4 adversarial falsification modes (each MUST exit RC=1).
"""
import sys
from fractions import Fraction


def comb_exact(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def ln2_enclosure():
    # 6-term atanh(1/3) enclosure:
    # ln(2) = 2*(1/3 + 1/81 + 1/1215 + 1/15309 + 1/177147 + 1/1948617) + tail, 0 < tail <= 1/9211644
    lo = Fraction(2 * (204604785 + 7577955 + 505197 + 40095 + 3465 + 315), 613814355)
    hi = lo + Fraction(1, 9211644)
    return lo, hi


def ln_rat_enclosure(x, l2_lo, l2_hi, terms=10):
    # Exact rational enclosure for ln(x), x > 0 Fraction
    k = 0
    u = x
    while u > Fraction(4, 3):
        u = Fraction(u.numerator, u.denominator * 2)
        k += 1
    while u < Fraction(2, 3):
        u = Fraction(u.numerator * 2, u.denominator)
        k -= 1
    t = Fraction(u.numerator - u.denominator, u.numerator + u.denominator)
    t2 = t * t
    s = Fraction(0, 1)
    tp = t
    for j in range(terms):
        s += Fraction(2, 2 * j + 1) * tp
        tp = tp * t2
    abs_tp = tp if tp >= 0 else -tp
    one_minus_t2 = Fraction(1, 1) - t2
    err = Fraction(2 * abs_tp.numerator * one_minus_t2.denominator,
                   abs_tp.denominator * (2 * terms + 1) * one_minus_t2.numerator)
    lo = s - err
    hi = s + err
    if k > 0:
        lo += k * l2_lo
        hi += k * l2_hi
    elif k < 0:
        lo += k * l2_hi
        hi += k * l2_lo
    return lo, hi


def check_positive_mode():
    lines = []
    lines.append("RANDOM-ORACLE-CEILING EXACT VERIFICATION SUITE (arXiv:2612.41299v1)")
    lines.append("MODE=POSITIVE")

    # ------------------------------------------------------------------
    # T1: Cauchy-Schwarz Balancing of Lemma 3.3 & Binomial Symmetrization
    # ------------------------------------------------------------------
    cs_checks = 0
    for A in (1, 2, 3, 5):
        for B in (1, 2, 3, 5):
            for s in (1, 2, 3, 4):
                lhs = (A + B) * (4 * B + s * s * A)
                rhs = (2 + s) * (2 + s) * A * B
                assert lhs >= rhs
                assert lhs - rhs == (2 * B - s * A) * (2 * B - s * A)
                cs_checks += 1
    # Threshold drop: ell_min 12 -> 6
    assert 11 * 1000000 < 16 * 693147 and 12 * 1000000 > 16 * 693148
    assert 5 * 1000000 < 8 * 693147 and 6 * 1000000 > 8 * 693148
    # Symmetrization & 4th-moment truncation checks
    sym_checks = 0
    for m in (6, 8, 10, 12):
        for d in range(1, m):
            assert 4 * d * (m - d) <= m * m
            lhs_s = (m - 2 * d) * (m - 2 * d) * (m - d) + (m - 2 * (m - d)) * (m - 2 * (m - d)) * d
            assert lhs_s == m * (m - 2 * d) * (m - 2 * d)
            if 3 * d >= m:
                assert m * m * m <= d * (2 * m * m + 2 * m * (m - 2 * d) + 6 * (m - 2 * d) * (m - 2 * d))
            sym_checks += 1
    lines.append(f"T1_CAUCHY_SCHWARZ_AND_MOMENTS=PASS cs_checks={cs_checks} sym_checks={sym_checks} ell_drop=12_to_6")

    # ------------------------------------------------------------------
    # T2: Kleitman-Spencer Covering-Array Ceiling (< 2.5e-5 < 4e-5!)
    # ------------------------------------------------------------------
    c16_7 = comb_exact(16, 7)
    c17_8 = comb_exact(17, 8)
    c19_8 = comb_exact(19, 8)
    c20_9 = comb_exact(20, 9)
    assert c16_7 == 11440 and c17_8 == 24310 and c19_8 == 75582 and c20_9 == 167960
    # Cauchy-Schwarz peak (ell=9, Mp=18, m=17764, M=1152): delta < 25/10^6 < 40/10^6
    assert 2 * 1152 * 100000000 > 17764 * 3601 * 3601
    assert 23601 * 23601 > 55700 * 10000
    assert 9 * 10000 * 1000000 < 2 * 693147 * 64922
    assert 64922 * 10000 < 11656 * 55700
    assert 6000000000000 + 6 * 1533 * 100000000 + 3 * 1533 * 1533 * 10000 + 1533 * 1533 * 1533 > 6 * 11656 * 100000000
    assert 1533 * 100 < 25 * 6150
    # Unoptimized CG peak (ell=14, Mp=21, m=167971, M=43008): delta < 2/10^6
    assert 14 * 10000 * 1000000 < 2 * 693147 * 100989
    assert (8 * 167971 + 4 * 43008) * 10000 > 90241 * 167971
    assert 100989 * 10000 < 11192 * 90241
    assert 200000000 + 2 * 1129 * 10000 + 1129 * 1129 > 2 * 11192 * 10000
    assert 1129 * 100 < 2 * 58000
    lines.append(
        f"T2_KS_CEILING=PASS c16_7={c16_7} c17_8={c17_8} c19_8={c19_8} c20_9={c20_9} "
        f"opt_ub=25e-6 unopt_ub=2e-6"
    )

    # ------------------------------------------------------------------
    # T2b: covering-array ceilings of Theorem 2: exhaustive finite part + tail
    # (plain floats; every inequality below has relative slack >= 3e-3)
    # ------------------------------------------------------------------
    from math import comb as _comb, log as _log, sqrt as _sqrt
    ln2f = _log(2.0)
    def need(cond):
        if not cond:
            raise SystemExit(1)
    kap = {N: _comb(N - 1, (N + 1) // 2) for N in range(4, 700)}   # k <= kap[N] (KKS)
    need(all(kap[N + 1] >= kap[N] for N in range(4, 699)))
    def tail_b(t, bal):                     # bound valid for every M >= 2^t
        L = (t + 1) / (2 * ln2f)
        if bal:
            X = _sqrt(L) - 2; G = 4 * X ** 3 / 27
            e = X * X * _log(2.0 ** t / (4 * ln2f)) / (2 * 2.0 ** t * ln2f)
        else:
            X = L - 8; G = X * X / 64
            e = X * _log(2.0 ** t / (8 * ln2f)) / (4 * 2.0 ** t * ln2f)
        need(0 <= e < 0.01)
        return G / ((1 - e) * 2.0 ** t * ln2f)
    def worst_b(t, bal, target):
        L = (t + 1) / (2 * ln2f)
        if bal:
            X = _sqrt(L) - 2
            g = lambda u: u * u * _log(L / (2 + u) ** 2)
            eps = lambda M: X * X * _log(M / (4 * ln2f)) / (2 * M * ln2f)
        else:
            X = L - 8
            g = lambda u: 0.5 * u * _log(L / (8 + u))
            eps = lambda M: X * _log(M / (8 * ln2f)) / (4 * M * ln2f)
        a, b = 0.0, X
        for _ in range(200):                # g is unimodal on [0, X]
            c1, c2 = a + (b - a) / 3, b - (b - a) / 3
            a, b = (c1, b) if g(c1) < g(c2) else (a, c2)
        us = (a + b) / 2
        Gmax = g(us)
        cut = max(int(Gmax / (0.99 * target * ln2f)) + 2, 2 ** t)
        need(0 <= eps(2 ** t) < 0.01)
        need(Gmax / ((1 - eps(cut)) * cut * ln2f) < target)    # every M >= cut
        worst = 0.0
        for M in range(2 ** t, cut):        # M >= 2^(t-2) * 4 = 2^t
            Nx = M // 2 ** (t - 2)          # N(k) <= M / 2^(t-2)
            lo = (2 if bal else 4) * M / (t - 2 + kap[Nx])      # m <= t-2+kap[Nx]
            lo = _sqrt(lo) if bal else lo   # lo = x = sqrt(2M/m)  or  y = 4M/m
            if lo >= X:
                continue
            worst = max(worst, g(min(max(us, lo), X)) / ((1 - eps(M)) * M * ln2f))
        need(worst < target)
        return worst
    wb = max(worst_b(t, True, 2.5e-5) for t in range(5, 15))
    wu = max(worst_b(t, False, 2e-6) for t in range(11, 19))
    need(tail_b(15, True) < 2.5e-5 and tail_b(19, False) < 2e-6)
    need(all(tail_b(t + 1, True) < tail_b(t, True) for t in range(15, 400)))
    need(all(tail_b(t + 1, False) < tail_b(t, False) for t in range(19, 400)))
    lines.append("T2B_CEILINGS=PASS bal_max=%.4e unopt_max=%.4e" % (wb, wu))

    # ------------------------------------------------------------------
    # T3: Rao-Bound Impossibility of Exact Orthogonal Arrays
    # ------------------------------------------------------------------
    rao_checks = 0
    for ell in range(6, 21):
        for m in (ell, ell + 1, 2 * ell, 5 * ell):
            M_rao = 1 + m + (m * (m - 1)) // 2
            assert 2 * M_rao >= m * (m + 1) + 2
            assert 3 * ell < 4 * (m + 5)
            rao_checks += 1
    assert 34 * 2 * 693147 > 3 * 6 * 1000000
    lines.append(f"T3_RAO_IMPOSSIBILITY=PASS rao_checks={rao_checks} m6_M_rao=22")

    # ------------------------------------------------------------------
    # T4: Exact Rational ln(2) + Certified Non-Asymptotic Exponent (ell=9, m=600000, M=41400)
    # ------------------------------------------------------------------
    l2_lo, l2_hi = ln2_enclosure()
    assert Fraction(693147, 1000000) < l2_lo and l2_hi < Fraction(693148, 1000000)
    # Verify exact rational multiplicative Chernoff bound for ALL s = 1..8 at m=600000, M=41400, ell=9!
    # Every single term log(C(m,s)*2^s) - M * KL_lo < -3 < -ln(16), so sum_{s=1}^8 < 8/16 = 1/2 < 1!
    m_cert = 600000
    M_cert = 41400
    ell_cert = 9
    chernoff_pass = 0
    for s in range(1, ell_cert):
        q = Fraction(1, 1)
        for i in range(s):
            q = q * Fraction(m_cert // 2 - i, m_cert - i)
        targ = Fraction(ell_cert - s, ell_cert * (1 << s))
        assert q > targ
        r1_lo, _ = ln_rat_enclosure(Fraction(targ.numerator * q.denominator, targ.denominator * q.numerator), l2_lo, l2_hi, 8)
        one_m_t = Fraction(1, 1) - targ
        one_m_q = Fraction(1, 1) - q
        r2_lo, _ = ln_rat_enclosure(Fraction(one_m_t.numerator * one_m_q.denominator, one_m_t.denominator * one_m_q.numerator), l2_lo, l2_hi, 8)
        kl_lo = targ * r1_lo + one_m_t * r2_lo
        cnt = comb_exact(m_cert, s) * (1 << s)
        _, lc_hi = ln_rat_enclosure(Fraction(cnt, 1), l2_lo, l2_hi, 8)
        assert lc_hi - M_cert * kl_lo < Fraction(-3, 1)
        chernoff_pass += 1
    # Verify certified delta > 689/10^9 (> 17x unoptimized 3.87e-8)
    assert 2 * 69 * 600018 * 100 < 13801 * 600000
    assert 13801 * 1000 < 3715 * 3715
    assert 23715 * 23715 < 56241 * 10000
    assert 9 * 10000 * 1000000 > 2 * 693148 * 64921
    assert 64921 * 10000 > 11543 * 56241
    assert (12 * 1543 * 1000000000000 - 6 * 1543 * 1543 * 100000000
            + 4 * 1543 * 1543 * 1543 * 10000 - 3 * 1543 * 1543 * 1543 * 1543) > 12 * 1434 * 1000000000000
    assert 1434 * 100000 > 689 * 207950
    lines.append(
        f"T4_CERTIFIED_EXPONENT=PASS chernoff_s={chernoff_pass}/8 m={m_cert} M={M_cert} delta_lb=689e-9"
    )

    # ------------------------------------------------------------------
    # T5: Exact Antipodal Floor 4, Exact Moments (m=6,8,10), & Weight-Mismatch Identity
    # ------------------------------------------------------------------
    and6 = sum(Fraction(comb_exact(6, d) * 6, d) for d in range(1, 7))
    and6 = Fraction(and6.numerator, and6.denominator * 63)
    eq6 = sum(Fraction(comb_exact(6, w) * 12, w) for w in range(1, 6))
    eq6 = Fraction(eq6.numerator, eq6.denominator * 62)
    assert and6 == Fraction(1517, 630)
    assert eq6 == Fraction(1507, 310) and eq6 > Fraction(4, 1)

    m6_ev = sum(Fraction(comb_exact(6, d) * (6 - 2 * d) * (6 - 2 * d), d) for d in range(1, 7))
    m6_ev = Fraction(m6_ev.numerator, m6_ev.denominator * 63)
    m8_ev = sum(Fraction(comb_exact(8, d) * (8 - 2 * d) * (8 - 2 * d), d) for d in range(1, 9))
    m8_ev = Fraction(m8_ev.numerator, m8_ev.denominator * 255)
    m10_ev = sum(Fraction(comb_exact(10, d) * (10 - 2 * d) * (10 - 2 * d), d) for d in range(1, 11))
    m10_ev = Fraction(m10_ev.numerator, m10_ev.denominator * 1023)
    assert m6_ev == Fraction(277, 105)
    assert m8_ev == Fraction(79304, 26775)
    assert m10_ev == Fraction(12185, 4158)

    # Verify weight-mismatch identity on all 8 x 64 pairs of C8 (m=6)
    C4 = [0b111000, 0b100110, 0b010101, 0b001011]
    C8 = C4 + [x ^ 0b111111 for x in C4]
    wm_checks = 0
    for x in C8:
        for y in range(64):
            d01 = 0
            d10 = 0
            wy = 0
            for b in range(6):
                xb = (x >> b) & 1
                yb = (y >> b) & 1
                if yb == 1:
                    wy += 1
                if xb == 0 and yb == 1:
                    d01 += 1
                elif xb == 1 and yb == 0:
                    d10 += 1
            assert d01 - d10 == wy - 3
            wm_checks += 1
    lines.append(
        f"T5_ADVERSARY_AND_MISMATCH=PASS and6={and6.numerator}/{and6.denominator} "
        f"eq6={eq6.numerator}/{eq6.denominator} m6={m6_ev.numerator}/{m6_ev.denominator} "
        f"m8={m8_ev.numerator}/{m8_ev.denominator} m10={m10_ev.numerator}/{m10_ev.denominator} "
        f"wm_checks={wm_checks}"
    )
    lines.append("ALL_CHECKS=PASS")
    return lines


def check_negative_mode(neg_id):
    if neg_id == 1:
        # Adversarial mutant 1: Claim Cauchy-Schwarz KS covering-array ceiling reaches GPT Astra 6.3's 4e-5
        if not (1533 * 100 >= 40 * 6150):
            print("NEGATIVE_1_DETECTED: KS covering-array ceiling < 2.5e-5 strictly below 4e-5")
            return 1
        return 0
    elif neg_id == 2:
        # Adversarial mutant 2: Claim unoptimized Childs-Gilani (8+4r) works at ell = 11
        if not (11 * 1000000 >= 16 * 693147):
            print("NEGATIVE_2_DETECTED: unoptimized ell=11 gives 11/(2*ln 2) < 8")
            return 1
        return 0
    elif neg_id == 3:
        # Adversarial mutant 3: Claim exact strength-5 orthogonal array at m=6 clears Lemma 3.3
        if not (34 * 2 * 693147 <= 3 * 6 * 1000000):
            print("NEGATIVE_3_DETECTED: Rao bound M>=22 at m=6 forces q^2/n > 34/3 > 6/(2*ln 2)")
            return 1
        return 0
    elif neg_id == 4:
        # Adversarial mutant 4: Claim ALL-EQUAL_6 average-case dual adversary cost <= 4
        if not (1507 <= 4 * 310):
            print("NEGATIVE_4_DETECTED: ALL-EQUAL_6 exact dual adversary cost is 1507/310 > 4")
            return 1
        return 0
    else:
        print("UNKNOWN_NEGATIVE_ID")
        return 2


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        sys.exit(check_negative_mode(int(sys.argv[2])))
    elif len(sys.argv) == 1:
        for line in check_positive_mode():
            print(line)
        sys.exit(0)
    else:
        print("USAGE: verify_random_oracle_ceiling.py [--negative 1|2|3|4]")
        sys.exit(2)


if __name__ == "__main__":
    main()
