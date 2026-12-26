/-
FragmentaryStemmaHelly.lean
Formal verification (Lean 4.35.0 Init only, zero sorryAx) of the Unbounded
Helly Obstruction for Fragmentary Stemma Cutting-Planes (arXiv:2611.37754v1 §2.3):

1. Universal rooted cascade F_k (k >= 3) on n = k + 1 witnesses:
   - Pairwise compatible & every (k-1)-element subset is jointly completable
     (constructive two-chain witness `looWitness`).
   - Full k-set F_k is jointly UNSAT (`cascade_unsat`).
2. Root-pinned Unrooted-to-Rooted equivalence (`unrooted_cascade_unsat`,
   `unrooted_cascade_loo_sat`):
   - Mapping F_k to U_k on k + 2 witnesses yields explicit MUS_k for EVERY k >= 3
     in BOTH rooted and unrooted fragmentary stemmatology (Helly = infinity).
-/

namespace FragmentaryStemma

/-- Two full clades on `n` witnesses are rooted-compatible iff disjoint or nested. -/
def RootedCompat {n : Nat} (c1 c2 : Fin n → Bool) : Prop :=
  (∀ v : Fin n, c1 v = true → c2 v = false) ∨
  (∀ v : Fin n, c1 v = true → c2 v = true) ∨
  (∀ v : Fin n, c2 v = true → c1 v = true)

/-- Two full bipartitions on `n` witnesses are unrooted-compatible iff at least one
    of the four gametes (1,1), (1,0), (0,1), (0,0) does not occur. -/
def UnrootedCompat {n : Nat} (s1 s2 : Fin n → Bool) : Prop :=
  (∀ v : Fin n, !(s1 v && s2 v) = true) ∨
  (∀ v : Fin n, !(s1 v && !s2 v) = true) ∨
  (∀ v : Fin n, !(!s1 v && s2 v) = true) ∨
  (∀ v : Fin n, !(!s1 v && !s2 v) = true)

structure PartialFamily (n : Nat) where
  pos : Fin n → Bool
  neg : Fin n → Bool

def Extends {n : Nat} (full : Fin n → Bool) (p : PartialFamily n) : Prop :=
  (∀ v : Fin n, p.pos v = true → full v = true) ∧
  (∀ v : Fin n, p.neg v = true → full v = false)

/-- Explicit rooted cascade family F_k on k + 1 witnesses (0-indexed j : Fin k):
    pos_j = {j, j+1}
    neg_j = {j+2, ..., k} if j + 1 < k, else {0} (when j = k - 1). -/
def cascade (k : Nat) (_hk : 3 ≤ k) (j : Fin k) : PartialFamily (k + 1) where
  pos v := decide (v.val = j.val ∨ v.val = j.val + 1)
  neg v :=
    if j.val + 1 < k then decide (j.val + 2 ≤ v.val)
    else decide (v.val = 0)

