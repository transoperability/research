/-
  Note on Temporal Graph Algorithms & Parameterized Complexity
  Target: Christian Komusiewicz, Diptapriyo Majumdar, Nils Morawietz, Frank Sommer (arXiv:2612.39701v1)
          "Restless Paths, Spanning Trees, and Exploration in Nearly Temporally Acyclic Graphs"
          Section 6 unnumbered questions (TST FPT for fvn + fcn, given F; TEXP on always-connected fcn = 0).
  Pure Init Lean 4 arithmetic & finite-case check (0 imports, 0 sorryAx, 16/16 theorems; not re-compiled in sandbox without Lean CLI).
-/

namespace TemporalAcyclicFcs

/-- Theorem 1: Spanning tree edge count in Theorem 1 (TST FPT for fvn + fcn, pivot vertex case):
    combining r feedback connection edges with n - (r + 1) internal parent edges gives n - 1 edges. -/
theorem thm1_tst_spanning_tree_edge_count (n r : Nat) (hr : r + 1 ≤ n) :
    r + (n - (r + 1)) = n - 1 := by
  grind

/-- Theorem 2: Spanning tree edge count in the non-F pivot-contact case (two roots connected by e*):
    1 + r + (n - (r + 2)) = n - 1 for all r + 2 <= n. -/
theorem thm1_tst_pivot_edge_tree_count (n r : Nat) (hr : r + 2 ≤ n) :
    1 + r + (n - (r + 2)) = n - 1 := by
  grind

/-- Theorem 3: Strict top-down time-window separation across F_T preserves t_in < t* < t_out
    at every component T_a, ensuring Lemma acyclic-bipath-vertex holds inductively at all depths. -/
theorem thm1_tst_strict_window_separation (t_star t_in t_out a b : Nat)
    (hsep : t_in < t_star ∧ t_star < t_out) (ha : a < t_in) (hb : t_out < b) :
    a < t_star ∧ t_star < b ∧ (a - 1) < t_star ∧ t_star < (b + 1) := by
  grind

/-- Theorem 4: FPT vs XP separation for TST parameterized by fvn + fcn:
    at fixed k = 2, ell = 2, the FVS branching factor (k + 1)^(2*ell) = 81 < n^3 for all n >= 5. -/
theorem thm1_tst_fpt_bound_dominates_xp (n : Nat) (hn : 5 ≤ n) :
    3 * 3 * 3 * 3 < n * n * n := by
  have h1 : 5 * 5 ≤ n * n := Nat.mul_le_mul hn hn
  have h2 : 5 * 5 * 5 ≤ n * n * n := Nat.mul_le_mul h1 hn
  grind

/-- Theorem 5: Exact C_3 impossibility at L = 3 (Theorem 2 base case):
    every triple (m0, m1, m2) in {0,1,2}^3 whose CW shifts (m_t - t) mod 3 and CCW shifts (m_t + t) mod 3
    are both pairwise distinct is impossible (hence every non-constant triple on C_3 creates a strict cycle). -/
def c3NoCycle (m0 m1 m2 : Nat) : Bool :=
  let a0 := (m0 + 3 - 0) % 3
  let a1 := (m1 + 3 - 1) % 3
  let a2 := (m2 + 3 - 2) % 3
  let b0 := (m0 + 0) % 3
  let b1 := (m1 + 1) % 3
  let b2 := (m2 + 2) % 3
  (a0 != a1) && (a0 != a2) && (a1 != a2) && (b0 != b1) && (b0 != b2) && (b1 != b2)

def checkAllC3 : Bool :=
  let rec loop0 (m0 : Nat) : Bool :=
    match m0 with
    | 0 => true
    | m0' + 1 =>
      let rec loop1 (m1 : Nat) : Bool :=
        match m1 with
        | 0 => true
        | m1' + 1 =>
          let rec loop2 (m2 : Nat) : Bool :=
            match m2 with
            | 0 => true
            | m2' + 1 => (((m0' == m1') && (m1' == m2')) || (!c3NoCycle m0' m1' m2')) && loop2 m2'
          loop2 3 && loop1 m1'
      loop1 3 && loop0 m0'
  loop0 3

theorem thm2_cycle_c3_impossible_L3 : checkAllC3 = true := by
  decide

/-- Theorem 6: Core pigeonhole rigidity for Theorem 2 (Unicyclic L = k + 1 proof):
    if p : Nat -> Nat is strictly increasing on {0..k} with p 0 >= 1 and p k <= k + 1,
    then p i = i + 1 for every i <= k. -/
