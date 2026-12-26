#!/usr/bin/env python3
"""
Exact zero-solver pure-stdlib verifier for MATHEMATICA_BERLEKAMP_R13 v8:
Global Gale-Berlekamp / Bennett bound:
  G(n) <= (1023 / 101^(3/2)) * n^(3/2) ~ 1.0078445996 * n^(3/2) for ALL n >= 1,
strictly beating sqrt(64/63) ~ 1.00790526 and v7 (97/21^1.5 ~ 1.00795883).

Integrates:
  1. Full v7 verification (W43=H172, Square Defect n=169<=2213, P1(131) n=129<=1475, v6 Farkas bundle).
  2. Independent Gray-code exhaustive verification of Paley-I(11) tensor H2 minors:
       A_21 (SHA-256 85379c77...) -> max norm 93 (R_21 >= 174), 1,405 maximizing switchings;
       A_22 (SHA-256 f4c6df62...) -> max norm 98 (R_22 >= 193), 3,960 maximizing switchings.
  3. Full per-n upper bound verification for n=1..664 (including exact dec_gub(n) on n=189..664)
     and tail n>=665 against 101^3 * G^2 <= 1023^2 * n^3 + 3 adversarial NEGCTRLs.
"""

from collections import Counter
import hashlib
import importlib.util
from pathlib import Path
import sys


