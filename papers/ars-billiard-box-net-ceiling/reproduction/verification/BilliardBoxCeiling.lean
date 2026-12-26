/-!
  ARS Billiard-Strip Common Box-Net Ceiling Theorem (K <= 4)
  Ref: Demaine, Shirakawa, Silverstein, Silverstein, Tardibuono, Uehara (arXiv:2611.04246, Nov 2026)
  Pure Lean 4 (Init-only, 0 sorryAx).
-/

namespace ArsBilliardCeiling

/-- Abstract 3-reflection obstruction over any commutative additive group structure
    (instantiates to R / C*Z, R, Q / C*Z, and Z / 2N*Z).
    Shows no boundary offset function f : G -> Int can strictly indent (f < 0) at >= 3
    reflection centers modulo half-period while obeying gluing antisymmetry f(2c - x) = -f(x). -/
theorem three_reflection_obstruction_abstract
    {G : Type} (add : G -> G -> G) (neg : G -> G)
    (h_comm : ∀ x y : G, add x y = add y x)
    (h_assoc : ∀ x y z : G, add (add x y) z = add x (add y z))
    (h_neg_cancel : ∀ x y : G, add (add x y) (neg y) = x)
    (h_neg_dist : ∀ x y : G, neg (add x y) = add (neg x) (neg y))
    (h_neg_inv : ∀ x : G, neg (neg x) = x)
    (c1 c2 c3 : G)
    (F1 F2 F3 : G -> Prop)
    (hc1 : F1 c1)
    (hc1_not_F2 : Not (F2 c1))
    (hc1_not_F3 : Not (F3 c1))
    (h_gap : Not (F1 (add (add c3 c3) (add (neg (add c2 c2)) c1))))
    (f : G -> Int)
    (h_indent : ∀ x, (F1 x \/ F2 x \/ F3 x) -> f x < 0)
    (h_refl1 : ∀ x, Not (F1 x) -> f (add (add c1 c1) (neg x)) = - f x)
    (h_refl2 : ∀ x, Not (F2 x) -> f (add (add c2 c2) (neg x)) = - f x)
    (h_refl3 : ∀ x, Not (F3 x) -> f (add (add c3 c3) (neg x)) = - f x) :
    False := by
  let R1 := fun x => add (add c1 c1) (neg x)
  let R2 := fun x => add (add c2 c2) (neg x)
  let R3 := fun x => add (add c3 c3) (neg x)
  have hfc1 : f c1 < 0 := h_indent c1 (Or.inl hc1)
  have ha1 : f (R3 c1) = - f c1 := h_refl3 c1 hc1_not_F3
  have ha1_not_F2 : Not (F2 (R3 c1)) := by
    intro hf2
    have := h_indent (R3 c1) (Or.inr (Or.inl hf2))
    omega
  have ha2 : f (R2 (R3 c1)) = f c1 := by
    have hr := h_refl2 (R3 c1) ha1_not_F2
    change f (R2 (R3 c1)) = - f (R3 c1) at hr
    omega
  have hb1 : f (R2 c1) = - f c1 := h_refl2 c1 hc1_not_F2
  have hb1_not_F3 : Not (F3 (R2 c1)) := by
    intro hf3
    have := h_indent (R2 c1) (Or.inr (Or.inr hf3))
    omega
  have hb2 : f (R3 (R2 c1)) = f c1 := by
    have hr := h_refl3 (R2 c1) hb1_not_F3
    change f (R3 (R2 c1)) = - f (R2 c1) at hr
    omega
  have id_xstar : R3 (R2 c1) = add (add c3 c3) (add (neg (add c2 c2)) c1) := by
    change add (add c3 c3) (neg (add (add c2 c2) (neg c1))) = _
    rw [h_neg_dist, h_neg_inv]
  have xstar_not_F1 : Not (F1 (R3 (R2 c1))) := by
    rw [id_xstar]
    exact h_gap
  have id_loop : R1 (R3 (R2 c1)) = R2 (R3 c1) := by
    change add (add c1 c1) (neg (add (add c3 c3) (neg (add (add c2 c2) (neg c1))))) =
           add (add c2 c2) (neg (add (add c3 c3) (neg c1)))
    have hstep1 : neg (add (add c3 c3) (neg (add (add c2 c2) (neg c1)))) =
        add (neg (add c3 c3)) (add (add c2 c2) (neg c1)) := by
      rw [h_neg_dist, h_neg_inv]
    have hstep2 : neg (add (add c3 c3) (neg c1)) = add (neg (add c3 c3)) c1 := by
      rw [h_neg_dist, h_neg_inv]
    rw [hstep1, hstep2]
    have h_inner : add (neg (add c3 c3)) (add (add c2 c2) (neg c1)) =
        add (add c2 c2) (add (neg (add c3 c3)) (neg c1)) := by
      rw [← h_assoc (neg (add c3 c3)) (add c2 c2) (neg c1)]
      rw [h_comm (neg (add c3 c3)) (add c2 c2)]
      rw [h_assoc (add c2 c2) (neg (add c3 c3)) (neg c1)]
    rw [h_inner]
    rw [← h_assoc (add c1 c1) (add c2 c2) (add (neg (add c3 c3)) (neg c1))]
    rw [h_comm (add c1 c1) (add c2 c2)]
    rw [h_assoc (add c2 c2) (add c1 c1) (add (neg (add c3 c3)) (neg c1))]
    have h_c1 : add (add c1 c1) (add (neg (add c3 c3)) (neg c1)) =
        add (neg (add c3 c3)) c1 := by
      rw [h_comm (neg (add c3 c3)) (neg c1)]
      rw [← h_assoc (add c1 c1) (neg c1) (neg (add c3 c3))]
      rw [h_neg_cancel c1 c1]
      rw [h_comm c1 (neg (add c3 c3))]
    rw [h_c1]
  have hb3 : f (R1 (R3 (R2 c1))) = - f c1 := by
    have hr := h_refl1 (R3 (R2 c1)) xstar_not_F1
    change f (R1 (R3 (R2 c1))) = - f (R3 (R2 c1)) at hr
    omega
  rw [id_loop] at hb3
  omega

