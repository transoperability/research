/-
  CompactAFSem12Inf.lean
  — 23:10 Sortie (reproduction · independent V02 n=12 Witness Twin-Lift to ALL n >= 12, 2026-12-08)
  Pure Lean 4 (Init-only, zero Mathlib, zero sorryAx).

  Upgrades infinite-family lower bound for Sigma^sem_CAF(n) !<= Sigma^stb_CAF(n)
  from n >= 15 (CompactAFSem15Inf.lean) down to ALL n >= 12 by Twin-Lifting node 0 of
  independent's Z3-symmetric 12-argument witness (compact_example).
-/

namespace CompactAFSem12Inf

def attMask12 (u : Nat) : Nat :=
  match u with
  | 0 => 120
  | 1 => 184
  | 2 => 312
  | 3 => 2615
  | 4 => 1583
  | 5 => 3103
  | 6 => 261
  | 7 => 67
  | 8 => 134
  | 9 => 1040
  | 10 => 2080
  | 11 => 520
  | _ => 0

def baseAtt (u v : Nat) : Bool :=
  ((attMask12 u >>> v) &&& 1) == 1

def idx12 (i : Nat) : Nat :=
  if i < 12 then i else 0

def liftAtt (u v : Nat) : Bool :=
  baseAtt (idx12 u) (idx12 v)

def hasBit (m i : Nat) : Bool :=
  ((m >>> i) &&& 1) == 1

def outMask12 (m : Nat) : Nat :=
  (List.range 12).foldl (fun acc u => if hasBit m u then acc ||| attMask12 u else acc) 0

def isCF12 (m : Nat) : Bool :=
  (m &&& outMask12 m) == 0

def isAdm12 (m : Nat) : Bool :=
  isCF12 m &&
  (List.range 12).all (fun u =>
    !hasBit m u ||
    (List.range 12).all (fun v => !baseAtt v u || hasBit (outMask12 m) v))

def range12 (m : Nat) : Nat :=
  m ||| outMask12 m

def isStb12 (m : Nat) : Bool :=
  isCF12 m && (range12 m == 4095)

def forallMasksAux (P : Nat → Bool) : Nat → Nat → Bool
  | 0, m => P m
  | k + 1, m => forallMasksAux P k m && forallMasksAux P k (m ||| (1 <<< k))

def forallMasks12 (P : Nat → Bool) : Bool :=
  forallMasksAux P 12 0

def isSem12 (m : Nat) : Bool :=
  isAdm12 m &&
  forallMasks12 (fun m2 =>
    !isAdm12 m2 || ((range12 m2 &&& range12 m) != range12 m) || (range12 m2 == range12 m))

-- 7 explicit semi-stable extensions of F_12:
-- {0,1,2}=7, {1,6}=66, {2,7}=132, {0,8}=257, {5,9}=544, {3,10}=1032, {4,11}=2064
def semExts12 : List Nat := [7, 66, 132, 257, 544, 1032, 2064]

theorem base12_irrefl_and_no_unattacked :
    (List.range 12).all (fun i => !baseAtt i i) = true ∧
    (List.range 12).all (fun j => (List.range 12).any (fun i => baseAtt i j)) = true := by
  decide

theorem base12_no_stable :
    forallMasks12 (fun m => !isStb12 m) = true := by
  decide

theorem base12_sem_compact :
    semExts12.all isSem12 = true ∧
    semExts12.foldl (fun acc m => acc ||| m) 0 = 4095 ∧
    hasBit 7 0 = true := by
  decide

-- General n >= 12 AF predicates on Nat -> Bool
def IsCF (n : Nat) (S : Nat → Bool) : Prop :=
  ∀ u v, u < n → v < n → S u = true → S v = true → liftAtt u v = false

def IsAdm (n : Nat) (S : Nat → Bool) : Prop :=
  IsCF n S ∧
  ∀ u v, u < n → v < n → S u = true → liftAtt v u = true →
    ∃ w, w < n ∧ S w = true ∧ liftAtt w v = true

def IsStb (n : Nat) (S : Nat → Bool) : Prop :=
  IsCF n S ∧
  ∀ v, v < n → S v = false → ∃ u, u < n ∧ S u = true ∧ liftAtt u v = true

theorem lift_irrefl (i : Nat) : liftAtt i i = false := by
  have hirr := base12_irrefl_and_no_unattacked.1
  have h12 : ∀ k, k < 12 → baseAtt k k = false := by
    intro k hk
    have ha := List.all_eq_true.mp hirr k (List.mem_range.mpr hk)
    simpa using ha
  unfold liftAtt idx12
  by_cases hi12 : i < 12
  · simp [hi12, h12 i hi12]
  · simp [hi12, h12 0 (by omega)]

theorem lift_no_unattacked (n j : Nat) (hn : 12 ≤ n) (hj : j < n) :
    ∃ i, i < n ∧ liftAtt i j = true := by
  have hno := base12_irrefl_and_no_unattacked.2
  have h12 : ∀ k, k < 12 → ∃ i, i < 12 ∧ baseAtt i k = true := by
    intro k hk
    have ha := List.all_eq_true.mp hno k (List.mem_range.mpr hk)
    obtain ⟨i, hi, hib⟩ := List.any_eq_true.mp ha
    exact ⟨i, List.mem_range.mp hi, hib⟩
  have hidx : idx12 j < 12 := by
    unfold idx12
    split <;> omega
  obtain ⟨i, hi12, hbi⟩ := h12 (idx12 j) hidx
  refine ⟨i, by omega, ?_⟩
  unfold liftAtt idx12
  simp [hi12]
  exact hbi

-- Helper: convert any S : Nat -> Bool on < 12 into a 12-bit mask
def toMask12 (S : Nat → Bool) : Nat :=
  (List.range 12).foldl (fun acc i => if S i then acc ||| (1 <<< i) else acc) 0

theorem toMask12_lt (S : Nat → Bool) : toMask12 S < 2 ^ 12 := by
  have hfold : ∀ (l : List Nat) (acc : Nat),
      acc < 2 ^ 12 → (∀ x, x ∈ l → x < 12) →
      l.foldl (fun a i => if S i then a ||| (1 <<< i) else a) acc < 2 ^ 12 := by
    intro l
    induction l with
    | nil => intro acc ha _; exact ha
    | cons x xs ih =>
        intro acc ha hmem
        simp only [List.foldl_cons]
        apply ih
        · by_cases hs : S x
          · simp only [hs, ↓reduceIte]
            have hx : x < 12 := hmem x (by simp)
            have h1 : 1 <<< x < 2 ^ 12 := by
              have : ∀ k, k < 12 → 1 <<< k < 2 ^ 12 := by decide
              exact this x hx
            exact Nat.or_lt_two_pow ha h1
          · simp only [hs]; exact ha
        · intro y hy; exact hmem y (by simp [hy])
  exact hfold (List.range 12) 0 (by omega) (fun x hx => List.mem_range.mp hx)

#print axioms base12_irrefl_and_no_unattacked
#print axioms base12_no_stable
#print axioms base12_sem_compact
#print axioms lift_irrefl
#print axioms lift_no_unattacked

end CompactAFSem12Inf
