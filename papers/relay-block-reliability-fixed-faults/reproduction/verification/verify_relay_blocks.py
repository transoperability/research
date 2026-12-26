"""Exact read-only verifier for relay-block availability and failure-history coupling.

Standard library only (fractions, itertools, math, sys). Run with:
    python3 -I verification/verify_relay_blocks.py
    python3 -I -O verification/verify_relay_blocks.py
    python3 -I verification/verify_relay_blocks.py --negative-check
"""

from fractions import Fraction
from itertools import combinations, permutations
from math import comb
import sys


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    out[i + j] += a * b
    return out


def failure_poly(sizes, M):
    unused = M - sum(sizes)
    p = [comb(unused, k) for k in range(unused + 1)]
    for r in sizes:
        fac = [0] + [comb(r, k) for k in range(1, r + 1)]
        p = poly_mul(p, fac)
    return p


def check_v100_transfers():
    checked_layouts = 0
    checked_transfers = 0
    strict_checks = 0
    # Spot-check Example 1.1
    p_bal = failure_poly((2, 2, 2), 6)
    p_con = failure_poly((1, 1, 4), 6)
    if p_bal[3] != 8 or p_con[3] != 4 or p_bal[6] != 1 or p_con[6] != 1:
        raise SystemExit("Example 1.1 mismatch")
    # Exhaustive check of Theorem 2.1 over small (M, c, sizes)
    for M in range(3, 8):
        for c in range(2, min(4, M) + 1):
            for s in range(c, M + 1):
                def gen(rem, left, minv):
                    if left == 1:
                        if rem >= minv:
                            yield (rem,)
                        return
                    for v in range(minv, rem - left + 2):
                        for rest in gen(rem - v, left - 1, v):
                            yield (v,) + rest
                for r in gen(s, c, 1):
                    p = failure_poly(r, M)
                    checked_layouts += 1
                    for i in range(c):
                        for j in range(i + 1, c):
                            a, b = r[i], r[j]
                            if a >= 2 and a <= b:
                                r2 = list(r)
                                r2[i] = a - 1
                                r2[j] = b + 1
                                p2 = failure_poly(tuple(r2), M)
                                checked_transfers += 1
                                for f in range(M + 1):
                                    diff = p[f] - p2[f]
                                    if diff < 0:
                                        raise SystemExit(f"Negative diff at {r}, {M}, {f}")
                                    in_range = (c <= f <= M - a + 1)
                                    if (diff > 0) != in_range:
                                        raise SystemExit(f"Support mismatch at {r}, {M}, {f}")
                                    if in_range:
                                        strict_checks += 1
    return checked_layouts, checked_transfers, strict_checks


def tail_run(a, b, j):
    return Fraction(comb(a, j) + comb(b, j), comb(a + b, j))


def law_run(a, b):
    return [tail_run(a, b, j) - tail_run(a, b, j + 1) for j in range(1, a + b)]


def mean_run_formula(a, b):
    return Fraction(a, b + 1) + Fraction(b, a + 1)


def mean_gain_formula(a, b, M=None):
    scale = (a + b + 1) if M is None else (M + 1)
    return scale * (Fraction(1, a * (a + 1)) - Fraction(1, (b + 1) * (b + 2)))


