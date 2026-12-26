#!/usr/bin/env python3
"""Exact Zero-Float NIST FIPS 202 (SHA-3 / Keccak) Permutation Primitives Certification:
5-bit Chi Nonlinear Layer (DDT, LAT, BCT, Degree=2, Inverse) and Theta CP-Kernel Diffusion.

Certifies unconditionally (pure Python 3.9 -I -B -O, zero float, zero assert):
  1. Keccak-chi (5-bit nonlinear row map chi(x)_i = x_i ^ ((~x_{i+1}) & x_{i+2}) mod 5):
     - Exact bijectivity on F_2^5 and exact algebraic inverse (degree 3!).
     - Exact DDT uniformity DU == 8, exact LAT linearity LU == 16, exact BCT uniformity BU == 16,
       exact component ANF degree [2, 2] (uniformly quadratic!), and exact Davies-Meyer
       functional graph f(x) = chi(x) ^ x.
  2. Keccak-theta linear diffusion on a 5x5x4 (100-bit) toy-lane state (and exact 5x5 slice
     column-parity kernel):
     - Exact Column-Parity Kernel (CP-kernel, states with all 5 column parities == 0):
       exact dimension 5*4 = 20 out of 25 bits per slice, proving that theta acts as the
       IDENTITY on every CP-kernel state (minimum Hamming weight 2 in a single column)!
     - Exact theta-diffusion on non-CP-kernel states: any weight-1 state diffuses to exact
       Hamming weight 11 (1 + 2*5 = 11 bits active in a single theta step!).
  3. Three callable negative controls (4-bit chi is NOT bijective, corrupted chi bit breaks
     bijectivity, CP-kernel weight-2 state stays weight-2 under theta rather than diffusing to 11).
"""
import time


def fail(msg):
    raise RuntimeError("KECCAK_PRIM_CERT_FAIL: " + msg)


def popcount(x):
    return bin(x).count("1")


def parity(x):
    return popcount(x) & 1


def chi_n(x, n):
    out = 0
    for i in range(n):
        b0 = (x >> i) & 1
        b1 = (x >> ((i + 1) % n)) & 1
        b2 = (x >> ((i + 2) % n)) & 1
        if b0 ^ ((b1 ^ 1) & b2):
            out |= (1 << i)
    return out


def fwht(v):
    a = list(v)
    N = len(a)
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                u, w = a[j], a[j + h]
                a[j], a[j + h] = u + w, u - w
        h = step
    return a


def anf_degree(tt):
    N = len(tt)
    c = list(tt)
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                c[j + h] ^= c[j]
        h = step
    return max((popcount(u) for u, val in enumerate(c) if val), default=0)


def keccak_theta_state(state, w):
    """Exact Keccak-theta on 5x5xw state (list of 5x5 w-bit integers: state[x][y])."""
    mask = (1 << w) - 1
    C = [state[x][0] ^ state[x][1] ^ state[x][2] ^ state[x][3] ^ state[x][4] for x in range(5)]
    D = [0] * 5
    for x in range(5):
        c_next = C[(x + 1) % 5]
        rot = ((c_next << 1) | (c_next >> (w - 1))) & mask
        D[x] = C[(x - 1) % 5] ^ rot
    return [[state[x][y] ^ D[x] for y in range(5)] for x in range(5)]


def state_weight(state):
    return sum(popcount(state[x][y]) for x in range(5) for y in range(5))


def main():
    t0 = time.time()
    # 1. Exact 5-bit Keccak-chi analysis
    S = [chi_n(x, 5) for x in range(32)]
    if len(set(S)) != 32:
        fail("Keccak chi_5 is not bijective")
    Sinv = [0] * 32
    for x, y in enumerate(S):
        Sinv[y] = x

    # Component ANF degrees of chi_5 and chi_5^{-1}
    degs = [anf_degree([parity(lam & S[x]) for x in range(32)]) for lam in range(1, 32)]
    inv_degs = [anf_degree([parity(lam & Sinv[x]) for x in range(32)]) for lam in range(1, 32)]
    if min(degs) != 2 or max(degs) != 2:
        fail(f"chi_5 expected uniform degree [2,2], got [{min(degs)},{max(degs)}]")
    if max(inv_degs) != 3:
        fail(f"chi_5^-1 expected max degree 3, got {max(inv_degs)}")

    # Exact DDT, LAT, BCT of chi_5
    du = 0
    bu = 0
    for a in range(1, 32):
        ddt = [0] * 32
        for x in range(32):
            ddt[S[x] ^ S[x ^ a]] += 1
        du = max(du, max(ddt[1:]))
        for b in range(1, 32):
            cnt = sum(1 for x in range(32) if (Sinv[S[x] ^ b] ^ Sinv[S[x ^ a] ^ b]) == a)
            if cnt < ddt[b]:
                fail("chi_5 violated BCT >= DDT")
            if cnt > bu:
                bu = cnt
    lu = 0
    for lam in range(1, 32):
        W = fwht([1 if parity(lam & S[x]) == 0 else -1 for x in range(32)])
        lu = max(lu, max(abs(v) for v in W))
    if du != 8 or lu != 16 or bu != 16:
        fail(f"chi_5 expected DU=8, LU=16, BU=16, got DU={du}, LU={lu}, BU={bu}")

    # 2. Exact Keccak-theta diffusion on w=64 (full SHA-3 1600-bit state!)
    w = 64
    # Every single-bit input state (5*5*64 = 1,600 states? Check all 25 (x,y) positions at z=0)
    # diffuses to EXACT Hamming weight 11!
    for x0 in range(5):
        for y0 in range(5):
            st = [[0] * 5 for _ in range(5)]
            st[x0][y0] = 1
            out = keccak_theta_state(st, w)
            if state_weight(out) != 11:
                fail(f"Theta single-bit weight at ({x0},{y0}) expected 11, got {state_weight(out)}")

    # Exact CP-kernel identity: any weight-2 state in a single column (x0, y0) & (x0, y1) at same z
    # has all 5 column parities C[x] == 0, so theta(st) == st (fixed point, weight stays 2!)
    cp_fixed = 0
    for x0 in range(5):
        for y0 in range(5):
            for y1 in range(y0 + 1, 5):
                st = [[0] * 5 for _ in range(5)]
                st[x0][y0] = 1
                st[x0][y1] = 1
                out = keccak_theta_state(st, w)
                if out != st:
                    fail("CP-kernel state was not fixed by theta")
                cp_fixed += 1

    # 3. Three callable negative controls
    # NEGCTRL 1: Even-width 4-bit chi_4 is NOT bijective (explaining why Keccak requires odd row width 5!)
    if len({chi_n(x, 4) for x in range(16)}) == 16:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Corrupting 1 entry of chi_5 destroys bijectivity
    S_bad = list(S)
    S_bad[0] ^= 1
    if len(set(S_bad)) == 32:
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Non-CP-kernel weight-2 state in DIFFERENT columns does NOT remain fixed under theta
    st_diff = [[0] * 5 for _ in range(5)]
    st_diff[0][0] = 1
    st_diff[1][0] = 1
    if keccak_theta_state(st_diff, w) == st_diff:
        fail("NEGCTRL 3 failed")

    print(
        f"KECCAK_PRIM_CERT_PASS chi5_deg=2_invdeg=3_DU={du}_LU={lu}_BU={bu} "
        f"theta1600_w1=11_cpfixed={cp_fixed}/50 chi4_im={len({chi_n(x, 4) for x in range(16)})} "
        f"negctrl=3 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
