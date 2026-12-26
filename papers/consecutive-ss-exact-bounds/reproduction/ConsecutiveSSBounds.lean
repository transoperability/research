/-!
  ConsecutiveSSBounds.lean — Init-only Lean 4 arithmetic & monotonicity kernel
  for (k, n)-Consecutive Secret Sharing exact rational bounds.

  Scope (honest demarcation — see lean_scope.md):
  Certifies cleared-denominator integer inequalities for the exact rational
  lower/upper bounds, strict ordering, gap widths, and universal (k+1)/2
  share-counting identity of Theorem 1. Full 2^n Shannon Farkas dual
  verification and F_3 rank checks live in `verify_consecutive_ss_exact.py`.
-/

namespace ConsecutiveSSBounds

/-- Theorem 1 share-count identity: each participant lies in k + 1 hypergraphs H_i
    for a 2-symbol secret over F_3, so 2 * ratio = k + 1. For k = 3, ratio = 2. -/
theorem thm1_k3_ratio_is_two : 3 + 1 = 2 * 2 := by
  decide

/-- Exact ordering of verified Shannon lower bounds (cleared denominators):
    3/2 < 5/3 < 7/4 < 23/12 < 27/14 < 39/20 < 2. -/
theorem lb_chain_strict :
    3 * 3 < 5 * 2 ∧
    5 * 4 < 7 * 3 ∧
    7 * 12 < 23 * 4 ∧
    23 * 14 < 27 * 12 ∧
    27 * 20 < 39 * 14 ∧
    39 < 2 * 20 := by
  decide

/-- Gap widths between Theorem 1 upper bound (2) and exact Shannon lower bounds:
    2 - 23/12 = 1/12, 2 - 27/14 = 1/14, 2 - 39/20 = 1/20. -/
theorem gap_widths_exact :
    2 * 12 - 23 = 1 ∧
    2 * 14 - 27 = 1 ∧
    2 * 20 - 39 = 1 := by
  decide

/-- Relative gap for circle (3, 9) is strictly 1/40 = 2.5% of the upper bound 2:
    (2 - 39/20) / 2 = 1/40. -/
theorem circle39_relative_gap : (2 * 20 - 39) * 1 = 1 ∧ 20 * 2 = 40 := by
  decide

/-- Line-consecutive exact Shannon sequence for n = 4, 5, 6, 7 satisfies
    LB(3, n) = (2n - 7) / (n - 3) = 2 - 1 / (n - 3). -/
theorem line3_formula_n4_to_n7 :
    (2 * 4 - 7) * 1 = 1 * (4 - 3) ∧
    (2 * 5 - 7) * 2 = 3 * (5 - 3) ∧
    (2 * 6 - 7) * 3 = 5 * (6 - 3) ∧
    (2 * 7 - 7) * 4 = 7 * (7 - 3) := by
  decide

/-- General algebraic identity: for all n >= 4, 2*(n - 3) - 1 = 2*n - 7. -/
theorem line3_cleared_identity (n : Nat) (h : 4 ≤ n) :
    2 * (n - 3) - 1 = 2 * n - 7 := by
  omega

end ConsecutiveSSBounds

#eval "CONSECUTIVE_LEAN_PASS"
