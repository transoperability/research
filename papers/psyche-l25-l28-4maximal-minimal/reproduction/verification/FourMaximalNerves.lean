/-
  This Init-only module checks four-facet incidences of L27 systems
  and finite codeword and sprocket properties of the specified L28 code.
  The manuscript derives the topology and convexity conclusions.
-/

-- =========================================================================
-- Part 1: Universal L27 Theorem over arbitrary neuron universe alpha
-- =========================================================================

structure L27System (α : Type) where
  F : Fin 4 → α → Bool
  triple_012 : ∃ x, F 0 x = true ∧ F 1 x = true ∧ F 2 x = true
  triple_013 : ∃ x, F 0 x = true ∧ F 1 x = true ∧ F 3 x = true
  triple_023 : ∃ x, F 0 x = true ∧ F 2 x = true ∧ F 3 x = true
  triple_123 : ∃ x, F 1 x = true ∧ F 2 x = true ∧ F 3 x = true
  quad_empty : ∀ x, ¬ (F 0 x = true ∧ F 1 x = true ∧ F 2 x = true ∧ F 3 x = true)

theorem l27_triple_general {α : Type} (S : L27System α)
    {i j k : Fin 4} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    ∃ x, S.F i x = true ∧ S.F j x = true ∧ S.F k x = true := by
  have case_eq : ∀ {a b c : Fin 4}, i = a → j = b → k = c →
      (∃ x, S.F a x = true ∧ S.F b x = true ∧ S.F c x = true) →
      ∃ x, S.F i x = true ∧ S.F j x = true ∧ S.F k x = true := by
    intro a b c ha hb hc h; subst ha; subst hb; subst hc; exact h
  rcases i with ⟨iv, hiv⟩; rcases j with ⟨jv, hjv⟩; rcases k with ⟨kv, hkv⟩
  match iv, jv, kv with
  | 0, 1, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,a,b,c⟩)
  | 0, 2, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,a,c,b⟩)
  | 1, 0, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,b,a,c⟩)
  | 1, 2, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,b,c,a⟩)
  | 2, 0, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,c,a,b⟩)
  | 2, 1, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_012; exact ⟨x,c,b,a⟩)
  | 0, 1, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,a,b,c⟩)
  | 0, 3, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,a,c,b⟩)
  | 1, 0, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,b,a,c⟩)
  | 1, 3, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,b,c,a⟩)
  | 3, 0, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,c,a,b⟩)
  | 3, 1, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_013; exact ⟨x,c,b,a⟩)
  | 0, 2, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,a,b,c⟩)
  | 0, 3, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,a,c,b⟩)
  | 2, 0, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,b,a,c⟩)
  | 2, 3, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,b,c,a⟩)
  | 3, 0, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,c,a,b⟩)
  | 3, 2, 0 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_023; exact ⟨x,c,b,a⟩)
  | 1, 2, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,a,b,c⟩)
  | 1, 3, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,a,c,b⟩)
  | 2, 1, 3 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,b,a,c⟩)
  | 2, 3, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,b,c,a⟩)
  | 3, 1, 2 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,c,a,b⟩)
  | 3, 2, 1 => exact case_eq rfl rfl rfl (by obtain ⟨x,a,b,c⟩ := S.triple_123; exact ⟨x,c,b,a⟩)
  | a+4, _, _ => exact absurd hiv (by omega)
  | _, b+4, _ => exact absurd hjv (by omega)
  | _, _, c+4 => exact absurd hkv (by omega)
  | 0, 0, _ => exact absurd rfl hij
  | 1, 1, _ => exact absurd rfl hij
  | 2, 2, _ => exact absurd rfl hij
  | 3, 3, _ => exact absurd rfl hij
  | 0, _, 0 => exact absurd rfl hik
  | 1, _, 1 => exact absurd rfl hik
  | 2, _, 2 => exact absurd rfl hik
  | 3, _, 3 => exact absurd rfl hik
  | _, 0, 0 => exact absurd rfl hjk
  | _, 1, 1 => exact absurd rfl hjk
  | _, 2, 2 => exact absurd rfl hjk
  | _, 3, 3 => exact absurd rfl hjk

