#!/usr/bin/env python3
"""Exact Zero-Float Post-Quantum Cryptography (NIST FIPS 203 ML-KEM & FIPS 204 ML-DSA)
Number-Theoretic Transform (NTT) Negacyclic Convolution Certification.

Certifies unconditionally (pure Python 3.9 -I -B -O, zero float, zero assert):
  1. NIST FIPS 203 ML-KEM (Kyber) ring Z_3329[X] / (X^256 + 1):
     - Exact primality of q = 3329, exact splitting 3329 - 1 = 2^8 * 13 (so X^256 + 1
       splits into 128 irreducible quadratic factors, NOT 256 linear factors).
     - Exact primitive 256th root of unity zeta = 17 mod 3329 (zeta^128 == -1 mod 3329).
     - Exact 7-layer Cooley-Tukey incomplete NTT + 128 degree-2 base-case multiplications
       + 7-layer Gentleman-Sande INTT matches direct O(N^2) negacyclic schoolbook product
       identically on 10/10 deterministic polynomial pairs.
  2. NIST FIPS 204 ML-DSA (Dilithium) ring Z_8380417[X] / (X^256 + 1):
     - Exact primality of q = 8380417, exact splitting 8380417 - 1 = 2^13 * 1023 (512 | q-1).
     - Exact primitive 512th root of unity zeta = 1753 mod 8380417 (zeta^256 == -1 mod 8380417).
     - Exact 8-layer complete NTT + 256 pointwise multiplications + 8-layer INTT matches
       direct O(N^2) negacyclic schoolbook product identically on 10/10 deterministic pairs.
  3. Three callable negative controls (non-NTT prime q=3323 has no 256th root of unity,
     wrong root zeta^2 fails Kyber negacyclic product, corrupted coefficient fails INTT(NTT(a))==a).
"""
import time


def fail(msg):
    raise RuntimeError("PQC_NTT_CERT_FAIL: " + msg)


