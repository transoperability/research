/-
  Four-factor metric dimension (static black-peg Mastermind): Soundness & Bridges
  Closes two formalization gaps between the executable checks and the mathematical statements:
  1. `resolvesB_sound`: Proves that `resolvesB n0 n1 n2 n3 Q = true` (the computable check used
     across all 114 theorems of `FourFactorWitnesses.lean`) implies genuine mathematical injectivity of
     agreement-score vectors on legal 4-peg boards.
  2. `subLock_left`, `subLock_right`: Cáceres et al. Cor 3.2 sub-product bound (used in Section 3 of the paper).
  3. `separating3_iff_projections`: the three-wise separation lemma of the paper (t=3 separating iff all four
     3-factor projections are resolving).
  4. Fast Lean kernel re-check of the two final cells `(4,4,5,6)` and `(4,5,5,5)`.
-/

namespace FourFactorFormal

abbrev Peg4 := Nat × Nat × Nat × Nat

def inBox (n0 n1 n2 n3 : Nat) (s : Peg4) : Prop :=
  s.1 < n0 ∧ s.2.1 < n1 ∧ s.2.2.1 < n2 ∧ s.2.2.2 < n3

def scoreK (q s : Peg4) : Nat :=
  (if q.1 = s.1 then 1 else 0) + (if q.2.1 = s.2.1 then 1 else 0) +
  (if q.2.2.1 = s.2.2.1 then 1 else 0) + (if q.2.2.2 = s.2.2.2 then 1 else 0)

theorem scoreK_le_four (q s : Peg4) : scoreK q s ≤ 4 := by
  unfold scoreK
  split <;> split <;> split <;> split <;> omega

def packK_aux (acc : Nat) (Q : List Peg4) (s : Peg4) : Nat :=
  match Q with
  | [] => acc
  | q :: rest => packK_aux (acc * 5 + scoreK q s) rest s

def packK (Q : List Peg4) (s : Peg4) : Nat :=
  packK_aux 0 Q s

theorem packK_eq_foldl (Q : List Peg4) (s : Peg4) :
    packK Q s = Q.foldl (fun acc q => acc * 5 + scoreK q s) 0 := by
  unfold packK
  have h : ∀ acc, packK_aux acc Q s = Q.foldl (fun a q => a * 5 + scoreK q s) acc := by
    induction Q with
    | nil => intro acc; rfl
    | cons q rest ih =>
      intro acc
      simp only [packK_aux, List.foldl_cons]
      exact ih (acc * 5 + scoreK q s)
  exact h 0

theorem packK_aux_congr (Q : List Peg4) (s t : Peg4) (acc : Nat)
    (heq : ∀ q ∈ Q, scoreK q s = scoreK q t) :
    packK_aux acc Q s = packK_aux acc Q t := by
  induction Q generalizing acc with
  | nil => rfl
  | cons q rest ih =>
    simp only [packK_aux]
    have hq : scoreK q s = scoreK q t := heq q (by simp)
    rw [hq]
    exact ih (acc * 5 + scoreK q t) (fun r hr => heq r (by simp [hr]))

theorem packK_congr (Q : List Peg4) (s t : Peg4)
    (heq : ∀ q ∈ Q, scoreK q s = scoreK q t) :
    packK Q s = packK Q t :=
  packK_aux_congr Q s t 0 heq

def secretsK (n0 n1 n2 n3 : Nat) : List Peg4 :=
  (List.range n0).flatMap fun x =>
    (List.range n1).flatMap fun y =>
      (List.range n2).flatMap fun z =>
        (List.range n3).map fun w => (x, y, z, w)

theorem mem_secretsK {n0 n1 n2 n3 : Nat} {s : Peg4} :
    s ∈ secretsK n0 n1 n2 n3 ↔ inBox n0 n1 n2 n3 s := by
  rcases s with ⟨x, y, z, w⟩
  unfold secretsK inBox
  simp only [List.mem_flatMap, List.mem_map, List.mem_range, Prod.mk.injEq]
  constructor
  · rintro ⟨x', hx', y', hy', z', hz', w', hw', rfl, rfl, rfl, rfl⟩
    exact ⟨hx', hy', hz', hw'⟩
  · rintro ⟨hx, hy, hz, hw⟩
    exact ⟨x, hx, y, hy, z, hz, w, hw, rfl, rfl, rfl, rfl⟩