private theorem fin4_mem_four (i j k l u : Fin 4)
    (hij : i ≠ j) (hik : i ≠ k) (hil : i ≠ l)
    (hjk : j ≠ k) (hjl : j ≠ l) (hkl : k ≠ l) :
    u = i ∨ u = j ∨ u = k ∨ u = l := by
  have : ∀ a b c d x : Fin 4, a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
      (x = a ∨ x = b ∨ x = c ∨ x = d) := by decide
  exact this i j k l u hij hik hil hjk hjl hkl

theorem l27_no_quad {α : Type} (S : L27System α) (x : α)
    {i j k l : Fin 4}
    (hij : i ≠ j) (hik : i ≠ k) (hil : i ≠ l)
    (hjk : j ≠ k) (hjl : j ≠ l) (hkl : k ≠ l) :
    ¬ (S.F i x = true ∧ S.F j x = true ∧ S.F k x = true ∧ S.F l x = true) := by
  intro ⟨hi, hj, hk, hl⟩
  have eval_true : ∀ u : Fin 4, S.F u x = true := by
    intro u
    rcases fin4_mem_four i j k l u hij hik hil hjk hjl hkl with rfl | rfl | rfl | rfl
    · exact hi
    · exact hj
    · exact hk
    · exact hl
  exact S.quad_empty x ⟨eval_true 0, eval_true 1, eval_true 2, eval_true 3⟩

/-- Pairwise intersection F_i ∩ F_j cannot be contained in any third facet F_k (S^0 link). -/
theorem l27_pair_not_sub_third {α : Type} (S : L27System α)
    {i j k l : Fin 4}
    (hij : i ≠ j) (hik : i ≠ k) (hil : i ≠ l)
    (hjk : j ≠ k) (hjl : j ≠ l) (hkl : k ≠ l) :
    ∃ x, (S.F i x = true ∧ S.F j x = true) ∧ S.F k x = false := by
  obtain ⟨x, hi, hj, hl⟩ := l27_triple_general S hij hil hjl
  refine ⟨x, ⟨hi, hj⟩, ?_⟩
  cases hk : S.F k x
  · rfl
  · exfalso
    exact l27_no_quad S x hij hik hil hjk hjl hkl ⟨hi, hj, hk, hl⟩

/-- For every triple F_i ∩ F_j ∩ F_k:
    (1) it is not contained in the fourth facet F_l,
    (2) outside it, F_i and F_j still intersect (giving edge {i,j} of the C_3 link). -/
theorem l27_triple_link_c3 {α : Type} (S : L27System α)
    {i j k l : Fin 4}
    (hij : i ≠ j) (hik : i ≠ k) (hil : i ≠ l)
    (hjk : j ≠ k) (hjl : j ≠ l) (hkl : k ≠ l) :
    (∃ x, S.F i x = true ∧ S.F j x = true ∧ S.F k x = true ∧ S.F l x = false) ∧
    (∃ y, S.F i y = true ∧ S.F j y = true ∧ S.F k y = false) := by
  refine ⟨?_, ?_⟩
  · obtain ⟨x, hi, hj, hk⟩ := l27_triple_general S hij hik hjk
    refine ⟨x, hi, hj, hk, ?_⟩
    cases hl : S.F l x
    · rfl
    · exfalso; exact l27_no_quad S x hij hik hil hjk hjl hkl ⟨hi, hj, hk, hl⟩
  · obtain ⟨y, hi, hj, hl⟩ := l27_triple_general S hij hil hjl
    refine ⟨y, hi, hj, ?_⟩
    cases hk : S.F k y
    · rfl
    · exfalso; exact l27_no_quad S y hij hik hil hjk hjl hkl ⟨hi, hj, hk, hl⟩

-- =========================================================================
-- Part 2: Finite checks for the seven-neuron L28 code
--         M_CE = [6, 7, 10, 11, 12, 13, 15]
-- =========================================================================

