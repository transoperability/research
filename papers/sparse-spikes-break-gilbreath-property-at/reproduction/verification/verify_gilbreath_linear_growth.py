#!/usr/bin/env python3
"""Exact integer and rational verifier for:
'Sparse spikes break the Gilbreath property at linear scale' (Version 1.0.1).

Modes:
  --mode selfcheck  Fast finite checks (L=1..10, schedules, small triangles, parity).
  --mode full       Full verification (L=1..12, exhaustive n<=6 lower bound,
                    monotone and non-monotone uniform schedules, concrete k=1..8,
                    and finite fair-parity right-edge map check for L=1..10).
  --negative        Adversarial mutation gate (must exit non-zero).

Uses only Python standard library exact integer and Fraction arithmetic.
"""
import argparse
import itertools
import math
import sys
from fractions import Fraction


def right_boundary(values):
    """Return right-edge tuple b_r = D^r(x_{m-r}, ..., x_m) for 0 <= r < m."""
    cur = list(values)
    out = [cur[-1]]
    while len(cur) > 1:
        cur = [abs(cur[i + 1] - cur[i]) for i in range(len(cur) - 1)]
        out.append(cur[-1])
    return tuple(out)


def bottom_entry(values):
    """Return D^{n-1}(values) for a nonempty integer sequence."""
    cur = list(values)
    while len(cur) > 1:
        cur = [abs(cur[i + 1] - cur[i]) for i in range(len(cur) - 1)]
    return cur[0]


def check_f2_bijection_and_symmetry(l_max, mutate_op=False):
    """Verify F_2 right-edge bijection, involution, Pascal mod 2, and half-weight."""
    total_words = 0
    for length in range(1, l_max + 1):
        images = set()
        le_half = 0
        for bits in itertools.product((0, 1), repeat=length):
            total_words += 1
            if mutate_op:
                cur = list(bits)
                edge = [cur[-1]]
                while len(cur) > 1:
                    cur = [cur[i] | cur[i + 1] for i in range(len(cur) - 1)]
                    edge.append(cur[-1])
                b = tuple(edge)
            else:
                b = right_boundary(bits)
            images.add(b)

            # Involution check in right-to-left coordinates (X_{n-1}, ..., X_{m+1}):
            # reversing b and taking right_boundary recovers bits reversed.
            if not mutate_op:
                inv = right_boundary(b[::-1])[::-1]
                if inv != bits:
                    return False, total_words, "involution failed at L=%d" % length

            # Pascal mod 2 check for L <= 10
            if not mutate_op and length <= 10:
                rev = bits[::-1]
                for r in range(length):
                    val = sum(math.comb(r, s) * rev[s] for s in range(r + 1)) % 2
                    if b[r] != val:
                        return False, total_words, "pascal mod 2 failed at L=%d" % length

            if sum(b) <= length // 2:
                le_half += 1

            # Spike domination on binary words up to L=10
            if not mutate_op and length <= 10:
                spike = sum(b) + 2
                if bottom_entry(bits + (spike,)) != 2:
                    return False, total_words, "spike residual failed at L=%d" % length

        if len(images) != (1 << length):
            return False, total_words, "bijection failed at L=%d" % length
        half_states = 1 << (length - 1)
        if length % 2 == 1:
            if le_half != half_states:
                return False, total_words, "odd symmetry failed at L=%d" % length
        else:
            if le_half <= half_states:
                return False, total_words, "even symmetry failed at L=%d" % length

    if not mutate_op and bottom_entry((0, 1, 0, 0)) != 1:
        return False, total_words, "deterministic control failed"
    return True, total_words, "ok"


def check_parity_barrier(l_max=10, biased_parity=False):
    """Verify exact fair-parity preservation under the right-edge map for L <= l_max.

    Each input has integer parity in {0, 1} with weight p_odd = 1/2 (or 1/4 when
    biased_parity=True for negative control). Because |x - y| == x + y (mod 2),
    the right-edge parity vector is an exact bijection of {0, 1}^L, so under
    independent fair-parity inputs the boundary parity sum has exact mean L/2
    and exact Bin(L, 1/2) distribution.
    """
    p_odd = Fraction(1, 4) if biased_parity else Fraction(1, 2)
    p_even = 1 - p_odd
    checked_words = 0
    for length in range(1, l_max + 1):
        weight_dist = [Fraction(0)] * (length + 1)
        for bits in itertools.product((0, 1), repeat=length):
            checked_words += 1
            k_ones = sum(bits)
            prob = (p_odd ** k_ones) * (p_even ** (length - k_ones))
            b_par = right_boundary(bits)
            weight_dist[sum(b_par)] += prob
        # Compare against exact Bin(length, 1/2)
        for w in range(length + 1):
            expected = Fraction(math.comb(length, w), 1 << length)
            if weight_dist[w] != expected:
                return False, checked_words, "parity distribution mismatch at L=%d" % length
    return True, checked_words, "ok"