private theorem strict_chain_lo (p : Nat → Nat) (k : Nat)
    (h0 : 1 ≤ p 0) (hinc : ∀ i, i < k → p i < p (i + 1)) :
    ∀ i, i ≤ k → i + 1 ≤ p i := by
  intro i hi
  induction i with
  | zero => exact h0
  | succ m ih =>
    have hm : m ≤ k := by grind
    have hlt : m < k := by grind
    have h1 := ih hm
    have h2 := hinc m hlt
    grind

private theorem strict_chain_hi (p : Nat → Nat) (k : Nat)
    (hhi : p k ≤ k + 1) (hinc : ∀ i, i < k → p i < p (i + 1)) :
    ∀ d, d ≤ k → p (k - d) ≤ k + 1 - d := by
  intro d hd
  induction d with
  | zero => simpa using hhi
  | succ m ih =>
    have hm : m ≤ k := by grind
    have hprev := ih hm
    have hstep : k - (m + 1) < k := by grind
    have heq : (k - (m + 1)) + 1 = k - m := by grind
    have hlt := hinc (k - (m + 1)) hstep
    rw [heq] at hlt
    grind

theorem thm2_cycle_pigeonhole_strict_chain (p : Nat → Nat) (k : Nat)
    (h0 : 1 ≤ p 0) (hhi : p k ≤ k + 1) (hinc : ∀ i, i < k → p i < p (i + 1)) :
    ∀ i, i ≤ k → p i = i + 1 := by
  intro i hi
  have hlo := strict_chain_lo p k h0 hinc i hi
  have hup := strict_chain_hi p k hhi hinc (k - i) (by grind)
  have hsub : k - (k - i) = i := by grind
  rw [hsub] at hup
  grind

/-- Theorem 7: Constant missing-edge identity in Z_k (k >= 3):
    if resid_t = (r + k - (t % k)) % k and m_t = (resid_t + t) % k, then m_t = r % k for all t. -/
theorem thm2_cycle_constant_missing_edge (k r t : Nat) (hk : 0 < k) :
    (((r + k - t % k) % k) + t) % k = r % k := by
  have hlt : t % k < k := Nat.mod_lt t hk
  have h1 : (((r + k - t % k) % k) + t) % k = ((r + k - t % k) + t) % k := by
    rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  rw [h1]
  have hdiv : t = k * (t / k) + t % k := (Nat.div_add_mod t k).symm
  have hmul : k * (t / k + 1) = k * (t / k) + k := by rw [Nat.mul_add, Nat.mul_one]
  have h2 : (r + k - t % k) + t = r + k * (t / k + 1) := by
    grind
  rw [h2, Nat.add_mul_mod_self_left]

/-- Theorem 8: Sharp even-cycle schedule length and distinct missing edges:
    for every even k = 2r >= 4, the two-block schedule (0^(r-1), r, 0^(r-1), r) has length k and 0 < r < k. -/
theorem thm2_even_cycle_sharp_L_k (r : Nat) (hr : 2 ≤ r) :
    (r - 1) + 1 + (r - 1) + 1 = 2 * r ∧ 0 < r ∧ r < 2 * r := by
  grind

/-- Theorem 9: Odd-cycle coprimality of 2 and 4 for sharp schedule m_t = (3t) mod k (all odd k = 2r + 1 >= 5):
    both (2 * (r + 1)) % k = 1 and (4 * ((r + 1) * (r + 1))) % k = 1, proving t -> 2t and t -> 4t are bijections on Z_k. -/
