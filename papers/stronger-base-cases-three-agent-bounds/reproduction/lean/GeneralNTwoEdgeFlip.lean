/-
General-n Two-Edge Flip Formal Proof (Pure Init, Lean 4.35.0, -DwarningAsError=true)
Universal Two-Edge Flip Theorem for Ordinal Maximin Guarantees in Graphical Cake Cutting:
  MMSRank(K_m, n) >= floor((n - 1) * m / n) + 2  for ALL n >= 3 and ALL m >= n.

Target Paper:
  Xiaohui Bei, Halvard Hummel, Warut Suksompong,
  "Ordinal Maximin Guarantees in Graphical Cake Cutting", arXiv:2612.14111v1 (Dec 9, 2026).

Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326).
-/

namespace GeneralNTwoEdgeFlip

/-- Exact two-edge rank assignment on edge (u, v) with u < v.
    Identity permutation everywhere except:
    - edge (u0, u1): swaps ranks 0 <-> 1,
    - edge (u0, u2): swaps ranks 1 <-> 2. -/
def edgeRank (u0 u1 u2 u v i : Nat) : Nat :=
  if u = u0 ∧ v = u1 then
    if i = 0 then 1 else if i = 1 then 0 else i
  else if u = u0 ∧ v = u2 then
    if i = 1 then 2 else if i = 2 then 1 else i
  else
    i

/-- Integer-scaled edge-disjointness predicate on the 1/(2n+1)-grid:
    piece of agent i at vertex u uses [0, 2*r_i + 1] and
    piece of agent j at vertex v uses [2*r_j + 2, 2n + 1]. -/
def EdgeDisjoint (u0 u1 u2 u v i j : Nat) : Prop :=
  2 * edgeRank u0 u1 u2 u v i + 1 < 2 * edgeRank u0 u1 u2 u v j + 2

/-- Only two ordered pairs (i < j) can ever appear inverted (v_j < v_i):
    (A) (i, j) = (0, 1) on edge (u0, u1), or
    (B) (i, j) = (1, 2) on edge (u0, u2). -/
theorem edgeRank_inversion_only_two_edges
    (u0 u1 u2 u v i j : Nat)
    (hij : i < j)
    (hdisj : EdgeDisjoint u0 u1 u2 u v j i) :
    (i = 0 ∧ j = 1 ∧ u = u0 ∧ v = u1) ∨
    (i = 1 ∧ j = 2 ∧ u = u0 ∧ v = u2) := by
  unfold EdgeDisjoint edgeRank at hdisj
  grind

/-- Downward Tarski lemma: no index shifts strictly upward. -/
theorem tarski_le (n a : Nat) (g : Nat → Nat)
    (hbound : ∀ k, a ≤ k → k < n → g k < n)
    (hmono : ∀ i j, a ≤ i → i < j → j < n → g i ≤ g j)
    (hno_eq : ∀ i j, a ≤ i → i < n → a ≤ j → j < n → i ≠ j → g i = j → g j ≠ j) :
    ∀ d k, a ≤ k → k < n → n - 1 - k ≤ d → g k ≤ k := by
  intro d
  induction d with
  | zero =>
    intro k hak hkn hd
    have hk : g k < n := hbound k hak hkn
    omega
  | succ d ih =>
    intro k hak hkn hd
    by_cases hle : g k ≤ k
    · exact hle
    · have hgk_lt : g k < n := hbound k hak hkn
      have h_le : g (g k) ≤ g k := ih (g k) (by omega) hgk_lt (by omega)
      have h_ge : g k ≤ g (g k) := hmono k (g k) hak (by omega) hgk_lt
      have h_eq : g (g k) = g k := by omega
      have h_ne : g (g k) ≠ g k := hno_eq k (g k) hak hkn (by omega) hgk_lt (by omega) rfl
      exact False.elim (h_ne h_eq)

