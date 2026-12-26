#!/usr/bin/env python3
"""Exact rational and integer verifier for:
  Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity,
  and Uniform All-k Quadratic Realization for Numerical Semigroups.

Pure Python 3.9+ standard library only (zero floating-point arithmetic,
zero assert statements). Supports default mode, --full, and --negative.
"""

import argparse
from collections import Counter
from fractions import Fraction
import heapq
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(2)


def check(cond, msg):
    if not cond:
        fail(msg)


def apery_set_from_gens(gens):
    m0 = min(gens)
    inf = 10**18
    ap = [inf] * m0
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d > ap[r]:
            continue
        for g in gens:
            nd = d + g
            nr = nd % m0
            if nd < ap[nr]:
                ap[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return ap


def check_kunz_valid(m0, k_vec):
    if len(k_vec) != m0 or k_vec[0] != 0:
        return False, "invalid length or k[0] != 0"
    for r in range(1, m0):
        if k_vec[r] < 1:
            return False, "k[%d] < 1" % r
    w = [k_vec[r] * m0 + r for r in range(m0)]
    for a in range(1, m0):
        wa = w[a]
        for b in range(a, m0):
            s = wa + w[b]
            r = (a + b) % m0
            if s < w[r]:
                return False, "Kunz violation at (%d, %d): %d < %d" % (a, b, s, w[r])
    return True, w


def apery_pair_counts(w):
    cnt = Counter()
    for a in w:
        for b in w:
            cnt[a + b] += 1
    return cnt


def direct_dk(m0, w, k):
    """Compute d_{k*m0}(S) directly from Ap(S, k*m0)."""
    ap_k = [x + j * m0 for x in w for j in range(k)]
    cnt = Counter()
    for a in ap_k:
        for b in ap_k:
            cnt[a + b] += 1
    return k * m0 - max(cnt.values())


def variational_dk(m0, cnt, k):
    """Compute min_{C0} sum_u min(|u|, k) N_{m0}(C0 + u*m0) and optimal residues."""
    by_res = {}
    for c, v in cnt.items():
        by_res.setdefault(c % m0, []).append((c // m0, v))
    best = 10**18
    opt_res = []
    for r in sorted(by_res.keys()):
        items = by_res[r]
        qs = [q for q, _ in items]
        r_best = 10**18
        for q0 in range(min(qs), max(qs) + 1):
            val = sum(min(abs(q - q0), k) * v for q, v in items)
            if val < r_best:
                r_best = val
        if r_best < best:
            best = r_best
            opt_res = [r]
        elif r_best == best:
            opt_res.append(r)
    return best, opt_res


def variational_d_inf(m0, cnt):
    """Compute exact L1-dispersion d_{inf*m0}(S) = min_{C0} sum_u |u| N_{m0}(C0 + u*m0)."""
    by_res = {}
    for c, v in cnt.items():
        by_res.setdefault(c % m0, []).append((c // m0, v))
    best = 10**18
    opt_res = []
    for r in sorted(by_res.keys()):
        items = by_res[r]
        qs = [q for q, _ in items]
        r_best = 10**18
        for q0 in range(min(qs), max(qs) + 1):
            val = sum(abs(q - q0) * v for q, v in items)
            if val < r_best:
                r_best = val
        if r_best < best:
            best = r_best
            opt_res = [r]
        elif r_best == best:
            opt_res.append(r)
    return best, opt_res


def compute_e_and_t(m0, w):
    is_sum = [False] * m0
    is_nonmax = [False] * m0
    for a in range(1, m0):
        wa = w[a]
        for b in range(a, m0):
            s = wa + w[b]
            r = (a + b) % m0
            if s == w[r]:
                is_sum[r] = True
                is_nonmax[a] = True
                is_nonmax[b] = True
    e = 1 + sum(1 for r in range(1, m0) if not is_sum[r])
    t = sum(1 for r in range(1, m0) if not is_nonmax[r])
    return e, t


def greedy_sumfree_sidon(h):
    """Construct shifted greedy Sidon set A_h of size h with M_h = max(max(A0)+1, 2h+6)."""
    a0 = []
    sums = set()
    x = 1
    while len(a0) < h:
        ok = True
        new_sums = set()
        for a in a0:
            if (a + x) in sums:
                ok = False
                break
            new_sums.add(a + x)
        if ok and (2 * x) not in sums:
            new_sums.add(2 * x)
            a0.append(x)
            sums |= new_sums
        x += 1
    shift = max(max(a0) + 1, 2 * h + 6)
    return [shift + a for a in a0]


def build_trilevel_family(mode, h):
    a_set = greedy_sumfree_sidon(h)
    max_a = max(a_set)
    if mode == "even":
        m0 = 4 * max_a + 11
        rstar = m0 - 1
        k_vec = [2] * m0
        k_vec[0] = 0
        k_vec[rstar] = 3
        for a in a_set:
            k_vec[a] = 1
    elif mode == "odd":
        m0 = 4 * max_a + 12
        rstar = m0 - 2
        k_vec = [2] * m0
        k_vec[0] = 0
        k_vec[rstar] = 3
        k_vec[m0 - 1] = 1
        for a in a_set:
            k_vec[a] = 1
    else:
        fail("unknown mode: " + str(mode))
    return m0, rstar, a_set, k_vec


def verify_theorem_1(full_mode):
    """Verify Theorem 2.2: exact variational identity, concavity, stabilization, two-step rigidity."""
    samples = [
        [4, 5, 6, 7],
        [5, 6, 7, 8],
        [6, 7, 8, 9, 10],
        [7, 9, 11, 13, 15],
        [8, 11, 13, 14, 15],
        [9, 11, 13, 14, 16, 17],
        [10, 13, 17, 19, 21, 22],
        [11, 13, 15, 17, 19, 21],
    ]
    if full_mode:
        samples.extend([
            [7, 8, 10, 11, 12],
            [9, 10, 12, 13, 15, 17],
            [12, 15, 17, 19, 21, 23],
            [13, 15, 17, 20, 22, 24],
        ])
    k_max_direct = 6 if not full_mode else 8
    total_checks = 0
    for gens in samples:
        m0 = min(gens)
        w = apery_set_from_gens(gens)
        cnt = apery_pair_counts(w)
        # Verify fiber-mass conservation sum_u N_{m0}(r + q*m0) = m0
        by_res = {}
        for c, v in cnt.items():
            by_res[c % m0] = by_res.get(c % m0, 0) + v
        for r in range(m0):
            check(by_res.get(r, 0) == m0, "fiber-mass conservation failed")
        h_max = max(x // m0 for x in w)
        seq = []
        for k in range(1, k_max_direct + 1):
            d_dir = direct_dk(m0, w, k)
            d_var, _ = variational_dk(m0, cnt, k)
            check(d_dir == d_var, "direct vs variational mismatch for %s k=%d" % (gens, k))
            seq.append(d_var)
            total_checks += 1
        # Check monotonicity and concavity up to 2*h_max + 2
        ext_seq = []
        for k in range(1, 2 * h_max + 4):
            d_var, _ = variational_dk(m0, cnt, k)
            ext_seq.append(d_var)
        d_inf, _ = variational_d_inf(m0, cnt)
        for i in range(len(ext_seq) - 1):
            check(ext_seq[i + 1] >= ext_seq[i], "non-decreasing failed")
        for i in range(len(ext_seq) - 2):
            check(ext_seq[i + 1] - ext_seq[i] >= ext_seq[i + 2] - ext_seq[i + 1], "concavity failed")
        check(ext_seq[2 * h_max] == d_inf, "stabilization by 2*h_max+1 failed")
        # Two-step rigidity check
        two_step_eq = (ext_seq[0] == ext_seq[1])
        all_k_eq = (ext_seq[0] == d_inf)
        check(two_step_eq == all_k_eq, "two-step rigidity equivalence failed")
    print("[PASS] Theorem 2.2 (variational identity, concavity, stabilization, rigidity): "
          "%d semigroups, %d direct convolution checks." % (len(samples), total_checks))


def verify_theorem_2(full_mode):
    """Verify Theorem 3.1: constant-height-H exact stabilization at k = 2H and phase transition."""
    h_max_test = 5 if not full_mode else 8
    rows = []
    for h_val in range(1, h_max_test + 1):
        m0 = 2 * h_val + 5
        k_vec = [0] + [h_val] * (m0 - 1)
        ok, w = check_kunz_valid(m0, k_vec)
        check(ok, "constant-height Kunz failed for H=%d" % h_val)
        cnt = apery_pair_counts(w)
        for k in range(1, 2 * h_val + 4):
            dk, opt_r = variational_dk(m0, cnt, k)
            exp_d = min(k, 2 * h_val)
            check(dk == exp_d, "H=%d k=%d expected %d got %d" % (h_val, k, exp_d, dk))
            if k < 2 * h_val:
                check(opt_r == [0], "H=%d k=%d expected opt_r=[0] got %s" % (h_val, k, opt_r))
            elif k == 2 * h_val:
                check(opt_r == [0, m0 - 1], "H=%d k=%d expected tie [0, m0-1] got %s" % (h_val, k, opt_r))
            else:
                check(opt_r == [m0 - 1], "H=%d k=%d expected opt_r=[m0-1] got %s" % (h_val, k, opt_r))
        # Also cross-check direct Ap(S, k*m0) for k = 1, 2, 3
        for k in (1, 2, 3):
            check(direct_dk(m0, w, k) == min(k, 2 * h_val), "direct H=%d k=%d mismatch" % (h_val, k))
        rows.append((h_val, m0, 2 * h_val))
    print("[PASS] Theorem 3.1 (constant-height-H exact threshold 2H & phase transition): "
          "H = 1..%d verified." % h_max_test)
    return rows


def verify_theorem_3(full_mode):
    """Verify Lemma 4.1 & Theorem 4.2: all-k invariant even and odd height-3 Sidon families."""
    h_limit = 6 if not full_mode else 8
    table_rows = []
    for mode in ("even", "odd"):
        for h in range(1, h_limit + 1):
            m0, rstar, a_set, k_vec = build_trilevel_family(mode, h)
            # Check Sidon and sum-free properties
            sums = set()
            for i in range(h):
                for j in range(i, h):
                    s = a_set[i] + a_set[j]
                    check(s not in sums, "Sidon violation")
                    check(s not in a_set, "sum-free violation")
                    sums.add(s)
            check(min(a_set) >= 2 * h + 7, "shift lower bound violated")
            ok, w = check_kunz_valid(m0, k_vec)
            check(ok, "Kunz violation in %s h=%d: %s" % (mode, h, w))
            e, t = compute_e_and_t(m0, w)
            exp_e = m0 - 1 - h * (h + 1) // 2
            exp_t = m0 - 1 - 2 * h if mode == "even" else m0 - 2 - 2 * h
            exp_T = h * (h - 3) // 2 if mode == "even" else h * (h - 3) // 2 - 1
            check(e == exp_e, "%s h=%d e=%d != %d" % (mode, h, e, exp_e))
            check(t == exp_t, "%s h=%d t=%d != %d" % (mode, h, t, exp_t))
            check(t - e == exp_T, "%s h=%d T=%d != %d" % (mode, h, t - e, exp_T))
            cnt = apery_pair_counts(w)
            exp_d = 2 * h + 2 if mode == "even" else 2 * h + 3
            # Verify bi-level fiber at rstar
            c_target = 4 * m0 + rstar
            n_main = cnt.get(c_target, 0)
            n_low = cnt.get(c_target - m0, 0)
            check(n_main == m0 - exp_d and n_low == exp_d and n_main + n_low == m0,
                  "%s h=%d bi-level fiber mismatch" % (mode, h))
            # Verify d_{k*m0} = exp_d for k = 1, 2, 3, 5, 10 and k = inf
            for k in (1, 2, 3, 5, 10):
                dk, _ = variational_dk(m0, cnt, k)
                check(dk == exp_d, "%s h=%d k=%d dk=%d != %d" % (mode, h, k, dk, exp_d))
            d_inf, _ = variational_d_inf(m0, cnt)
            check(d_inf == exp_d, "%s h=%d d_inf=%d != %d" % (mode, h, d_inf, exp_d))
            # Cross-check direct Ap(S, 2*m0) for h <= 3
            if h <= 3:
                check(direct_dk(m0, w, 2) == exp_d, "%s h=%d direct k=2 mismatch" % (mode, h))
            ratio = Fraction(t - e, exp_d * exp_d)
            table_rows.append((mode, h, m0, e, t, t - e, exp_d, ratio))
    print("[PASS] Lemma 4.1 & Theorem 4.2 (height-3 tri-level all-k families): "
          "even & odd h = 1..%d verified." % h_limit)
    for row in table_rows:
        mode, h, m0, e, t, T, d, ratio = row
        print("  %-4s h=%d  m0=%3d  e=%3d  t=%3d  t-e=%3d  d_allk=%2d  (t-e)/d^2=%s"
              % (mode, h, m0, e, t, T, d, ratio))


def run_negative_controls():
    """Four adversarial failure-injection controls; must detect all 4 and exit with code 2."""
    caught = 0

    # Trap 1: Invalid Kunz vector (k[2] = 3 > k[1] + k[1] = 2)
    ok, _ = check_kunz_valid(5, [0, 1, 3, 2, 2])
    if not ok:
        caught += 1

    # Trap 2: False all-k invariance claim on S_{7, 1} (d_1 = 1 != d_2 = 2)
    w = [0] + [7 + r for r in range(1, 7)]
    cnt = apery_pair_counts(w)
    d1, _ = variational_dk(7, cnt, 1)
    d2, _ = variational_dk(7, cnt, 2)
    if d1 != d2:
        caught += 1

    # Trap 3: Non-sum-free set A = {1, 2} fails sum-free disjointness (1 + 1 = 2 in A)
    bad_a = [1, 2]
    if any((x + y) in bad_a for x in bad_a for y in bad_a):
        caught += 1

    # Trap 4: False phase-transition residue claim on S_{9, 2} at k = 5 (opt_r is [8], not [0])
    w2 = [0] + [18 + r for r in range(1, 9)]
    cnt2 = apery_pair_counts(w2)
    _, opt5 = variational_dk(9, cnt2, 5)
    if opt5 != [0]:
        caught += 1

    if caught == 4:
        sys.stderr.write("NEGATIVE CONTROL TRIGGERED: 4/4 adversarial traps caught as expected.\n")
        sys.exit(2)
    sys.stderr.write("UNEXPECTED: only %d/4 negative traps caught.\n" % caught)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Verify k-fold symmetry-drop stabilization theorems.")
    parser.add_argument("--full", action="store_true", help="Run extended verification range.")
    parser.add_argument("--negative", action="store_true", help="Run adversarial negative controls (exits 2).")
    args = parser.parse_args()

    if args.negative:
        run_negative_controls()

    mode_str = "FULL" if args.full else "DEFAULT"
    print("=== Exact Rational Verification: kstabquad (%s MODE) ===" % mode_str)
    verify_theorem_1(args.full)
    verify_theorem_2(args.full)
    verify_theorem_3(args.full)
    print("=== ALL CHECKS PASSED (0 defects) ===")


if __name__ == "__main__":
    main()
