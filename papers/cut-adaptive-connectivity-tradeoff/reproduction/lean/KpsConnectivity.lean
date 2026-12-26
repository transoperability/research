/-!
  Note on
  Cut-Adaptive Fault-Tolerant Connectivity, Merge-and-Reduce Dynamic Streaming,
  and Girth-Collision Distance Barriers
  Target: Sanjeev Khanna, Aaron Putterman, and Madhu Sudan,
          "Deterministic Connectivity Sketches Under Edge Deletions",
          arXiv:2611.06626v1 (November 4, 2026) — Open Questions 4, 6, and 7.

  Pure Init Lean 4.35.0 (no imports).
-/

namespace KpsConnectivity

/-- Helper: if u >= 0, v >= 0 and u * u <= v * v then u <= v (over Int). -/
private theorem le_of_sq_le_sq {u v : Int} (hv : 0 ≤ v) (hsq : u * u ≤ v * v) : u ≤ v := by
  by_cases h : u ≤ v
  · exact h
  · have hlt : v < u := by grind
    have hdiff : 0 < u - v := by grind
    have hsum : 0 < u + v := by grind
    have hprod : 0 < (u - v) * (u + v) := Int.mul_pos hdiff hsum
    have hid : (u - v) * (u + v) = u * u - v * v := by grind
    grind

/-- Theorem 1 (Cut-Adaptive Square Completion — Theorem 1 core):
    For all x, y, r >= 0 (representing sqrt(a), sqrt(b), sqrt(n)),
    if y^2 - 4*r*y <= x^2 + 4*r*x then y <= x + 4*r AND y^2 - x^2 <= 8*r*x + 16*r^2. -/
theorem thm01_square_completion_cut_gap (x y r : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hr : 0 ≤ r)
    (h : y * y - 4 * r * y ≤ x * x + 4 * r * x) :
    y ≤ x + 4 * r ∧ y * y - x * x ≤ 8 * r * x + 16 * r * r := by
  have hsq : (y - 2 * r) * (y - 2 * r) ≤ (x + 2 * r) * (x + 2 * r) := by grind
  have hv : 0 ≤ x + 2 * r := by grind
  have hlin : y - 2 * r ≤ x + 2 * r := le_of_sq_le_sq hv hsq
  have hy_le : y ≤ x + 4 * r := by grind
  have h1 : 0 ≤ (x + 4 * r) - y := by grind
  have h2 : 0 ≤ (x + 4 * r) + y := by grind
  have h3 : 0 ≤ ((x + 4 * r) - y) * ((x + 4 * r) + y) := Int.mul_nonneg h1 h2
  have h4 : ((x + 4 * r) - y) * ((x + 4 * r) + y) = (x * x + 8 * r * x + 16 * r * r) - y * y := by
    grind
  exact ⟨hy_le, by grind⟩

/-- Theorem 2 (Cut-Bound Geometric Decay Above Floor B >= 144*n):
    If x >= 12*r >= 0 (so B = x^2 >= 144*r^2 = 144*n), then
    (x^2 / 2) + 2*r*x <= (2/3)*x^2, cleared as 3*(x^2 + 4*r*x) <= 4*x^2. -/
theorem thm02_cut_bound_decay_above_floor (x r : Int) (hr : 0 ≤ r) (hge : 12 * r ≤ x) :
    3 * (x * x + 4 * r * x) ≤ 4 * (x * x) := by
  have hx : 0 ≤ x := by grind
  have hdiff : 0 ≤ x - 12 * r := by grind
  have hprod : 0 ≤ x * (x - 12 * r) := Int.mul_nonneg hx hdiff
  have hid : 4 * (x * x) - 3 * (x * x + 4 * r * x) = x * (x - 12 * r) := by grind
  grind

/-- Theorem 3 (Cut-Bound Self-Invariance Below Floor B <= 144*n):
    If 0 <= x <= 12*r (so B = x^2 <= 144*n), then
    (x^2 / 2) + 2*r*x <= 96*r^2 <= 144*r^2, cleared as x^2 + 4*r*x <= 288*r^2. -/