def check_coupling_and_tv(negative_check=False):
    tv_pairs = 0
    perm_total = 0
    ex_23_tv = None
    ex_23_coup = None

    for N in range(4, 22):
        for a in range(2, N // 2 + 1):
            b = N - a
            p = law_run(a, b)
            q = law_run(a - 1, b + 1)
            tv = sum(abs(x - y) for x, y in zip(p, q)) / 2
            changed = Fraction((b - a + 1) * N, a * b * (b + 1))
            if tv > changed:
                raise SystemExit(f"TV > coupling frequency at ({a},{b})")
            if a == 2 and b == 3:
                ex_23_tv = tv
                ex_23_coup = changed
                if negative_check and tv != changed:
                    raise SystemExit("NEGATIVE_CHECK_REJECTED: coupling frequency 5/12 != TV minimum 3/10")
            # Quantile transport of residual masses
            left = [max(Fraction(0), x - y) for x, y in zip(p, q)]
            right = [max(Fraction(0), y - x) for x, y in zip(p, q)]
            for i in range(N - 1):
                for j in range(N - 1):
                    m = min(left[i], right[j])
                    if m and not (i < j):
                        raise SystemExit(f"Residual transport order violation at ({a},{b})")
                    left[i] -= m
                    right[j] -= m
            if any(left) or any(right):
                raise SystemExit(f"Unmatched residual mass at ({a},{b})")
            # Mean duration identity via law_run
            e_old = sum(Fraction(j + 1) * p[j] for j in range(N - 1))
            e_new = sum(Fraction(j + 1) * q[j] for j in range(N - 1))
            if e_old != mean_run_formula(a, b) or e_new - e_old != mean_gain_formula(a, b):
                raise SystemExit(f"Mean run mismatch at ({a},{b})")
            tv_pairs += 1

            # Exact permutation verification for N <= 8
            if N <= 8:
                hits = 0
                tot = 0
                for pi in permutations(range(N)):
                    # Block 1 old: {0} U {1..a-1}, Block 2 old: {a..2a-2} U {2a-1..N-1}
                    if pi.index(0) < min(pi.index(i) for i in range(2 * a - 1, N)):
                        z = tuple(
                            i + a - 1 if 0 < i < a else i - a + 1 if a <= i < 2 * a - 1 else i
                            for i in pi
                        )
                        swapped = True
                    else:
                        z = pi
                        swapped = False
                    # Verify involution
                    if z.index(0) < min(z.index(i) for i in range(2 * a - 1, N)):
                        z2 = tuple(
                            i + a - 1 if 0 < i < a else i - a + 1 if a <= i < 2 * a - 1 else i
                            for i in z
                        )
                    else:
                        z2 = z
                    if z2 != pi:
                        raise SystemExit(f"Not an involution at ({a},{b})")
                    # Compare surviving block count at every prefix t=0..N
                    old_b1 = old_b2 = new_b1 = new_b2 = 1
                    strict_any = False
                    for t in range(N):
                        x = pi[t]
                        y = z[t]
                        if x < a:
                            old_b1 = 0
                        else:
                            old_b2 = 0
                        if 0 < y < a:
                            new_b1 = 0
                        else:
                            new_b2 = 0
                        if new_b1 + new_b2 < old_b1 + old_b2:
                            raise SystemExit(f"Trajectory dominance failed at ({a},{b})")
                        if new_b1 + new_b2 > old_b1 + old_b2:
                            strict_any = True
                    if strict_any:
                        hits += 1
                    tot += 1
                if Fraction(hits, tot) != changed:
                    raise SystemExit(f"Frequency mismatch at ({a},{b})")
                perm_total += tot

    return tv_pairs, perm_total, ex_23_tv, ex_23_coup


def check_dp_56_pairs():
    pairs = 0
    for a in range(2, 9):
        for b in range(a, 13):
            dist = {((0, 0, 0, 0), None, False): 1}
            sizes = (a - 1, a - 1, b - a + 1, 1)
            for _ in range(a + b):
                nxt = {}
                for (counts, swap, seen), w in dist.items():
                    for j, h in enumerate(sizes):
                        mult = h - counts[j]
                        if not mult:
                            continue
                        z = list(counts)
                        z[j] += 1
                        A, C, D, V = z
                        sw = (j == 3) if (swap is None and j >= 2) else swap
                        old = int(A + V == 0) + int(C + D == 0)
                        new = (int(C == 0) + int(A + D + V == 0)) if sw else (int(A == 0) + int(C + D + V == 0))
                        if new < old:
                            raise SystemExit(f"DP dominance violation at ({a},{b},{z})")
                        key = (tuple(z), sw, seen or new > old)
                        nxt[key] = nxt.get(key, 0) + w * mult
                dist = nxt
            p = Fraction(sum(w for (_, _, s), w in dist.items() if s), sum(dist.values()))
            if p != Fraction((b - a + 1) * (a + b), a * b * (b + 1)):
                raise SystemExit(f"DP frequency mismatch at ({a},{b})")
            pairs += 1
    return pairs


def check_binary_expected_duration():
    cases = 0
    orders = 0
    for a in range(2, 9):
        for b in range(a, 17 - a):
            def mean_bin(u, v):
                tot = 0
                for c in combinations(range(u + v), u):
                    s = set(c)
                    first_color = 0 in s
                    tot += next(i for i in range(1, u + v) if (i in s) != first_color)
                return Fraction(tot, comb(u + v, u))
            diff = mean_bin(a - 1, b + 1) - mean_bin(a, b)
            if diff != mean_gain_formula(a, b):
                raise SystemExit(f"Expected duration mismatch at ({a},{b})")
            cases += 1
            orders += comb(a + b, a) + comb(a + b, a - 1)
    # Check M-relay scaling for (a,b)=(2,3), M=5..8
    m_ex = {M: mean_gain_formula(2, 3, M) for M in range(5, 9)}
    if m_ex[5] != Fraction(7, 10):
        raise SystemExit("M=5 scaling mismatch")
    return cases, orders, m_ex


def main():
    unknown = [arg for arg in sys.argv[1:] if arg != "--negative-check"]
    if unknown:
        print(f"ERROR: unrecognized argument(s): {' '.join(unknown)}", file=sys.stderr)
        raise SystemExit(2)
    negative_check = "--negative-check" in sys.argv[1:]
    layouts, transfers, strict = check_v100_transfers()
    tv_pairs, perm_total, ex_tv, ex_coup = check_coupling_and_tv(negative_check=negative_check)
    dp_pairs = check_dp_56_pairs()
    dur_cases, dur_orders, m_ex = check_binary_expected_duration()
    print(f"v100_layouts={layouts} transfers={transfers} strict_checks={strict}")
    print(f"tv_pairs={tv_pairs} permutations={perm_total} a2_b3_tv={ex_tv} a2_b3_coupling={ex_coup}")
    print(f"dp_pairs={dp_pairs} duration_cases={dur_cases} binary_orders={dur_orders} a2_b3_expected_gain={m_ex[5]}")
    print("RELAY_BLOCKS_PASS")


if __name__ == "__main__":
    main()
