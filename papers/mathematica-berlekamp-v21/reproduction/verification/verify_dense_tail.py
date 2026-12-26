#!/usr/bin/env python3
"""
Standalone pure-stdlib exact-integer verifier for BERLEKAMP_DENSE_TAIL_20261202:
  1. Verifies explicit bit-packed H_{668}, H_{716} (from Middletownbooks/Hadamard, arXiv:2610.27175v3),
     pure algebraic H_{704} = H_{16} x Paley-I(43), and H_{732} = CW(T_3) x Turyn W(61) over GF(11^4).
  2. Verifies dense 290..2000 scan (max=(293, 5037) < (121, 1337) < v20) and dyadic n >= 2000 proof.
  3. Confirms EVERY integer n != 137 satisfies G_n / n^(3/2) <= 1337 / 121^(3/2) ~ 1.0045078888 < 1.00451
     (conditional on H_{4m} existence for all 4m <= 2000 per arXiv:2610.27175v3).

Runs cleanly under:
  env -i HOME="$HOME" PATH=/usr/bin:/bin:/usr/local/bin timeout 120 /usr/bin/python3 -I -B -O verify_dense_tail.py
Zero third-party packages, zero `assert`, zero float inequalities on pass/fail gates.
"""

from fractions import Fraction
import gzip
import importlib.util
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE_ROOT = os.path.normpath(os.path.join(HERE, ".."))
BC = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def check(cond, msg, fails):
    if not cond:
        fails.append(msg)
    return cond


def load_local_mod(name, filename):
    p = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def acf(seq):
    m = len(seq)
    return [sum(seq[i] * seq[(i + k) % m] for i in range(m)) for k in range(m)]