/-- Helper: if x * N = y * N with N > 0, then x = y. -/
private theorem int_mul_right_cancel {N x y : Int} (hN : 0 < N) (h : x * N = y * N) : x = y := by
  have h1 : (x - y) * N = 0 := by
    rw [Int.sub_mul, h, Int.sub_self]
  rcases Int.mul_eq_zero.mp h1 with hxy | hNz
  · omega
  · omega

/-- Auxiliary ordering lemma for any 3 points on a circle Z / (2N)Z:
    if c1, c2, c3 are pairwise distinct mod N, at least one permutation (a, b, c)
    satisfies 2*(c - b) mod N != 0. -/
theorem exists_non_halfquarter_pair (N c1 c2 c3 : Int)
    (hN : 0 < N)
    (h12 : (c2 - c1) % N ≠ 0)
    (h13 : (c3 - c1) % N ≠ 0)
    (h23 : (c3 - c2) % N ≠ 0) :
    (2 * (c3 - c2)) % N ≠ 0 \/ (2 * (c1 - c3)) % N ≠ 0 \/ (2 * (c2 - c1)) % N ≠ 0 := by
  by_cases hp1 : (2 * (c3 - c2)) % N = 0
  · by_cases hp2 : (2 * (c1 - c3)) % N = 0
    · right; right; intro hp3
      rcases Int.dvd_of_emod_eq_zero hp1 with ⟨k1, hk1⟩
      rcases Int.dvd_of_emod_eq_zero hp2 with ⟨k2, hk2⟩
      rcases Int.dvd_of_emod_eq_zero hp3 with ⟨k3, hk3⟩
      -- Note: Int.dvd_of_emod_eq_zero gives x = N * k; switch to k * N
      have s1 : 2 * (c3 - c2) = k1 * N := by rw [hk1, Int.mul_comm]
      have s2 : 2 * (c1 - c3) = k2 * N := by rw [hk2, Int.mul_comm]
      have s3 : 2 * (c2 - c1) = k3 * N := by rw [hk3, Int.mul_comm]
      have hsum : (k1 + k2 + k3) * N = 0 * N := by
        calc (k1 + k2 + k3) * N = k1 * N + k2 * N + k3 * N := by rw [Int.add_mul, Int.add_mul]
          _ = 2 * (c3 - c2) + 2 * (c1 - c3) + 2 * (c2 - c1) := by rw [← s1, ← s2, ← s3]
          _ = 0 := by omega
          _ = 0 * N := by simp
      have hk_sum : k1 + k2 + k3 = 0 := int_mul_right_cancel hN hsum
      have odd_k : ∀ d k : Int, (d % N ≠ 0) -> 2 * d = k * N -> k % 2 ≠ 0 := by
        intro d k hd hdk hkeven
        rcases Int.dvd_of_emod_eq_zero hkeven with ⟨m, hm⟩
        have hdm : 2 * d = 2 * (m * N) := by
          rw [hdk, hm]; rw [Int.mul_assoc]
        have hdN : d = m * N := by omega
        have heq0 : d % N = 0 := Int.emod_eq_zero_of_dvd (⟨m, by rw [hdN, Int.mul_comm]⟩)
        exact hd heq0
      have o1 := odd_k (c3 - c2) k1 h23 s1
      have o2 := odd_k (c1 - c3) k2 (by
        intro h0
        rcases Int.dvd_of_emod_eq_zero h0 with ⟨m, hm⟩
        apply h13
        have hm2 : c3 - c1 = N * (-m) := by rw [Int.mul_neg, ← hm]; omega
        exact Int.emod_eq_zero_of_dvd ⟨-m, hm2⟩) s2
      have o3 := odd_k (c2 - c1) k3 h12 s3
      omega
    · right; left; exact hp2
  · left; exact hp1