theorem cascade_unsat (k : Nat) (hk : 3 ≤ k)
    (C : Fin k → Fin (k + 1) → Bool)
    (hext : ∀ j : Fin k, Extends (C j) (cascade k hk j))
    (hcomp : ∀ i j : Fin k, i.val < j.val → RootedCompat (C i) (C j)) :
    False := by
  have hinv : ∀ t : Nat, (ht : t + 1 < k) →
      (∀ v : Nat, (hv : v ≤ k) → v ≤ t + 1 → C ⟨t, Nat.lt_of_succ_lt ht⟩ ⟨v, Nat.lt_succ_of_le hv⟩ = true) ∧
      (∀ v : Nat, (hv : v ≤ k) → t + 2 ≤ v → C ⟨t, Nat.lt_of_succ_lt ht⟩ ⟨v, Nat.lt_succ_of_le hv⟩ = false) := by
    intro t
    induction t with
    | zero =>
      intro ht
      have h0 := hext ⟨0, Nat.lt_of_succ_lt ht⟩
      constructor
      · intro v hv hle
        apply h0.1 ⟨v, Nat.lt_succ_of_le hv⟩
        simp only [cascade, decide_eq_true_eq]
        omega
      · intro v hv hge
        apply h0.2 ⟨v, Nat.lt_succ_of_le hv⟩
        simp only [cascade, ht, ↓reduceIte, decide_eq_true_eq]
        exact hge
    | succ t ih =>
      intro ht
      have ht_prev : t + 1 < k := by omega
      obtain ⟨ih_true, ih_false⟩ := ih ht_prev
      have hcur := hext ⟨t + 1, Nat.lt_of_succ_lt ht⟩
      have hpair := hcomp ⟨t, Nat.lt_of_succ_lt ht_prev⟩ ⟨t + 1, Nat.lt_of_succ_lt ht⟩ (by simp)
      have hv1_prev : C ⟨t, Nat.lt_of_succ_lt ht_prev⟩ ⟨t + 1, by omega⟩ = true :=
        ih_true (t + 1) (by omega) (by omega)
      have hv1_cur : C ⟨t + 1, Nat.lt_of_succ_lt ht⟩ ⟨t + 1, by omega⟩ = true := by
        apply hcur.1 ⟨t + 1, by omega⟩
        simp only [cascade, decide_eq_true_eq]; left; simp
      have hv2_prev : C ⟨t, Nat.lt_of_succ_lt ht_prev⟩ ⟨t + 2, by omega⟩ = false :=
        ih_false (t + 2) (by omega) (by omega)
      have hv2_cur : C ⟨t + 1, Nat.lt_of_succ_lt ht⟩ ⟨t + 2, by omega⟩ = true := by
        apply hcur.1 ⟨t + 2, by omega⟩
        simp only [cascade, decide_eq_true_eq]; right; simp
      have hsub : ∀ v : Fin (k + 1), C ⟨t, Nat.lt_of_succ_lt ht_prev⟩ v = true →
          C ⟨t + 1, Nat.lt_of_succ_lt ht⟩ v = true := by
        rcases hpair with hdisj | hsub | hsup
        · exfalso
          have hf := hdisj ⟨t + 1, by omega⟩ hv1_prev
          rw [hv1_cur] at hf; contradiction
        · exact hsub
        · exfalso
          have ht2 := hsup ⟨t + 2, by omega⟩ hv2_cur
          rw [hv2_prev] at ht2; contradiction
      constructor
      · intro v hv hle
        by_cases hv_le : v ≤ t + 1
        · exact hsub ⟨v, Nat.lt_succ_of_le hv⟩ (ih_true v hv hv_le)
        · have hv_eq : v = t + 2 := by omega
          subst hv_eq
          exact hv2_cur
      · intro v hv hge
        apply hcur.2 ⟨v, Nat.lt_succ_of_le hv⟩
        simp only [cascade, ht, ↓reduceIte, decide_eq_true_eq]
        exact hge
  have hlast_prev : (k - 2) + 1 < k := by omega
  obtain ⟨htrue, hfalse⟩ := hinv (k - 2) hlast_prev
  have hlast := hext ⟨k - 1, by omega⟩
  have hcoll := hcomp ⟨k - 2, by omega⟩ ⟨k - 1, by omega⟩ (by simp; omega)
  have hp_k1 : C ⟨k - 2, by omega⟩ ⟨k - 1, by omega⟩ = true :=
    htrue (k - 1) (by omega) (by omega)
  have hc_k1 : C ⟨k - 1, by omega⟩ ⟨k - 1, by omega⟩ = true := by
    apply hlast.1 ⟨k - 1, by omega⟩
    simp only [cascade, decide_eq_true_eq]; left; simp
  have hp_0 : C ⟨k - 2, by omega⟩ ⟨0, by omega⟩ = true :=
    htrue 0 (by omega) (by omega)
  have hc_0 : C ⟨k - 1, by omega⟩ ⟨0, by omega⟩ = false := by
    apply hlast.2 ⟨0, by omega⟩
    have hnot : ¬((k - 1) + 1 < k) := by omega
    simp [cascade, hnot]
  have hp_k : C ⟨k - 2, by omega⟩ ⟨k, by omega⟩ = false :=
    hfalse k (by omega) (by omega)
  have hc_k : C ⟨k - 1, by omega⟩ ⟨k, by omega⟩ = true := by
    apply hlast.1 ⟨k, by omega⟩
    simp only [cascade, decide_eq_true_eq]; right; omega
  rcases hcoll with hdisj | hsub | hsup
  · have hf := hdisj ⟨k - 1, by omega⟩ hp_k1
    rw [hc_k1] at hf; contradiction
  · have ht0 := hsub ⟨0, by omega⟩ hp_0
    rw [hc_0] at ht0; contradiction
  · have htk := hsup ⟨k, by omega⟩ hc_k
    rw [hp_k] at htk; contradiction

/-- Constructive laminar completion when omitting index `r : Fin k`. -/
def looWitness (k : Nat) (r j : Fin k) (v : Fin (k + 1)) : Bool :=
  if r.val = 0 then
    decide (1 ≤ v.val ∧ v.val ≤ j.val + 1)
  else if j.val < r.val then
    decide (v.val ≤ j.val + 1)
  else
    decide (r.val + 1 ≤ v.val ∧ v.val ≤ j.val + 1)