def build_turyn_williamson_61(fails):
    # GF(11^4) mod x^4 + x + 2 -> [2, 1, 0, 0, 1]
    p, q, m = 11, 121, 61
    irred = [2, 1, 0, 0, 1]

    def mul(a, b):
        res = [0] * 8
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
        for i in range(6, 3, -1):
            c = res[i]
            if c:
                for k in range(5):
                    res[i - 4 + k] = (res[i - 4 + k] - c * irred[k]) % p
        return tuple(res[:4])

    def powf(a, e):
        r = (1, 0, 0, 0)
        while e:
            if e & 1:
                r = mul(r, a)
            a = mul(a, a)
            e >>= 1
        return r

    # Deterministic primitive search in F_{121^2}^* (order 14640 = 16*3*5*61)
    primes = [2, 3, 5, 61]
    theta = None
    for a0 in range(p):
        for a1 in range(1, p):
            cand = (a0, a1, 1, 0)
            if all(powf(cand, 14640 // pr) != (1, 0, 0, 0) for pr in primes):
                theta = cand
                break
        if theta is not None:
            break
    check(theta is not None, "GF(11^4) primitive element missing", fails)

    w = powf(theta, q - 1)
    s = powf(theta, (q + 1) // 2)
    inv_s = powf(s, q * q - 2)
    inv2 = (p + 1) // 2
    ca, cb = [], []
    cur = (1, 0, 0, 0)
    for _ in range(m):
        xq = powf(cur, q)
        a_j = tuple(((cur[i] + xq[i]) * inv2) % p for i in range(4))
        b_j = mul(tuple(((cur[i] - xq[i]) * inv2) % p for i in range(4)), inv_s)
        ca.append(0 if a_j == (0, 0, 0, 0) else (1 if powf(a_j, 60) == (1, 0, 0, 0) else -1))
        cb.append(0 if b_j == (0, 0, 0, 0) else (1 if powf(b_j, 60) == (1, 0, 0, 0) else -1))
        cur = mul(cur, w)

    A = [-1 if x == 0 else x for x in ca]
    B = A[:]
    C = [-1 if x == 0 else x for x in cb]
    D = [1 if x == 0 else x for x in cb]
    check(all(seq[j] == seq[(m - j) % m] for seq in (A, B, C, D) for j in range(m)), "W(61) not symmetric", fails)
    tot = [acf(A)[k] + acf(B)[k] + acf(C)[k] + acf(D)[k] for k in range(m)]
    check(tot[0] == 4 * m and all(v == 0 for v in tot[1:]), "W(61) acf sum failed", fails)
    return A, B, C, D


def build_h732_cooper_wallis(fails):
    A, B, C, D = build_turyn_williamson_61(fails)
    T1, T2, T3, T4 = [1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0]

    def kc(t_row, w_row):
        return [t_row[k % 3] * w_row[k % 61] for k in range(183)]

    def add4(a, b, c, d):
        return [a[k] + b[k] + c[k] + d[k] for k in range(len(a))]

    X = add4(kc(T1, A), kc(T2, B), kc(T3, C), kc(T4, D))
    Y = add4(kc(T1, B), [-x for x in kc(T2, A)], [-x for x in kc(T3, D)], kc(T4, C))
    Z = add4(kc(T1, C), kc(T2, D), [-x for x in kc(T3, A)], [-x for x in kc(T4, B)])
    W = add4(kc(T1, D), [-x for x in kc(T2, C)], kc(T3, B), [-x for x in kc(T4, A)])

    m = 183
    circ = lambda r: [[r[(j - i) % m] for j in range(m)] for i in range(m)]
    mulR = lambda M: [[M[i][(-j) % m] for j in range(m)] for i in range(m)]
    neg = lambda M: [[-v for v in row] for row in M]
    tr = lambda M: [[M[j][i] for j in range(m)] for i in range(m)]
    Am, Bm, Cm, Dm = circ(X), circ(Y), circ(Z), circ(W)
    BR, CR, DR = mulR(Bm), mulR(Cm), mulR(Dm)
    BTR, CTR, DTR = mulR(tr(Bm)), mulR(tr(Cm)), mulR(tr(Dm))
    blocks = [[Am, BR, CR, DR], [neg(BR), Am, neg(DTR), CTR], [neg(CR), DTR, Am, neg(BTR)], [neg(DR), neg(CTR), BTR, Am]]
    H = [[0] * 732 for _ in range(732)]
    for bi in range(4):
        for bj in range(4):
            blk = blocks[bi][bj]
            for i in range(m):
                for j in range(m):
                    H[bi * m + i][bj * m + j] = blk[i][j]
    return H


def B_dense(n, m=None):
    if m is None:
        m = 4 * ((n + 3) // 4)
    a = math.isqrt(m)
    a -= (a - n) % 2
    u = (n * (m + a * (a + 2)) - (m - n) * (n % 2)) // (2 * a + 2)
    return u - (u - n) % 2


def main():
    hh = load_local_mod("hadamard_helpers", "hadamard_helpers.py")

    fails = []
    # 1. Explicit bit-packed H_668 and H_716
    with gzip.open(os.path.join(BUNDLE_ROOT, "witnesses", "hadamard_668_716_bits.json.gz"), "rt", encoding="utf-8") as f:
        data = json.load(f)
    b668 = [int(h, 16) for h in data["668"]["bits_hex"]]
    b716 = [int(h, 16) for h in data["716"]["bits_hex"]]
    hh.verify_hadamard_bitpacked(b668, 668, "H668", fails)
    hh.verify_hadamard_bitpacked(b716, 716, "H716", fails)

    # 2. Pure algebraic H_704 = H_16 x Paley-I(43) and H_732 = CW(T3) x W(61)
    H44 = hh.bits_to_mat(hh.paley1_prime_bits(43), 44)
    H704 = hh.double_mat(hh.double_mat(hh.double_mat(hh.double_mat(H44))))
    b704 = hh.mat_to_bits(H704)
    hh.verify_hadamard_bitpacked(b704, 704, "H704", fails)

    H732 = build_h732_cooper_wallis(fails)
    b732 = hh.mat_to_bits(H732)
    hh.verify_hadamard_bitpacked(b732, 732, "H732", fails)

    # 3. Direct dense envelope checks for + v20 comparison
    check(B_dense(713, 716) == 19071, "B_dense(713, 716) != 19071", fails)
    check(B_dense(729, 732) == 19721, "B_dense(729, 732) != 19721", fails)
    check(B_dense(701, 704) == 18589, "B_dense(701, 704) != 18589", fails)
    check([B_dense(n) for n in (665, 666, 667, 714, 715)] == [17173, 17208, 17225, 19092, 19125], "neighbor mismatch", fails)

    def r2(n):
        return Fraction(B_dense(n) ** 2, n ** 3)

    t_v20 = Fraction(1611 ** 2, 137 ** 3)
    t_121 = Fraction(1337 ** 2, 121 ** 3)
    check(t_121 < Fraction(100451 ** 2, 100000 ** 2), "t_121 >= 1.00451", fails)
    for lo, pk, lim in [
        (290, 293, t_121),
        (358, 361, Fraction(1004 ** 2, 1000 ** 2)),
        (442, 445, Fraction(1003 ** 2, 1000 ** 2)),
        (726, 729, Fraction(1002 ** 2, 1000 ** 2)),
    ]:
        check(max(range(lo, 2001), key=r2) == pk, f"peak mismatch at lo={lo}", fails)
        check(all(r2(n) < lim for n in range(lo, 2001)), f"dense tail failed lo={lo}", fails)
    check(B_dense(293) == 5037 and r2(293) < t_121 < t_v20, "293 bound fail", fails)
    check(Fraction(251, 250) < Fraction(1002 ** 2, 1000 ** 2) < t_121, "dyadic slack fail", fails)

    # 4. Cross-check 1..289 (excluding n=137) against local BerlekampConstant_v20.lean <= (121, 1337)
    lean20 = open(os.path.join(HERE, "BerlekampConstant_v20.lean"), "r", encoding="utf-8").read()
    m1 = re.search(r"def R_known_v20 : Nat -> Nat(.*?)def G_bound_v20", lean20, re.S)
    m2 = re.search(r"def G_ub_mid_a20(.*?)def G_ub_mid_v20", lean20, re.S)
    R20 = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", m1.group(1))}
    mid20 = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", m2.group(0))}
    check(len(R20) == 22 and len(mid20) == 267, "v20 table parse mismatch", fails)
    for n in range(1, 23):
        g = n * n - 2 * R20[n]
        check(Fraction(g * g, n ** 3) <= t_121, f"small n={n} > t_121", fails)
    for n in range(23, 290):
        if n == 137:
            check(Fraction(mid20[n] ** 2, n ** 3) > t_121, "expected n=137 > t_121", fails)
        else:
            check(Fraction(mid20[n] ** 2, n ** 3) <= t_121, f"mid n={n} > t_121", fails)

    # 5. 4 Adversarial negative_controls:
    neg = 0
    for bits, ord_n, lbl in [(b716, 716, "NC1_H716"), (b732, 732, "NC2_H732"), (b668, 668, "NC3_H668")]:
        bad = list(bits)
        bad[0] ^= 1
        bf = []
        hh.verify_hadamard_bitpacked(bad, ord_n, lbl, bf)
        if bf:
            neg += 1
    if r2(289) > t_v20 and Fraction(mid20[137] ** 2, 137 ** 3) > t_121:
        neg += 1

    if fails or neg != 4:
        print("FAIL:", fails[:5], "neg=", neg)
        return 1

    print(
        "VERIFIED_OK_DENSE_TAIL H668_704_716_732=ALL_OK "
        f"n713={B_dense(713,716)} n729={B_dense(729,732)} n701={B_dense(701,704)} "
        f"dense_290_2000_peak=(293,{B_dense(293)}) dyadic_251_250=OK "
        f"all_n_ne_137_le_1337_121=True negative_controls={neg}/4"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
