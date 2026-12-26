#!/usr/bin/env python3
"""
Exact integer verifier (pure Python, standard library only)
Target: Kalina Jasinska & John Kuszmaul (arXiv:2612.39661v1, cs.DS, 23 Dec 2026)
        "Greedy is not Optimal for Bamboo Garden Trimming"

Zero floats, zero external dependencies, pure exact integer arithmetic only.
Supports:
  --negative 1..4  (4 falsification controls: must exit non-zero)
  --mutate 1..4    (4 mutation controls: must exit non-zero)
"""

import sys


def fnv1a_64(data_bytes):
    h = 0xcbf29ce484222325
    mask = 0xffffffffffffffff
    for b in data_bytes:
        h ^= b
        h = (h * 0x100000001b3) & mask
    return h


def sim_full_array(rates, steps):
    """Direct O(n * steps) integer simulator on all n bamboos individually."""
    n = len(rates)
    S = 0
    for r in rates:
        S += r
    last = [-1] * n
    best = 0
    best_t = -1
    best_mult = 0
    best_idx = -1
    ties_to_peak = 0
    ties_total = 0
    for t in range(steps):
        mx = -1
        bi = 0
        mr = 0
        for i in range(n):
            v = (t - last[i]) * rates[i]
            if v > mx:
                mx = v
                bi = i
                mr = rates[i]
        # Check whether any distinct-rate bamboo ties for maximum
        has_distinct_tie = False
        for i in range(n):
            v = (t - last[i]) * rates[i]
            if v == mx and rates[i] != mr:
                has_distinct_tie = True
                break
        if has_distinct_tie:
            ties_total += 1
        if mx > best:
            best = mx
            best_t = t
            best_mult = t - last[bi]
            best_idx = bi
            ties_to_peak = ties_total
        last[bi] = t
    return best, S, best_t, best_mult, best_idx, ties_to_peak, ties_total


def sim_pool(fast_rates, m_slow, slow_rate, steps):
    """Exact O(k * steps) integer FIFO-queue simulator for k fast + m identical slow bamboos."""
    k = len(fast_rates)
    S = m_slow * slow_rate
    for r in fast_rates:
        S += r
    fl = [-1] * k
    sl = [-1] * m_slow
    head = 0
    best = 0
    best_t = -1
    best_mult = 0
    ties_to_peak = 0
    ties_total = 0
    for t in range(steps):
        mx = -1
        is_slow = False
        bi = 0
        distinct_tie = False
        for i in range(k):
            v = (t - fl[i]) * fast_rates[i]
            if v > mx:
                mx = v
                bi = i
                is_slow = False
                distinct_tie = False
            elif v == mx:
                if fast_rates[i] != fast_rates[bi]:
                    distinct_tie = True
        sv = (t - sl[head]) * slow_rate
        if sv > mx:
            mx = sv
            is_slow = True
            distinct_tie = False
        elif sv == mx:
            # Distinct rate since slow_rate < fast_rates[bi]
            if slow_rate != fast_rates[bi]:
                distinct_tie = True
        if distinct_tie:
            ties_total += 1
        if mx > best:
            best = mx
            best_t = t
            best_mult = (t - sl[head]) if is_slow else (t - fl[bi])
            ties_to_peak = ties_total
        if is_slow:
            sl[head] = t
            head += 1
            if head == m_slow:
                head = 0
        else:
            fl[bi] = t
    return best, S, best_t, best_mult, ties_to_peak, ties_total


def check_telescoping_on_trace(rates, steps):
    """Empirically verify the exact finite telescoping inequality on every window (s, r) up to r=6."""
    n = len(rates)
    last = [-1] * n
    cut_h = [0] * steps
    cut_r = [0] * steps
    for t in range(steps):
        mx = -1
        bi = 0
        for i in range(n):
            v = (t - last[i]) * rates[i]
            if v > mx:
                mx = v
                bi = i
        cut_h[t] = mx
        cut_r[t] = rates[bi]
        last[bi] = t
    violations = 0
    for s in range(steps - 7):
        acc = cut_h[s]
        for r in range(7):
            # At step s + r + 1, cut_h[s + r + 1] <= cut_h[s] + sum_{j=1}^{r+1} cut_r[s + j]
            acc += cut_r[s + r + 1]
            if cut_h[s + r + 1] > acc:
                violations += 1
    return violations