theorem cascade_loo_sat (k : Nat) (hk : 3 ≤ k) (r : Fin k) :
    (∀ j : Fin k, j ≠ r → Extends (looWitness k r j) (cascade k hk j)) ∧
    (∀ i j : Fin k, i ≠ r → j ≠ r → RootedCompat (looWitness k r i) (looWitness k r j)) := by
  constructor
  · intro j hne
    have hval_ne : j.val ≠ r.val := fun h => hne (Fin.ext h)
    constructor
    · intro v hv
      simp only [cascade, decide_eq_true_eq] at hv
      simp only [looWitness]
      by_cases hr0 : r.val = 0
      · simp only [hr0, ↓reduceIte, decide_eq_true_eq]; omega
      · simp only [hr0, ↓reduceIte]
        by_cases hjr : j.val < r.val
        · simp only [hjr, ↓reduceIte, decide_eq_true_eq]; omega
        · simp only [hjr, ↓reduceIte, decide_eq_true_eq]; omega
    · intro v hv
      simp only [cascade] at hv
      simp only [looWitness]
      by_cases hjlt : j.val + 1 < k
      · simp only [hjlt, ↓reduceIte, decide_eq_true_eq] at hv
        by_cases hr0 : r.val = 0
        · simp only [hr0, ↓reduceIte, decide_eq_false_iff_not]; omega
        · simp only [hr0, ↓reduceIte]
          by_cases hjr : j.val < r.val
          · simp only [hjr, ↓reduceIte, decide_eq_false_iff_not]; omega
          · simp only [hjr, ↓reduceIte, decide_eq_false_iff_not]; omega
      · simp only [hjlt, ↓reduceIte, decide_eq_true_eq] at hv
        by_cases hr0 : r.val = 0
        · simp only [hr0, ↓reduceIte, decide_eq_false_iff_not]; omega
        · simp only [hr0, ↓reduceIte]
          by_cases hjr : j.val < r.val
          · exfalso; omega
          · simp only [hjr, ↓reduceIte, decide_eq_false_iff_not]; omega
  · intro i j _ _
    simp only [looWitness, RootedCompat]
    by_cases hr0 : r.val = 0
    · simp only [hr0, ↓reduceIte]
      by_cases hij : i.val ≤ j.val
      · right; left; intro v hv
        simp only [decide_eq_true_eq] at hv ⊢; omega
      · right; right; intro v hv
        simp only [decide_eq_true_eq] at hv ⊢; omega
    · simp only [hr0, ↓reduceIte]
      by_cases hi : i.val < r.val <;> by_cases hj : j.val < r.val
      · simp only [hi, hj, ↓reduceIte]
        by_cases hij : i.val ≤ j.val
        · right; left; intro v hv
          simp only [decide_eq_true_eq] at hv ⊢; omega
        · right; right; intro v hv
          simp only [decide_eq_true_eq] at hv ⊢; omega
      · simp only [hi, hj, ↓reduceIte]
        left; intro v hv
        simp only [decide_eq_true_eq] at hv
        simp only [decide_eq_false_iff_not]; omega
      · simp only [hi, hj, ↓reduceIte]
        left; intro v hv
        simp only [decide_eq_true_eq] at hv
        simp only [decide_eq_false_iff_not]; omega
      · simp only [hi, hj, ↓reduceIte]
        by_cases hij : i.val ≤ j.val
        · right; left; intro v hv
          simp only [decide_eq_true_eq] at hv ⊢; omega
        · right; right; intro v hv
          simp only [decide_eq_true_eq] at hv ⊢; omega

/-- Root-pinned lift of a partial rooted family to n+1 witnesses (pinning omega = n to neg). -/
def pinRoot {n : Nat} (p : PartialFamily n) : PartialFamily (n + 1) where
  pos v := if h : v.val < n then p.pos ⟨v.val, h⟩ else false
  neg v := if h : v.val < n then p.neg ⟨v.val, h⟩ else true

theorem rooted_compat_implies_unrooted_pin {n : Nat} (c1 c2 : Fin n → Bool)
    (hr : RootedCompat c1 c2) :
    UnrootedCompat
      (fun v : Fin (n + 1) => if h : v.val < n then c1 ⟨v.val, h⟩ else false)
      (fun v : Fin (n + 1) => if h : v.val < n then c2 ⟨v.val, h⟩ else false) := by
  rcases hr with hdisj | hsub | hsup
  · left; intro v
    by_cases hv : v.val < n
    · simp only [hv, ↓reduceDIte]
      cases hc1 : c1 ⟨v.val, hv⟩
      · simp
      · simp [hdisj ⟨v.val, hv⟩ hc1]
    · simp [hv]
  · right; left; intro v
    by_cases hv : v.val < n
    · simp only [hv, ↓reduceDIte]
      cases hc1 : c1 ⟨v.val, hv⟩
      · simp
      · simp [hsub ⟨v.val, hv⟩ hc1]
    · simp [hv]
  · right; right; left; intro v
    by_cases hv : v.val < n
    · simp only [hv, ↓reduceDIte]
      cases hc2 : c2 ⟨v.val, hv⟩
      · simp
      · simp [hsup ⟨v.val, hv⟩ hc2]
    · simp [hv]

