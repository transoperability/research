#!/usr/bin/env python3
"""Independent exact checker for greedy (Reduce-Max) Bamboo Garden Trimming.

Model (Jasinska and Kuszmaul, arXiv:2612.39661v1, Section 2, PDF p. 3):
steps t = 0, 1, 2, ...; at each step every bamboo grows by its rate, the
maximum height is recorded (pre-cut), and one tallest bamboo is cut to 0.
Rates are positive integers; normalized height is height / S, S = sum of rates.

Two tie rules are run everywhere: F (larger rate wins a tie) and
L (smaller rate wins a tie).  A step has a "distinct-rate tie" if two
bamboos of different rates share the maximum.  Ties among equal rates only
permute identical bamboos and do not change the height multiset.

Standard library only; integer and Fraction arithmetic only; no file access,
no network.  Usage: python3 -I check_staircase_independent.py
"""

import sys
from fractions import Fraction

RESULTS = []


def report(name, ok, detail):
    RESULTS.append(ok)
    sys.stdout.write(("PASS " if ok else "FAIL ") + name + " " + detail + "\n")


def better(rule, r_new, r_cur):
    return r_new > r_cur if rule == "F" else r_new < r_cur


# ---------------------------------------------------------------------------
# 1. Explicit-height simulator: every bamboo stored individually.
# ---------------------------------------------------------------------------
def explicit_run(rates, steps, rule):
    n = len(rates)
    h = [0] * n
    best, best_t, ties, ties_at_best, over = 0, -1, 0, 0, 0
    S = sum(rates)
    for t in range(steps):
        for i in range(n):
            h[i] += rates[i]
        w = 0
        for i in range(1, n):
            if h[i] > h[w] or (h[i] == h[w] and better(rule, rates[i], rates[w])):
                w = i
        mx = h[w]
        if any(h[i] == mx and rates[i] != rates[w] for i in range(n)):
            ties += 1
        if mx > 2 * S:
            over += 1
        if mx > best:
            best, best_t, ties_at_best = mx, t, ties
        h[w] = 0
    return best, best_t, ties_at_best, over


# ---------------------------------------------------------------------------
# 2. Pool simulator for k fast bamboos plus m slow bamboos of one rate,
#    with exact eventual-period detection (gives the exact backlog).
#    Slow bamboos are kept in a ring of last-cut times; the oldest is the
#    tallest slow bamboo.  Post-cut state = (fast ages, multiset of slow ages).
# ---------------------------------------------------------------------------
P61 = (1 << 61) - 1
BASE = 1000003


def pool_state(fast, m, rs, T, rule):
    """Exact post-cut state after steps 0..T-1: (fast ages, sorted slow ages)."""
    k = len(fast)
    fl = [-1] * k
    sl = [-1] * m
    head = 0
    for t in range(T):
        w = 0
        for i in range(1, k):
            a, b = (t - fl[i]) * fast[i], (t - fl[w]) * fast[w]
            if a > b or (a == b and better(rule, fast[i], fast[w])):
                w = i
        fv = (t - fl[w]) * fast[w]
        sv = (t - sl[head]) * rs if m else -1
        if m and (sv > fv or (sv == fv and better(rule, rs, fast[w]))):
            sl[head] = t
            head = (head + 1) % m
        else:
            fl[w] = t
    last = T - 1
    return tuple(last - x for x in fl), tuple(sorted(last - x for x in sl))