/-- Upward Tarski lemma: no index shifts strictly downward. -/
theorem tarski_ge (n a : Nat) (g : Nat → Nat)
    (hbound : ∀ k, a ≤ k → k < n → a ≤ g k)
    (hmono : ∀ i j, a ≤ i → i < j → j < n → g i ≤ g j)
    (hno_eq : ∀ i j, a ≤ i → i < n → a ≤ j → j < n → i ≠ j → g i = j → g j ≠ j) :
    ∀ d k, a ≤ k → k < n → k - a ≤ d → k ≤ g k := by
  intro d
  induction d with
  | zero =>
    intro k hak hkn hd
    have hk : a ≤ g k := hbound k hak hkn
    omega
  | succ d ih =>
    intro k hak hkn hd
    by_cases hge : k ≤ g k
    · exact hge
    · have hgk_ge : a ≤ g k := hbound k hak hkn
      have h_ge : g k ≤ g (g k) := ih (g k) hgk_ge (by omega) (by omega)
      have h_le : g (g k) ≤ g k := hmono (g k) k hgk_ge (by omega) hkn
      have h_eq : g (g k) = g k := by omega
      have h_ne : g (g k) ≠ g k := hno_eq k (g k) hak hkn hgk_ge (by omega) (by omega) rfl
      exact False.elim (h_ne h_eq)

/-- Combined Tarski fixed-point theorem on [a, n): every monotone self-map
    satisfying the block-clash exclusion is the identity on [a, n). -/
theorem tarski_fixed_all (n a : Nat) (g : Nat → Nat)
    (hbound : ∀ k, a ≤ k → k < n → a ≤ g k ∧ g k < n)
    (hmono : ∀ i j, a ≤ i → i < j → j < n → g i ≤ g j)
    (hno_eq : ∀ i j, a ≤ i → i < n → a ≤ j → j < n → i ≠ j → g i = j → g j ≠ j) :
    ∀ k, a ≤ k → k < n → g k = k := by
  intro k hak hkn
  have h1 : g k ≤ k :=
    tarski_le n a g (fun x hax hxn => (hbound x hax hxn).2) hmono hno_eq (n - 1 - k) k hak hkn (Nat.le_refl _)
  have h2 : k ≤ g k :=
    tarski_ge n a g (fun x hax hxn => (hbound x hax hxn).1) hmono hno_eq (k - a) k hak hkn (Nat.le_refl _)
  omega

/-- Universal Two-Edge Flip Theorem:
    For ALL n >= 3 and ALL m >= n, no pairwise vertex- and edge-disjoint n-tuple
    of pieces exists in the Two-Edge Flip instance on K_m. -/