def is_prime_det(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def bitrev(x, bits):
    r = 0
    for _ in range(bits):
        r = (r << 1) | (x & 1)
        x >>= 1
    return r


def schoolbook_negacyclic(a, b, q):
    N = len(a)
    res = [0] * N
    for i in range(N):
        ai = a[i]
        for j in range(N):
            idx = i + j
            if idx < N:
                res[idx] = (res[idx] + ai * b[j]) % q
            else:
                res[idx - N] = (res[idx - N] - ai * b[j]) % q
    return res


# --- FIPS 203 ML-KEM (Kyber): q=3329, N=256, zeta=17 (order 256), 7-layer incomplete NTT ---
def kyber_ntt(f, q=3329, zeta=17):
    a = list(f)
    k = 1
    length = 128
    while length >= 2:
        for start in range(0, 256, 2 * length):
            z = pow(zeta, bitrev(k, 7), q)
            k += 1
            for j in range(start, start + length):
                t = (z * a[j + length]) % q
                a[j + length] = (a[j] - t) % q
                a[j] = (a[j] + t) % q
        length >>= 1
    return a


def kyber_intt(f_hat, q=3329, zeta=17):
    a = list(f_hat)
    k = 127
    length = 2
    while length <= 128:
        for start in range(0, 256, 2 * length):
            z = pow(zeta, bitrev(k, 7), q)
            k -= 1
            for j in range(start, start + length):
                t = a[j]
                a[j] = (t + a[j + length]) % q
                a[j + length] = (z * (a[j + length] - t)) % q
        length <<= 1
    inv128 = pow(128, -1, q)
    return [(x * inv128) % q for x in a]


def kyber_basemul(a_hat, b_hat, q=3329, zeta=17):
    c_hat = [0] * 256
    for i in range(128):
        # X^2 - gamma where gamma = zeta^(2*bitrev(i,7) + 1)
        gamma = pow(zeta, 2 * bitrev(i, 7) + 1, q)
        a0, a1 = a_hat[2 * i], a_hat[2 * i + 1]
        b0, b1 = b_hat[2 * i], b_hat[2 * i + 1]
        c_hat[2 * i] = (a0 * b0 + a1 * b1 * gamma) % q
        c_hat[2 * i + 1] = (a0 * b1 + a1 * b0) % q
    return c_hat


# --- FIPS 204 ML-DSA (Dilithium): q=8380417, N=256, zeta=1753 (order 512), 8-layer complete NTT ---
def dilithium_ntt(f, q=8380417, zeta=1753):
    a = list(f)
    k = 0
    length = 128
    while length >= 1:
        for start in range(0, 256, 2 * length):
            k += 1
            z = pow(zeta, bitrev(k, 8), q)
            for j in range(start, start + length):
                t = (z * a[j + length]) % q
                a[j + length] = (a[j] - t) % q
                a[j] = (a[j] + t) % q
        length >>= 1
    return a


def dilithium_intt(f_hat, q=8380417, zeta=1753):
    a = list(f_hat)
    k = 256
    length = 1
    while length <= 128:
        for start in range(0, 256, 2 * length):
            k -= 1
            z = (-pow(zeta, bitrev(k, 8), q)) % q
            for j in range(start, start + length):
                t = a[j]
                a[j] = (t + a[j + length]) % q
                a[j + length] = (z * (t - a[j + length])) % q
        length <<= 1
    inv256 = pow(256, -1, q)
    return [(x * inv256) % q for x in a]


def det_poly(seed, q, N=256):
    x = seed
    out = []
    for _ in range(N):
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        out.append(x % q)
    return out


def main():
    t0 = time.time()
    q_k, z_k = 3329, 17
    q_d, z_d = 8380417, 1753

    # 1. Exact prime & primitive root-of-unity order checks
    if not is_prime_det(q_k) or (q_k - 1) % 256 != 0 or (q_k - 1) % 512 == 0:
        fail("Kyber q=3329 splitting property failed")
    if pow(z_k, 128, q_k) != q_k - 1 or pow(z_k, 256, q_k) != 1:
        fail("Kyber zeta=17 is not a primitive 256th root of unity")

    if not is_prime_det(q_d) or (q_d - 1) % 512 != 0:
        fail("Dilithium q=8380417 splitting property failed")
    if pow(z_d, 256, q_d) != q_d - 1 or pow(z_d, 512, q_d) != 1:
        fail("Dilithium zeta=1753 is not a primitive 512th root of unity")

    # 2. Exact negacyclic convolution verification on 10/10 deterministic pairs for BOTH FIPS 203 & 204
    for idx in range(1, 11):
        ak = det_poly(1000 + 7 * idx, q_k)
        bk = det_poly(2000 + 13 * idx, q_k)
        if kyber_intt(kyber_ntt(ak)) != ak:
            fail(f"Kyber round-trip failed at idx={idx}")
        prod_k_ntt = kyber_intt(kyber_basemul(kyber_ntt(ak), kyber_ntt(bk)))
        prod_k_sb = schoolbook_negacyclic(ak, bk, q_k)
        if prod_k_ntt != prod_k_sb:
            fail(f"Kyber NTT vs schoolbook mismatch at idx={idx}")

        ad = det_poly(3000 + 11 * idx, q_d)
        bd = det_poly(4000 + 19 * idx, q_d)
        if dilithium_intt(dilithium_ntt(ad)) != ad:
            fail(f"Dilithium round-trip failed at idx={idx}")
        ah, bh = dilithium_ntt(ad), dilithium_ntt(bd)
        prod_d_ntt = dilithium_intt([(x * y) % q_d for x, y in zip(ah, bh)])
        prod_d_sb = schoolbook_negacyclic(ad, bd, q_d)
        if prod_d_ntt != prod_d_sb:
            fail(f"Dilithium NTT vs schoolbook mismatch at idx={idx}")

    # 3. Three callable negative controls
    # NEGCTRL 1: Prime q = 3323 has 256 not dividing q - 1 (no 256th root of unity)
    if not is_prime_det(3323) or (3323 - 1) % 256 == 0:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Wrong root zeta^2 = 289 (order 128) fails Kyber negacyclic product
    a0, b0 = det_poly(1007, q_k), det_poly(2013, q_k)
    bad_prod = kyber_intt(
        kyber_basemul(kyber_ntt(a0, q_k, (z_k * z_k) % q_k), kyber_ntt(b0, q_k, (z_k * z_k) % q_k), q_k, (z_k * z_k) % q_k),
        q_k, (z_k * z_k) % q_k
    )
    if bad_prod == schoolbook_negacyclic(a0, b0, q_k):
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Corrupting 1 NTT coefficient breaks round-trip INTT(NTT(a)) == a
    ah0 = kyber_ntt(a0)
    ah0[0] = (ah0[0] + 1) % q_k
    if kyber_intt(ah0) == a0:
        fail("NEGCTRL 3 failed")

    print(
        f"PQC_NTT_CERT_PASS fips203_q3329_z17_7layer=10/10 "
        f"fips204_q8380417_z1753_8layer=10/10 negctrl=3 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()


def horner(coefficients, point, modulus):
    value = 0
    for coefficient in reversed(coefficients):
        value = (value*point+coefficient) % modulus
    return value


def reverse_index(i, digits):
    return int(format(i, f'0{digits}b')[::-1], 2)


def direct_203(coefficients):
    def pair(i):
        point = pow(17, 2*reverse_index(i,7)+1, 3329)
        return [horner(coefficients[j::2],point,3329) for j in (0,1)]
    return [v for i in range(128) for v in pair(i)]


def direct_204(coefficients):
    return [
        horner(coefficients,pow(1753,2*reverse_index(i,8)+1,8380417),8380417)
        for i in range(256)
    ]


for q, first, second, fwd, inv, mul, direct in (
    (3329,(1000,7),(2000,13),kyber_ntt,kyber_intt,kyber_basemul,direct_203),
    (8380417,(3000,11),(4000,19),dilithium_ntt,dilithium_intt,
        lambda a,b: [x*y % 8380417 for x,y in zip(a,b)],direct_204),
):
    for idx in range(1,11):
        a=det_poly(first[0]+first[1]*idx,q)
        b=det_poly(second[0]+second[1]*idx,q)
        school=schoolbook_negacyclic(a,b,q)
        ah,bh=direct(a),direct(b)
        product=mul(ah,bh)
        if (fwd(a)!=ah or fwd(b)!=bh or product!=direct(school)
            or inv(ah)!=a or inv(bh)!=b or inv(product)!=school):
            raise ValueError(f'Direct component check failed for {(q,idx)}')

print("RELEASE_REPLAY_PASS")