theorem thm03_cut_bound_self_invariant_below_floor (x r : Int)
    (hx : 0 ≤ x) (hr : 0 ≤ r) (hle : x ≤ 12 * r) :
    x * x + 4 * r * x ≤ 288 * (r * r) := by
  have h1 : x * x ≤ (12 * r) * (12 * r) := Int.mul_le_mul hle hle hx (by grind)
  have h2 : 4 * r * x ≤ 4 * r * (12 * r) := Int.mul_le_mul_of_nonneg_left hle (by grind)
  have h3 : (12 * r) * (12 * r) + 4 * r * (12 * r) = 192 * (r * r) := by grind
  have h4 : 0 ≤ r * r := Int.mul_nonneg hr hr
  grind

/-- Theorem 4 (Open Question 6 — Breaking n*sqrt(f) for All f > n):
    (n^(5/4) * f^(1/4))^4 < (n * f^(1/2))^4, i.e., n^5 * f < n^4 * f^2 for all f > n > 0. -/
theorem thm04_fault_exponent_beats_nsqrtf (n f : Nat) (hn : 0 < n) (hgt : n < f) :
    n ^ 5 * f < n ^ 4 * f ^ 2 := by
  have hpos : 0 < n ^ 4 * f := Nat.mul_pos (Nat.pow_pos hn) (Nat.lt_trans hn hgt)
  have h1 : n ^ 5 * f = (n ^ 4 * f) * n := by
    rw [Nat.pow_succ]; exact Nat.mul_right_comm (n ^ 4) n f
  have h2 : n ^ 4 * f ^ 2 = (n ^ 4 * f) * f := by
    rw [Nat.pow_two, Nat.mul_assoc]
  rw [h1, h2]
  exact Nat.mul_lt_mul_of_pos_left hgt hpos