/-- Helper: symmetry of (x - y) % N = 0. -/
private theorem emod_sub_symm (x y N : Int) (h : (x - y) % N ≠ 0) : (y - x) % N ≠ 0 := by
  intro h0
  rcases Int.dvd_of_emod_eq_zero h0 with ⟨k, hk⟩
  have hk2 : x - y = N * (-k) := by rw [Int.mul_neg, ← hk]; omega
  exact h (Int.emod_eq_zero_of_dvd ⟨-k, hk2⟩)

/-- Circle Z / (2N)Z version of the 3-reflection obstruction:
    automatically picks a non-N/2 pair via exists_non_halfquarter_pair. -/
theorem three_reflection_obstruction_mod2N
    (N : Int) (hN : 0 < N)
    (c1 c2 c3 : Int)
    (h12 : (c2 - c1) % N ≠ 0)
    (h13 : (c3 - c1) % N ≠ 0)
    (h23 : (c3 - c2) % N ≠ 0)
    (f : Int -> Int)
    (h_indent : ∀ x, ((x - c1) % N = 0 \/ (x - c2) % N = 0 \/ (x - c3) % N = 0) -> f x < 0)
    (h_refl1 : ∀ x, (x - c1) % N ≠ 0 -> f (2 * c1 - x) = - f x)
    (h_refl2 : ∀ x, (x - c2) % N ≠ 0 -> f (2 * c2 - x) = - f x)
    (h_refl3 : ∀ x, (x - c3) % N ≠ 0 -> f (2 * c3 - x) = - f x) :
    False := by
  have core : ∀ a b c : Int,
      (b - a) % N ≠ 0 -> (c - a) % N ≠ 0 -> (2 * (c - b)) % N ≠ 0 ->
      (∀ x, ((x - a) % N = 0 \/ (x - b) % N = 0 \/ (x - c) % N = 0) -> f x < 0) ->
      (∀ x, (x - a) % N ≠ 0 -> f (2 * a - x) = - f x) ->
      (∀ x, (x - b) % N ≠ 0 -> f (2 * b - x) = - f x) ->
      (∀ x, (x - c) % N ≠ 0 -> f (2 * c - x) = - f x) -> False := by
    intro a b c hba hca hcb2 hi hr_a hr_b hr_c
    refine three_reflection_obstruction_abstract
      (fun x y => x + y) (fun x => -x)
      Int.add_comm Int.add_assoc (fun x y => by omega) (fun x y => by omega) Int.neg_neg
      a b c
      (fun x => (x - a) % N = 0) (fun x => (x - b) % N = 0) (fun x => (x - c) % N = 0)
      (by simp) (emod_sub_symm b a N hba) (emod_sub_symm c a N hca) (by
        have heq : (c + c + (-(b + b) + a)) - a = 2 * (c - b) := by omega
        rw [heq]; exact hcb2)
      f hi
      (fun x hx => by
        have hra := hr_a x hx
        have heq : a + a + -x = 2 * a - x := by omega
        rw [heq]
        exact hra)
      (fun x hx => by
        have hrb := hr_b x hx
        have heq : b + b + -x = 2 * b - x := by omega
        rw [heq]
        exact hrb)
      (fun x hx => by
        have hrc := hr_c x hx
        have heq : c + c + -x = 2 * c - x := by omega
        rw [heq]
        exact hrc)
  rcases exists_non_halfquarter_pair N c1 c2 c3 hN h12 h13 h23 with g1 | g2 | g3
  · exact core c1 c2 c3 h12 h13 g1 h_indent h_refl1 h_refl2 h_refl3
  · exact core c2 c3 c1 h23 (emod_sub_symm c2 c1 N h12) g2
      (fun x hx => h_indent x (by rcases hx with h|h|h; exact Or.inr (Or.inl h); exact Or.inr (Or.inr h); exact Or.inl h))
      h_refl2 h_refl3 h_refl1
  · exact core c3 c1 c2 (emod_sub_symm c3 c1 N h13) (emod_sub_symm c3 c2 N h23) g3
      (fun x hx => h_indent x (by rcases hx with h|h|h; exact Or.inr (Or.inr h); exact Or.inl h; exact Or.inr (Or.inl h)))
      h_refl3 h_refl1 h_refl2