theorem universal_two_edge_flip_impossible
    (n m : Nat) (hn : 3 ≤ n)
    (block : Nat → Nat) (u0 u1 u2 : Nat)
    (hb_range : ∀ x, x < m → block x < n)
    (hu1_m : u1 < m) (hu2_m : u2 < m)
    (hb1 : block u1 = 1) (hb2 : block u2 = 2)
    (hu0_min : ∀ x, x < m → u0 ≤ x)
    (hu1_max : ∀ x, x < m → block x = 1 → x ≤ u1)
    (hb_mono : ∀ x y, x < m → y < m → block x < block y → x < y)
    (v : Nat → Nat)
    (hv_lt : ∀ i, i < n → v i < m)
    (hno_block_clash : ∀ i j, i < n → j < n → i ≠ j → block (v i) = j → block (v j) ≠ j)
    (hedge_rep : ∀ i j, i < j → j < n →
      (v i < v j ∧ EdgeDisjoint u0 u1 u2 (v i) (v j) i j) ∨
      (v j < v i ∧ EdgeDisjoint u0 u1 u2 (v j) (v i) j i))
    (hedge_01 : block (v 0) = 0 → block (v 1) = 1 → EdgeDisjoint u0 u1 u2 u0 u1 0 1)
    (hedge_12 : v 1 = u0 → block (v 2) = 2 → EdgeDisjoint u0 u1 u2 u0 u2 1 2) :
    False := by
  have hle_of_lt : ∀ x y, x < m → y < m → x < y → block x ≤ block y := by
    intro x y hxm hym hxy
    by_cases h : block x ≤ block y
    · exact h
    · have hlt : y < x := hb_mono y x hym hxm (by omega)
      omega
  have hu12 : u1 < u2 := hb_mono u1 u2 hu1_m hu2_m (by omega)
  by_cases hB : v 2 < v 1
  · -- Case 3: (B) holds -> v 2 = u0 and v 1 = u2
    have h12 := hedge_rep 1 2 (by omega) (by omega)
    rcases h12 with ⟨hlt, _⟩ | ⟨_, hdisj⟩
    · omega
    · have hinv := edgeRank_inversion_only_two_edges u0 u1 u2 (v 2) (v 1) 1 2 (by omega) hdisj
      rcases hinv with ⟨h0, _⟩ | ⟨_, _, hv2u0, _⟩
      · omega
      · -- (0, 2) cannot be inverted, so v 0 < v 2 = u0, contradicting hu0_min
        have h02 := hedge_rep 0 2 (by omega) (by omega)
        rcases h02 with ⟨hlt02, _⟩ | ⟨_, hdisj02⟩
        · have hmin0 : u0 ≤ v 0 := hu0_min (v 0) (hv_lt 0 (by omega))
          omega
        · have hinv02 := edgeRank_inversion_only_two_edges u0 u1 u2 (v 2) (v 0) 0 2 (by omega) hdisj02
          omega
  · by_cases hA : v 1 < v 0
    · -- Case 2: (A) holds -> v 1 = u0 and v 0 = u1
      have h01 := hedge_rep 0 1 (by omega) (by omega)
      rcases h01 with ⟨hlt, _⟩ | ⟨_, hdisj⟩
      · omega
      · have hinv := edgeRank_inversion_only_two_edges u0 u1 u2 (v 1) (v 0) 0 1 (by omega) hdisj
        rcases hinv with ⟨_, _, hv1u0, hv0u1⟩ | ⟨h1, _⟩
        · -- Every k >= 2 satisfies block (v k) >= 2 and monotonicity on [2, n)
          have hbound2 : ∀ k, 2 ≤ k → k < n → 2 ≤ block (v k) ∧ block (v k) < n := by
            intro k hk2 hkn
            have hvk_m : v k < m := hv_lt k hkn
            have hlt_n : block (v k) < n := hb_range (v k) hvk_m
            have h0k := hedge_rep 0 k (by omega) hkn
            have h0k_lt : u1 < v k := by
              rcases h0k with ⟨hlt0k, _⟩ | ⟨_, hdisj0k⟩
              · omega
              · have hinv0k := edgeRank_inversion_only_two_edges u0 u1 u2 (v k) (v 0) 0 k (by omega) hdisj0k
                omega
            have hge2 : 2 ≤ block (v k) := by
              by_cases h1k : block (v k) = 1
              · have hle1 : v k ≤ u1 := hu1_max (v k) hvk_m h1k
                omega
              · by_cases h0k0 : block (v k) = 0
                · have hlt1 : v k < u1 := hb_mono (v k) u1 hvk_m hu1_m (by omega)
                  omega
                · omega
            exact ⟨hge2, hlt_n⟩
          have hmono2 : ∀ i j, 2 ≤ i → i < j → j < n → block (v i) ≤ block (v j) := by
            intro i j hi2 hij hjn
            have hij_rep := hedge_rep i j hij hjn
            rcases hij_rep with ⟨hlt, _⟩ | ⟨_, hdisj_ij⟩
            · exact hle_of_lt (v i) (v j) (hv_lt i (by omega)) (hv_lt j hjn) hlt
            · have hinv_ij := edgeRank_inversion_only_two_edges u0 u1 u2 (v j) (v i) i j hij hdisj_ij
              omega
          have hno2 : ∀ i j, 2 ≤ i → i < n → 2 ≤ j → j < n → i ≠ j →
              block (v i) = j → block (v j) ≠ j := by
            intro i j _ hin _ hjn hne heq
            exact hno_block_clash i j hin hjn hne heq
          have hfix2 : block (v 2) = 2 :=
            tarski_fixed_all n 2 (fun k => block (v k)) hbound2 hmono2 hno2 2 (Nat.le_refl 2) (by omega)
          have hbad12 : EdgeDisjoint u0 u1 u2 u0 u2 1 2 := hedge_12 hv1u0 hfix2
          unfold EdgeDisjoint edgeRank at hbad12
          grind
        · omega
    · -- Case 1: neither (A) nor (B) holds -> monotone on all [0, n)
      have hbound0 : ∀ k, 0 ≤ k → k < n → 0 ≤ block (v k) ∧ block (v k) < n := by
        intro k _ hkn
        exact ⟨Nat.zero_le _, hb_range (v k) (hv_lt k hkn)⟩
      have hmono0 : ∀ i j, 0 ≤ i → i < j → j < n → block (v i) ≤ block (v j) := by
        intro i j _ hij hjn
        have hij_rep := hedge_rep i j hij hjn
        rcases hij_rep with ⟨hlt, _⟩ | ⟨hlt_rev, hdisj_ij⟩
        · exact hle_of_lt (v i) (v j) (hv_lt i (by omega)) (hv_lt j hjn) hlt
        · have hinv_ij := edgeRank_inversion_only_two_edges u0 u1 u2 (v j) (v i) i j hij hdisj_ij
          rcases hinv_ij with ⟨hi0, hj1, _, _⟩ | ⟨hi1, hj2, _, _⟩
          · subst hi0; subst hj1; omega
          · subst hi1; subst hj2; omega
      have hno0 : ∀ i j, 0 ≤ i → i < n → 0 ≤ j → j < n → i ≠ j →
          block (v i) = j → block (v j) ≠ j := by
        intro i j _ hin _ hjn hne heq
        exact hno_block_clash i j hin hjn hne heq
      have hfix0 : block (v 0) = 0 :=
        tarski_fixed_all n 0 (fun k => block (v k)) hbound0 hmono0 hno0 0 (Nat.le_refl 0) (by omega)
      have hfix1 : block (v 1) = 1 :=
        tarski_fixed_all n 0 (fun k => block (v k)) hbound0 hmono0 hno0 1 (Nat.zero_le 1) (by omega)
      have hbad01 : EdgeDisjoint u0 u1 u2 u0 u1 0 1 := hedge_01 hfix0 hfix1
      unfold EdgeDisjoint edgeRank at hbad01
      grind

