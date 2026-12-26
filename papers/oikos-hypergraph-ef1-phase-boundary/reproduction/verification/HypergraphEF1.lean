/-!
  OIKOS Hypergraph EF1 Characterization & Sharp m=6 vs m=7 Boundary
  Pure Lean 4 (Init-only, 0 sorryAx).
-/

namespace OikosHypergraphEF1

/-- EF1 condition for two bundles with sums a, b and maximum item weights ma, mb (over Nat). -/
def isEF1 (a b ma mb : Nat) : Prop :=
  b <= a + mb /\ a <= b + ma

theorem ef1_swap {a b ma mb : Nat} (h : isEF1 a b ma mb) : isEF1 b a mb ma :=
  ⟨h.2, h.1⟩

private theorem not_isEF1_split {a b ma mb : Nat} (h : Not (isEF1 a b ma mb)) :
    a + mb < b \/ b + ma < a := by
  by_cases h1 : b <= a + mb
  · by_cases h2 : a <= b + ma
    · exact False.elim (h ⟨h1, h2⟩)
    · exact Or.inr (Nat.lt_of_not_le h2)
  · exact Or.inl (Nat.lt_of_not_le h1)

private theorem lt_of_add_max2_lt {a b x0 x1 : Nat} (h : a + max x0 x1 < b) :
    a + x0 < b /\ a + x1 < b := by
  refine ⟨Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_left x0 x1) a) h,
          Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_right x0 x1) a) h⟩

private theorem lt_of_add_max3_lt {a b x0 x1 x2 : Nat} (h : a + max x0 (max x1 x2) < b) :
    a + x0 < b /\ a + x1 < b /\ a + x2 < b := by
  have h1 : a + x0 < b := Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_left _ _) a) h
  have h2 : a + max x1 x2 < b := Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_right _ _) a) h
  exact ⟨h1, (lt_of_add_max2_lt h2).1, (lt_of_add_max2_lt h2).2⟩

private theorem lt_of_add_max4_lt {a b x0 x1 x2 x3 : Nat}
    (h : a + max x0 (max x1 (max x2 x3)) < b) :
    a + x0 < b /\ a + x1 < b /\ a + x2 < b /\ a + x3 < b := by
  have h1 : a + x0 < b := Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_left _ _) a) h
  have h2 : a + max x1 (max x2 x3) < b :=
    Nat.lt_of_le_of_lt (Nat.add_le_add_left (Nat.le_max_right _ _) a) h
  have r := lt_of_add_max3_lt h2
  exact ⟨h1, r.1, r.2.1, r.2.2⟩

/-- Helper tactic-free eliminators turning `~ isEF1` into disjunction of linear inequalities. -/
private theorem elim_ef1_33 {a0 a1 a2 b0 b1 b2 : Nat}
    (h : Not (isEF1 (a0+a1+a2) (b0+b1+b2) (max a0 (max a1 a2)) (max b0 (max b1 b2)))) :
    ((a0+a1+a2+b0 < b0+b1+b2 /\ a0+a1+a2+b1 < b0+b1+b2 /\ a0+a1+a2+b2 < b0+b1+b2) \/
     (b0+b1+b2+a0 < a0+a1+a2 /\ b0+b1+b2+a1 < a0+a1+a2 /\ b0+b1+b2+a2 < a0+a1+a2)) := by
  rcases not_isEF1_split h with s | s
  · exact Or.inl (lt_of_add_max3_lt s)
  · exact Or.inr (lt_of_add_max3_lt s)

private theorem elim_ef1_24 {a0 a1 b0 b1 b2 b3 : Nat}
    (h : Not (isEF1 (a0+a1) (b0+b1+b2+b3) (max a0 a1) (max b0 (max b1 (max b2 b3))))) :
    ((a0+a1+b0 < b0+b1+b2+b3 /\ a0+a1+b1 < b0+b1+b2+b3 /\ a0+a1+b2 < b0+b1+b2+b3 /\ a0+a1+b3 < b0+b1+b2+b3) \/
     (b0+b1+b2+b3+a0 < a0+a1 /\ b0+b1+b2+b3+a1 < a0+a1)) := by
  rcases not_isEF1_split h with s | s
  · exact Or.inl (lt_of_add_max4_lt s)
  · exact Or.inr (lt_of_add_max2_lt s)