def check_right_edge_lower_bound(n_max, slack=0):
    """Exhaustively check D^{n-1}(x_1..x_n) >= x_n - sum b_r + slack on {0..3}^n."""
    checked = 0
    for n in range(2, n_max + 1):
        for row in itertools.product(range(4), repeat=n):
            checked += 1
            s = sum(right_boundary(row[:-1]))
            if bottom_entry(row) < row[-1] - s + slack:
                return False, checked, "lower bound failed at n=%d" % n
    # Exact equality when x_n >= sum b_r for n <= 5
    eq_checked = 0
    for n in range(2, min(n_max, 5) + 1):
        for pref in itertools.product(range(4), repeat=n - 1):
            s = sum(right_boundary(pref))
            for xn in range(s, s + 3):
                eq_checked += 1
                if bottom_entry(pref + (xn,)) != xn - s:
                    return False, checked, "equality failed at n=%d" % n
    return True, checked + eq_checked, "ok"


def check_monotone_uniform(jump_factor=2, full=True):
    """Verify monotone uniform schedule M_k = jump_factor*n_k*M_{k-1} + 4."""
    def psi_sqrt(n):
        return 2 + math.isqrt(n)

    def psi_sqrt_inv(need):
        return (need - 2) ** 2

    def psi_log(n):
        return 2 + (n.bit_length() - 1)

    def psi_log_inv(need):
        return 1 << (need - 2)

    schedules = [
        ("sqrt", psi_sqrt, psi_sqrt_inv, 5 if full else 3),
        ("log2", psi_log, psi_log_inv, 2),
    ]
    steps_verified = 0
    for label, psi, psi_inv, kmax in schedules:
        n_prev, m_prev = 1, 2
        for _ in range(kmax):
            need = 2 * m_prev + 4
            nk = max(n_prev + 1, psi_inv(need))
            mk = jump_factor * nk * m_prev + 4
            if not (m_prev < mk and mk <= nk * psi(nk)):
                return False, steps_verified, "growth cap failed (%s)" % label
            thresh = (nk - 1) * m_prev + 2
            prob = Fraction(max(0, mk - thresh), mk)
            if not (prob > Fraction(1, 2)):
                return False, steps_verified, "prob <= 1/2 (%s)" % label
            steps_verified += 1
            n_prev, m_prev = nk, mk

    # Concrete worst-case full-triangle simulation at jumps
    for nk, m_prev in ((4, 2), (10, 20), (25, 404), (60, 20204)):
        mk = jump_factor * nk * m_prev + 4
        thresh = (nk - 1) * m_prev + 2
        past = [m_prev if (i & 1) == 0 else 0 for i in range(nk - 1)]
        if bottom_entry(past + [thresh]) < 2 or bottom_entry(past + [mk - 1]) < 2:
            return False, steps_verified, "worst-case triangle failed at nk=%d" % nk
        steps_verified += 1

    # Exhaustive small-triangle verification for monotone jumps
    small_cases = ((3, 2), (4, 2), (4, 3), (5, 2)) if full else ((3, 2), (4, 2))
    for nk, m_prev in small_cases:
        thresh = (nk - 1) * m_prev + 2
        for past in itertools.product(range(m_prev), repeat=nk - 1):
            for xn in (thresh, thresh + 1, thresh + 5):
                if bottom_entry(past + (xn,)) < 2:
                    return False, steps_verified, "small triangle failed"
                steps_verified += 1

    # Concrete n_k = 2^(2^k): M_k <= 4^(k-1) n_k^2 fails at k=1 (20 > 16), holds k=2..8
    m_val = 2
    k_limit = 8 if full else 5
    for k in range(1, k_limit + 1):
        nk = 1 << (1 << k)
        m_val = 2 * nk * m_val + 4
        rhs = (4 ** (k - 1)) * nk * nk
        if k == 1:
            if not (m_val == 20 and rhs == 16 and m_val > rhs):
                return False, steps_verified, "k=1 counterexample mismatch"
        else:
            if not (m_val <= rhs):
                return False, steps_verified, "k=%d bound failed" % k
        steps_verified += 1

    return True, steps_verified, "ok"


