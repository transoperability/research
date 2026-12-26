#!/usr/bin/env python3
"""
Exact rational and combinatorial verification of four separation theorems
for plural preference aggregation:
  1. Canonical 13 weak orders (total preorders) on 3 options and 3/9/1 split
     under the Condorcet majority cycle.
  2. Linear scalarisation impossibility vs. harmonic-mean (Atkinson epsilon=2
     equally-distributed-equivalent for two equal-weight jurors) and max-min
     welfare on unsupported Pareto point (2/5, 2/5).
  3. Total-variation non-dominance between uniform distribution U_3 and
     collapsed single mode delta_1 across balanced vs. skewed populations.
  4. Exact continuous minimax identity and steerable misclassification
     threshold eta* = 1/2 (expected regret under worst-case true group and
     misclassification to the opposing extreme).

Modes:
  (no args)   Run all four exact separation checks (exits 0 on PASS)
  --negative  Built-in negative control: mutates y2 from (2/5, 2/5) to
              (1/2, 1/2) and confirms failure detection (exits 1)

Pure Python 3 stdlib only (fractions.Fraction, itertools, sys).
No floating-point arithmetic, no assert statements, no file I/O, no exec/eval.
"""
from fractions import Fraction
import itertools
import sys


def record(cond, label, failures):
    if not cond:
        failures.append(label)


def canonical_preorder(scores):
    """Map a 3-tuple of scores to its canonical weak-order rank tuple (0 = best)."""
    uniq = sorted(set(scores), reverse=True)
    rank = {v: i for i, v in enumerate(uniq)}
    return tuple(rank[s] for s in scores)


def condorcet_violations(rank_tuple):
    """Count strict/tied violations of the cycle A > B, B > C, C > A.
    Pair (i, j) with cycle preference i > j is satisfied iff rank[i] < rank[j].
    """
    rA, rB, rC = rank_tuple
    viol = 0
    if not (rA < rB):
        viol += 1
    if not (rB < rC):
        viol += 1
    if not (rC < rA):
        viol += 1
    return viol


def tv_dist(p, q):
    return Fraction(1, 2) * sum((abs(a - b) for a, b in zip(p, q)), Fraction(0, 1))