theorem unrooted_compat_implies_rooted_compat {n : Nat} (s1 s2 : Fin (n + 1) → Bool)
    (h1 : s1 ⟨n, Nat.lt_succ_self n⟩ = false)
    (h2 : s2 ⟨n, Nat.lt_succ_self n⟩ = false)
    (hu : UnrootedCompat s1 s2) :
    RootedCompat (fun v : Fin n => s1 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩)
                 (fun v : Fin n => s2 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩) := by
  rcases hu with fg11 | fg10 | fg01 | fg00
  · left; intro v hv
    have h := fg11 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩
    cases hs2 : s2 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩ <;> simp_all
  · right; left; intro v hv
    have h := fg10 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩
    cases hs2 : s2 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩ <;> simp_all
  · right; right; intro v hv
    have h := fg01 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩
    cases hs1 : s1 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩ <;> simp_all
  · exfalso
    have h := fg00 ⟨n, Nat.lt_succ_self n⟩
    simp [h1, h2] at h

/-- Unrooted lift of F_k onto k + 2 witnesses is jointly UNSAT for every k >= 3. -/
theorem unrooted_cascade_unsat (k : Nat) (hk : 3 ≤ k)
    (S : Fin k → Fin (k + 2) → Bool)
    (hext : ∀ j : Fin k, Extends (S j) (pinRoot (cascade k hk j)))
    (hcomp : ∀ i j : Fin k, i.val < j.val → UnrootedCompat (S i) (S j)) :
    False := by
  let C : Fin k → Fin (k + 1) → Bool := fun j v => S j ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩
  apply cascade_unsat k hk C
  · intro j
    have hj := hext j
    constructor
    · intro v hv; exact hj.1 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩ (by simp [pinRoot, v.isLt, hv])
    · intro v hv; exact hj.2 ⟨v.val, Nat.lt_succ_of_lt v.isLt⟩ (by simp [pinRoot, v.isLt, hv])
  · intro i j hij
    have hi0 : S i ⟨k + 1, Nat.lt_succ_self (k + 1)⟩ = false :=
      (hext i).2 ⟨k + 1, Nat.lt_succ_self (k + 1)⟩ (by simp [pinRoot])
    have hj0 : S j ⟨k + 1, Nat.lt_succ_self (k + 1)⟩ = false :=
      (hext j).2 ⟨k + 1, Nat.lt_succ_self (k + 1)⟩ (by simp [pinRoot])
    exact unrooted_compat_implies_rooted_compat (S i) (S j) hi0 hj0 (hcomp i j hij)

/-- Every proper (k-1)-subset of the unrooted lift U_k on k+2 witnesses IS jointly SAT. -/
theorem unrooted_cascade_loo_sat (k : Nat) (hk : 3 ≤ k) (r : Fin k) :
    let W : Fin k → Fin (k + 2) → Bool := fun j v =>
      if h : v.val < k + 1 then looWitness k r j ⟨v.val, h⟩ else false
    (∀ j : Fin k, j ≠ r → Extends (W j) (pinRoot (cascade k hk j))) ∧
    (∀ i j : Fin k, i ≠ r → j ≠ r → UnrootedCompat (W i) (W j)) := by
  intro W
  obtain ⟨hl_ext, hl_comp⟩ := cascade_loo_sat k hk r
  constructor
  · intro j hne
    constructor
    · intro v hv
      by_cases hvn : v.val < k + 1
      · simp only [pinRoot, hvn, ↓reduceDIte] at hv
        simp only [W, hvn, ↓reduceDIte]
        exact (hl_ext j hne).1 ⟨v.val, hvn⟩ hv
      · exfalso; simp [pinRoot, hvn] at hv
    · intro v hv
      by_cases hvn : v.val < k + 1
      · simp only [pinRoot, hvn, ↓reduceDIte] at hv
        simp only [W, hvn, ↓reduceDIte]
        exact (hl_ext j hne).2 ⟨v.val, hvn⟩ hv
      · simp [W, hvn]
  · intro i j hi hj
    exact rooted_compat_implies_unrooted_pin (looWitness k r i) (looWitness k r j) (hl_comp i j hi hj)

end FragmentaryStemma

#print axioms FragmentaryStemma.cascade_unsat
#print axioms FragmentaryStemma.cascade_loo_sat
#print axioms FragmentaryStemma.unrooted_cascade_unsat
#print axioms FragmentaryStemma.unrooted_cascade_loo_sat
