-- Pure Lean 4.35.0 Formalization (Init only; zero Mathlib, zero external axioms)
-- Target: antikythera-jupiter-period (Freeth et al., Scientific Reports 11:5821, 2021, Supp. S3)

/-- Theorem 1: Exact FCI shared-prime anchors (Saturn/Mars gcd=7, Venus/Mercury gcd=17). -/
theorem superior_inferior_gcd_anchors :
    Nat.gcd 427 133 = 7 ∧ Nat.gcd 289 1513 = 17 := by
  decide

private theorem coprime_11_of_lt100 (x : Nat) (hx : x < 100) (hnd : ¬ (11 ∣ x)) :
    Nat.Coprime 11 x := by
  have hmod : x % 11 ≠ 0 := fun hm => hnd (Nat.dvd_of_mod_eq_zero hm)
  have hcheck : ∀ f : Fin 100, f.val % 11 ≠ 0 → Nat.gcd 11 f.val = 1 := by decide
  exact hcheck ⟨x, hx⟩ hmod

private theorem coprime_71_of_lt100 (x : Nat) (hx0 : 0 < x) (hx : x < 100) (hne : x ≠ 71) :
    Nat.Coprime 71 x := by
  have hcheck : ∀ f : Fin 100, 0 < f.val → f.val ≠ 71 → Nat.gcd 71 f.val = 1 := by decide
  exact hcheck ⟨x, hx⟩ hx0 hne

private theorem coprime_83_of_lt100 (x : Nat) (hx0 : 0 < x) (hx : x < 100) (hne : x ≠ 83) :
    Nat.Coprime 83 x := by
  have hcheck : ∀ f : Fin 100, 0 < f.val → f.val ≠ 83 → Nat.gcd 83 f.val = 1 := by decide
  exact hcheck ⟨x, hx⟩ hx0 hne

private theorem dvd_4862_lt100_impossible (a b : Nat)
    (ha0 : 0 < a) (ha : a < 100) (hb0 : 0 < b) (hb : b < 100)
    (hd : 4862 ∣ a * b) : False := by
  rcases hd with ⟨m, hm⟩
  have hm_pos : 0 < m := by
    by_cases h0 : m = 0
    · subst h0; have : a * b > 0 := Nat.mul_pos ha0 hb0; omega
    · omega
  have hmax : a * b < 10000 := by
    have : a ≤ 99 := by omega
    have : b ≤ 99 := by omega
    have h99 : a * b ≤ 99 * 99 := Nat.mul_le_mul ‹a ≤ 99› ‹b ≤ 99›
    omega
  have hm_le : m = 1 ∨ m = 2 := by omega
  have hdvd_a : a ∣ a * b := ⟨b, rfl⟩
  have hdvd_b : b ∣ a * b := ⟨a, Nat.mul_comm a b⟩
  rcases hm_le with rfl | rfl
  · have ha_le : a ≤ 34 := by
      have hchk : ∀ f : Fin 100, 0 < f.val → 4862 % f.val = 0 → f.val ≤ 34 := by decide
      have : 4862 % a = 0 := Nat.mod_eq_zero_of_dvd (by rw [show (4862 : Nat) = 4862 * 1 from rfl, ← hm]; exact hdvd_a)
      exact hchk ⟨a, ha⟩ ha0 this
    have hb_le : b ≤ 34 := by
      have hchk : ∀ f : Fin 100, 0 < f.val → 4862 % f.val = 0 → f.val ≤ 34 := by decide
      have : 4862 % b = 0 := Nat.mod_eq_zero_of_dvd (by rw [show (4862 : Nat) = 4862 * 1 from rfl, ← hm]; exact hdvd_b)
      exact hchk ⟨b, hb⟩ hb0 this
    have hprod : a * b ≤ 34 * 34 := Nat.mul_le_mul ha_le hb_le
    omega
  · have ha_le : a ≤ 68 := by
      have hchk : ∀ f : Fin 100, 0 < f.val → 9724 % f.val = 0 → f.val ≤ 68 := by decide
      have : 9724 % a = 0 := Nat.mod_eq_zero_of_dvd (by rw [show 9724 = 4862 * 2 from rfl, ← hm]; exact hdvd_a)
      exact hchk ⟨a, ha⟩ ha0 this
    have hb_le : b ≤ 68 := by
      have hchk : ∀ f : Fin 100, 0 < f.val → 9724 % f.val = 0 → f.val ≤ 68 := by decide
      have : 9724 % b = 0 := Nat.mod_eq_zero_of_dvd (by rw [show 9724 = 4862 * 2 from rfl, ← hm]; exact hdvd_b)
      exact hchk ⟨b, hb⟩ hb0 this
    have hprod : a * b ≤ 68 * 68 := Nat.mul_le_mul ha_le hb_le
    omega

