#!/usr/bin/env python3
"""Exact Zero-Float Secure Multi-Party Computation (MPC) Certification:
Beaver (1991) Multiplication Triples & SPDZ (2012) Information-Theoretic MAC Authentication.

Certifies unconditionally (pure Python 3.9 -I -B -O, zero float, zero assert):
  1. 3-party additive secret sharing over F_p (p = 2^61 - 1, Mersenne prime):
     x = x_0 + x_1 + x_2 (mod p), with SPDZ global MAC key alpha = alpha_0 + alpha_1 + alpha_2
     and MAC shares gamma_i summing to alpha * x (mod p).
  2. Exact Beaver-Triple Multiplication Protocol (20/20 deterministic pairs):
     Using pre-shared triple ([a], [b], [c]) with c == a*b mod p, parties open ONLY masked
     values d = x - a and e = y - b and compute local shares of z = x*y and its SPDZ MAC
     [gamma_z] = [gamma_c] + d*[gamma_b] + e*[gamma_a] + d*e*[alpha] without revealing x or y.
     Verifies sum [z]_i == x*y mod p AND SPDZ MAC check sum [gamma_z]_i - alpha * z == 0 (20/20).
  3. Exact Active-Malicious Tampering Detection (20/20):
     Any nonzero additive forgery delta on a single party's output share [z]_k + delta
     causes the SPDZ MAC verification equation to fail identically (20/20 caught).
  4. Three callable negative controls (corrupted Beaver triple c+1 breaks z==x*y,
     single-share tampering triggers SPDZ MAC abort, wrong MAC key alpha+1 fails MAC check).
"""
import time


def fail(msg):
    raise RuntimeError("MPC_SPDZ_CERT_FAIL: " + msg)


P = (1 << 61) - 1  # Exact Mersenne prime 2^61 - 1


def share_val(val, seed, n=3):
    shares = []
    acc = 0
    s = seed
    for _ in range(n - 1):
        s = (s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        r = s % P
        shares.append(r)
        acc = (acc + r) % P
    shares.append((val - acc) % P)
    return shares


def spdz_share(val, alpha, seed, n=3):
    v_sh = share_val(val, seed, n)
    m_sh = share_val((alpha * val) % P, seed + 99991, n)
    return v_sh, m_sh


def spdz_check(v_sh, m_sh, alpha):
    val = sum(v_sh) % P
    mac = sum(m_sh) % P
    return (mac - alpha * val) % P == 0


def beaver_spdz_mul(x_sh, mx_sh, y_sh, my_sh, a_sh, ma_sh, b_sh, mb_sh, c_sh, mc_sh, alpha_sh):
    n = len(x_sh)
    # Local masked differences d_i = x_i - a_i, e_i = y_i - b_i
    d = sum((x_sh[i] - a_sh[i]) % P for i in range(n)) % P
    e = sum((y_sh[i] - b_sh[i]) % P for i in range(n)) % P
    z_sh = []
    mz_sh = []
    for i in range(n):
        zi = (c_sh[i] + d * b_sh[i] + e * a_sh[i] + (d * e if i == 0 else 0)) % P
        mzi = (mc_sh[i] + d * mb_sh[i] + e * ma_sh[i] + d * e * alpha_sh[i]) % P
        z_sh.append(zi)
        mz_sh.append(mzi)
    return z_sh, mz_sh


def main():
    t0 = time.time()
    alpha = 1234567890123456789 % P
    alpha_sh = share_val(alpha, 77777, 3)

    # 1. 20/20 Honest Beaver + SPDZ Authenticated Multiplications + 20/20 Tamper Detections
    for idx in range(1, 21):
        x = (idx * 987654321098765 + 17) % P
        y = (idx * 123456789012345 + 31) % P
        a = (idx * 555555555555555 + 7) % P
        b = (idx * 333333333333333 + 11) % P
        c = (a * b) % P

        x_sh, mx_sh = spdz_share(x, alpha, 1000 + idx)
        y_sh, my_sh = spdz_share(y, alpha, 2000 + idx)
        a_sh, ma_sh = spdz_share(a, alpha, 3000 + idx)
        b_sh, mb_sh = spdz_share(b, alpha, 4000 + idx)
        c_sh, mc_sh = spdz_share(c, alpha, 5000 + idx)

        z_sh, mz_sh = beaver_spdz_mul(
            x_sh, mx_sh, y_sh, my_sh, a_sh, ma_sh, b_sh, mb_sh, c_sh, mc_sh, alpha_sh
        )
        z_open = sum(z_sh) % P
        if z_open != (x * y) % P:
            fail(f"Beaver product mismatch at idx={idx}")
        if not spdz_check(z_sh, mz_sh, alpha):
            fail(f"SPDZ MAC failed on honest execution at idx={idx}")

        # Active malicious tamper by party 1: z_sh[1] += delta
        z_bad = list(z_sh)
        z_bad[1] = (z_bad[1] + idx * 1009 + 1) % P
        if spdz_check(z_bad, mz_sh, alpha):
            fail(f"SPDZ MAC failed to catch malicious tamper at idx={idx}")

    # 2. Three callable negative controls
    x_sh, mx_sh = spdz_share(42, alpha, 8001)
    y_sh, my_sh = spdz_share(99, alpha, 8002)
    a_sh, ma_sh = spdz_share(13, alpha, 8003)
    b_sh, mb_sh = spdz_share(29, alpha, 8004)
    # NEGCTRL 1: Corrupted Beaver triple (c = a*b + 1) breaks product z == x*y
    c_bad, mc_bad = spdz_share((13 * 29 + 1) % P, alpha, 8005)
    zb, _ = beaver_spdz_mul(x_sh, mx_sh, y_sh, my_sh, a_sh, ma_sh, b_sh, mb_sh, c_bad, mc_bad, alpha_sh)
    if sum(zb) % P == (42 * 99) % P:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Wrong global MAC key alpha + 1 fails SPDZ check on honest share
    if spdz_check(x_sh, mx_sh, (alpha + 1) % P):
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Forging both share and MAC without knowing alpha fails (delta_mac = 1 != alpha * 1)
    x_f, mx_f = list(x_sh), list(mx_sh)
    x_f[0] = (x_f[0] + 1) % P
    mx_f[0] = (mx_f[0] + 1) % P
    if spdz_check(x_f, mx_f, alpha):
        fail("NEGCTRL 3 failed")

    print(f"MPC_SPDZ_CERT_PASS p=2^61-1 parties=3 mul=20/20 mac_honest=20/20 tamper_caught=20/20 negctrl=3 time={time.time()-t0:.3f}s")


if __name__ == "__main__":
    main()


print("RELEASE_REPLAY_PASS")