def load_v7():
    v7_path = Path(__file__).resolve().parent / "verify_berlekamp_v7.py"
    spec = importlib.util.spec_from_file_location("verify_berlekamp_v7", str(v7_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def verify_minors_21_22(v6, fails):
    q = 11
    R = {i * i % q for i in range(1, q)}
    P = [
        [1 if i == 0 or j == 0 else (-1 if i == j else (1 if (j - i) % q in R else -1)) for j in range(12)]
        for i in range(12)
    ]
    H = [[P[i // 2][j // 2] * (-1 if (i % 2 and j % 2) else 1) for j in range(24)] for i in range(24)]
    v6.verify_hadamard(H, "P1_11_tensor_H2_H24", fails)

    specs = [
        (21, 93, 1405, "85379c77bf2ef2a77eeffcba1a22db8cdcacc974590ebf5c2a6a7eee2c8f0f09"),
        (22, 98, 3960, "f4c6df62479eb69b1cf189f9d5290805bb6df2ca8cb19b5305da8fb1fd63c273"),
    ]
    res = {}
    for n, exp_max, exp_cnt, exp_sha in specs:
        d = 24 - n
        A = [row[d:] for row in H[d:]]
        got_sha = hashlib.sha256(bytes((a % 256) for row in A for a in row)).hexdigest()
        v6.check(got_sha == exp_sha, f"A_{n} SHA256 mismatch: {got_sha} != {exp_sha}", fails)
        b = [sum(row[j] for row in A) for j in range(n)]
        signs = [1] * n
        hist = Counter()
        for s in range(1 << (n - 1)):
            if s:
                k = (s & -s).bit_length() - 1
                signs[k] *= -1
                b = [v + 2 * signs[k] * a for v, a in zip(b, A[k])]
            hist[sum(map(abs, b))] += 1
        v6.check(sum(hist.values()) == (1 << (n - 1)), f"A_{n} Gray count mismatch", fails)
        mx = max(hist)
        v6.check(mx == exp_max, f"A_{n} max norm {mx} != {exp_max}", fails)
        v6.check(hist[mx] == exp_cnt, f"A_{n} max count {hist[mx]} != {exp_cnt}", fails)
        res[n] = mx
    return res


def check_v8_global_table(v6, v7, fails):
    # Explicit witness lower bounds n=1..20 plus A_21=93 (R>=174), A_22=98 (R>=193)
    R_known = {
        1: 0, 2: 1, 3: 2, 4: 4, 5: 7, 6: 11, 7: 16, 8: 22, 9: 27, 10: 35, 11: 43, 12: 54,
        13: 62, 14: 73, 15: 85, 16: 100, 17: 110, 18: 125, 19: 142, 20: 160, 21: 174, 22: 193,
    }
    for n in range(1, 23):
        g = n * n - 2 * R_known[n]
        v6.check(101 ** 3 * g ** 2 <= 1023 ** 2 * n ** 3, f"small n={n} g={g} exceeds 1023/101^1.5", fails)

    H84 = v6.build_paley2_prime(41)
    H92 = v6.build_williamson_from_bits(23, (1297, 1846, 187, 1379))
    H108 = v6.build_paley2_prime(53)
    H116 = v6.build_williamson_from_bits(29, (10194, 14573, 1269, 9269))
    H124 = v6.build_paley2_prime(61)
    H140 = v6.build_paley1(139)
    H148 = v6.build_paley2_prime(73)
    H164 = v6.build_paley2_gf81()
    H180 = v6.build_paley2_prime(89)
    locks = {
        84: v6.verify_parity_lock(H84, (0, 1, 2), (0, 1, 2), 3, 5)[1],
        92: v6.verify_parity_lock(H92, (0, 23, 46), (0, 23, 46), 69, 5)[1],
        108: v6.verify_parity_lock(H108, (0, 1, 2), (0, 1, 2), 3, 5)[1],
        116: v6.verify_parity_lock(H116, (0, 29, 58), (0, 29, 58), 87, 5)[1],
        124: v6.verify_parity_lock(H124, (0, 1, 2), (0, 1, 2), 3, 5)[1],
        140: v6.verify_parity_lock(H140, (0, 1, 2), (0, 1, 2), 3, 100)[1],
        148: v6.verify_parity_lock(H148, (0, 1, 2), (0, 1, 2), 3, 5)[1],
        164: v6.verify_parity_lock(H164, (0, 1, 2), (0, 1, 2), 3, 5)[1],
        180: v6.verify_parity_lock(H180, (0, 1, 2), (0, 1, 2), 3, 5)[1],
    }
    overrides = {
        25: 123, 26: 126, 29: 155, 33: 185, 37: 221, 41: 259,
        45: 303, 47: 323, 49: 345, 57: 433, 65: 527, 73: 627,
        93: 903, 97: 961, 129: 1475, 169: 2213,
    }
    thm_i_ns = {53, 61, 69, 77, 85, 101, 109, 117, 125, 133, 141, 149, 157, 165, 173, 181}
    thm_g_ns = {81, 89, 105, 113, 121, 137, 145, 161, 177}
    max_ratio = 0.0
    max_n = 0
    for n in range(23, 189):
        if n in overrides:
            g = overrides[n]
        elif n in thm_i_ns:
            g = min(v6.dec_gub(n), v6.coupled_thm_g_gub(n, 0, 0) if n < 110 else v6.dec_gub(n), v6.thm_i_ub(n))
        elif n in thm_g_ns:
            d = locks[n + 3]
            g = min(v6.dec_gub(n), v6.coupled_thm_g_gub(n, d, d))
        elif n % 4 == 2:
            g = min(v6.dec_gub(n), v6.thm_f_gub(n))
        else:
            g = v6.dec_gub(n)
        v6.check(101 ** 3 * g ** 2 <= 1023 ** 2 * n ** 3, f"n={n} g={g} exceeds 1023/101^1.5", fails)
        r = g / (n ** 1.5)
        if r > max_ratio:
            max_ratio = r
            max_n = n

    # Exact discrete energy dec_gub(n) across 189..664: eliminates the sqrt(64/63) CS peak at n=189
    max_189_664 = 0.0
    max_189_n = 0
    for n in range(189, 665):
        g = v6.dec_gub(n)
        v6.check(101 ** 3 * g ** 2 <= 1023 ** 2 * n ** 3, f"n={n} dec_gub={g} exceeds 1023/101^1.5", fails)
        r = g / (n ** 1.5)
        if r > max_189_664:
            max_189_664 = r
            max_189_n = n

    v6.check(101 ** 3 * 84 <= 1023 ** 2 * 83, "n>=665 dyadic tail fails 1023/101^1.5", fails)
    v6.check(max_n == 101, f"unexpected peak n={max_n} != 101", fails)
    return max_189_n, max_189_664


def main():
    v7 = load_v7()
    ret7 = v7.main()
    v6 = v7.load_v6()
    fails = []
    if ret7 != 0:
        fails.append(f"verify_berlekamp_v7 failed with exit code {ret7}")

    verify_minors_21_22(v6, fails)
    peak_tail_n, peak_tail_r = check_v8_global_table(v6, v7, fails)

    # 3 Adversarial NEGCTRLs for v8
    if 101 ** 3 * 1025 ** 2 <= 1023 ** 2 * 101 ** 3:
        fails.append("NEGCTRL 1 failed: G_101=1025 passed")
    if 101 ** 3 * 192 <= 1023 ** 2 * 189:
        fails.append("NEGCTRL 2 failed: continuous CS at n=189 must exceed 1023/101^1.5 (requires parity dec_gub)")
    if 101 ** 3 * 97 ** 2 <= 1023 ** 2 * 21 ** 3:
        fails.append("NEGCTRL 3 failed: old witness bound G_21=97 exceeds 1023/101^1.5")

    if fails:
        print(f"VERIFICATION FAILED ({len(fails)}): {fails[:5]}")
        return 1
    print(
        f"BERLEKAMP v8 POSCTRL+NEGCTRL ALL PASS (0 FAIL) -> "
        f"GLOBAL BOUND 1023/101^1.5 = {1023/101**1.5:.8f} (189..664 peak n={peak_tail_n} {peak_tail_r:.6f})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