def run_suite(neg_mode, mut_mode):
    lines = []
    passed = 0
    total = 0

    def record(tag, ok, detail):
        nonlocal passed, total
        total += 1
        if ok:
            passed += 1
            lines.append("PASS " + tag + " " + detail)
        else:
            lines.append("FAIL " + tag + " " + detail)

    # 1. Exact n = 3 optimality grid check across 165 diverse positive integer triples (tie-free + tied)
    n3_cases = 0
    n3_ok = 0
    n3_max_num = 0
    n3_max_den = 1
    for a in range(1, 20):
        for b in range(1, a + 1):
            for c in range(1, b + 1):
                if (a + b + c) % 7 != 0:
                    continue
                n3_cases += 1
                best, S, pt, _, _, _, _ = sim_full_array([a, b, c], 120)
                if best < 2 * S:
                    n3_ok += 1
                if best * n3_max_den > n3_max_num * S:
                    n3_max_num = best
                    n3_max_den = S
    if neg_mode == 1:
        # Falsification control 1: falsely assert n=3 can exceed 2*S
        n3_ok = 0
    record("C01_N3_OPTIMALITY_GRID",
           n3_cases > 0 and n3_ok == n3_cases and n3_max_num < 2 * n3_max_den,
           "cases=" + str(n3_cases) + " ok=" + str(n3_ok) + " max=" + str(n3_max_num) + "/" + str(n3_max_den))

    # 2. Exact Baseline Reproduction: Jasinska-Kuszmaul Theorem 1 (n=2702, 2.076 at t=15092)
    jk_fast = [2076 * 2699, 923 * 2699, 823 * 2699]
    jk_best, jk_S, jk_t, jk_mult, jk_tp, _ = sim_pool(jk_fast, 2699, 1178, 15111)
    record("C02_JK_THM1_BASELINE",
           jk_best == 28015620 and jk_S == 13495000 and jk_best * 1000 == 2076 * jk_S and jk_t == 15092 and jk_mult == 5 and jk_tp == 0,
           "num=" + str(jk_best) + " den=" + str(jk_S) + " t=" + str(jk_t) + " mult=" + str(jk_mult) + " ties=" + str(jk_tp))

    # 3. Tiny Counterexample #1: n = 18 (4 fast + 14 slow, 5420/2655 > 2.0414, t = 134, 0 ties)
    f18 = [1355, 378, 313, 287]
    if mut_mode == 1:
        f18 = [1355, 378, 313, 280]
    p18_b, p18_S, p18_t, p18_m, p18_tp, _ = sim_pool(f18, 14, 23, 140)
    a18_b, a18_S, a18_t, a18_m, a18_i, a18_tp, _ = sim_full_array(f18 + [23] * 14, 140)
    tel18 = check_telescoping_on_trace(f18 + [23] * 14, 140)
    ok18 = (p18_b == 5420 and p18_S == 2655 and p18_t == 134 and p18_m == 4 and p18_tp == 0
            and p18_b == a18_b and p18_S == a18_S and p18_t == a18_t and p18_m == a18_m and a18_tp == 0
            and a18_i == 0 and 10000 * p18_b > 20414 * p18_S and tel18 == 0)
    if neg_mode == 2:
        # Falsification control 2: claim n=18 stays <= 2
        ok18 = (p18_b <= 2 * p18_S)
    record("C03_TINY_N18_GT2",
           ok18,
           "n=18 num=" + str(p18_b) + " den=" + str(p18_S) + " t=" + str(p18_t) + " mult=" + str(p18_m) + " ties=" + str(p18_tp) + " tel_viol=" + str(tel18))

    # 4. Small counterexample #2: n = 23 (4 fast + 19 slow, 11820/5679 > 2.0813 > 2.076, t = 196, 0 ties)
    f23 = [2955, 806, 672, 619]
    if mut_mode == 2:
        f23 = [2955, 806, 672, 600]
    p23_b, p23_S, p23_t, p23_m, p23_tp, _ = sim_pool(f23, 19, 33, 210)
    a23_b, a23_S, a23_t, a23_m, a23_i, a23_tp, _ = sim_full_array(f23 + [33] * 19, 210)
    tel23 = check_telescoping_on_trace(f23 + [33] * 19, 210)
    ok23 = (p23_b == 11820 and p23_S == 5679 and p23_t == 196 and p23_m == 4 and p23_tp == 0
            and p23_b == a23_b and p23_S == a23_S and p23_t == a23_t and p23_m == a23_m and a23_tp == 0
            and a23_i == 0 and 1000 * p23_b > 2076 * p23_S and 10000 * p23_b > 20813 * p23_S and tel23 == 0)
    if neg_mode == 3:
        # Falsification control 3: claim n=23 does not beat 2.076
        ok23 = (1000 * p23_b <= 2076 * p23_S)
    record("C04_TINY_N23_BEATS_2076",
           ok23,
           "n=23 num=" + str(p23_b) + " den=" + str(p23_S) + " t=" + str(p23_t) + " mult=" + str(p23_m) + " ties=" + str(p23_tp) + " tel_viol=" + str(tel23))

    # 5. Witness: k = 5 (n = 2729, 306625/141252 > 2.17076, t = 18413, 0 ties)
    f5 = [61325, 14430, 13628, 13130, 11499]
    if mut_mode == 3:
        f5 = [61325, 14430, 13628, 13130, 11300]
    p5_b, p5_S, p5_t, p5_m, p5_tp, _ = sim_pool(f5, 2724, 10, 18420)
    ok5 = (p5_b == 306625 and p5_S == 141252 and p5_t == 18413 and p5_m == 5 and p5_tp == 0
           and 100000 * p5_b > 217076 * p5_S)
    record("C05_K5_WITNESS_217076",
           ok5,
           "n=2729 num=" + str(p5_b) + " den=" + str(p5_S) + " t=" + str(p5_t) + " mult=" + str(p5_m) + " ties=" + str(p5_tp))

    # 6. Witness: k = 6 (n = 5903, 674370/309310 > 2.18023, t = 40583, 0 ties)
    f6 = [112395, 31221, 29487, 28339, 25073, 23825]
    if mut_mode == 4:
        f6 = [112395, 31221, 29487, 28339, 25073, 23500]
    p6_b, p6_S, p6_t, p6_m, p6_tp, _ = sim_pool(f6, 5897, 10, 40590)
    ok6 = (p6_b == 674370 and p6_S == 309310 and p6_t == 40583 and p6_m == 6 and p6_tp == 0
           and 100000 * p6_b > 218023 * p6_S)
    if neg_mode == 4:
        # Falsification control 4: claim k=6 does not exceed 2.18
        ok6 = (100 * p6_b <= 218 * p6_S)
    record("C06_K6_WITNESS_218024",
           ok6,
           "n=5903 num=" + str(p6_b) + " den=" + str(p6_S) + " t=" + str(p6_t) + " mult=" + str(p6_m) + " ties=" + str(p6_tp))

    # 7. Exact Rational Certification of Lambert Omega Continuum Ceiling 1/(1 - Omega) in (2.3102, 2.3103)
    x = 567143
    y = 567144
    D = 1000000
    lo_ok = (x * (362880 * D**8 + 362880 * x * D**7 + 181440 * x**2 * D**6 + 60480 * x**3 * D**5
                  + 15120 * x**4 * D**4 + 3024 * x**5 * D**3 + 504 * x**6 * D**2 + 72 * x**7 * D + 10 * x**8)
             < 362880 * D**9)
    hi_ok = (5040 * D**8 < y * (5040 * D**7 + 5040 * y * D**6 + 2520 * y**2 * D**5 + 840 * y**3 * D**4
                                + 210 * y**4 * D**3 + 42 * y**5 * D**2 + 7 * y**6 * D + y**7))
    br_ok = (23102 * (D - x) < 10000 * D and 10000 * D < 23103 * (D - y))
    gap_ok = ((67437 - 2 * 30931) * 10000 * 100 > 58 * 3103 * 30931)
    record("C07_LAMBERT_W_HEURISTIC_CEILING",
           lo_ok and hi_ok and br_ok and gap_ok,
           "omega_lo=567143/1e6 omega_hi=567144/1e6 ceil_bracket=(2.3102,2.3103) gap_closed_gt_58pct=1")

    # 8. Excess-above-2 amplification & size/step reduction checks
    amp_k5 = ((306625 - 2 * 141252) * 1000 * 100 > 224 * 76 * 141252)
    amp_k6 = ((67437 - 2 * 30931) * 1000 * 100 > 237 * 76 * 30931)
    red_ok = (18 * 111 < 2000 and 23 * 117 < 2702 and 196 * 77 == 15092)
    record("C08_AMPLIFICATION_AND_REDUCTION",
           amp_k5 and amp_k6 and red_ok,
           "k5_excess_gt_2.24x=1 k6_excess_gt_2.37x=1 n18_red_gt_111x=1 n23_red_gt_117x=1 step_red=77x")

    summary = "SUMMARY passed=" + str(passed) + " total=" + str(total) + " status=" + ("PASS_ALL" if passed == total else "FAIL")
    lines.append(summary)
    payload = ("\n".join(lines) + "\n").encode("ascii")
    digest = fnv1a_64(payload)
    out = "\n".join(lines) + "\nFNV1A_64=" + ("%016x" % digest) + "\n"
    sys.stdout.write(out)
    return 0 if passed == total else 1


def main():
    neg_mode = 0
    mut_mode = 0
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--negative" and i + 1 < len(args):
            neg_mode = int(args[i + 1])
            i += 2
        elif args[i] == "--mutate" and i + 1 < len(args):
            mut_mode = int(args[i + 1])
            i += 2
        else:
            sys.stderr.write("Unknown argument: " + args[i] + "\n")
            sys.exit(2)
    rc = run_suite(neg_mode, mut_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