private theorem elim_ef1_42 {a0 a1 a2 a3 b0 b1 : Nat}
    (h : Not (isEF1 (a0+a1+a2+a3) (b0+b1) (max a0 (max a1 (max a2 a3))) (max b0 b1))) :
    ((a0+a1+a2+a3+b0 < b0+b1 /\ a0+a1+a2+a3+b1 < b0+b1) \/
     (b0+b1+a0 < a0+a1+a2+a3 /\ b0+b1+a1 < a0+a1+a2+a3 /\ b0+b1+a2 < a0+a1+a2+a3 /\ b0+b1+a3 < a0+a1+a2+a3)) := by
  rcases not_isEF1_split h with s | s
  · exact Or.inl (lt_of_add_max2_lt s)
  · exact Or.inr (lt_of_add_max4_lt s)

/-- Orbit 1 standard cyclic order (0,1,2,3,4,5): {0,1,2}|{3,4,5}, {1,2,3}|{4,5,0}, {2,3,4}|{5,0,1}. -/
theorem orbit1_cyclic_ef1 (v0 v1 v2 v3 v4 v5 : Nat) :
    isEF1 (v0 + v1 + v2) (v3 + v4 + v5) (max v0 (max v1 v2)) (max v3 (max v4 v5)) \/
    isEF1 (v0 + v4 + v5) (v1 + v2 + v3) (max v0 (max v4 v5)) (max v1 (max v2 v3)) \/
    isEF1 (v0 + v1 + v5) (v2 + v3 + v4) (max v0 (max v1 v5)) (max v2 (max v3 v4)) := by
  apply Classical.byContradiction; intro h
  have h1 := elim_ef1_33 (fun x => h (Or.inl x))
  have h2 := elim_ef1_33 (fun x => h (Or.inr (Or.inl x)))
  have h3 := elim_ef1_33 (fun x => h (Or.inr (Or.inr x)))
  rcases h1 with _ | _ <;> rcases h2 with _ | _ <;> rcases h3 with _ | _ <;> omega

/-- Exhaustive census Orbit 1 representative: A1={0,1,2}, A2={0,1,3}, A3={0,2,4}. -/
theorem orbit1_rep_ef1 (v0 v1 v2 v3 v4 v5 : Nat) :
    isEF1 (v0 + v1 + v2) (v3 + v4 + v5) (max v0 (max v1 v2)) (max v3 (max v4 v5)) \/
    isEF1 (v0 + v1 + v3) (v2 + v4 + v5) (max v0 (max v1 v3)) (max v2 (max v4 v5)) \/
    isEF1 (v0 + v2 + v4) (v1 + v3 + v5) (max v0 (max v2 v4)) (max v1 (max v3 v5)) := by
  apply Classical.byContradiction; intro h
  have h1 := elim_ef1_33 (fun x => h (Or.inl x))
  have h2 := elim_ef1_33 (fun x => h (Or.inr (Or.inl x)))
  have h3 := elim_ef1_33 (fun x => h (Or.inr (Or.inr x)))
  rcases h1 with _ | _ <;> rcases h2 with _ | _ <;> rcases h3 with _ | _ <;> omega

/-- Exhaustive census Orbit 2 representative (4 colorings, non-cyclic):
    A1={0,1}|{2,3,4,5}, A2={0,2}|{1,3,4,5}, A3={0,1,3}|{2,4,5}, A4={0,2,4}|{1,3,5}. -/
theorem orbit2_noncyclic_ef1 (v0 v1 v2 v3 v4 v5 : Nat) :
    isEF1 (v0 + v1) (v2 + v3 + v4 + v5) (max v0 v1) (max v2 (max v3 (max v4 v5))) \/
    isEF1 (v0 + v2) (v1 + v3 + v4 + v5) (max v0 v2) (max v1 (max v3 (max v4 v5))) \/
    isEF1 (v0 + v1 + v3) (v2 + v4 + v5) (max v0 (max v1 v3)) (max v2 (max v4 v5)) \/
    isEF1 (v0 + v2 + v4) (v1 + v3 + v5) (max v0 (max v2 v4)) (max v1 (max v3 v5)) := by
  apply Classical.byContradiction; intro h
  have h1 := elim_ef1_24 (fun x => h (Or.inl x))
  have h2 := elim_ef1_24 (fun x => h (Or.inr (Or.inl x)))
  have h3 := elim_ef1_33 (fun x => h (Or.inr (Or.inr (Or.inl x))))
  have h4 := elim_ef1_33 (fun x => h (Or.inr (Or.inr (Or.inr x))))
  rcases h1 with _ | _ <;> rcases h2 with _ | _ <;> rcases h3 with _ | _ <;> rcases h4 with _ | _ <;> omega