def pool_run(fast, m, rs, horizon, rule):
    k = len(fast)
    S = sum(fast) + m * rs
    fl = [-1] * k
    sl = [-1] * m
    head = 0
    pw = [1]
    hsh = m % P61  # sum of BASE**age over slow bamboos (all ages 0 before step 0)
    seen = {}
    best, best_t, ties, ties_at_best, first_over = 0, -1, 0, 0, -1
    cyc = None
    for t in range(horizon):
        w = 0
        for i in range(1, k):
            a, b = (t - fl[i]) * fast[i], (t - fl[w]) * fast[w]
            if a > b or (a == b and better(rule, fast[i], fast[w])):
                w = i
        fv = (t - fl[w]) * fast[w]
        sv = (t - sl[head]) * rs if m else -1
        slow = m and (sv > fv or (sv == fv and better(rule, rs, fast[w])))
        mx = sv if slow else fv
        dt = False
        for i in range(k):
            if (t - fl[i]) * fast[i] == mx and fast[i] != (rs if slow else fast[w]):
                dt = True
        if m and sv == mx and rs != (rs if slow else fast[w]):
            dt = True
        if dt:
            ties += 1
        if mx > 2 * S and first_over < 0:
            first_over = t
        if mx > best:
            best, best_t, ties_at_best = mx, t, ties
        hsh = hsh * BASE % P61
        if slow:
            age = t - sl[head]
            while len(pw) <= age:
                pw.append(pw[-1] * BASE % P61)
            hsh = (hsh - pw[age] + 1) % P61
            sl[head] = t
            head = (head + 1) % m
        else:
            fl[w] = t
        key = (hsh, tuple(t - x for x in fl))
        if key in seen:
            t1 = seen[key]
            if pool_state(fast, m, rs, t1 + 1, rule) == pool_state(fast, m, rs, t + 1, rule):
                cyc = (t1, t)
                break
        else:
            seen[key] = t
    cyc_max = None
    if cyc is not None:
        # maximum over one full period (steps t1+1 .. t2)
        fl = [-1] * k
        sl = [-1] * m
        head = 0
        cyc_max = 0
        for t in range(cyc[1] + 1):
            w = 0
            for i in range(1, k):
                a, b = (t - fl[i]) * fast[i], (t - fl[w]) * fast[w]
                if a > b or (a == b and better(rule, fast[i], fast[w])):
                    w = i
            fv = (t - fl[w]) * fast[w]
            sv = (t - sl[head]) * rs if m else -1
            if m and (sv > fv or (sv == fv and better(rule, rs, fast[w]))):
                mx = sv
                sl[head] = t
                head = (head + 1) % m
            else:
                mx = fv
                fl[w] = t
            if t > cyc[0] and mx > cyc_max:
                cyc_max = mx
    return dict(S=S, best=best, best_t=best_t, ties=ties_at_best,
                first_over=first_over, cyc=cyc, cyc_max=cyc_max)


def exact_small_backlog(rates, rule):
    """Exact backlog for a small instance by storing every post-cut state."""
    n = len(rates)
    h = [0] * n
    seen = {tuple(h): -1}
    trace = []
    t = 0
    while True:
        for i in range(n):
            h[i] += rates[i]
        w = 0
        for i in range(1, n):
            if h[i] > h[w] or (h[i] == h[w] and better(rule, rates[i], rates[w])):
                w = i
        trace.append(h[w])
        h[w] = 0
        key = tuple(h)
        if key in seen:
            return max(trace)
        seen[key] = t
        t += 1


def partitions(n, total_max):
    def rec(i, cap, rem):
        if i == n:
            yield ()
            return
        for v in range(1, min(cap, rem - (n - i - 1)) + 1):
            for rest in rec(i + 1, v, rem - v):
                yield (v,) + rest
    yield from rec(0, total_max, total_max)