/-- Theorem 2 (Lean 4 Upgrade of Freeth Discussion S3):
    No 4-gear realization of Jupiter (847, 925) with gears < 100 can share a fixed gear gf < 100
    with any 4-gear realization of Saturn (427, 442). -/
theorem jupiter_847_925_saturn_impossible
    (gf gs g1 g2 sgs sg1 sg2 : Nat)
    (hgf : gf < 100)
    (hgs0 : 0 < gs) (hgs : gs < 100)
    (hsg1_0 : 0 < sg1) (hsg1 : sg1 < 100)
    (hsg2_0 : 0 < sg2) (hsg2 : sg2 < 100)
    (hjup : gf * gs * 925 = 847 * g1 * g2)
    (hsat : gf * sgs * 442 = 427 * sg1 * sg2) :
    False := by
  have h121_jup : 121 ∣ gf * gs * 925 := by
    refine ⟨7 * g1 * g2, ?_⟩
    rw [hjup, show (847 : Nat) = 121 * 7 from rfl, Nat.mul_assoc 121 7 g1, Nat.mul_assoc 121 (7 * g1) g2]
  have h121_g : 121 ∣ gf * gs := (by decide : Nat.Coprime 121 925).dvd_of_dvd_mul_right h121_jup
  have h11_gf : 11 ∣ gf := by
    by_cases h11 : 11 ∣ gf
    · exact h11
    · have hcop11 : Nat.Coprime 11 gf := coprime_11_of_lt100 gf hgf h11
      have hcop121 : Nat.Coprime 121 gf := by
        rw [show (121 : Nat) = 11 * 11 from rfl]
        exact hcop11.mul_left hcop11
      have h121_gs : 121 ∣ gs := hcop121.dvd_of_dvd_mul_left h121_g
      have : 121 ≤ gs := Nat.le_of_dvd hgs0 h121_gs
      omega
  rcases h11_gf with ⟨q, rfl⟩
  have h4862 : 4862 ∣ 427 * (sg1 * sg2) := by
    refine ⟨q * sgs, ?_⟩
    have h1 : 427 * (sg1 * sg2) = 427 * sg1 * sg2 := (Nat.mul_assoc 427 sg1 sg2).symm
    have h2 : 11 * q * sgs * 442 = 4862 * (q * sgs) := by
      have : 11 * q * sgs * 442 = (11 * 442) * (q * sgs) := by
        rw [Nat.mul_assoc 11 q sgs, Nat.mul_comm (11 * (q * sgs)) 442, ← Nat.mul_assoc 442 11 (q * sgs), Nat.mul_comm 442 11]
      exact this
    rw [h1, ← hsat, h2]
  have hdvd : 4862 ∣ sg1 * sg2 := (by decide : Nat.Coprime 4862 427).dvd_of_dvd_mul_left h4862
  exact dvd_4862_lt100_impossible sg1 sg2 hsg1_0 hsg1 hsg2_0 hsg2 hdvd

private theorem mars_year_gears_structure (a b : Nat)
    (ha0 : 0 < a) (ha : a < 100) (hb0 : 0 < b) (hb : b < 100)
    (hd : 284 ∣ a * b) : (a = 71 ∧ 4 ∣ b) ∨ (b = 71 ∧ 4 ∣ a) := by
  have h4_ab : 4 ∣ a * b := Nat.dvd_trans ⟨71, rfl⟩ hd
  have h71_ab : 71 ∣ a * b := Nat.dvd_trans ⟨4, rfl⟩ hd
  by_cases ha71 : a = 71
  · subst ha71
    exact Or.inl ⟨rfl, (by decide : Nat.Coprime 4 71).dvd_of_dvd_mul_left h4_ab⟩
  · have hcop : Nat.Coprime 71 a := coprime_71_of_lt100 a ha0 ha ha71
    have h71_b : 71 ∣ b := hcop.dvd_of_dvd_mul_left h71_ab
    rcases h71_b with ⟨k, rfl⟩
    have hk : k = 1 := by omega
    subst hk
    have hb_eq : 71 * 1 = 71 := rfl
    rw [hb_eq] at h4_ab ⊢
    exact Or.inr ⟨rfl, (by decide : Nat.Coprime 4 71).dvd_of_dvd_mul_right h4_ab⟩