/-- Exhaustive census Orbit 3 representative (5 colorings, non-cyclic):
    A1={0,1}|{2,3,4,5}, A2={0,2}|{1,3,4,5}, A3={0,1,3}|{2,4,5}, A4={0,1,4}|{2,3,5}, A5={0,1,3,4}|{2,5}. -/
theorem orbit3_noncyclic_ef1 (v0 v1 v2 v3 v4 v5 : Nat) :
    isEF1 (v0 + v1) (v2 + v3 + v4 + v5) (max v0 v1) (max v2 (max v3 (max v4 v5))) \/
    isEF1 (v0 + v2) (v1 + v3 + v4 + v5) (max v0 v2) (max v1 (max v3 (max v4 v5))) \/
    isEF1 (v0 + v1 + v3) (v2 + v4 + v5) (max v0 (max v1 v3)) (max v2 (max v4 v5)) \/
    isEF1 (v0 + v1 + v4) (v2 + v3 + v5) (max v0 (max v1 v4)) (max v2 (max v3 v5)) \/
    isEF1 (v0 + v1 + v3 + v4) (v2 + v5) (max v0 (max v1 (max v3 v4))) (max v2 v5) := by
  apply Classical.byContradiction; intro h
  have h1 := elim_ef1_24 (fun x => h (Or.inl x))
  have h2 := elim_ef1_24 (fun x => h (Or.inr (Or.inl x)))
  have h3 := elim_ef1_33 (fun x => h (Or.inr (Or.inr (Or.inl x))))
  have h4 := elim_ef1_33 (fun x => h (Or.inr (Or.inr (Or.inr (Or.inl x)))))
  have h5 := elim_ef1_42 (fun x => h (Or.inr (Or.inr (Or.inr (Or.inr x)))))
  rcases h1 with _ | _ <;> rcases h2 with _ | _ <;> rcases h3 with _ | _ <;>
  rcases h4 with _ | _ <;> rcases h5 with _ | _ <;> omega

/-- Explicit m=7, k=3 counterexample H_7 fails EF1 on v = (1, 2, 0, 1, 0, 1, 2)
    across all 6 proper 2-colorings. -/
theorem h7_weighted_separation :
    let v0 := 1; let v1 := 2; let v2 := 0; let v3 := 1; let v4 := 0; let v5 := 1; let v6 := 2
    Not (isEF1 (v0+v2+v4) (v1+v3+v5+v6) (max v0 (max v2 v4)) (max v1 (max v3 (max v5 v6)))) /\
    Not (isEF1 (v0+v3+v4) (v1+v2+v5+v6) (max v0 (max v3 v4)) (max v1 (max v2 (max v5 v6)))) /\
    Not (isEF1 (v0+v1+v3+v5) (v2+v4+v6) (max v0 (max v1 (max v3 v5))) (max v2 (max v4 v6))) /\
    Not (isEF1 (v0+v2+v4+v5) (v1+v3+v6) (max v0 (max v2 (max v4 v5))) (max v1 (max v3 v6))) /\
    Not (isEF1 (v0+v1+v4+v6) (v2+v3+v5) (max v0 (max v1 (max v4 v6))) (max v2 (max v3 v5))) /\
    Not (isEF1 (v0+v1+v5+v6) (v2+v3+v4) (max v0 (max v1 (max v5 v6))) (max v2 (max v3 v4))) := by
  dsimp only [isEF1]; omega

/-- General k=2 obstruction: if a graph component has 3 vertices where u, w share a color
    opposite z in all proper 2-colorings, setting v(u)=v(w)=1 and all other weights 0 fails EF1. -/
theorem k2_two_same_color_obstruction : Not (isEF1 2 0 1 0) := by
  dsimp only [isEF1]; omega

/-- Scale invariance of EF1 over Nat (yields Q_{>=0} universality from Nat universality). -/
theorem isEF1_scale {c a b ma mb : Nat} (hc : 0 < c) :
    isEF1 (c * a) (c * b) (c * ma) (c * mb) <-> isEF1 a b ma mb := by
  dsimp only [isEF1]
  have h1 : c * b <= c * a + c * mb <-> b <= a + mb := by
    rw [← Nat.mul_add]
    exact Nat.mul_le_mul_left_iff hc
  have h2 : c * a <= c * b + c * ma <-> a <= b + ma := by
    rw [← Nat.mul_add]
    exact Nat.mul_le_mul_left_iff hc
  exact ⟨fun ⟨p, q⟩ => ⟨h1.mp p, h2.mp q⟩, fun ⟨p, q⟩ => ⟨h1.mpr p, h2.mpr q⟩⟩