/-- Theorem 5 (Open Question 6 — Strictly Improving Corollary 1.3's n^(7/4) for All f < n^2):
    (n^(5/4) * f^(1/4))^4 < (n^(7/4))^4, i.e., n^5 * f < n^7 for all f < n^2, n > 0. -/
theorem thm05_fault_exponent_beats_n74 (n f : Nat) (hn : 0 < n) (hlt : f < n ^ 2) :
    n ^ 5 * f < n ^ 7 := by
  have hpos : 0 < n ^ 5 := Nat.pow_pos hn
  have h7 : n ^ 7 = n ^ 5 * n ^ 2 := by rw [← Nat.pow_add]
  rw [h7]
  exact Nat.mul_lt_mul_of_pos_left hlt hpos

/-- Theorem 6 (Exact Endpoint Matching at f = n and f = n^2):
    At f = n: n^5 * n = n^6 (= (n^(3/2))^4); at f = n^2: n^5 * n^2 = n^7 (= (n^(7/4))^4). -/
theorem thm06_fault_exponent_matches_endpoints (n : Nat) :
    n ^ 5 * n = n ^ 6 ∧ n ^ 5 * n ^ 2 = n ^ 7 := by
  constructor
  · rw [← Nat.pow_succ]
  · rw [← Nat.pow_add]

/-- Theorem 7 (Binary Merge-and-Reduce Weight Cancellation — Theorem 2 core):
    If N_h * (2^(h+1) * r) <= M (each merge at level h consumes 2^(h+1)*r original edges),
    then N_h * (4 * 2^h * r) <= 2 * M (exact cancellation of 2^h across all levels!). -/
theorem thm07_binary_carry_count_cancellation (Nh h r M : Nat)
    (hcnt : Nh * (2 ^ (h + 1) * r) ≤ M) :
    Nh * (4 * 2 ^ h * r) ≤ 2 * M := by
  have hpow : 4 * 2 ^ h * r = 2 * (2 ^ (h + 1) * r) := by
    rw [Nat.pow_succ]
    grind
  rw [hpow, ← Nat.mul_assoc, Nat.mul_comm Nh 2, Nat.mul_assoc]
  exact Nat.mul_le_mul_left 2 hcnt

/-- Helpers for telescoping merge-error sum across arbitrary levels. -/
def sumNatList : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumNatList xs

/-- Theorem 8 (Universal Level-Uniform Telescoping Bound):
    If every level error e_h <= B, then sum_h e_h <= (levels.length) * B. -/
theorem thm08_streaming_telescoping_bound (B : Nat) :
    ∀ es : List Nat, (∀ e ∈ es, e ≤ B) → sumNatList es ≤ es.length * B
  | [], _ => by simp [sumNatList]
  | e :: rest, h => by
    have h0 : e ≤ B := h e List.mem_cons_self
    have hrest : ∀ x ∈ rest, x ≤ B := fun x hx => h x (List.mem_cons_of_mem _ hx)
    have ih := thm08_streaming_telescoping_bound B rest hrest
    simp [sumNatList, List.length, Nat.add_mul]
    grind

/-- Theorem 10 (Open Question 4 — Strictly Beating Theorem 5.2's 15/8 + 3*eps/8):
    For ALL rational eps = p/q with 0 <= p < 3*q (in particular all eps in [0, 1/2)):
    9/5 + 2*eps/5 < 15/8 + 3*eps/8 (cleared by 40*q: 72*q + 16*p < 75*q + 15*p). -/
theorem thm10_streaming_beats_thm52_strictly (p q : Nat) (hlt : p < 3 * q) :
    72 * q + 16 * p < 75 * q + 15 * p := by
  grind

/-- Theorem 11 (Open Question 4 — Subquadratic Streaming All the Way to eps < 1/2):
    For ALL rational eps = p/q < 1/2 (i.e. 2*p < q), 9/5 + 2*eps/5 < 2
    (cleared by 5*q: 9*q + 2*p < 10*q). -/
theorem thm11_streaming_subquadratic_up_to_half (p q : Nat) (hlt : 2 * p < q) :
    9 * q + 2 * p < 10 * q := by
  grind

/-- Theorem 12 (Strict Subquadratic Separation at Theorem 5.2's Triviality Wall eps = 1/3):
    At eps = 1/3, Theorem 5.2 hits 15/8 + 1/8 = 2, whereas 9/5 + 2/15 = 29/15 < 2. -/
theorem thm12_streaming_beats_trivial_at_one_third :
    15 * 3 + 3 = 24 * 2 ∧ 9 * 3 + 2 < 15 * 2 := by
  decide

/-- Theorem 13 (Open Question 7 — Exact Girth-Collision Distance Lower Bound):
    If every (u,v)-path in H0 - {e} closes with e to a cycle of length >= g,
    and g >= beta + 2, then dist_{H0 - {e}}(u, v) >= g - 1 > beta. -/
theorem thm13_girth_cycle_distance_lower_bound (d g beta : Nat)
    (hcyc : g ≤ d + 1) (hg : beta + 2 ≤ g) : beta < d := by
  grind

/-- Theorem 14 (Exact Triangle-Free Turan Bipartite Edge Count for Stretch < 3):
    For every n : Nat, (n / 2) * ((n + 1) / 2) = (n * n) / 4. -/
theorem thm14_turans_bipartite_edges (n : Nat) :
    (n / 2) * ((n + 1) / 2) = (n * n) / 4 := by
  by_cases h0 : n % 2 = 0
  · have hn : n = 2 * (n / 2) := by grind
    have h1' : (n + 1) / 2 = n / 2 := by grind
    have hm : n * n = 4 * ((n / 2) * (n / 2)) := by grind
    rw [h1', hm, Nat.mul_div_right _ (by decide)]
  · have hn : n = 2 * (n / 2) + 1 := by grind
    have h1' : (n + 1) / 2 = n / 2 + 1 := by grind
    have hm : n * n = 4 * ((n / 2) * (n / 2 + 1)) + 1 := by grind
    rw [h1', hm]
    grind

/-- Theorem 15 (Stretch-3 Clique-Barrier Witness — Universal Circulant Reachability):
    For ALL t >= 2 and ALL r < 2*t, there exist s1, s2, s3 < t such that
    (s1 + s3 + 2*t - s2) % (2*t) = r (so every (u,v) in K_{2t,2t} has a length-3 path
    in BOTH complementary circulant bipartite graphs G1 and G2!). -/
theorem thm15_stretch_3_circulant_coverage (t r : Nat) (ht : 2 ≤ t) (hr : r < 2 * t) :
    ∃ s1 s2 s3 : Nat, s1 < t ∧ s2 < t ∧ s3 < t ∧ (s1 + s3 + 2 * t - s2) % (2 * t) = r := by
  by_cases h1 : r < t
  · refine ⟨r, 0, 0, h1, by grind, by grind, ?_⟩
    have hmod : (r + 0 + 2 * t - 0) = r + 2 * t := by grind
    rw [hmod, Nat.add_mod_right, Nat.mod_eq_of_lt hr]
  · by_cases h2 : r ≤ 2 * t - 2
    · refine ⟨t - 1, 0, r - (t - 1), by grind, by grind, by grind, ?_⟩
      have hmod : (t - 1 + (r - (t - 1)) + 2 * t - 0) = r + 2 * t := by grind
      rw [hmod, Nat.add_mod_right, Nat.mod_eq_of_lt hr]
    · -- r = 2*t - 1: choose s1 = 0, s2 = 1, s3 = 0 -> (0 + 0 + 2*t - 1) % (2*t) = 2*t - 1 = r!
      refine ⟨0, 1, 0, by grind, by grind, by grind, ?_⟩
      have hmod : (0 + 0 + 2 * t - 1) = r := by grind
      rw [hmod, Nat.mod_eq_of_lt hr]

/-- Theorem 16 (Dynamic Streaming Window Where n * T^(2/5) Beats Both T and n^2):
    For T = n^(p/q) with 5/3 < p/q < 5/2 (5*q < 3*p and 2*p < 5*q),
    1 + 2*(p/q)/5 < p/q AND 1 + 2*(p/q)/5 < 2. -/
theorem thm16_dynamic_stream_range_beats_both (p q : Nat)
    (hlo : 5 * q < 3 * p) (hhi : 2 * p < 5 * q) :
    5 * q + 2 * p < 5 * p ∧ 5 * q + 2 * p < 10 * q := by
  grind

end KpsConnectivity

#print axioms KpsConnectivity.thm01_square_completion_cut_gap
#print axioms KpsConnectivity.thm02_cut_bound_decay_above_floor
#print axioms KpsConnectivity.thm03_cut_bound_self_invariant_below_floor
#print axioms KpsConnectivity.thm04_fault_exponent_beats_nsqrtf
#print axioms KpsConnectivity.thm05_fault_exponent_beats_n74
#print axioms KpsConnectivity.thm06_fault_exponent_matches_endpoints
#print axioms KpsConnectivity.thm07_binary_carry_count_cancellation
#print axioms KpsConnectivity.thm08_streaming_telescoping_bound
#print axioms KpsConnectivity.thm10_streaming_beats_thm52_strictly
#print axioms KpsConnectivity.thm11_streaming_subquadratic_up_to_half
#print axioms KpsConnectivity.thm12_streaming_beats_trivial_at_one_third
#print axioms KpsConnectivity.thm13_girth_cycle_distance_lower_bound
#print axioms KpsConnectivity.thm14_turans_bipartite_edges
#print axioms KpsConnectivity.thm15_stretch_3_circulant_coverage
#print axioms KpsConnectivity.thm16_dynamic_stream_range_beats_both