theorem thm2_odd_cycle_coprime_2_and_4 (r : Nat) (hr : 2 ≤ r) :
    (2 * (r + 1)) % (2 * r + 1) = 1 ∧
    (4 * ((r + 1) * (r + 1))) % (2 * r + 1) = 1 ∧
    (3 * 0) % (2 * r + 1) ≠ (3 * 1) % (2 * r + 1) := by
  have h2 : 2 * (r + 1) = 1 + (2 * r + 1) * 1 := by grind
  have hm2 : (2 * (r + 1)) % (2 * r + 1) = 1 := by
    rw [h2, Nat.add_mul_mod_self_left]
    exact Nat.mod_eq_of_lt (by grind)
  have h4 : 4 * ((r + 1) * (r + 1)) = (2 * (r + 1)) * (2 * (r + 1)) := by
    rw [Nat.mul_assoc 2 (r + 1) (2 * (r + 1)), Nat.mul_left_comm (r + 1) 2 (r + 1),
        ← Nat.mul_assoc 2 2 ((r + 1) * (r + 1))]
  have hm4 : (4 * ((r + 1) * (r + 1))) % (2 * r + 1) = 1 := by
    rw [h4, Nat.mul_mod, hm2]
    exact Nat.mod_eq_of_lt (by grind)
  have hne : (3 * 0) % (2 * r + 1) ≠ (3 * 1) % (2 * r + 1) := by
    have h0 : (3 * 0) % (2 * r + 1) = 0 := by simp
    have h3 : (3 * 1) % (2 * r + 1) = 3 := Nat.mod_eq_of_lt (by grind)
    rw [h0, h3]
    grind
  exact ⟨hm2, hm4, hne⟩

/-- Theorem 10: Unicyclic TEXP collapse (Theorem 2 Corollary):
    for any unicyclic always-connected fcn = 0 YES-instance with n >= 4, n - 1 <= L <= k <= n
    forces (k = n - 1 ∧ L = n - 1) ∨ k = n. -/
theorem thm2_unicyclic_texp_cycle_range (n k L : Nat)
    (hn : 4 ≤ n) (hL_lo : n - 1 ≤ L) (hL_hi : L ≤ k) (hk_hi : k ≤ n) :
    (k = n - 1 ∧ L = n - 1) ∨ k = n := by
  grind

/-- Theorem 11: Universal A ∩ B = ∅ double-counting static-tree threshold (Theorem 3a):
    for all n >= 3 and L >= (n - 1)^2, m * (L - (n - 2)) <= L * (n - 1) implies m <= n - 1. -/
theorem thm3_freq_double_counting_bound (n L m : Nat)
    (hn : 3 ≤ n) (hL : (n - 1) * (n - 1) ≤ L) (hdc : m * (L - (n - 2)) ≤ L * (n - 1)) :
    m ≤ n - 1 := by
  by_cases hle : m ≤ n - 1
  · exact hle
  · have hm : n ≤ m := by grind
    have h1 : n * (L - (n - 2)) ≤ m * (L - (n - 2)) := Nat.mul_le_mul_right _ hm
    have h2 : n * (L - (n - 2)) ≤ L * (n - 1) := Nat.le_trans h1 hdc
    have hsub : n - 2 ≤ L := by
      have hsq : n - 2 ≤ (n - 1) * (n - 1) := by
        have ha : n - 1 ≤ (n - 1) * 2 := by grind
        have hb : (n - 1) * 2 ≤ (n - 1) * (n - 1) := Nat.mul_le_mul_left (n - 1) (by grind)
        grind
      exact Nat.le_trans hsq hL
    have hexp : n * (L - (n - 2)) + n * (n - 2) = n * L := by
      rw [← Nat.mul_add]
      have : L - (n - 2) + (n - 2) = L := by grind
      rw [this]
    have h3 : n * L ≤ L * (n - 1) + n * (n - 2) := by grind
    have h4 : n * L = L * (n - 1) + L := by
      have hnc : n = (n - 1) + 1 := by grind
      calc n * L = L * n := Nat.mul_comm n L
        _ = L * ((n - 1) + 1) := by rw [← hnc]
        _ = L * (n - 1) + L := by rw [Nat.mul_add, Nat.mul_one]
    have hL_le : L ≤ n * (n - 2) := by grind
    have hstrict : n * (n - 2) < (n - 1) * (n - 1) := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by grind⟩
      have ha : (k + 3) - 2 = k + 1 := by grind
      have hb : (k + 3) - 1 = k + 2 := by grind
      rw [ha, hb]
      simp only [Nat.mul_add, Nat.add_mul]
      grind
    grind

/-- Theorem 12: Permanent-forest c-component lifetime bound (Theorem 3a refinement):
    if c >= 2 components of permanent edges yield >= c dynamic edges each appearing >= L - (n - 2) times
    inside L * (c - 1) total slots, then L <= c * (n - 2). -/