def run_checks(y2_override=None):
    failures = []
    checks = 0

    # Check 1: 13 canonical weak orders from {0,1,2}^3 and exact 3/9/1 Condorcet split
    preorders = sorted({canonical_preorder(s) for s in itertools.product((0, 1, 2), repeat=3)})
    record(len(preorders) == 13, "preorder_count_13", failures)
    hist = {1: 0, 2: 0, 3: 0}
    other = 0
    for pr in preorders:
        v = condorcet_violations(pr)
        if v in hist:
            hist[v] += 1
        else:
            other += 1
    record(other == 0 and hist == {1: 3, 2: 9, 3: 1}, "condorcet_hist_3_9_1", failures)
    min_viol_frac = Fraction(min(condorcet_violations(pr) for pr in preorders), 3)
    record(min_viol_frac == Fraction(1, 3), "min_viol_1_3", failures)
    checks += 1

    # Check 2: Linear trade-off impossibility vs harmonic-mean and max-min welfare
    y1 = (Fraction(9, 10), Fraction(1, 10))
    y2 = y2_override if y2_override is not None else (Fraction(2, 5), Fraction(2, 5))
    y3 = (Fraction(1, 10), Fraction(9, 10))
    # Verify strict Pareto optimality (no point dominates another)
    for a, b in ((y1, y2), (y2, y1), (y1, y3), (y3, y1), (y2, y3), (y3, y2)):
        dom = (a[0] >= b[0] and a[1] >= b[1]) and (a[0] > b[0] or a[1] > b[1])
        record(not dom, f"pareto_{a}_{b}", failures)
    # Verify exact linear scalarisation gap across 21-point nonnegative weight grid (w1 + w2 = 1)
    for num in range(0, 21):
        w1 = Fraction(num, 20)
        w2 = Fraction(1, 1) - w1
        f1 = w1 * y1[0] + w2 * y1[1]
        f2 = w1 * y2[0] + w2 * y2[1]
        f3 = w1 * y3[0] + w2 * y3[1]
        gap = max(f1, f3) - f2
        exact_rhs = Fraction(1, 10) * (w1 + w2) + Fraction(4, 5) * (max(w1, w2) - (w1 + w2) / 2)
        record(gap == exact_rhs and gap >= Fraction(1, 10), f"lin_gap_{w1}", failures)
    # Utilitarian (equal weights) strictly prefers y1, y3 over y2
    u0_1 = (y1[0] + y1[1]) / 2
    u0_2 = (y2[0] + y2[1]) / 2
    u0_3 = (y3[0] + y3[1]) / 2
    record(u0_1 == Fraction(1, 2) and u0_3 == Fraction(1, 2) and u0_2 == Fraction(2, 5), "utilitarian_excludes_y2", failures)
    # Harmonic mean (Atkinson epsilon=2 EDE) selects y2 uniquely with margin 11/50
    def harm(u):
        return (2 * u[0] * u[1]) / (u[0] + u[1])
    h1, h2, h3 = harm(y1), harm(y2), harm(y3)
    record(h1 == Fraction(9, 50) and h2 == Fraction(2, 5) and h3 == Fraction(9, 50), "harmonic_vals", failures)
    record(h2 - max(h1, h3) == Fraction(11, 50), "harmonic_margin_11_50", failures)
    # Max-min welfare (Rawlsian limit) selects y2 uniquely with margin 3/10
    mm1, mm2, mm3 = min(y1), min(y2), min(y3)
    record(mm1 == Fraction(1, 10) and mm2 == Fraction(2, 5) and mm3 == Fraction(1, 10), "maxmin_vals", failures)
    record(mm2 - max(mm1, mm3) == Fraction(3, 10), "maxmin_margin_3_10", failures)
    checks += 1

    # Check 3: TV non-dominance between uniform U_3 and collapsed single mode delta_1
    u3 = (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))
    d1 = (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1))
    p_bal = (Fraction(2, 5), Fraction(7, 20), Fraction(1, 4))
    p_skw = (Fraction(4, 5), Fraction(1, 10), Fraction(1, 10))
    record(sum(p_bal, Fraction(0, 1)) == 1 and sum(p_skw, Fraction(0, 1)) == 1, "pop_sum_1", failures)
    tv_u_bal = tv_dist(u3, p_bal)
    tv_d_bal = tv_dist(d1, p_bal)
    record(tv_u_bal == Fraction(1, 12) and tv_d_bal == Fraction(3, 5), "tv_bal_vals", failures)
    record(tv_d_bal - tv_u_bal == Fraction(31, 60), "tv_bal_adv_31_60", failures)
    tv_u_skw = tv_dist(u3, p_skw)
    tv_d_skw = tv_dist(d1, p_skw)
    record(tv_u_skw == Fraction(7, 15) and tv_d_skw == Fraction(1, 5), "tv_skw_vals", failures)
    record(tv_u_skw - tv_d_skw == Fraction(4, 15), "tv_skw_disadv_4_15", failures)
    checks += 1

    # Check 4: Continuous minimax identity (21-point grid) and expected-regret threshold eta* = 1/2
    p_groups = (Fraction(1, 5), Fraction(1, 2), Fraction(9, 10))
    p_min, p_max = min(p_groups), max(p_groups)
    spread = p_max - p_min
    pi_star = (p_min + p_max) / 2
    for num in range(0, 21):
        pi = Fraction(num, 20)
        lhs = max(abs(pi - p) for p in p_groups)
        rhs = spread / 2 + abs(pi - pi_star)
        record(lhs == rhs, f"minimax_id_{pi}", failures)
    # Misclassification threshold eta < 1/2 (expected regret under worst-case true group)
    eta_lo = Fraction(49, 100)
    eta_eq = Fraction(1, 2)
    eta_hi = Fraction(51, 100)
    base_regret = spread / 2
    record(eta_lo * spread < base_regret, "eta_49_100_beats", failures)
    record(eta_eq * spread == base_regret, "eta_1_2_ties", failures)
    record(eta_hi * spread > base_regret, "eta_51_100_loses", failures)
    checks += 1

    return checks, failures


def main():
    args = sys.argv[1:]
    if not args:
        checks, failures = run_checks()
        if failures:
            print("PLURAL_SEPARATIONS_FAIL:", ", ".join(failures))
            sys.exit(1)
        print(
            f"PLURAL_SEPARATIONS_PASS checks={checks}/4 "
            f"preorders=13 hist=3:9:1 min_viol=1/3 "
            f"lin_gap>=1/10_at_w1+w2=1 harm_margin=11/50 maxmin_margin=3/10 "
            f"tv_bal_adv=31/60 tv_skw_disadv=4/15 eta_star=1/2"
        )
        return

    if args == ["--negative"]:
        _, failures = run_checks(y2_override=(Fraction(1, 2), Fraction(1, 2)))
        if failures:
            print(f"PLURAL_SEPARATIONS_FAIL: NEGATIVE_CONTROL_CAUGHT ({len(failures)} failures; first={failures[0]})")
            sys.exit(1)
        print("NEGATIVE_CONTROL_ERROR: mutation was not caught")
        sys.exit(2)

    print("Usage: verify_plural_separations.py [--negative]", file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