private theorem jup_1162_year_gears_no_71_no_div4 (gf g1 g2 : Nat)
    (hgf0 : 0 < gf) (hgf : gf < 100)
    (hg1_0 : 0 < g1) (hg1 : g1 < 100)
    (hg2_0 : 0 < g2) (hg2 : g2 < 100)
    (h14 : 14 ∣ gf)
    (heq : gf * 1269 = 14 * (g1 * g2)) :
    g1 ≠ 71 ∧ g2 ≠ 71 ∧ ¬ (4 ∣ g1) ∧ ¬ (4 ∣ g2) := by
  rcases h14 with ⟨k, rfl⟩
  have hk0 : 0 < k := by omega
  have hk8 : k < 8 := by omega
  have hprod : k * 1269 = g1 * g2 := by
    have h1 : 14 * (k * 1269) = 14 * (g1 * g2) := by
      rw [← Nat.mul_assoc 14 k 1269, heq]
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < 14) h1
  have hg1_div : (k * 1269) % g1 = 0 := Nat.mod_eq_zero_of_dvd ⟨g2, hprod⟩
  have hg1_quo : (k * 1269) / g1 = g2 := by rw [hprod, Nat.mul_div_cancel_left g2 hg1_0]
  have hg2_div : (k * 1269) % g2 = 0 := Nat.mod_eq_zero_of_dvd ⟨g1, by rw [hprod, Nat.mul_comm]⟩
  have hg2_quo : (k * 1269) / g2 = g1 := by rw [hprod, Nat.mul_div_cancel g1 hg2_0]
  have hchk : ∀ kv : Fin 8, ∀ fx : Fin 100,
      0 < kv.val → 0 < fx.val → (kv.val * 1269) % fx.val = 0 → (kv.val * 1269) / fx.val < 100 →
      fx.val ≠ 71 ∧ fx.val % 4 ≠ 0 := by
    decide
  rcases hchk ⟨k, hk8⟩ ⟨g1, hg1⟩ hk0 hg1_0 hg1_div (by rw [hg1_quo]; exact hg2) with ⟨g1n71, g1nd4⟩
  rcases hchk ⟨k, hk8⟩ ⟨g2, hg2⟩ hk0 hg2_0 hg2_div (by rw [hg2_quo]; exact hg1) with ⟨g2n71, g2nd4⟩
  refine ⟨g1n71, g2n71, ?_, ?_⟩
  · intro hd; exact g1nd4 (Nat.mod_eq_zero_of_dvd hd)
  · intro hd; exact g2nd4 (Nat.mod_eq_zero_of_dvd hd)

/-- Theorem 3 (Strict Formal Upgrade Beyond Freeth Discussion S3):
    For EVERY shared fixed gear gf < 100, any < 100-tooth 4-gear realization of Jupiter (1162, 1269)
    has year gears {g1, g2} completely disjoint from EVERY < 100-tooth 4-gear realization {mg1, mg2}
    of Mars (133, 284). Thus sharing a second-stage year gear is universally impossible, not merely
    "very unlikely" at gf=56. -/
