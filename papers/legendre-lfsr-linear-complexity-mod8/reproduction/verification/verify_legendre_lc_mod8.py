"""Exact F_2[x] GCD & Berlekamp-Massey Verification Suite for the
4-Way Mod-8 Linear Complexity Dichotomy of Binary Legendre Sequences.

Pure Python 3.9 stdlib-only (-I -B -O), ZERO float, ZERO assert.

Verifies:
  1. Theorem 1 (Ding-Helleseth-Shan 4-Way Mod-8 Exact Linear Complexity Dichotomy):
     For ALL 167 odd primes 3 <= p < 1000 and BOTH s_0 in {0, 1} (334 sequences):
       p == 1 (mod 8): L = (p - 1)/2 (s_0 = 0), (p + 1)/2 (s_0 = 1)
       p == 7 (mod 8): L = (p + 1)/2 (s_0 = 0), (p - 1)/2 (s_0 = 1)
       p == 3 (mod 8): L = p         (s_0 = 0), p - 1     (s_0 = 1)
       p == 5 (mod 8): L = p - 1     (s_0 = 0), p         (s_0 = 1)
     Verified via BOTH exact F_2[x] polynomial GCD (p - deg gcd(x^p + 1, S(x)))
     for all 167 primes AND independent F_2 Berlekamp-Massey over 2p bits for all
     45 odd primes 3 <= p <= 200!
  2. Exact |L(s_0=0) - L(s_0=1)| == 1 parity-bit shift law for all 167 primes.
  3. Three Negative Controls (NEGCTRL-1..3):
     - NEGCTRL-1: Primitive-polynomial m-sequences of Mersenne prime periods p = 31 (m=5)
       and p = 127 (m=7) have L = m << (p-1)/2 (separating m-sequences from Legendre).
     - NEGCTRL-2: Flipping bit s_1 in Legendre(p=17, s_0=0) breaks Frobenius invariance
       and pushes L strictly above (p+1)/2 = 9.
     - NEGCTRL-3: Composite odd modulus n = 15 (Jacobi-like QR indicator) deviates from
       the prime mod-8 formula.

Usage:
  /usr/bin/python3 -I -B -O verify_legendre_lc_mod8.py
"""
import sys
import time


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def poly_gcd_f2(a, b):
    while b:
        da = a.bit_length() - 1
        db = b.bit_length() - 1
        while a and da >= db:
            a ^= b << (da - db)
            da = a.bit_length() - 1
        a, b = b, a
    return a


def berlekamp_massey_f2(seq):
    n = len(seq)
    C = 1
    B = 1
    L = 0
    m = 1
    for i in range(n):
        d = seq[i]
        c_tmp = C >> 1
        j = 1
        while c_tmp:
            if c_tmp & 1:
                d ^= seq[i - j]
            c_tmp >>= 1
            j += 1
        if d == 1:
            T = C
            C ^= (B << m)
            if 2 * L <= i:
                L = i + 1 - L
                B = T
                m = 1
            else:
                m += 1
        else:
            m += 1
    return L


def legendre_seq(p, s0):
    qr = set((x * x) % p for x in range(1, p))
    return [s0] + [0 if i in qr else 1 for i in range(1, p)]


def expected_lc(p, s0):
    r = p % 8
    if r == 1:
        return (p - 1) // 2 if s0 == 0 else (p + 1) // 2
    if r == 7:
        return (p + 1) // 2 if s0 == 0 else (p - 1) // 2
    if r == 3:
        return p if s0 == 0 else p - 1
    return p - 1 if s0 == 0 else p


def mseq_from_taps(m, taps):
    """Generate one full period (2^m - 1) of an LFSR m-sequence with primitive feedback taps."""
    state = 1
    period = (1 << m) - 1
    seq = []
    for _ in range(period):
        seq.append(state & 1)
        fb = 0
        for t in taps:
            fb ^= (state >> t) & 1
        state = (state >> 1) | (fb << (m - 1))
    return seq