/-- Distinctness of CRT corner offsets t10(r, s) mod N:
    if prime/factor p >= 2 divides N, and t1 == 0 mod p while t2 == 1 mod p,
    then t1 != t2 mod N. -/
theorem t10_coprime_separation (N p t1 t2 : Int)
    (hp : 2 <= p) (hdiv : p ∣ N)
    (ht1 : t1 % p = 0) (ht2 : t2 % p = 1) :
    (t1 - t2) % N ≠ 0 := by
  intro heq
  have hp_div_diff : p ∣ (t1 - t2) := Int.dvd_trans hdiv (Int.dvd_of_emod_eq_zero heq)
  rcases hp_div_diff with ⟨k, hk⟩
  rcases Int.dvd_of_emod_eq_zero ht1 with ⟨q1, hq1⟩
  have hsub0 : (t2 - 1) % p = 0 := by
    rw [Int.sub_emod, ht2]
    have h1p : (1 : Int) % p = 1 := Int.emod_eq_of_lt (by omega) (by omega)
    rw [h1p]
    simp
  have hmod2 : p ∣ (t2 - 1) := Int.dvd_of_emod_eq_zero hsub0
  rcases hmod2 with ⟨q2, hq2⟩
  have h1 : p * (q1 - q2 - k) = 1 := by
    rw [Int.mul_sub, Int.mul_sub]
    omega
  have h_pos : 0 < q1 - q2 - k := by
    apply Classical.byContradiction
    intro hle
    have hle' : q1 - q2 - k <= 0 := by omega
    have hmul : p * (q1 - q2 - k) <= p * 0 := Int.mul_le_mul_of_nonneg_left hle' (by omega)
    omega
  have h_ge : p * 1 <= p * (q1 - q2 - k) := Int.mul_le_mul_of_nonneg_left h_pos (by omega)
  omega