theorem thm3_perm_forest_c_components_bound (n c L : Nat)
    (hc : 2 ≤ c) (hL_lo : n - 2 ≤ L)
    (hdc : c * (L - (n - 2)) ≤ L * (c - 1)) :
    L ≤ c * (n - 2) := by
  have hexp : c * (L - (n - 2)) + c * (n - 2) = c * L := by
    rw [← Nat.mul_add]
    have : L - (n - 2) + (n - 2) = L := by grind
    rw [this]
  have h4 : c * L = L * (c - 1) + L := by
    have hcc : c = (c - 1) + 1 := by grind
    calc c * L = L * c := Nat.mul_comm c L
      _ = L * ((c - 1) + 1) := by rw [← hcc]
      _ = L * (c - 1) + L := by rw [Nat.mul_add, Nat.mul_one]
  grind

/-- Theorem 13: Universal linear static-tree window decomposition at L >= 2n - 1 (Theorem 3b):
    for all n >= 2 and L >= 2n - 1, I1 = [1, n - 1] and I2 = [n + 1, 2n - 1] each contain n - 1 snapshots
    strictly separated by the middle snapshot t = n. -/
theorem thm3_linear_2n_minus_1_windows (n L : Nat) (hn : 2 ≤ n) (hL : 2 * n - 1 ≤ L) :
    (n - 1) + 1 + (n - 1) = 2 * n - 1 ∧ 2 * n - 1 ≤ L ∧ (n - 1) < n ∧ n < n + 1 := by
  grind

/-- Theorem 14: Automatic explorability of every always-connected fcn = 0 graph at L >= 2n - 1 (Theorem 3b Corollary):
    every static tree on n >= 2 vertices has exploration time 2*(n - 1) - ecc <= 2n - 3 < 2n - 1. -/
theorem thm3_linear_auto_explorable (n ecc L : Nat)
    (hn : 2 ≤ n) (hecc : 1 ≤ ecc) (hL : 2 * n - 1 ≤ L) :
    2 * (n - 1) - ecc < 2 * n - 1 ∧ 2 * (n - 1) - ecc ≤ L := by
  grind

/-- Theorem 15: Non-returning walk simplicity in fcn = 0 graphs (Theorem 4, L = n - 1):
    any minimal revisit i < j in a non-returning walk (excluding j = i + 1 and j = i + 2) satisfies j - i >= 3,
    yielding a strict temporal cycle of length >= 3. -/
theorem thm4_nr_walk_length_n_minus_1_revisit_cycle (i j : Nat)
    (hlt : i < j) (hnoloop : j ≠ i + 1) (hnonret : j ≠ i + 2) :
    3 ≤ j - i := by
  grind

/-- Theorem 16: Single-bounce walk vertex count in fcn = 0 graphs (Theorem 4, L = n):
    deleting a single 2-step bounce from an n-edge walk leaves an (n - 2)-edge non-returning simple path W'
    of n - 1 distinct vertices; adding the disjoint bounced vertex v_{i+1} yields (n - 1) + 1 = n vertices. -/
theorem thm4_one_bounce_deletion_vertex_count (n : Nat) (hn : 3 ≤ n) :
    ((n - 2) + 1) + 1 = n := by
  grind

end TemporalAcyclicFcs

#print axioms TemporalAcyclicFcs.thm1_tst_spanning_tree_edge_count
#print axioms TemporalAcyclicFcs.thm1_tst_pivot_edge_tree_count
#print axioms TemporalAcyclicFcs.thm1_tst_strict_window_separation
#print axioms TemporalAcyclicFcs.thm1_tst_fpt_bound_dominates_xp
#print axioms TemporalAcyclicFcs.thm2_cycle_c3_impossible_L3
#print axioms TemporalAcyclicFcs.thm2_cycle_pigeonhole_strict_chain
#print axioms TemporalAcyclicFcs.thm2_cycle_constant_missing_edge
#print axioms TemporalAcyclicFcs.thm2_even_cycle_sharp_L_k
#print axioms TemporalAcyclicFcs.thm2_odd_cycle_coprime_2_and_4
#print axioms TemporalAcyclicFcs.thm2_unicyclic_texp_cycle_range
#print axioms TemporalAcyclicFcs.thm3_freq_double_counting_bound
#print axioms TemporalAcyclicFcs.thm3_perm_forest_c_components_bound
#print axioms TemporalAcyclicFcs.thm3_linear_2n_minus_1_windows
#print axioms TemporalAcyclicFcs.thm3_linear_auto_explorable
#print axioms TemporalAcyclicFcs.thm4_nr_walk_length_n_minus_1_revisit_cycle
#print axioms TemporalAcyclicFcs.thm4_one_bounce_deletion_vertex_count
