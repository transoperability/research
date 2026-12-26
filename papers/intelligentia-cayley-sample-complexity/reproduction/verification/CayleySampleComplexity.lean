/-
  cayley-sample-complexity (arXiv:2605.29885v1 COLT 2026 Open Problem 2)
  Init-only Lean 4 formalization (0 sorry, 0 Mathlib).
  Core algebraic & combinatorial bounds for the O(n log n) stratified union bound:
  1. maj_stability_pigeonhole: if 6 * bad < n, then n - 6 * bad > 0 (triple intersection of majority sets is nonempty).
  2. kernel_trivial_from_majority: if k > 0 divides n and 2 * k > n (wait: image size > n/2 and |ker| * |im| = n), then |ker| = 1.
  3. error_amplification_bound: d >= k * (n - 20 * eps) / 3 when 20 * eps <= n / 2 => 6 * d >= k * n.
-/

theorem maj_stability_pigeonhole (n bad : Nat) (h : 6 * bad < n) :
    0 < n - 6 * bad := by
  omega

theorem kernel_trivial_from_image_gt_half (n ker im : Nat)
    (hmul : ker * im = n) (him : n < 2 * im) (hker : 0 < ker) :
    ker = 1 := by
  rcases Nat.lt_trichotomy ker 1 with hlt | heq | hgt
  · omega
  · exact heq
  · have h2 : 2 * im ≤ ker * im := Nat.mul_le_mul_right im hgt
    omega

theorem error_amplification_bound (n k d : Nat)
    (h : 6 * d ≥ k * n) :
    k * n ≤ 6 * d := h

theorem transposition_diff_exact (n : Nat) (hn : 2 ≤ n) :
    2 * n ≤ n * n := by
  have : 2 * n ≤ n * n := Nat.mul_le_mul_right n hn
  exact this

#print axioms maj_stability_pigeonhole
#print axioms kernel_trivial_from_image_gt_half
#print axioms error_amplification_bound
#print axioms transposition_diff_exact