def main():
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        return 2

    # A. Small instances: explicit simulator, both rules.
    small = [
        ("n18", [1355, 378, 313, 287] + [23] * 14, 5420, 134, 140),
        ("n23", [2955, 806, 672, 619] + [33] * 19, 11820, 196, 200),
        ("lm99_n10", [3200, 790, 860, 1067] + [69] * 6, 12800, 97, 100),
        ("gh_n32", [678, 407] + [9] * 30, 2712, 182, 190),
    ]
    for name, rates, num, tt, steps in small:
        S = sum(rates)
        for rule in "FL":
            b, bt, ti, ov = explicit_run(rates, steps, rule)
            report("EXPLICIT_" + name + "_" + rule, b == num and bt == tt and ti == 0 and b > 2 * S,
                   "S=%d peak=%d t=%d ties_to_peak=%d ratio=%s" % (S, b, bt, ti, Fraction(b, S)))

    # B. Pool simulator with exact eventual period, both rules.
    pools = [
        ("n18", [1355, 378, 313, 287], 14, 23, 5420, 134, 10 ** 5),
        ("n23", [2955, 806, 672, 619], 19, 33, 11820, 196, 10 ** 5),
        ("k5_n2729", [61325, 14430, 13628, 13130, 11499], 2724, 10, 306625, 18413, 4 * 10 ** 5),
        ("k6_n5903", [112395, 31221, 29487, 28339, 25073, 23825], 5897, 10, 674370, 40583, 4 * 10 ** 5),
        ("jk_thm1_n2702", [5603124, 2491177, 2221277], 2699, 1178, 28015620, 15092, 2 * 10 ** 5),
        ("lm99_n7454", [1656999, 349709, 366997, 389908, 310408], 7449, 100, 8284995, 49724, 6 * 10 ** 5),
    ]
    for name, fast, m, rs, num, tt, hz in pools:
        for rule in "FL":
            d = pool_run(fast, m, rs, hz, rule)
            ok = (d["best"] == num and d["best_t"] == tt and d["ties"] == 0 and d["first_over"] == tt
                  and d["cyc"] is not None and d["cyc_max"] < num)
            report("POOL_" + name + "_" + rule, ok,
                   "S=%d backlog=%d/%d (first reached t=%d) ties_to_peak=%d period=%s->%s cycle_max=%s"
                   % (d["S"], d["best"], d["S"], d["best_t"], d["ties"],
                      d["cyc"][0] if d["cyc"] else None, d["cyc"][1] if d["cyc"] else None, d["cyc_max"]))

    # C. Exhaustive exact backlog, small n, both rules (no counterexample expected).
    for n, smax in ((2, 40), (3, 30), (4, 24)):
        worst = Fraction(0)
        cnt = 0
        for rates in partitions(n, smax):
            S = sum(rates)
            for rule in "FL":
                cnt += 1
                q = Fraction(exact_small_backlog(list(rates), rule), S)
                if q > worst:
                    worst = q
        report("EXHAUSTIVE_n%d_S_le_%d" % (n, smax), worst < 2, "runs=%d worst=%s" % (cnt, worst))

    # D. Arithmetic: reduced fractions and the Omega bracket (rigorous tail bound).
    report("FRACTIONS", Fraction(5420, 2655) == Fraction(1084, 531) and Fraction(11820, 5679) == Fraction(3940, 1893)
           and Fraction(674370, 309310) == Fraction(67437, 30931) and Fraction(674370, 309310) > Fraction(216946, 100000)
           and Fraction(306625, 141252) > Fraction(8284995, 3818921), "k6 > k5 > 2.16946 bound")

    def xexp_bounds(x, terms=12):
        s = Fraction(0)
        term = Fraction(1)
        for j in range(terms):
            s += term
            term = term * x / (j + 1)
        # tail <= term / (1 - x/(terms+1)) for 0 < x < terms+1
        return x * s, x * (s + term / (1 - x / (terms + 1)))
    lo = Fraction(567143, 10 ** 6)
    hi = Fraction(567144, 10 ** 6)
    ok = xexp_bounds(lo)[1] < 1 < xexp_bounds(hi)[0]
    report("LAMBERT_W_BRACKET", ok and Fraction(23102, 10000) < 1 / (1 - lo) and 1 / (1 - hi) < Fraction(23103, 10000),
           "567143e-6 < W(1) < 567144e-6, 1/(1-W(1)) in (2.3102, 2.3103)")

    total = len(RESULTS)
    passed = sum(1 for r in RESULTS if r)
    sys.stdout.write("CHECKS %d PASSED %d FAILED %d\n" % (total, passed, total - passed))
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