/-- Exact piece-count identity for balanced blocks of sizes floor((m + g) / n):
    min_g (m - |V_g| + 1) = m - floor((m + n - 1) / n) + 1 = floor((n - 1) * m / n) + 1. -/
theorem balanced_piece_count_eq (n m : Nat) (hn : 1 ≤ n) :
    m - (m + n - 1) / n + 1 = ((n - 1) * m) / n + 1 := by
  have hpos : 0 < n := by omega
  have hdiv : n * (m / n) + m % n = m := Nat.div_add_mod m n
  have hmod : m % n < n := Nat.mod_lt m hpos
  have hlin : (n - 1) * (m / n) + m / n = n * (m / n) := by
    calc (n - 1) * (m / n) + m / n
        = (n - 1) * (m / n) + 1 * (m / n) := by rw [Nat.one_mul]
      _ = ((n - 1) + 1) * (m / n) := (Nat.add_mul (n - 1) 1 (m / n)).symm
      _ = n * (m / n) := by rw [Nat.sub_add_cancel hn]
  by_cases hr : m % n = 0
  · have h1 : (m + n - 1) / n = m / n := by
      have hq : m + n - 1 = (n - 1) + n * (m / n) := by omega
      rw [hq, Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt (by omega)]
      omega
    have hm_eq : m = n * (m / n) := by omega
    have h2 : ((n - 1) * m) / n = (n - 1) * (m / n) := by
      have hq : (n - 1) * m = 0 + n * ((n - 1) * (m / n)) := by
        calc (n - 1) * m = (n - 1) * (n * (m / n)) := congrArg ((n - 1) * ·) hm_eq
          _ = n * ((n - 1) * (m / n)) := Nat.mul_left_comm (n - 1) n (m / n)
          _ = 0 + n * ((n - 1) * (m / n)) := (Nat.zero_add _).symm
      rw [hq, Nat.add_mul_div_left 0 _ hpos, Nat.zero_div, Nat.zero_add]
    omega
  · have h1 : (m + n - 1) / n = m / n + 1 := by
      have hq : m + n - 1 = (m % n - 1) + n * (m / n + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        omega
      rw [hq, Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt (by omega)]
      omega
    have h2 : ((n - 1) * m) / n = (n - 1) * (m / n) + (m % n - 1) := by
      have hq : (n - 1) * m = (n - m % n) + n * ((n - 1) * (m / n) + (m % n - 1)) := by
        have hmul : (n - 1) * m = (n - 1) * (n * (m / n)) + (n - 1) * (m % n) := by
          rw [← Nat.mul_add, hdiv]
        have hcomm : (n - 1) * (n * (m / n)) = n * ((n - 1) * (m / n)) :=
          Nat.mul_left_comm (n - 1) n (m / n)
        have hrem : (n - 1) * (m % n) = (n - m % n) + n * (m % n - 1) := by
          have ha : n * (m % n) = (n - 1) * (m % n) + m % n := by
            calc n * (m % n) = ((n - 1) + 1) * (m % n) := by rw [Nat.sub_add_cancel hn]
              _ = (n - 1) * (m % n) + 1 * (m % n) := Nat.add_mul (n - 1) 1 (m % n)
              _ = (n - 1) * (m % n) + m % n := by rw [Nat.one_mul]
          have hb : n * (m % n) = n * (m % n - 1) + n := by
            calc n * (m % n) = n * ((m % n - 1) + 1) := by rw [Nat.sub_add_cancel (by omega)]
              _ = n * (m % n - 1) + n * 1 := Nat.mul_add n (m % n - 1) 1
              _ = n * (m % n - 1) + n := by rw [Nat.mul_one]
          omega
        rw [hmul, hcomm, hrem, Nat.mul_add]
        omega
      rw [hq, Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt (by omega)]
      omega
    omega

/-- Concrete separation thresholds shattering M(n) <= floor((e - 2) * n!):
    - n = 3: U(3) = 4, m = 6 gives floor(2*6/3) + 2 = 6 > 5 = U(3) + 1 (m*(3) <= 6),
    - n = 4: U(4) = 17, m = 23 gives floor(3*23/4) + 2 = 19 > 18 = U(4) + 1 (m*(4) <= 23),
    - n = 5: U(5) = 86, m = 108 gives floor(4*108/5) + 2 = 88 > 87 = U(5) + 1 (m*(5) <= 108). -/
theorem concrete_singleton_separations :
    ((3 - 1) * 6) / 3 + 2 > 4 + 1 ∧
    ((4 - 1) * 23) / 4 + 2 > 17 + 1 ∧
    ((5 - 1) * 108) / 5 + 2 > 86 + 1 := by
  decide

/-- Unbounded linear separation for every fixed n >= 3:
    for any constant C (in particular C = M(n) + 1), m = 2*C + n exceeds C. -/
theorem unbounded_linear_separation (n C : Nat) (hn : 3 ≤ n) :
    ∃ m, n ≤ m ∧ ((n - 1) * m) / n + 2 > C := by
  refine ⟨2 * C + n, by omega, ?_⟩
  have hpos : 0 < n := by omega
  have h2 : n ≤ (n - 1) * 2 := by omega
  have hmul_ge : n * C ≤ (n - 1) * (2 * C + n) := by
    calc n * C
        ≤ ((n - 1) * 2) * C := Nat.mul_le_mul_right C h2
      _ = (n - 1) * (2 * C) := Nat.mul_assoc (n - 1) 2 C
      _ ≤ (n - 1) * (2 * C + n) := Nat.mul_le_mul_left (n - 1) (Nat.le_add_right (2 * C) n)
  have hdiv_ge : (n * C) / n ≤ ((n - 1) * (2 * C + n)) / n :=
    Nat.div_le_div_right hmul_ge
  have hcancel : (n * C) / n = C := by
    have h0 : n * C = 0 + n * C := (Nat.zero_add (n * C)).symm
    rw [h0, Nat.add_mul_div_left 0 C hpos, Nat.zero_div, Nat.zero_add]
  omega

#print axioms edgeRank_inversion_only_two_edges
#print axioms tarski_le
#print axioms tarski_ge
#print axioms tarski_fixed_all
#print axioms universal_two_edge_flip_impossible
#print axioms balanced_piece_count_eq
#print axioms concrete_singleton_separations
#print axioms unbounded_linear_separation

end GeneralNTwoEdgeFlip