def check_nonmonotone_uniform(full=True):
    """Verify non-monotone uniform remark f(n) <= n + 2*omega(n) (D^{n-1} >= 3)."""
    configs = ((1, 1, 9), (2, 2, 10), (3, 1, 9)) if full else ((1, 1, 7),)
    blocks_checked = 0
    for n_prev, f_prev, L in configs:
        n_cur = n_prev + L + 1
        omega = n_prev * f_prev + 2
        half_cap = (n_cur // 2) + omega
        f_cur = 2 * half_cap
        # Check f_cur <= n_cur + 2*omega and P(X >= half_cap) == 1/2
        if f_cur > n_cur + 2 * omega:
            return False, blocks_checked, "f_cur exceeded n + 2*omega"
        prob_hi = Fraction(f_cur - half_cap, f_cur)
        if prob_hi != Fraction(1, 2):
            return False, blocks_checked, "uniform upper half probability != 1/2"
        # Exhaustive check over all heads in {0..f_prev}^{n_prev} (a superset of
        # the uniform support {0..f_prev-1}^{n_prev}) and bits in {0,1}^L
        good_bits = 0
        for bits in itertools.product((0, 1), repeat=L):
            tail_sum = sum(right_boundary(bits))
            if tail_sum <= L // 2:
                good_bits += 1
        if Fraction(good_bits, 1 << L) < Fraction(1, 2):
            return False, blocks_checked, "binomial tail prob < 1/2"
        for head in itertools.product(range(f_prev + 1), repeat=n_prev):
            for bits in itertools.product((0, 1), repeat=L):
                pref = head + bits
                edge = right_boundary(pref)
                if sum(edge[:L]) <= L // 2:
                    if bottom_entry(pref + (half_cap,)) < 3:
                        return False, blocks_checked, "nonmonotone domination failed (< 3)"
                    blocks_checked += 1
    return True, blocks_checked, "ok"


def main():
    parser = argparse.ArgumentParser(description="Verify Gilbreath linear-scale results.")
    parser.add_argument("--mode", choices=("selfcheck", "full"), default="full")
    parser.add_argument("--negative", action="store_true")
    args = parser.parse_args()

    if args.negative:
        ok1, _, _ = check_right_edge_lower_bound(5, slack=1)
        ok2, _, _ = check_monotone_uniform(jump_factor=1, full=False)
        ok3, _, _ = check_f2_bijection_and_symmetry(8, mutate_op=True)
        ok4, _, _ = check_parity_barrier(6, biased_parity=True)
        if ok1 or ok2 or ok3 or ok4:
            sys.stdout.write("NEGATIVE_CONTROL_UNEXPECTED_PASS\n")
            sys.exit(0)
        sys.stdout.write("NEGATIVE_CONTROL_CAUGHT mutations=4/4\n")
        sys.exit(1)

    is_full = (args.mode == "full")
    l_max = 12 if is_full else 10
    n_max = 6 if is_full else 5
    p_max = 10 if is_full else 8

    ok_g1, words, msg = check_f2_bijection_and_symmetry(l_max)
    if not ok_g1:
        sys.stdout.write("FAIL G1: %s\n" % msg)
        sys.exit(1)

    ok_g2, lb_cnt, msg = check_right_edge_lower_bound(n_max, slack=0)
    if not ok_g2:
        sys.stdout.write("FAIL G2: %s\n" % msg)
        sys.exit(1)

    ok_g3, mono_cnt, msg = check_monotone_uniform(jump_factor=2, full=is_full)
    if not ok_g3:
        sys.stdout.write("FAIL G3: %s\n" % msg)
        sys.exit(1)

    ok_g4, nonmono_cnt, msg = check_nonmonotone_uniform(full=is_full)
    if not ok_g4:
        sys.stdout.write("FAIL G4: %s\n" % msg)
        sys.exit(1)

    ok_g5, parity_words, msg = check_parity_barrier(p_max, biased_parity=False)
    if not ok_g5:
        sys.stdout.write("FAIL G5: %s\n" % msg)
        sys.exit(1)

    sys.stdout.write(
        "GILBREATH_LINEAR_GROWTH_PASS mode=%s f2_words=%d lb_cases=%d mono_steps=%d nonmono_cases=%d parity_words=%d\n"
        % (args.mode, words, lb_cnt, mono_cnt, nonmono_cnt, parity_words)
    )


if __name__ == "__main__":
    main()