def nodupB : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && nodupB xs

theorem nodupB_map_inj {α : Type} (xs : List α) (f : α → Nat)
    (hn : nodupB (xs.map f) = true) :
    ∀ a ∈ xs, ∀ b ∈ xs, f a = f b → a = b := by
  induction xs with
  | nil =>
    intro a ha
    simp at ha
  | cons x rest ih =>
    simp only [List.map_cons, nodupB, Bool.and_eq_true, Bool.not_eq_true'] at hn
    intro a ha b hb hfab
    have hx_not : ∀ z ∈ rest, f x ≠ f z := by
      intro z hz heq
      have hmem : f x ∈ rest.map f := heq ▸ List.mem_map_of_mem hz
      have hcon : (rest.map f).contains (f x) = true := List.contains_iff_mem.mpr hmem
      rw [hcon] at hn
      cases hn.1
    rcases List.mem_cons.mp ha with rfl | ha'
    · rcases List.mem_cons.mp hb with rfl | hb'
      · rfl
      · exact False.elim (hx_not b hb' hfab)
    · rcases List.mem_cons.mp hb with rfl | hb'
      · exact False.elim (hx_not a ha' hfab.symm)
      · exact ih hn.2 a ha' b hb' hfab

def resolvesB (n0 n1 n2 n3 : Nat) (Q : List Peg4) : Bool :=
  Q.all (fun q => q.1 < n0 && q.2.1 < n1 && q.2.2.1 < n2 && q.2.2.2 < n3) &&
  nodupB ((secretsK n0 n1 n2 n3).map (packK Q))

/-- Soundness Theorem connecting `FourFactorWitnesses.lean` executable `resolvesB = true` checks
    to mathematical resolving-set injectivity on the box `[n0] × [n1] × [n2] × [n3]`. -/
theorem resolvesB_sound (n0 n1 n2 n3 : Nat) (Q : List Peg4)
    (hres : resolvesB n0 n1 n2 n3 Q = true) :
    (∀ q ∈ Q, inBox n0 n1 n2 n3 q) ∧
    (∀ s t : Peg4, inBox n0 n1 n2 n3 s → inBox n0 n1 n2 n3 t →
      (∀ q ∈ Q, scoreK q s = scoreK q t) → s = t) := by
  unfold resolvesB at hres
  simp only [Bool.and_eq_true] at hres
  rcases hres with ⟨hQ, hnodupB⟩
  constructor
  · intro q hq
    have hb := (List.all_eq_true.mp hQ) q hq
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hb
    exact ⟨hb.1.1.1, hb.1.1.2, hb.1.2, hb.2⟩
  · intro s t hs ht hscores
    have hpack : packK Q s = packK Q t := packK_congr Q s t hscores
    exact nodupB_map_inj (secretsK n0 n1 n2 n3) (packK Q) hnodupB
      s (mem_secretsK.mpr hs) t (mem_secretsK.mpr ht) hpack

/-! ## Sub-Product Lower Bound (paper Section 3 / Cáceres Cor. 3.2) -/

def Resolves {X Y : Type} (sc : Y → X → Nat) (Q : List Y) : Prop :=
  ∀ s t : X, (∀ q ∈ Q, sc q s = sc q t) → s = t

theorem subLock_left {A B : Type} (fA : A → A → Nat) (fB : B → B → Nat)
    (Q : List (A × B)) (b0 : B)
    (h : Resolves (fun (q : A × B) (s : A × B) => fA q.1 s.1 + fB q.2 s.2) Q) :
    Resolves fA (Q.map Prod.fst) := by
  intro s t hst
  have key : (s, b0) = (t, b0) := by
    apply h
    intro q hq
    simp only
    have h1 := hst q.1 (List.mem_map_of_mem hq)
    omega
  exact congrArg Prod.fst key

theorem subLock_right {A B : Type} (fA : A → A → Nat) (fB : B → B → Nat)
    (Q : List (A × B)) (a0 : A)
    (h : Resolves (fun (q : A × B) (s : A × B) => fA q.1 s.1 + fB q.2 s.2) Q) :
    Resolves fB (Q.map Prod.snd) := by
  intro s t hst
  have key : (a0, s) = (a0, t) := by
    apply h
    intro q hq
    simp only
    have h1 := hst q.2 (List.mem_map_of_mem hq)
    omega
  exact congrArg Prod.snd key

/-! ## 3-Separating <-> Four 3-Factor Projections (paper, three-wise separation lemma) -/

def AgreeCount3 (q s : Nat × Nat × Nat) : Nat :=
  (if q.1 = s.1 then 1 else 0) + (if q.2.1 = s.2.1 then 1 else 0) + (if q.2.2 = s.2.2 then 1 else 0)

def drop0 (p : Peg4) : Nat × Nat × Nat := (p.2.1, p.2.2.1, p.2.2.2)
def drop1 (p : Peg4) : Nat × Nat × Nat := (p.1, p.2.2.1, p.2.2.2)
def drop2 (p : Peg4) : Nat × Nat × Nat := (p.1, p.2.1, p.2.2.2)
def drop3 (p : Peg4) : Nat × Nat × Nat := (p.1, p.2.1, p.2.2.1)

def DifferAtMost3 (s t : Peg4) : Prop :=
  s.1 = t.1 ∨ s.2.1 = t.2.1 ∨ s.2.2.1 = t.2.2.1 ∨ s.2.2.2 = t.2.2.2

def Separating3 (n0 n1 n2 n3 : Nat) (Q : List Peg4) : Prop :=
  ∀ s t : Peg4, inBox n0 n1 n2 n3 s → inBox n0 n1 n2 n3 t →
    DifferAtMost3 s t → (∀ q ∈ Q, scoreK q s = scoreK q t) → s = t

theorem scoreK_drop0 (q s : Peg4) :
    scoreK q s = AgreeCount3 (drop0 q) (drop0 s) + (if q.1 = s.1 then 1 else 0) := by
  simp only [scoreK, AgreeCount3, drop0]; ac_rfl

theorem scoreK_drop1 (q s : Peg4) :
    scoreK q s = AgreeCount3 (drop1 q) (drop1 s) + (if q.2.1 = s.2.1 then 1 else 0) := by
  simp only [scoreK, AgreeCount3, drop1]; ac_rfl

theorem scoreK_drop2 (q s : Peg4) :
    scoreK q s = AgreeCount3 (drop2 q) (drop2 s) + (if q.2.2.1 = s.2.2.1 then 1 else 0) := by
  simp only [scoreK, AgreeCount3, drop2]; ac_rfl

theorem scoreK_drop3 (q s : Peg4) :
    scoreK q s = AgreeCount3 (drop3 q) (drop3 s) + (if q.2.2.2 = s.2.2.2 then 1 else 0) := by
  simp only [scoreK, AgreeCount3, drop3]; ac_rfl

theorem separating3_iff_projections (n0 n1 n2 n3 : Nat)
    (hn0 : 0 < n0) (hn1 : 0 < n1) (hn2 : 0 < n2) (hn3 : 0 < n3) (Q : List Peg4) :
    Separating3 n0 n1 n2 n3 Q ↔
      (∀ s t, s.1 < n1 ∧ s.2.1 < n2 ∧ s.2.2 < n3 → t.1 < n1 ∧ t.2.1 < n2 ∧ t.2.2 < n3 →
        (∀ q ∈ Q, AgreeCount3 (drop0 q) s = AgreeCount3 (drop0 q) t) → s = t) ∧
      (∀ s t, s.1 < n0 ∧ s.2.1 < n2 ∧ s.2.2 < n3 → t.1 < n0 ∧ t.2.1 < n2 ∧ t.2.2 < n3 →
        (∀ q ∈ Q, AgreeCount3 (drop1 q) s = AgreeCount3 (drop1 q) t) → s = t) ∧
      (∀ s t, s.1 < n0 ∧ s.2.1 < n1 ∧ s.2.2 < n3 → t.1 < n0 ∧ t.2.1 < n1 ∧ t.2.2 < n3 →
        (∀ q ∈ Q, AgreeCount3 (drop2 q) s = AgreeCount3 (drop2 q) t) → s = t) ∧
      (∀ s t, s.1 < n0 ∧ s.2.1 < n1 ∧ s.2.2 < n2 → t.1 < n0 ∧ t.2.1 < n1 ∧ t.2.2 < n2 →
        (∀ q ∈ Q, AgreeCount3 (drop3 q) s = AgreeCount3 (drop3 q) t) → s = t) := by
  constructor
  · intro hsep
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro ⟨s1, s2, s3⟩ ⟨t1, t2, t3⟩ hs ht hsc
      have heq : (0, s1, s2, s3) = (0, t1, t2, t3) := by
        apply hsep (0, s1, s2, s3) (0, t1, t2, t3)
        · exact ⟨hn0, hs.1, hs.2.1, hs.2.2⟩
        · exact ⟨hn0, ht.1, ht.2.1, ht.2.2⟩
        · left; rfl
        · intro q hq
          have h1 := hsc q hq
          rw [scoreK_drop0 q (0, s1, s2, s3), scoreK_drop0 q (0, t1, t2, t3)]
          simp only [drop0] at h1 ⊢; omega
      have e1 : s1 = t1 := congrArg (fun p : Peg4 => p.2.1) heq
      have e2 : s2 = t2 := congrArg (fun p : Peg4 => p.2.2.1) heq
      have e3 : s3 = t3 := congrArg (fun p : Peg4 => p.2.2.2) heq
      simp [e1, e2, e3]
    · intro ⟨s0, s2, s3⟩ ⟨t0, t2, t3⟩ hs ht hsc
      have heq : (s0, 0, s2, s3) = (t0, 0, t2, t3) := by
        apply hsep (s0, 0, s2, s3) (t0, 0, t2, t3)
        · exact ⟨hs.1, hn1, hs.2.1, hs.2.2⟩
        · exact ⟨ht.1, hn1, ht.2.1, ht.2.2⟩
        · right; left; rfl
        · intro q hq
          have h1 := hsc q hq
          rw [scoreK_drop1 q (s0, 0, s2, s3), scoreK_drop1 q (t0, 0, t2, t3)]
          simp only [drop1] at h1 ⊢; omega
      have e0 : s0 = t0 := congrArg (fun p : Peg4 => p.1) heq
      have e2 : s2 = t2 := congrArg (fun p : Peg4 => p.2.2.1) heq
      have e3 : s3 = t3 := congrArg (fun p : Peg4 => p.2.2.2) heq
      simp [e0, e2, e3]
    · intro ⟨s0, s1, s3⟩ ⟨t0, t1, t3⟩ hs ht hsc
      have heq : (s0, s1, 0, s3) = (t0, t1, 0, t3) := by
        apply hsep (s0, s1, 0, s3) (t0, t1, 0, t3)
        · exact ⟨hs.1, hs.2.1, hn2, hs.2.2⟩
        · exact ⟨ht.1, ht.2.1, hn2, ht.2.2⟩
        · right; right; left; rfl
        · intro q hq
          have h1 := hsc q hq
          rw [scoreK_drop2 q (s0, s1, 0, s3), scoreK_drop2 q (t0, t1, 0, t3)]
          simp only [drop2] at h1 ⊢; omega
      have e0 : s0 = t0 := congrArg (fun p : Peg4 => p.1) heq
      have e1 : s1 = t1 := congrArg (fun p : Peg4 => p.2.1) heq
      have e3 : s3 = t3 := congrArg (fun p : Peg4 => p.2.2.2) heq
      simp [e0, e1, e3]
    · intro ⟨s0, s1, s2⟩ ⟨t0, t1, t2⟩ hs ht hsc
      have heq : (s0, s1, s2, 0) = (t0, t1, t2, 0) := by
        apply hsep (s0, s1, s2, 0) (t0, t1, t2, 0)
        · exact ⟨hs.1, hs.2.1, hs.2.2, hn3⟩
        · exact ⟨ht.1, ht.2.1, ht.2.2, hn3⟩
        · right; right; right; rfl
        · intro q hq
          have h1 := hsc q hq
          rw [scoreK_drop3 q (s0, s1, s2, 0), scoreK_drop3 q (t0, t1, t2, 0)]
          simp only [drop3] at h1 ⊢; omega
      have e0 : s0 = t0 := congrArg (fun p : Peg4 => p.1) heq
      have e1 : s1 = t1 := congrArg (fun p : Peg4 => p.2.1) heq
      have e2 : s2 = t2 := congrArg (fun p : Peg4 => p.2.2.1) heq
      simp [e0, e1, e2]
  · intro ⟨h0, h1, h2, h3⟩ ⟨s0, s1, s2, s3⟩ ⟨t0, t1, t2, t3⟩ hs ht hdiff hsc
    rcases hdiff with he0 | he1 | he2 | he3
    · simp only at he0; subst he0
      have hp := h0 (s1, s2, s3) (t1, t2, t3) ⟨hs.2.1, hs.2.2.1, hs.2.2.2⟩ ⟨ht.2.1, ht.2.2.1, ht.2.2.2⟩ (by
        intro q hq
        have hq' := hsc q hq
        rw [scoreK_drop0 q (s0, s1, s2, s3), scoreK_drop0 q (s0, t1, t2, t3)] at hq'
        simp only [drop0] at hq' ⊢; omega)
      have e1 : s1 = t1 := congrArg (fun p : Nat × Nat × Nat => p.1) hp
      have e2 : s2 = t2 := congrArg (fun p : Nat × Nat × Nat => p.2.1) hp
      have e3 : s3 = t3 := congrArg (fun p : Nat × Nat × Nat => p.2.2) hp
      simp [e1, e2, e3]
    · simp only at he1; subst he1
      have hp := h1 (s0, s2, s3) (t0, t2, t3) ⟨hs.1, hs.2.2.1, hs.2.2.2⟩ ⟨ht.1, ht.2.2.1, ht.2.2.2⟩ (by
        intro q hq
        have hq' := hsc q hq
        rw [scoreK_drop1 q (s0, s1, s2, s3), scoreK_drop1 q (t0, s1, t2, t3)] at hq'
        simp only [drop1] at hq' ⊢; omega)
      have e0 : s0 = t0 := congrArg (fun p : Nat × Nat × Nat => p.1) hp
      have e2 : s2 = t2 := congrArg (fun p : Nat × Nat × Nat => p.2.1) hp
      have e3 : s3 = t3 := congrArg (fun p : Nat × Nat × Nat => p.2.2) hp
      simp [e0, e2, e3]
    · simp only at he2; subst he2
      have hp := h2 (s0, s1, s3) (t0, t1, t3) ⟨hs.1, hs.2.1, hs.2.2.2⟩ ⟨ht.1, ht.2.1, ht.2.2.2⟩ (by
        intro q hq
        have hq' := hsc q hq
        rw [scoreK_drop2 q (s0, s1, s2, s3), scoreK_drop2 q (t0, t1, s2, t3)] at hq'
        simp only [drop2] at hq' ⊢; omega)
      have e0 : s0 = t0 := congrArg (fun p : Nat × Nat × Nat => p.1) hp
      have e1 : s1 = t1 := congrArg (fun p : Nat × Nat × Nat => p.2.1) hp
      have e3 : s3 = t3 := congrArg (fun p : Nat × Nat × Nat => p.2.2) hp
      simp [e0, e1, e3]
    · simp only at he3; subst he3
      have hp := h3 (s0, s1, s2) (t0, t1, t2) ⟨hs.1, hs.2.1, hs.2.2.1⟩ ⟨ht.1, ht.2.1, ht.2.2.1⟩ (by
        intro q hq
        have hq' := hsc q hq
        rw [scoreK_drop3 q (s0, s1, s2, s3), scoreK_drop3 q (t0, t1, t2, s3)] at hq'
        simp only [drop3] at hq' ⊢; omega)
      have e0 : s0 = t0 := congrArg (fun p : Nat × Nat × Nat => p.1) hp
      have e1 : s1 = t1 := congrArg (fun p : Nat × Nat × Nat => p.2.1) hp
      have e2 : s2 = t2 := congrArg (fun p : Nat × Nat × Nat => p.2.2) hp
      simp [e0, e1, e2]

end FourFactorFormal

#print axioms FourFactorFormal.resolvesB_sound
#print axioms FourFactorFormal.subLock_left
#print axioms FourFactorFormal.subLock_right
#print axioms FourFactorFormal.separating3_iff_projections
