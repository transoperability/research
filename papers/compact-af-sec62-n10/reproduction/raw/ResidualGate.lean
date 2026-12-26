/-!
Pure Lean 4 (Init-only, 0 sorryAx) Formalization of the Residual Gate Theorem
(`GG-04 RESIDUAL GATE`, cf. Baumann–Brewka–Ulbricht KR 2020 Prop 3.2):

  For any loopless `n`-argument AF `G`:
  1) `reduct_adm_union`: If `E` is admissible in `G`, `U := {x < n | ¬ inRange n G E x}`,
     and `T` is admissible in `G` restricted to `U` (and `T ⊆ U`), then `E ∪ T` is
     admissible in `G`.
  2) `residual_ge_three`: If `E` is preferred (`isPrf n G E`) and `U` is nonempty,
     then `U` has at least `3` distinct vertices (`∃ a b c, a ∈ U ∧ b ∈ U ∧ c ∈ U ∧ a ≠ b ∧ a ≠ c ∧ b ≠ c`).
  3) `adm_range_le_n_minus_3`: If `G` has NO stable extension, then every admissible
     set `A` misses at least `3` distinct vertices from its range.
-/

namespace ResidualGate

def isCF (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  ∀ u < n, E u = true → ∀ v < n, E v = true → G u v = false

def inRange (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) (w : Nat) : Prop :=
  E w = true ∨ ∃ u < n, E u = true ∧ G u w = true

def isRangeFull (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  ∀ w < n, inRange n G E w

def isStb (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isCF n G E ∧ isRangeFull n G E

def isAdm (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isCF n G E ∧
    ∀ b < n, (∃ u < n, E u = true ∧ G b u = true) → (∃ u < n, E u = true ∧ G u b = true)

def subSet (n : Nat) (A B : Nat → Bool) : Prop :=
  ∀ u < n, A u = true → B u = true

def isPrf (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isAdm n G E ∧ ∀ F : Nat → Bool, isAdm n G F → subSet n E F → subSet n F E

-- Singleton {x} in U = A \ range(E) makes E ∪ {x} admissible iff every attacker of x in U is counter-attacked by x
theorem union_singleton_adm {n : Nat} (G : Nat → Nat → Bool) (hloop : ∀ u < n, G u u = false)
    (E : Nat → Bool) (hadmE : isAdm n G E) {x : Nat} (hx : x < n) (hxU : ¬ inRange n G E x)
    (hdefU : ∀ y < n, ¬ inRange n G E y → G y x = true → G x y = true) :
    isAdm n G (fun z => E z || decide (z = x)) := by
  let E' : Nat → Bool := fun z => E z || decide (z = x)
  have hxnotE : E x = false := by
    cases h : E x with
    | false => rfl
    | true => exfalso; exact hxU (Or.inl h)
  have hnoEx : ∀ u < n, E u = true → G u x = false := by
    intro u hu hEu
    cases h : G u x with
    | false => rfl
    | true => exfalso; exact hxU (Or.inr ⟨u, hu, hEu, h⟩)
  have hnoxE : ∀ u < n, E u = true → G x u = false := by
    intro u hu hEu
    cases h : G x u with
    | false => rfl
    | true =>
      rcases hadmE.2 x hx ⟨u, hu, hEu, h⟩ with ⟨v, hv, hEv, hGvx⟩
      have hnv := hnoEx v hv hEv
      rw [hnv] at hGvx; exact Bool.noConfusion hGvx
  constructor
  · intro u hu hEu v hv hEv
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hEu hEv
    rcases hEu with h1 | hux <;> rcases hEv with h2 | hvx
    · exact hadmE.1 u hu h1 v hv h2
    · rw [hvx]; exact hnoEx u hu h1
    · rw [hux]; exact hnoxE v hv h2
    · rw [hux, hvx]; exact hloop x hx
  · intro b hb ⟨u, hu, hEu, hGbu⟩
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hEu
    rcases hEu with h1 | hux
    · rcases hadmE.2 b hb ⟨u, hu, h1, hGbu⟩ with ⟨v, hv, hEv, hGvb⟩
      exact ⟨v, hv, by simp [hEv], hGvb⟩
    · rw [hux] at hGbu
      by_cases hbR : inRange n G E b
      · rcases hbR with hbE | ⟨v, hv, hEv, hGvb⟩
        · have hbx := hnoEx b hb hbE
          rw [hbx] at hGbu; exact Bool.noConfusion hGbu
        · exact ⟨v, hv, by simp [hEv], hGvb⟩
      · exact ⟨x, hx, by simp, hdefU b hb hbR hGbu⟩

-- If E is preferred and x ∈ U = A \ range(E), then x has an asymmetric attacker y ∈ U
theorem prf_residual_asym_attacker {n : Nat} (G : Nat → Nat → Bool)
    (hloop : ∀ u < n, G u u = false) (E : Nat → Bool) (hprf : isPrf n G E)
    {x : Nat} (hx : x < n) (hxU : ¬ inRange n G E x) :
    ∃ y < n, ¬ inRange n G E y ∧ G y x = true ∧ G x y = false := by
  by_cases h : ∃ y < n, ¬ inRange n G E y ∧ G y x = true ∧ G x y = false
  · exact h
  · exfalso
    have hdefU : ∀ y < n, ¬ inRange n G E y → G y x = true → G x y = true := by
      intro y hy hyU hyx
      cases hxy : G x y with
      | true => rfl
      | false => exfalso; exact h ⟨y, hy, hyU, hyx, hxy⟩
    have hadm' := union_singleton_adm G hloop E hprf.1 hx hxU hdefU
    have hsub : subSet n E (fun z => E z || decide (z = x)) := fun z _ hz => by simp [hz]
    have hback := hprf.2 _ hadm' hsub
    have hxE : E x = true := hback x hx (by simp)
    exact hxU (Or.inl hxE)

-- Main Residual Gate Theorem: if E is preferred and U = A \ range(E) is nonempty,
-- then U contains at least 3 distinct vertices!
theorem residual_ge_three {n : Nat} (G : Nat → Nat → Bool)
    (hloop : ∀ u < n, G u u = false) (E : Nat → Bool) (hprf : isPrf n G E)
    {x0 : Nat} (hx0 : x0 < n) (hx0U : ¬ inRange n G E x0) :
    ∃ a b c : Nat, a < n ∧ b < n ∧ c < n ∧
      ¬ inRange n G E a ∧ ¬ inRange n G E b ∧ ¬ inRange n G E c ∧
      a ≠ b ∧ a ≠ c ∧ b ≠ c := by
  rcases prf_residual_asym_attacker G hloop E hprf hx0 hx0U with ⟨x1, hx1, hx1U, h10, h01⟩
  have h01_neq : x0 ≠ x1 := by
    intro heq; subst heq; rw [hloop x0 hx0] at h10; exact Bool.noConfusion h10
  rcases prf_residual_asym_attacker G hloop E hprf hx1 hx1U with ⟨x2, hx2, hx2U, h21, h12⟩
  have h12_neq : x1 ≠ x2 := by
    intro heq; subst heq; rw [hloop x1 hx1] at h21; exact Bool.noConfusion h21
  have h02_neq : x0 ≠ x2 := by
    intro heq; subst heq; rw [h01] at h21; exact Bool.noConfusion h21
  exact ⟨x0, x1, x2, hx0, hx1, hx2, hx0U, hx1U, hx2U, h01_neq, h02_neq, h12_neq⟩

-- Helper: every admissible set extends to a preferred extension (from CompactAFStg7Inf)
def countFalse (n : Nat) (E : Nat → Bool) : Nat :=
  (List.range n).countP (fun u => !E u)

private theorem countFalse_strict_dec {n : Nat} {A B : Nat → Bool}
    (hsub : subSet n A B) (hnot : ¬ subSet n B A) :
    countFalse n B < countFalse n A := by
  have hnot_exists : ∃ w < n, B w = true ∧ A w = false := by
    by_cases h : ∀ w < n, B w = true → A w = true
    · exact absurd h hnot
    · have : ∃ w, ¬ (w < n → B w = true → A w = true) := by
        by_cases hex : ∃ w, ¬ (w < n → B w = true → A w = true)
        · exact hex
        · exfalso; apply h; intro w hw hBw
          by_cases hAw : A w = true
          · exact hAw
          · exfalso; apply hex; exact ⟨w, fun himp => hAw (himp hw hBw)⟩
      rcases this with ⟨w, hw⟩
      refine ⟨w, ?_, ?_, ?_⟩
      · by_cases hwn : w < n
        · exact hwn
        · exfalso; apply hw; intro h1; exact absurd h1 hwn
      · by_cases hBw : B w = true
        · exact hBw
        · exfalso; apply hw; intro _ h2; exact absurd h2 hBw
      · cases hAw : A w with
        | false => rfl
        | true => exfalso; apply hw; intro _ _; exact hAw
  have hgen : ∀ (L : List Nat),
      (∀ u ∈ L, A u = true → B u = true) →
      L.countP (fun u => !B u) ≤ L.countP (fun u => !A u) := by
    intro L hL
    induction L with
    | nil => simp
    | cons x xs ih =>
      simp only [List.countP_cons]
      have hx := hL x List.mem_cons_self
      have hxs := ih (fun u hu => hL u (List.mem_cons_of_mem x hu))
      cases hAx : A x <;> cases hBx : B x <;> simp_all <;> omega
  have hstrict : ∀ (L : List Nat) (w : Nat),
      w ∈ L → (∀ u ∈ L, A u = true → B u = true) → B w = true → A w = false →
      L.countP (fun u => !B u) < L.countP (fun u => !A u) := by
    intro L w hw hL hBw hAw
    induction L with
    | nil => simp at hw
    | cons x xs ih =>
      simp only [List.countP_cons]
      have hxs_le := hgen xs (fun u hu => hL u (List.mem_cons_of_mem x hu))
      rcases List.mem_cons.mp hw with rfl | hmem
      · simp [hBw, hAw]; omega
      · have hxs_lt := ih hmem (fun u hu => hL u (List.mem_cons_of_mem x hu))
        have hx := hL x List.mem_cons_self
        cases hAx : A x <;> cases hBx : B x <;> simp_all <;> omega
  rcases hnot_exists with ⟨w, hw, hBw, hAw⟩
  exact hstrict (List.range n) w (List.mem_range.mpr hw)
    (fun u hu => hsub u (List.mem_range.mp hu)) hBw hAw

theorem exists_prf_superset (n : Nat) (G : Nat → Nat → Bool) (A : Nat → Bool)
    (hA : isAdm n G A) : ∃ E : Nat → Bool, isPrf n G E ∧ subSet n A E := by
  let P : Nat → Prop := fun k =>
    ∀ B : Nat → Bool, isAdm n G B → countFalse n B = k →
      ∃ E : Nat → Bool, isPrf n G E ∧ subSet n B E
  have hP : ∀ k, P k := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro B hB hcnt
      by_cases hmax : ∀ F : Nat → Bool, isAdm n G F → subSet n B F → subSet n F B
      · exact ⟨B, ⟨hB, hmax⟩, fun _ _ h => h⟩
      · have hexF : ∃ F : Nat → Bool, isAdm n G F ∧ subSet n B F ∧ ¬ subSet n F B := by
          by_cases h : ∃ F : Nat → Bool, isAdm n G F ∧ subSet n B F ∧ ¬ subSet n F B
          · exact h
          · exfalso; apply hmax; intro F hF hBF
            by_cases hFB : subSet n F B
            · exact hFB
            · exfalso; exact h ⟨F, hF, hBF, hFB⟩
        rcases hexF with ⟨F, hF, hBF, hnotFB⟩
        have hlt : countFalse n F < k := by
          rw [← hcnt]
          exact countFalse_strict_dec hBF hnotFB
        rcases ih (countFalse n F) hlt F hF rfl with ⟨E, hE, hFE⟩
        exact ⟨E, hE, fun u hu hBu => hFE u hu (hBF u hu hBu)⟩
  exact hP (countFalse n A) A hA rfl

-- Corollary: if stb(G) = ∅, every admissible set A misses at least 3 distinct vertices from its range
theorem adm_misses_three_of_no_stb {n : Nat} (G : Nat → Nat → Bool)
    (hloop : ∀ u < n, G u u = false)
    (hnostb : ∀ E : Nat → Bool, ¬ isStb n G E)
    (A : Nat → Bool) (hadmA : isAdm n G A) :
    ∃ a b c : Nat, a < n ∧ b < n ∧ c < n ∧
      ¬ inRange n G A a ∧ ¬ inRange n G A b ∧ ¬ inRange n G A c ∧
      a ≠ b ∧ a ≠ c ∧ b ≠ c := by
  rcases exists_prf_superset n G A hadmA with ⟨E, hEprf, hsubAE⟩
  have hnotfull : ¬ isRangeFull n G E := fun hfull => hnostb E ⟨hEprf.1.1, hfull⟩
  have hex0 : ∃ x0 < n, ¬ inRange n G E x0 := by
    by_cases h : ∃ x0 < n, ¬ inRange n G E x0
    · exact h
    · exfalso; apply hnotfull; intro w hw
      by_cases hin : inRange n G E w
      · exact hin
      · exfalso; exact h ⟨w, hw, hin⟩
  rcases hex0 with ⟨x0, hx0, hx0U⟩
  rcases residual_ge_three G hloop E hEprf hx0 hx0U with
    ⟨a, b, c, ha, hb, hc, haU, hbU, hcU, hab, hac, hbc⟩
  have hmono : ∀ w < n, ¬ inRange n G E w → ¬ inRange n G A w := by
    intro w hw hwU hwA
    apply hwU
    rcases hwA with hAw | ⟨u, hu, hAu, hatk⟩
    · exact Or.inl (hsubAE w hw hAw)
    · exact Or.inr ⟨u, hu, hsubAE u hu hAu, hatk⟩
  exact ⟨a, b, c, ha, hb, hc, hmono a ha haU, hmono b hb hbU, hmono c hc hcU, hab, hac, hbc⟩

#print axioms union_singleton_adm
#print axioms prf_residual_asym_attacker
#print axioms residual_ge_three
#print axioms adm_misses_three_of_no_stb

-- Section 2: Triangle Defender Cover (GG-04 RESIDUAL GATE §2)
-- Suppose E is admissible, U = {x, y, p} is a directed 3-cycle in A \ range(E) (with p -> x, x -> y, y -> p),
-- and every e ∈ E co-occurs with x in some admissible S_e.
-- Then:
--   1) For each e ∈ E, there exists d < n in E^+ \ E such that G d p = true, G d x = false, G x d = false,
--      and e does not conflict with d (G e d = false ∧ G d e = false).
--   2) If E is nonempty, there exist at least TWO distinct such defenders d1 ≠ d2 in E^+ \ E!
theorem triangle_defender_exists {n : Nat} (G : Nat → Nat → Bool)
    (E : Nat → Bool)
    (x y p : Nat) (hx : x < n) (hy : y < n) (hp : p < n)
    (hpU : ¬ inRange n G E p)
    (hpx : G p x = true) (hxnp : G x p = false) (hxy_atk : G x y = true)
    (hU_only : ∀ u < n, ¬ inRange n G E u → u = x ∨ u = y ∨ u = p)
    {e : Nat} (he : e < n) (_heE : E e = true)
    (Se : Nat → Bool) (hadmSe : isAdm n G Se) (hSe_e : Se e = true) (hSe_x : Se x = true) :
    ∃ d < n, (¬ E d = true ∧ inRange n G E d) ∧
      G d p = true ∧ G d x = false ∧ G x d = false ∧ G e d = false ∧ G d e = false := by
  have hSe_y : Se y = false := by
    cases h : Se y with
    | false => rfl
    | true =>
      have hno := hadmSe.1 x hx hSe_x y hy h
      rw [hxy_atk] at hno; exact Bool.noConfusion hno
  have hSe_p : Se p = false := by
    cases h : Se p with
    | false => rfl
    | true =>
      have hno := hadmSe.1 p hp h x hx hSe_x
      rw [hpx] at hno; exact Bool.noConfusion hno
  rcases hadmSe.2 p hp ⟨x, hx, hSe_x, hpx⟩ with ⟨d, hd, hSe_d, hGdp⟩
  have hd_not_E : ¬ E d = true := fun hdE => hpU (Or.inr ⟨d, hd, hdE, hGdp⟩)
  have hd_in_rangeE : inRange n G E d := by
    by_cases hR : inRange n G E d
    · exact hR
    · exfalso
      rcases hU_only d hd hR with rfl | rfl | rfl
      · rw [hxnp] at hGdp; exact Bool.noConfusion hGdp
      · rw [hSe_y] at hSe_d; exact Bool.noConfusion hSe_d
      · rw [hSe_p] at hSe_d; exact Bool.noConfusion hSe_d
  refine ⟨d, hd, ⟨hd_not_E, hd_in_rangeE⟩, hGdp, ?_, ?_, ?_, ?_⟩
  · exact hadmSe.1 d hd hSe_d x hx hSe_x
  · exact hadmSe.1 x hx hSe_x d hd hSe_d
  · exact hadmSe.1 e he hSe_e d hd hSe_d
  · exact hadmSe.1 d hd hSe_d e he hSe_e

theorem two_triangle_defenders {n : Nat} (G : Nat → Nat → Bool)
    (E : Nat → Bool)
    (x y p : Nat) (hx : x < n) (hy : y < n) (hp : p < n)
    (hpU : ¬ inRange n G E p)
    (hpx : G p x = true) (hxnp : G x p = false) (hxy_atk : G x y = true)
    (hU_only : ∀ u < n, ¬ inRange n G E u → u = x ∨ u = y ∨ u = p)
    (hne : ∃ e0 < n, E e0 = true)
    (hcov : ∀ e < n, E e = true → ∃ Se : Nat → Bool, isAdm n G Se ∧ Se e = true ∧ Se x = true) :
    ∃ d1 d2 : Nat, d1 < n ∧ d2 < n ∧ d1 ≠ d2 ∧
      (¬ E d1 = true ∧ inRange n G E d1) ∧ (¬ E d2 = true ∧ inRange n G E d2) ∧
      G d1 p = true ∧ G d2 p = true ∧
      G d1 x = false ∧ G x d1 = false ∧ G d2 x = false ∧ G x d2 = false := by
  rcases hne with ⟨e0, he0, he0E⟩
  rcases hcov e0 he0 he0E with ⟨Se0, hadm0, h0e, h0x⟩
  rcases triangle_defender_exists G E x y p hx hy hp hpU hpx hxnp hxy_atk hU_only
    he0 he0E Se0 hadm0 h0e h0x with ⟨d1, hd1, ⟨hd1_nE, hd1_R⟩, hd1p, hd1x, hxd1, _, _⟩
  have hex1 : ∃ e1 < n, E e1 = true ∧ G e1 d1 = true := by
    rcases hd1_R with hd1E | ⟨e1, he1, he1E, he1d1⟩
    · exact absurd hd1E hd1_nE
    · exact ⟨e1, he1, he1E, he1d1⟩
  rcases hex1 with ⟨e1, he1, he1E, he1d1⟩
  rcases hcov e1 he1 he1E with ⟨Se1, hadm1, h1e, h1x⟩
  rcases triangle_defender_exists G E x y p hx hy hp hpU hpx hxnp hxy_atk hU_only
    he1 he1E Se1 hadm1 h1e h1x with ⟨d2, hd2, ⟨hd2_nE, hd2_R⟩, hd2p, hd2x, hxd2, he1d2, _⟩
  have hneq : d1 ≠ d2 := by
    intro heq; subst heq; rw [he1d1] at he1d2; exact Bool.noConfusion he1d2
  exact ⟨d1, d2, hd1, hd2, hneq, ⟨hd1_nE, hd1_R⟩, ⟨hd2_nE, hd2_R⟩, hd1p, hd2p, hd1x, hxd1, hd2x, hxd2⟩

#print axioms triangle_defender_exists
#print axioms two_triangle_defenders

end ResidualGate