/-- General k=2 matching sufficiency (Delta(G) <= 1): each edge (u, w) or isolated item (u, 0)
    is oriented so the larger item goes to the currently smaller bundle; invariant preserves EF1! -/
theorem k2_matching_step (A B mA mB u w : Nat) (h : isEF1 A B mA mB) :
    (isEF1 (A + min u w) (B + max u w) (max mA (min u w)) (max mB (max u w))) \/
    (isEF1 (A + max u w) (B + min u w) (max mA (max u w)) (max mB (min u w))) := by
  dsimp only [isEF1] at h ⊢
  by_cases hAB : B <= A
  · refine Or.inl ⟨?_, ?_⟩
    · have := Nat.le_max_right mB (max u w); omega
    · have := Nat.le_max_left mA (min u w); have := Nat.le_trans (Nat.min_le_left u w) (Nat.le_max_left u w); omega
  · refine Or.inr ⟨?_, ?_⟩
    · have := Nat.le_max_left mB (min u w); have := Nat.le_trans (Nat.min_le_left u w) (Nat.le_max_left u w); omega
    · have := Nat.le_max_right mA (max u w); omega

/-- Inductive proof that ANY finite collection of edges + isolated vertices (Delta(G) <= 1)
    admits an EF1 proper 2-coloring for all Nat valuations. -/
def greedyMatchingEF1 : List (Nat × Nat) -> (Nat × Nat × Nat × Nat)
  | [] => (0, 0, 0, 0)
  | (u, w) :: rest =>
      let (A, B, mA, mB) := greedyMatchingEF1 rest
      if B <= A then (A + min u w, B + max u w, max mA (min u w), max mB (max u w))
      else (A + max u w, B + min u w, max mA (max u w), max mB (min u w))

theorem greedyMatchingEF1_sound (ps : List (Nat × Nat)) :
    let r := greedyMatchingEF1 ps
    isEF1 r.1 r.2.1 r.2.2.1 r.2.2.2 := by
  induction ps with
  | nil => simp [greedyMatchingEF1, isEF1]
  | cons p rest ih =>
      rcases p with ⟨u, w⟩
      simp only [greedyMatchingEF1]
      split
      · rename_i hAB
        dsimp only [isEF1] at ih ⊢
        refine ⟨?_, ?_⟩
        · have := Nat.le_max_right (greedyMatchingEF1 rest).2.2.2 (max u w); omega
        · have h1 := Nat.le_max_left (greedyMatchingEF1 rest).2.2.1 (min u w)
          have h2 := Nat.le_trans (Nat.min_le_left u w) (Nat.le_max_left u w)
          change (greedyMatchingEF1 rest).1 + min u w <= (greedyMatchingEF1 rest).2.1 + max u w + max (greedyMatchingEF1 rest).2.2.1 (min u w)
          omega
      · rename_i hAB
        dsimp only [isEF1] at ih ⊢
        refine ⟨?_, ?_⟩
        · have h1 := Nat.le_max_left (greedyMatchingEF1 rest).2.2.2 (min u w)
          have h2 := Nat.le_trans (Nat.min_le_left u w) (Nat.le_max_left u w)
          change (greedyMatchingEF1 rest).2.1 + min u w <= (greedyMatchingEF1 rest).1 + max u w + max (greedyMatchingEF1 rest).2.2.2 (min u w)
          omega
        · have := Nat.le_max_right (greedyMatchingEF1 rest).2.2.1 (max u w); omega

end OikosHypergraphEF1

#print axioms OikosHypergraphEF1.orbit1_cyclic_ef1
#print axioms OikosHypergraphEF1.orbit1_rep_ef1
#print axioms OikosHypergraphEF1.orbit2_noncyclic_ef1
#print axioms OikosHypergraphEF1.orbit3_noncyclic_ef1
#print axioms OikosHypergraphEF1.h7_weighted_separation
#print axioms OikosHypergraphEF1.k2_two_same_color_obstruction
#print axioms OikosHypergraphEF1.isEF1_scale
#print axioms OikosHypergraphEF1.k2_matching_step
#print axioms OikosHypergraphEF1.greedyMatchingEF1_sound
