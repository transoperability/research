#!/usr/bin/env python3
"""Exact Rational Verifier for AES 2-Round Directional Asymmetry (1->4, 4->1, all 6 2->3)
and 5-Round Single-Key Differential Trail & Single-Prefix Cluster Amplification.

Pure Python 3.9 -I -B -O, zero float, zero assert, 3 callable negative controls.
"""
from fractions import Fraction
import time


def fail(msg):
    raise RuntimeError("AES_2R_5R_VERIFY_FAIL: " + msg)


def gf_mul(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p


def gf_inv(a):
    if a == 0:
        return 0
    res, base, e = 1, a, 254
    while e:
        if e & 1:
            res = gf_mul(res, base)
        base = gf_mul(base, base)
        e >>= 1
    return res


def rotl8(x, k):
    return ((x << k) | (x >> (8 - k))) & 0xFF


def build_aes_ddt():
    sbox = []
    for x in range(256):
        y = gf_inv(x)
        sbox.append(y ^ rotl8(y, 1) ^ rotl8(y, 2) ^ rotl8(y, 3) ^ rotl8(y, 4) ^ 0x63)
    ddt = [[0] * 256 for _ in range(256)]
    for a in range(256):
        for x in range(256):
            ddt[a][sbox[x] ^ sbox[x ^ a]] += 1
    return ddt


M = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
MINV = [
    [0x0E, 0x0B, 0x0D, 0x09],
    [0x09, 0x0E, 0x0B, 0x0D],
    [0x0D, 0x09, 0x0E, 0x0B],
    [0x0B, 0x0D, 0x09, 0x0E],
]


def mix_col(col, mat=M):
    out = [0, 0, 0, 0]
    for r in range(4):
        v = 0
        for c in range(4):
            v ^= gf_mul(mat[r][c], col[c])
        out[r] = v
    return out


def shift_rows(st):
    return [[st[r][(c + r) % 4] for c in range(4)] for r in range(4)]


def mix_columns(st):
    out = [[0] * 4 for _ in range(4)]
    for c in range(4):
        mc = mix_col([st[r][c] for r in range(4)], M)
        for r in range(4):
            out[r][c] = mc[r]
    return out


def check_1to4(ddt, a0, b_vec):
    edp = Fraction(0)
    for y in range(1, 256):
        d0 = ddt[a0][y]
        if d0 == 0:
            continue
        z = mix_col([y, 0, 0, 0], M)
        p = Fraction(d0, 256)
        for i in range(4):
            p *= Fraction(ddt[z[i]][b_vec[i]], 256)
        edp += p
    return edp


def check_4to1(ddt, a_vec, b0, mat_inv=MINV):
    edp = Fraction(0)
    for z0 in range(1, 256):
        dout = ddt[z0][b0]
        if dout == 0:
            continue
        y_vec = mix_col([z0, 0, 0, 0], mat_inv)
        p = Fraction(dout, 256)
        for i in range(4):
            p *= Fraction(ddt[a_vec[i]][y_vec[i]], 256)
        edp += p
    return edp


def check_2to3(ddt, r1, r2, a0, a1, b_vec):
    c1 = gf_mul(M[3][r1], gf_inv(M[3][r2]))
    edp = Fraction(0)
    for y0 in range(1, 256):
        y1 = gf_mul(c1, y0)
        z = [gf_mul(M[i][r1], y0) ^ gf_mul(M[i][r2], y1) for i in range(4)]
        if z[3] != 0:
            fail("z3 != 0 in 2->3 check")
        p = (
            Fraction(ddt[a0][y0], 256)
            * Fraction(ddt[a1][y1], 256)
            * Fraction(ddt[z[0]][b_vec[0]], 256)
            * Fraction(ddt[z[1]][b_vec[1]], 256)
            * Fraction(ddt[z[2]][b_vec[2]], 256)
        )
        edp += p
    return edp


def check_5r_trail_and_prefix(ddt, a_in, x, v_col, t_col, z, b_out):
    r_col = [0, 3, 2, 1]
    r1_in = [[0] * 4 for _ in range(4)]
    r1_in[0][0] = a_in
    r1_sb = [[0] * 4 for _ in range(4)]
    r1_sb[0][0] = x
    r2_in = mix_columns(shift_rows(r1_sb))

    r2_sb = [[0] * 4 for _ in range(4)]
    for j, r in enumerate(r_col):
        r2_sb[r][0] = v_col[j]
    r3_in = mix_columns(shift_rows(r2_sb))

    r4_in = [[0] * 4 for _ in range(4)]
    for c in range(4):
        r4_in[c][c] = t_col[c]
    r3_sr = [[0] * 4 for _ in range(4)]
    for c in range(4):
        imc = mix_col([r4_in[r][c] for r in range(4)], MINV)
        for r in range(4):
            r3_sr[r][c] = imc[r]
    r3_sb = [[0] * 4 for _ in range(4)]
    for r in range(4):
        for c in range(4):
            r3_sb[r][(c + r) % 4] = r3_sr[r][c]
    if mix_columns(shift_rows(r3_sb)) != r4_in:
        fail("R3 SR+MC mismatch")

    r5_in = [[0] * 4 for _ in range(4)]
    r5_in[0][0] = z
    r4_sr = [[0] * 4 for _ in range(4)]
    imc4 = mix_col([z, 0, 0, 0], MINV)
    for r in range(4):
        r4_sr[r][0] = imc4[r]
    r4_sb = [[0] * 4 for _ in range(4)]
    for r in range(4):
        for c in range(4):
            r4_sb[r][(c + r) % 4] = r4_sr[r][c]
    if mix_columns(shift_rows(r4_sb)) != r5_in:
        fail("R4 SR+MC mismatch")

    r5_sb = [[0] * 4 for _ in range(4)]
    r5_sb[0][0] = b_out

    active = 0
    ddt4 = 0
    trail_prob = Fraction(1)
    for sin, sout in [(r1_in, r1_sb), (r2_in, r2_sb), (r3_in, r3_sb), (r4_in, r4_sb), (r5_in, r5_sb)]:
        for r in range(4):
            for c in range(4):
                a, b = sin[r][c], sout[r][c]
                if a == 0 and b == 0:
                    continue
                d = ddt[a][b]
                if d == 0:
                    return 0, 0, Fraction(0), Fraction(0)
                active += 1
                if d == 4:
                    ddt4 += 1
                trail_prob *= Fraction(d, 256)

    # Exact single-prefix (x, v_col) column-factored sum over all (t_0..t_3, z)
    p12 = Fraction(ddt[a_in][x], 256)
    for j in range(4):
        u = gf_mul(M[r_col[j]][0], x)
        p12 *= Fraction(ddt[u][v_col[j]], 256)
    sum_z = Fraction(0)
    for zv in range(1, 256):
        dz = ddt[zv][b_out]
        if dz == 0:
            continue
        pz = Fraction(dz, 256)
        for c in range(4):
            r3_in_c = [gf_mul(M[i][r_col[(c + i) & 3]], v_col[(c + i) & 3]) for i in range(4)]
            wc = gf_mul(MINV[c][0], zv)
            csum = Fraction(0)
            for tc in range(1, 256):
                d4 = ddt[tc][wc]
                if d4 == 0:
                    continue
                p3 = Fraction(d4, 256)
                for i in range(4):
                    p3 *= Fraction(ddt[r3_in_c[i]][gf_mul(MINV[i][c], tc)], 256)
                csum += p3
            pz *= csum
        sum_z += pz
    prefix_prob = p12 * sum_z
    return active, ddt4, trail_prob, prefix_prob


def main():
    t0 = time.time()
    ddt = build_aes_ddt()

    # 1. Exact 1->4 and 4->1 witnesses
    e_1to4 = check_1to4(ddt, 0x75, [0xF7, 0xD8, 0xD8, 0xB7])
    if e_1to4 != Fraction(53, 1 << 34):
        fail(f"1->4 mismatch: {e_1to4}")

    e_4to1 = check_4to1(ddt, [0xDA, 0x65, 0x08, 0x0C], 0x2B)
    if e_4to1 != Fraction(49, 1 << 35):
        fail(f"4->1 mismatch: {e_4to1}")

    # 2. All 6 non-equivalent 2->3 patterns (out_zero = 3)
    patterns_2to3 = [
        ((1, 2), (0x75, 0x75), (0xF7, 0xD8, 0xB7), 106),
        ((0, 3), (0xDA, 0x65), (0x39, 0xC1, 0x39), 81),
        ((1, 3), (0x8D, 0x01), (0x2F, 0x98, 0xA3), 81),
        ((2, 3), (0x8D, 0x01), (0x9E, 0x2F, 0x2F), 81),
        ((0, 1), (0x8D, 0x7B), (0x97, 0x97, 0x73), 80),
        ((0, 2), (0x8D, 0x7B), (0xD1, 0x22, 0x97), 80),
    ]
    for (r1, r2), (a0, a1), b_vec, exp_num in patterns_2to3:
        got = check_2to3(ddt, r1, r2, a0, a1, b_vec)
        if got != Fraction(exp_num, 1 << 35):
            fail(f"2->3 ({r1},{r2}) mismatch: got {got}")

    # 3. 5-round single-key trail & single-prefix exact cluster sum
    act, d4, tprob, pprob = check_5r_trail_and_prefix(
        ddt, 0x73, 0xEC, [0x4D, 0x76, 0xAD, 0xAD], [0x40, 0x40, 0xF6, 0xFC], 0xDE, 0x7E
    )
    if act != 26 or d4 != 12 or tprob != Fraction(1, 1 << 170):
        fail(f"5R trail mismatch: act={act}, d4={d4}, prob={tprob}")
    if pprob != Fraction(863673, 1 << 177):
        fail(f"5R single-prefix mismatch: {pprob}")

    # 4. Three callable negative controls
    # NEGCTRL 1: Corrupted 1->4 output byte must NOT achieve 53 * 2^-34
    if check_1to4(ddt, 0x75, [0xF7, 0xD8, 0xD8, 0xB6]) == Fraction(53, 1 << 34):
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Wrong InvMixColumns matrix (forward M instead of MINV) fails 4->1 witness
    if check_4to1(ddt, [0xDA, 0x65, 0x08, 0x0C], 0x2B, mat_inv=M) == Fraction(49, 1 << 35):
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Corrupted 5R trail output byte fails 2^-170
    _, _, bad_tp, _ = check_5r_trail_and_prefix(
        ddt, 0x73, 0xEC, [0x4D, 0x76, 0xAD, 0xAD], [0x40, 0x40, 0xF6, 0xFC], 0xDE, 0x7F
    )
    if bad_tp == Fraction(1, 1 << 170):
        fail("NEGCTRL 3 failed")

    print(
        f"AES_2R_ASYMMETRY_5R_CLUSTER_PASS "
        f"medp2_1to4=53*2^-34 medp2_4to1=49*2^-35 medp2_2to3_6of6=106,81,81,81,80,80 "
        f"trail5r=2^-170 prefix5r=863673*2^-177 negctrl=3 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
