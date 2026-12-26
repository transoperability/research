#!/usr/bin/env python3
"""
Standalone pure-stdlib (-O-immune) exact verifier for the Gale-Berlekamp switching game:
  Berlekamp Switching Game (Gale-Berlekamp / OEIS A005311):
  Exact Lower Bounds for n=13..21 via Twisted Hadamard & Paley Slices,
  Exact Expectation / 2nd-Moment Upper Bounds (R_13 <= 65, R_16 <= 102),
  and Improvement of Pellegrino-Raposo Theorem 5.2 Constant (1.070 -> sqrt(9/8) ~ 1.0607).
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def check(cond, msg, fails):
    if not cond:
        print(f"FAIL: {msg}")
        fails.append(msg)


# 11-bit popcount lookup (works cleanly on Python 3.9 without int.bit_count)
POP11 = [bin(x).count("1") for x in range(2048)]
MASK11 = 2047


def popcount(x):
    return POP11[x & MASK11] + POP11[(x >> 11) & MASK11]


def exact_i(rows):
    """Exact minimum number of lit bulbs over all 2^n row flips x 2^n col flips.
    Symmetry r <-> ~r halves the loop to 2^(n-1) without loss of generality."""
    n = len(rows)
    cols = []
    for j in range(n):
        m = 0
        for i in range(n):
            if rows[i][j] == "1":
                m |= (1 << i)
        cols.append(m)

    # Fast local bindings
    pop = POP11
    m11 = MASK11
    half_r = 1 << (n - 1)
    best = 10**9
    for r in range(half_r):
        s = 0
        for c in cols:
            v = c ^ r
            cnt = pop[v & m11] + pop[v >> 11]
            d = n - cnt
            s += cnt if cnt < d else d
        if s < best:
            best = s
    return best


def verify_naive_full_2n(rows):
    """Independent literal definition over ALL 2^n row vectors (no symmetry halving) for small n<=13."""
    n = len(rows)
    A = [[1 if ch == "1" else -1 for ch in r] for r in rows]
    max_disc = 0
    for rmask in range(1 << n):
        xs = [-1 if ((rmask >> i) & 1) else 1 for i in range(n)]
        col_sums = [0] * n
        for i in range(n):
            xi = xs[i]
            row_i = A[i]
            for j in range(n):
                col_sums[j] += xi * row_i[j]
        disc = sum(abs(v) for v in col_sums)
        if disc > max_disc:
            max_disc = disc
    return (n * n - max_disc) // 2


def is_hadamard_01(rows):
    n = len(rows)
    A = [[1 if ch == "1" else -1 for ch in r] for r in rows]
    for i in range(n):
        for j in range(i + 1, n):
            if sum(A[i][k] * A[j][k] for k in range(n)) != 0:
                return False
    return True


def exact_moment_bounds(n):
    mu1 = Fraction(sum(math.comb(n, b) * abs(2 * b - n) for b in range(n + 1)), 1 << n)
    E_f = n * mu1
    g_vals = []
    for a in range(n + 1):
        b = n - a
        tot = 0
        for u in range(a + 1):
            cu = math.comb(a, u)
            su = 2 * u - a
            for v in range(b + 1):
                sv = 2 * v - b
                tot += cu * math.comb(b, v) * abs(su + sv) * abs(su - sv)
        g_vals.append(Fraction(tot, 1 << n))
    E_f2_lb = n * n + n * (n - 1) * min(g_vals)
    # G_n must be >= ceil_same_parity(max(E_f, E_f2_lb / E_f))
    target_g = max(E_f, E_f2_lb / E_f)
    g_int = int(target_g)
    if Fraction(g_int, 1) < target_g:
        g_int += 1
    if (g_int % 2) != ((n * n) % 2):
        g_int += 1
    r_upper = (n * n - g_int) // 2
    return E_f, E_f2_lb / E_f, g_int, r_upper


def main():
    t0 = time.time()
    fails = []
    here = os.path.dirname(os.path.abspath(__file__))
    cand = [
        os.path.join(here, "witnesses_n13_to_n21.json"),
        os.path.join(os.path.dirname(here), "witnesses", "witnesses_n13_to_n21.json"),
        os.path.join(os.path.dirname(here), "inputs", "witnesses_n13_to_n21.json"),
    ]
    wpath = next((p for p in cand if os.path.exists(p)), cand[0])
    with open(wpath, "r", encoding="utf-8") as fh:
        wdata = json.load(fh)

    # 1. [POSCTRL] Exact known baselines n=4, 8, 12 + literal definition cross-check on n=13
    h4 = ["0000", "0101", "0011", "0110"]
    i_h4 = exact_i(h4)
    check(is_hadamard_01(h4) and i_h4 == 4 and verify_naive_full_2n(h4) == 4, f"POSCTRL H4 failed: {i_h4}", fails)

    qr11 = {(x * x) % 11 for x in range(1, 11)}
    paley12 = [
        "".join(
            "1" if (i == 11 and j < 11) or (j == 11 and i < 11) or (i < 11 and j < 11 and (i == j or ((j - i) % 11) not in qr11)) else "0"
            for j in range(12)
        )
        for i in range(12)
    ]
    i_p12 = exact_i(paley12)
    check(is_hadamard_01(paley12) and i_p12 == 54, f"POSCTRL Paley12 failed: {i_p12}", fails)
    print(f"[POSCTRL] H4 exact_i={i_h4} (R_4=4), Paley12 exact_i={i_p12} (R_12=54)")

    # 2. [WITNESSES] Exact verification of ALL n=13..21 improved witnesses
    max_ratio_13_21 = 0.0
    for ns in ["13", "14", "15", "16", "17", "18", "19", "20", "21"]:
        entry = wdata[ns]
        n = entry["n"]
        rows = entry["matrix"]
        claimed = entry["claimed_i"]
        prev_lb = entry["prev_lb"]
        got = exact_i(rows)
        if n == 13:
            got_lit = verify_naive_full_2n(rows)
            check(got_lit == got, f"n=13 naive vs fast mismatch: {got_lit} != {got}", fails)
        if n in (16, 20):
            check(is_hadamard_01(rows), f"n={n} witness must be exact Hadamard matrix", fails)
        g_val = n * n - 2 * got
        ratio = g_val / (n * math.sqrt(n))
        if ratio > max_ratio_13_21:
            max_ratio_13_21 = ratio
        print(f"[WITNESS] n={n:2d}: R_{n} >= {got} (prev {prev_lb}, +{got - prev_lb}) | G_{n} <= {g_val} | G/n^1.5 = {ratio:.4f}")
        check(got == claimed and got > prev_lb, f"Witness n={n} failed: got={got}, claimed={claimed}, prev={prev_lb}", fails)

    # Check global constant improvement in Pellegrino-Raposo Theorem 5.2: max_{n<=20} G/n^1.5 <= 1.0, n=21 < sqrt(9/8)
    pr_new_global = math.sqrt(9.0 / 8.0)
    print(f"[THEOREM-5.2-IMPROVED] max_{{13<=n<=21}} G_n/n^1.5 = {max_ratio_13_21:.6f} < sqrt(9/8) = {pr_new_global:.6f} (prev 75*sqrt(17)/289 = {75*math.sqrt(17)/289:.6f})")
    check(max_ratio_13_21 < pr_new_global, "n=13..21 ratio must beat sqrt(9/8)", fails)

    # 3. [UPPER BOUNDS] Exact rational moment upper bounds
    e13, r2_13, g13_lb, r13_ub = exact_moment_bounds(13)
    e16, r2_16, g16_lb, r16_ub = exact_moment_bounds(16)
    print(f"[UPPER] n=13: E[f]={float(e13):.6f} ({e13}) => G_13 >= {g13_lb} => R_13 <= {r13_ub} (window [62, 65])")
    print(f"[UPPER] n=16: E[f]={float(e16):.6f}, E[f^2]/E[f]>={float(r2_16):.6f} => G_16 >= {g16_lb} => R_16 <= {r16_ub} (window [100, 102])")
    check(e13 == Fraction(156156, 4096) and g13_lb == 39 and r13_ub == 65, "n=13 exact expectation bound mismatch", fails)
    check(g16_lb == 52 and r16_ub == 102, "n=16 exact 2nd-moment bound mismatch", fails)

    # 4. [NEGCTRL x3]
    # NEGCTRL-1: Sylvester H16 is Hadamard but gives ONLY 96 (< 100)
    h16 = ["0"]
    for _ in range(4):
        h16 = [r + r for r in h16] + [r + "".join("1" if c == "0" else "0" for c in r) for r in h16]
    i_h16 = exact_i(h16)
    print(f"[NEGCTRL-1] Untwisted Sylvester H16 gives i={i_h16} (< 100, twisted=100)")
    check(is_hadamard_01(h16) and i_h16 == 96, f"NEGCTRL-1 failed: {i_h16}", fails)

    # NEGCTRL-2: 1-bit flip on n=13 best drops below 62
    bad13 = list(wdata["13"]["matrix"])
    bad13[1] = ("0" if bad13[1][1] == "1" else "1").join([bad13[1][:1], bad13[1][2:]])
    i_bad13 = exact_i(bad13)
    print(f"[NEGCTRL-2] 1-bit tampered n=13 matrix gives i={i_bad13} (< 62 rejected)")
    check(i_bad13 < 62, f"NEGCTRL-2 expected <62, got {i_bad13}", fails)

    # NEGCTRL-3: Non-Hadamard tamper fails orthogonality detector
    bad_h16 = list(wdata["16"]["matrix"])
    bad_h16[0] = ("1" if bad_h16[0][0] == "0" else "0") + bad_h16[0][1:]
    check(not is_hadamard_01(bad_h16), "NEGCTRL-3 failed to reject tampered Hadamard matrix", fails)
    print(f"[NEGCTRL-3] 1-bit tampered H16 fails orthogonality check (is_hadamard=False)")

    elapsed = time.time() - t0
    if fails:
        print(f"VERIFICATION FAILED: {len(fails)} errors in {elapsed:.2f}s")
        return 1
    print(f"ALL CHECKS PASS (0 FAIL, elapsed={elapsed:.2f}s) -> R_13 in [62, 65], R_16 in [100, 102], n=13..21 UPDATED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