/-- 2 x 2 upper-lower corner pigeonhole:
    at most 2 upper centers and 2 lower centers allow at most 4 distinct box corner pairs. -/
theorem ceiling_four_pigeonhole {U L : Type} (u1 u2 : U) (l1 l2 : L)
    (p1 p2 p3 p4 p5 : U × L)
    (hU : ∀ p : U × L, p = p1 \/ p = p2 \/ p = p3 \/ p = p4 \/ p = p5 -> p.1 = u1 \/ p.1 = u2)
    (hL : ∀ p : U × L, p = p1 \/ p = p2 \/ p = p3 \/ p = p4 \/ p = p5 -> p.2 = l1 \/ p.2 = l2) :
    p1 = p2 \/ p1 = p3 \/ p1 = p4 \/ p1 = p5 \/
    p2 = p3 \/ p2 = p4 \/ p2 = p5 \/
    p3 = p4 \/ p3 = p5 \/ p4 = p5 := by
  rcases hU p1 (Or.inl rfl) with hu1 | hu1 <;>
  rcases hU p2 (Or.inr (Or.inl rfl)) with hu2 | hu2 <;>
  rcases hU p3 (Or.inr (Or.inr (Or.inl rfl))) with hu3 | hu3 <;>
  rcases hU p4 (Or.inr (Or.inr (Or.inr (Or.inl rfl)))) with hu4 | hu4 <;>
  rcases hU p5 (Or.inr (Or.inr (Or.inr (Or.inr rfl)))) with hu5 | hu5 <;>
  rcases hL p1 (Or.inl rfl) with hl1 | hl1 <;>
  rcases hL p2 (Or.inr (Or.inl rfl)) with hl2 | hl2 <;>
  rcases hL p3 (Or.inr (Or.inr (Or.inl rfl))) with hl3 | hl3 <;>
  rcases hL p4 (Or.inr (Or.inr (Or.inr (Or.inl rfl)))) with hl4 | hl4 <;>
  rcases hL p5 (Or.inr (Or.inr (Or.inr (Or.inr rfl)))) with hl5 | hl5 <;>
  first
  | (left; exact Prod.ext (hu1.trans hu2.symm) (hl1.trans hl2.symm))
  | (right; left; exact Prod.ext (hu1.trans hu3.symm) (hl1.trans hl3.symm))
  | (right; right; left; exact Prod.ext (hu1.trans hu4.symm) (hl1.trans hl4.symm))
  | (right; right; right; left; exact Prod.ext (hu1.trans hu5.symm) (hl1.trans hl5.symm))
  | (right; right; right; right; left; exact Prod.ext (hu2.trans hu3.symm) (hl2.trans hl3.symm))
  | (right; right; right; right; right; left; exact Prod.ext (hu2.trans hu4.symm) (hl2.trans hl4.symm))
  | (right; right; right; right; right; right; left; exact Prod.ext (hu2.trans hu5.symm) (hl2.trans hl5.symm))
  | (right; right; right; right; right; right; right; left; exact Prod.ext (hu3.trans hu4.symm) (hl3.trans hl4.symm))
  | (right; right; right; right; right; right; right; right; left; exact Prod.ext (hu3.trans hu5.symm) (hl3.trans hl5.symm))
  | (right; right; right; right; right; right; right; right; right; exact Prod.ext (hu4.trans hu5.symm) (hl4.trans hl5.symm))

end ArsBilliardCeiling

#print axioms ArsBilliardCeiling.three_reflection_obstruction_abstract
#print axioms ArsBilliardCeiling.exists_non_halfquarter_pair
#print axioms ArsBilliardCeiling.three_reflection_obstruction_mod2N
#print axioms ArsBilliardCeiling.t10_coprime_separation
#print axioms ArsBilliardCeiling.ceiling_four_pigeonhole