/-- The 4 maximal codewords of M_CE as 7-bit masks. -/
def ceFacets : List Nat := [106, 79, 115, 124]

def bitAndAll (xs : List Nat) : Nat :=
  xs.foldl (· &&& ·) 127

def allNonemptyFacetInters : List Nat :=
  (List.range 16).filterMap fun s =>
    if s == 0 then none
    else
      let chosen := (List.range 4).filterMap fun i =>
        if (s >>> i) &&& 1 == 1 then ceFacets[i]? else none
      some (bitAndAll chosen)

def ceCodeExact : List Nat :=
  allNonemptyFacetInters.filter (· != 64)

theorem ce_quad_is_64 : bitAndAll ceFacets = 64 := by decide

/-- Every codeword in ceCodeExact containing bit 6 (neuron 15) contains at least one of
    bit 1 (7), bit 3 (11), or bit 5 (13): mask 2 + 8 + 32 = 42. -/
theorem ce_15_covered_by_7_11_13 :
    ceCodeExact.all (fun c => ((c &&& 64) == 0) || ((c &&& 42) != 0)) = true := by decide

/-- U_6 ∩ U_11 = U_10 ∩ U_7 = U_6 ∩ U_10 in ceCodeExact. -/
theorem ce_6_11_eq_6_10 :
    ceCodeExact.all (fun c => ((c &&& 9 == 9) == (c &&& 5 == 5))) = true := by decide

theorem ce_10_7_eq_6_10 :
    ceCodeExact.all (fun c => ((c &&& 6 == 6) == (c &&& 5 == 5))) = true := by decide

/-- No codeword of ceCodeExact contains {7, 11, 13} (= 42) together with {6} or {10} (= 5). -/
theorem ce_7_11_13_excludes_6_10 :
    ceCodeExact.all (fun c => (!(c &&& 42 == 42)) || (c &&& 5 == 0)) = true := by decide

def ceCands : List Nat :=
  [106, 79, 115, 124, 74, 98, 104, 67, 76, 112, 66, 72, 96, 64]

def inDelta (x : Nat) : Bool :=
  ceFacets.any (fun f => (x &&& f) == x)

def tkMask (x : Nat) : Nat :=
  (List.range ceCodeExact.length).foldl (fun acc i =>
    match ceCodeExact[i]? with
    | some c => if (x &&& c) == x then acc ||| (1 <<< i) else acc
    | none => acc) 0

def cePairs : List (Nat × Nat) :=
  ceCands.map fun c => (c, tkMask c)

def hasSprocketFast : Bool :=
  cePairs.any fun (s1, t1) =>
  cePairs.any fun (s2, t2) =>
    if !inDelta (s1 ||| s2) then false
    else
      cePairs.any fun (s3, t3) =>
        let u123 := s1 ||| s2 ||| s3
        if !inDelta u123 then false
        else
          let t123 := t1 &&& t2 &&& t3
          if (t1 &&& t2) != t123 || (t1 &&& t3) != t123 || (t2 &&& t3) != t123 then false
          else
            cePairs.any fun (tau, tTau) =>
              if inDelta (u123 ||| tau) then false
              else if !inDelta (s1 ||| tau) || !inDelta (s2 ||| tau) || !inDelta (s3 ||| tau) then false
              else
                let t1t := t1 &&& tTau
                let t3t := t3 &&& tTau
                cePairs.any fun (_, tr1) =>
                  if (t1t &&& tr1) != t1t then false
                  else
                    cePairs.any fun (_, tr3) =>
                      ((t3t &&& tr3) == t3t) &&
                      ((tTau &&& (tr1 ||| tr3)) == tTau) &&
                      (((tr1 &&& tr3 &&& tTau) &&& t2) == (tr1 &&& tr3 &&& tTau))

theorem ce_has_zero_sprockets : hasSprocketFast = false := by decide

#print axioms l27_triple_general
#print axioms l27_pair_not_sub_third
#print axioms l27_triple_link_c3
#print axioms ce_has_zero_sprockets