theorem jupiter_1162_1269_disjoint_mars_year_gear
    (gf gs g1 g2 mgs mg1 mg2 : Nat)
    (hgf0 : 0 < gf) (hgf : gf < 100)
    (hgs0 : 0 < gs) (hgs : gs < 100)
    (hg1_0 : 0 < g1) (hg1 : g1 < 100)
    (hg2_0 : 0 < g2) (hg2 : g2 < 100)
    (hmg1_0 : 0 < mg1) (hmg1 : mg1 < 100)
    (hmg2_0 : 0 < mg2) (hmg2 : mg2 < 100)
    (hjup : gf * gs * 1269 = 1162 * g1 * g2)
    (hmars : gf * mgs * 284 = 133 * mg1 * mg2) :
    g1 ≠ mg1 ∧ g1 ≠ mg2 ∧ g2 ≠ mg1 ∧ g2 ≠ mg2 := by
  have h83_jup : 83 ∣ gf * gs * 1269 := by
    refine ⟨14 * g1 * g2, ?_⟩
    rw [hjup, show (1162 : Nat) = 83 * 14 from rfl, Nat.mul_assoc 83 14 g1, Nat.mul_assoc 83 (14 * g1) g2]
  have h83_g : 83 ∣ gf * gs := (by decide : Nat.Coprime 83 1269).dvd_of_dvd_mul_right h83_jup
  have h284_mars : 284 ∣ mg1 * mg2 := by
    have h284_all : 284 ∣ 133 * (mg1 * mg2) := by
      refine ⟨gf * mgs, ?_⟩
      have h1 : 133 * (mg1 * mg2) = 133 * mg1 * mg2 := (Nat.mul_assoc 133 mg1 mg2).symm
      rw [h1, ← hmars, Nat.mul_comm 284]
    exact (by decide : Nat.Coprime 284 133).dvd_of_dvd_mul_left h284_all
  have hmars_struct := mars_year_gears_structure mg1 mg2 hmg1_0 hmg1 hmg2_0 hmg2 h284_mars
  have hgf_ne83 : gf ≠ 83 := by
    intro h83
    subst h83
    have h83_mg : 83 ∣ mg1 * mg2 := by
      have h83_all : 83 ∣ 133 * (mg1 * mg2) := by
        refine ⟨mgs * 284, ?_⟩
        have h1 : 133 * (mg1 * mg2) = 133 * mg1 * mg2 := (Nat.mul_assoc 133 mg1 mg2).symm
        rw [h1, ← hmars, Nat.mul_assoc 83 mgs 284]
      exact (by decide : Nat.Coprime 83 133).dvd_of_dvd_mul_left h83_all
    have h83_mem : mg1 = 83 ∨ mg2 = 83 := by
      by_cases hm1 : mg1 = 83
      · exact Or.inl hm1
      · have hcop := coprime_83_of_lt100 mg1 hmg1_0 hmg1 hm1
        have h83_m2 := hcop.dvd_of_dvd_mul_left h83_mg
        rcases h83_m2 with ⟨k, rfl⟩
        have : k = 1 := by omega
        subst this; exact Or.inr rfl
    rcases h83_mem with rfl | rfl
    · rcases hmars_struct with ⟨h71, _⟩ | ⟨_, h4⟩
      · omega
      · have : 83 % 4 = 0 := Nat.mod_eq_zero_of_dvd h4; omega
    · rcases hmars_struct with ⟨_, h4⟩ | ⟨h71, _⟩
      · have : 83 % 4 = 0 := Nat.mod_eq_zero_of_dvd h4; omega
      · omega
  have h83_gs : 83 ∣ gs := (coprime_83_of_lt100 gf hgf0 hgf hgf_ne83).dvd_of_dvd_mul_left h83_g
  have hgs_eq : gs = 83 := by
    rcases h83_gs with ⟨k, rfl⟩
    have : k = 1 := by omega
    subst this; rfl
  subst hgs_eq
  have heq_cancel : gf * 1269 = 14 * (g1 * g2) := by
    have h1 : 83 * (gf * 1269) = gf * 83 * 1269 := by
      rw [Nat.mul_comm 83 (gf * 1269), Nat.mul_assoc gf 1269 83, Nat.mul_comm 1269 83, ← Nat.mul_assoc gf 83 1269]
    have h2 : 83 * (14 * (g1 * g2)) = 1162 * g1 * g2 := by
      have : 83 * 14 = 1162 := rfl
      rw [← Nat.mul_assoc 83 14 (g1 * g2), this, Nat.mul_assoc 1162 g1 g2]
    have h3 : 83 * (gf * 1269) = 83 * (14 * (g1 * g2)) := by rw [h1, h2, hjup]
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < 83) h3
  have h14_gf : 14 ∣ gf :=
    (by decide : Nat.Coprime 14 1269).dvd_of_dvd_mul_right ⟨g1 * g2, heq_cancel⟩
  rcases jup_1162_year_gears_no_71_no_div4 gf g1 g2 hgf0 hgf hg1_0 hg1 hg2_0 hg2 h14_gf heq_cancel
    with ⟨g1_n71, g2_n71, g1_nd4, g2_nd4⟩
  rcases hmars_struct with ⟨rfl, hm4⟩ | ⟨rfl, hm4⟩
  · exact ⟨g1_n71, fun h => g1_nd4 (h ▸ hm4), g2_n71, fun h => g2_nd4 (h ▸ hm4)⟩
  · exact ⟨fun h => g1_nd4 (h ▸ hm4), g1_n71, fun h => g2_nd4 (h ▸ hm4), g2_n71⟩

/-- Theorem 4: Explicit Freeth shared-56 / shared-64 realization witness for (315, 344). -/
theorem freeth_315_344_witness_gf56 :
    56 * 45 * 344 = 315 * 43 * 64 ∧
    56 * 38 * 284 = 133 * 64 * 71 ∧
    56 * 61 * 442 = 427 * 52 * 68 := by
  decide

#print axioms superior_inferior_gcd_anchors
#print axioms jupiter_847_925_saturn_impossible
#print axioms jupiter_1162_1269_disjoint_mars_year_gear
#print axioms freeth_315_344_witness_gf56