def main():
    t0 = time.time()
    all_ok = True

    print("=== PART 1: Theorem 1 — Exact 4-Way Mod-8 Legendre Linear Complexity (3 <= p < 1000) ===")
    primes = [p for p in range(3, 1000) if is_prime(p)]
    gcd_checks = 0
    bm_checks = 0
    mismatches = 0
    shift_ok = True
    mod8_counts = {1: 0, 3: 0, 5: 0, 7: 0}

    for p in primes:
        mod8_counts[p % 8] += 1
        lcs = []
        for s0 in (0, 1):
            seq = legendre_seq(p, s0)
            S_poly = sum(seq[i] << i for i in range(p))
            xp1 = (1 << p) | 1
            g = poly_gcd_f2(xp1, S_poly)
            L_gcd = p - (g.bit_length() - 1)
            gcd_checks += 1
            exp = expected_lc(p, s0)
            if L_gcd != exp:
                mismatches += 1
                print(f"  [ERROR] GCD mismatch p={p} s0={s0}: got={L_gcd} exp={exp}")
            if p <= 200:
                L_bm = berlekamp_massey_f2(seq + seq)
                bm_checks += 1
                if L_bm != L_gcd:
                    mismatches += 1
                    print(f"  [ERROR] BM mismatch p={p} s0={s0}: BM={L_bm} GCD={L_gcd}")
            lcs.append(L_gcd)
        if abs(lcs[0] - lcs[1]) != 1:
            shift_ok = False

    p1 = (mismatches == 0 and shift_ok and len(primes) == 167)
    print(f"  Odd primes 3..997: {len(primes)} (mod8 counts={mod8_counts})")
    print(f"  Exact F_2[x] GCD checks: {gcd_checks}, Independent Berlekamp-Massey checks (p<=200): {bm_checks}")
    print(f"  Mismatches: {mismatches}, |L(s0=0)-L(s0=1)|==1 for all 167 primes: {shift_ok} -> PASS={p1}")
    if not p1:
        all_ok = False

    print("\n=== PART 2: Three Negative Controls (NEGCTRL-1..3) ===")
    # NEGCTRL-1: Primitive m-sequences of Mersenne prime periods p=31 (x^5+x^2+1) and p=127 (x^7+x+1)
    m5 = mseq_from_taps(5, [0, 2])
    m7 = mseq_from_taps(7, [0, 1])
    L_m5 = berlekamp_massey_f2(m5 + m5)
    L_m7 = berlekamp_massey_f2(m7 + m7)
    nc1 = (len(m5) == 31 and L_m5 == 5 and len(m7) == 127 and L_m7 == 7)
    print(f"  NEGCTRL-1 (Mersenne-period m-seq collapse): p=31 -> L={L_m5} (vs Legendre 16), p=127 -> L={L_m7} (vs Legendre 64) -> PASS={nc1}")
    if not nc1:
        all_ok = False

    # NEGCTRL-2: Flipping s_1 in Legendre(p=17, s0=0) breaks Frobenius invariance (L jumps from 8 to > 9)
    seq17 = legendre_seq(17, 0)
    seq17_flip = list(seq17)
    seq17_flip[1] ^= 1
    L17_flip = berlekamp_massey_f2(seq17_flip + seq17_flip)
    nc2 = (L17_flip > 9)
    print(f"  NEGCTRL-2 (single-bit flip s_1 in p=17 breaks half-LC collapse): L_orig=8 -> L_flipped={L17_flip} > 9 -> PASS={nc2}")
    if not nc2:
        all_ok = False

    # NEGCTRL-3: Composite odd n=15 QR-indicator deviates from prime mod-8 formula (15 == 7 mod 8 -> would predict 8)
    seq15 = legendre_seq(15, 0)
    L15 = berlekamp_massey_f2(seq15 + seq15)
    nc3 = (L15 != (15 + 1) // 2)
    print(f"  NEGCTRL-3 (composite n=15 breaks prime mod-8 formula): got L={L15} != 8 -> PASS={nc3}")
    if not nc3:
        all_ok = False

    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
