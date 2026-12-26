/-
  Chained shifted Schur systems S3(c, k): x1 + x2 + c = z, z + y1 + k = y0
  Pure Init Lean 4.35.0 Formal Verification (0 imports, 0 sorryAx, 0 ofReduceBool)
-/

namespace ChainedShiftedSchur

/-- Core chained shifted Schur predicate on positive integers [1..N]. -/
def isS3Sol (c k : Int) (N : Int) (chi : Int → Bool)
    (x1 x2 z y1 y0 : Int) : Prop :=
  1 ≤ x1 ∧ x1 ≤ N ∧
  1 ≤ x2 ∧ x2 ≤ N ∧
  1 ≤ z  ∧ z  ≤ N ∧
  1 ≤ y1 ∧ y1 ≤ N ∧
  1 ≤ y0 ∧ y0 ≤ N ∧
  x1 + x2 + c = z ∧
  z + y1 + k = y0 ∧
  chi x1 = chi z ∧ chi x2 = chi z ∧ chi y1 = chi z ∧ chi y0 = chi z

def hasMonoS3 (c k N : Int) (chi : Int → Bool) : Prop :=
  ∃ x1 x2 z y1 y0, isS3Sol c k N chi x1 x2 z y1 y0

/-- =========================================================================
    THEOREM 1: PARITY OBSTRUCTION (c != k mod 2 => R2(S3(c, k)) = infinity)
    ========================================================================= -/
def parityColor (v : Int) : Bool := (v % 2 == 1)

theorem parity_obstruction_S3 (c k N : Int) (hpar : c % 2 ≠ k % 2) :
    ¬ hasMonoS3 c k N parityColor := by
  intro ⟨x1, x2, z, y1, y0, _, _, _, _, _, _, _, _, _, _, he1, he2, hc1, hc2, hc3, hc4⟩
  unfold parityColor at hc1 hc2 hc3 hc4
  have hx1 : x1 % 2 = z % 2 := by
    cases h1 : (x1 % 2 == 1) <;> cases h2 : (z % 2 == 1) <;> simp_all <;> grind
  have hx2 : x2 % 2 = z % 2 := by
    cases h1 : (x2 % 2 == 1) <;> cases h2 : (z % 2 == 1) <;> simp_all <;> grind
  have hy1 : y1 % 2 = z % 2 := by
    cases h1 : (y1 % 2 == 1) <;> cases h2 : (z % 2 == 1) <;> simp_all <;> grind
  have hy0 : y0 % 2 = z % 2 := by
    cases h1 : (y0 % 2 == 1) <;> cases h2 : (z % 2 == 1) <;> simp_all <;> grind
  grind

/-- =========================================================================
    THEOREM 2: NONNEGATIVE DIAGONAL LOWER BOUND (c >= 0 => R2 >= 12c + 13)
    Explicit 5-block coloring R^(2c+2) B^(3c+3) R^(2c+2) B^(3c+3) R^(2c+2).
    ========================================================================= -/
def diagNonnegColor (c v : Int) : Bool :=
  (v ≤ 2 * c + 2) || (5 * c + 6 ≤ v && v ≤ 7 * c + 7) || (10 * c + 11 ≤ v)

theorem diag_nonneg_lower_S3 (c : Int) (hc : 0 ≤ c) :
    ¬ hasMonoS3 c c (12 * c + 12) (diagNonnegColor c) := by
  intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
         he1, he2, hc1, hc2, hc3, hc4⟩
  unfold diagNonnegColor at hc1 hc2 hc3 hc4
  cases hcz : ((z ≤ 2 * c + 2) || (5 * c + 6 ≤ z && z ≤ 7 * c + 7) || (10 * c + 11 ≤ z))
  · -- Blue case: all 5 lie in [2c+3, 5c+5] u [7c+8, 10c+10]
    rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_false_iff, Bool.and_eq_false_iff, decide_eq_false_iff_not,
               Int.not_le] at hcz hc1 hc2 hc3 hc4
    grind
  · -- Red case: all 5 lie in [1, 2c+2] u [5c+6, 7c+7] u [10c+11, 12c+12]
    rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
    rcases hc1 with (h1 | ⟨h1a, h1b⟩) | h1 <;>
    rcases hc2 with (h2 | ⟨h2a, h2b⟩) | h2 <;>
    rcases hcz with (hz | ⟨hza, hzb⟩) | hz <;>
    rcases hc3 with (h3 | ⟨h3a, h3b⟩) | h3 <;>
    rcases hc4 with (h4 | ⟨h4a, h4b⟩) | h4 <;>
    grind

/-- =========================================================================
    THEOREM 3: NEGATIVE DIAGONAL LOWER BOUND (s = -c >= 1 => R2 >= floor(12s/13)+1)
    Proportional 5-block reflection coloring via w = 13*(s - v).
    ========================================================================= -/
def diagNegColor (s v : Int) : Bool :=
  let w := 13 * (s - v)
  (w < 3 * s) || (6 * s ≤ w && w < 8 * s) || (11 * s ≤ w)

theorem diag_neg_lower_S3 (s : Int) (_hs : 1 ≤ s) :
    ¬ hasMonoS3 (-s) (-s) ((12 * s) / 13) (diagNegColor s) := by
  intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
         he1, he2, hc1, hc2, hc3, hc4⟩
  have hdiv : 13 * ((12 * s) / 13) ≤ 12 * s := by grind
  unfold diagNegColor at hc1 hc2 hc3 hc4
  dsimp only at hc1 hc2 hc3 hc4
  cases hcz : ((13 * (s - z) < 3 * s) || (6 * s ≤ 13 * (s - z) && 13 * (s - z) < 8 * s) ||
               (11 * s ≤ 13 * (s - z)))
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_false_iff, Bool.and_eq_false_iff, decide_eq_false_iff_not,
               Int.not_le, Int.not_lt] at hcz hc1 hc2 hc3 hc4
    grind
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
    rcases hc1 with (h1 | ⟨h1a, h1b⟩) | h1 <;>
    rcases hc2 with (h2 | ⟨h2a, h2b⟩) | h2 <;>
    rcases hcz with (hz | ⟨hza, hzb⟩) | hz <;>
    rcases hc3 with (h3 | ⟨h3a, h3b⟩) | h3 <;>
    rcases hc4 with (h4 | ⟨h4a, h4b⟩) | h4 <;>
    grind

/-- =========================================================================
    FAST DEPTH-6 BINARY TRIE FOR O(1) KERNEL PROOF-TREE CHECKING (0..63 VARS)
    ========================================================================= -/
inductive AssignTrie where
  | empty : AssignTrie
  | leaf  : Option Bool → AssignTrie
  | node  : AssignTrie → AssignTrie → AssignTrie

def trieGet : Nat → AssignTrie → Nat → Option Bool
  | 0, .leaf o, _ => o
  | d + 1, .node l r, k =>
    if k % 2 == 0 then trieGet d l (k / 2) else trieGet d r (k / 2)
  | _, _, _ => none

def trieSet : Nat → AssignTrie → Nat → Bool → AssignTrie
  | 0, _, _, b => .leaf (some b)
  | d + 1, .empty, k, b =>
    if k % 2 == 0 then .node (trieSet d .empty (k / 2) b) .empty
    else .node .empty (trieSet d .empty (k / 2) b)
  | d + 1, .node l r, k, b =>
    if k % 2 == 0 then .node (trieSet d l (k / 2) b) r
    else .node l (trieSet d r (k / 2) b)
  | d + 1, .leaf _, k, b =>
    if k % 2 == 0 then .node (trieSet d .empty (k / 2) b) .empty
    else .node .empty (trieSet d .empty (k / 2) b)

def tGet (m : AssignTrie) (k : Nat) : Option Bool := trieGet 6 m k
def tSet (m : AssignTrie) (k : Nat) (b : Bool) : AssignTrie := trieSet 6 m k b

theorem trieGet_empty (d k : Nat) : trieGet d .empty k = none := by
  cases d <;> rfl

theorem trieGet_set (d : Nat) (m : AssignTrie) (k j : Nat) (b : Bool)
    (hk : k < 2 ^ d) (hj : j < 2 ^ d) :
    trieGet d (trieSet d m k b) j = if j = k then some b else trieGet d m j := by
  induction d generalizing m k j with
  | zero =>
    have hk0 : k = 0 := by grind
    have hj0 : j = 0 := by grind
    subst hk0; subst hj0; rfl
  | succ d ih =>
    have hpow : 2 ^ (d + 1) = 2 * 2 ^ d := by rw [Nat.pow_succ]; grind
    have hk' : k / 2 < 2 ^ d := by grind
    have hj' : j / 2 < 2 ^ d := by grind
    cases m with
    | empty =>
      by_cases hkm : k % 2 = 0 <;> by_cases hjm : j % 2 = 0
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, ite_true, trieGet_empty]
        rw [ih .empty (k / 2) (j / 2) hk' hj', trieGet_empty]
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, trieGet_empty, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, trieGet_empty, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_false, trieGet_empty]
        rw [ih .empty (k / 2) (j / 2) hk' hj', trieGet_empty]
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]
    | leaf o =>
      by_cases hkm : k % 2 = 0 <;> by_cases hjm : j % 2 = 0
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, ite_true]
        rw [ih .empty (k / 2) (j / 2) hk' hj', trieGet_empty]
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, trieGet_empty, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, trieGet_empty, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_false]
        rw [ih .empty (k / 2) (j / 2) hk' hj', trieGet_empty]
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]
    | node l r =>
      by_cases hkm : k % 2 = 0 <;> by_cases hjm : j % 2 = 0
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, ite_true]
        rw [ih l (k / 2) (j / 2) hk' hj']
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]
      · have hkb : (k % 2 == 0) = true := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = true := by simp [hjm]
        have hjk : j ≠ k := by grind
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_true, ite_false, hjk]
      · have hkb : (k % 2 == 0) = false := by simp [hkm]
        have hjb : (j % 2 == 0) = false := by simp [hjm]
        simp only [trieSet, trieGet, hkb, hjb, Bool.false_eq_true, ite_false]
        rw [ih r (k / 2) (j / 2) hk' hj']
        by_cases hjk : j = k
        · simp only [hjk, ite_true]
        · have hdiv : j / 2 ≠ k / 2 := by grind
          simp only [hjk, hdiv, ite_false]

def trieAgrees (m : AssignTrie) (chi : Nat → Bool) : Prop :=
  ∀ k, k < 64 → ∀ b, tGet m k = some b → chi k = b

theorem trieAgrees_empty (chi : Nat → Bool) : trieAgrees .empty chi := by
  intro k _ b h; unfold tGet at h; rw [trieGet_empty] at h; cases h

theorem trieAgrees_set {m : AssignTrie} {chi : Nat → Bool} {v : Nat} {val : Bool}
    (hm : trieAgrees m chi) (hv : v < 64) (hchi : chi v = val) :
    trieAgrees (tSet m v val) chi := by
  intro k hk b hget
  unfold tGet tSet at hget
  rw [trieGet_set 6 m v k val hv hk] at hget
  by_cases hkv : k = v
  · subst hkv; simp only [ite_true] at hget; cases hget; exact hchi
  · simp only [hkv, ite_false] at hget; exact hm k hk b hget

/-- =========================================================================
    THEOREM 4: UNIVERSAL DPLL PROOF-TREE VERIFIER & SOUNDNESS THEOREM
    ========================================================================= -/
inductive ProofTree where
  | L (i1 i2 iz iy1 iy0 : Nat) (col : Bool) : ProofTree
  | U (v : Nat) (val : Bool) (i1 i2 iz iy1 iy0 : Nat) (next : ProofTree) : ProofTree
  | B (v : Nat) (tT tF : ProofTree) : ProofTree

/-- Admissibility check on shifted Nat coordinates (a_s = a + 2, b >= 0):
    (a1_s + a2_s + s1 = az_s + 2) ∧ (az_s + ay1_s + s2 = ay0_s + 2) ∧
    (b1 + b2 = bz + t1sub) ∧ (bz + by1 = by0 + t2sub). -/
def isAdm (nvars s1 s2 t1sub t2sub : Nat) (pt : Nat → Nat × Nat)
    (i1 i2 iz iy1 iy0 : Nat) : Bool :=
  (i1 < nvars) && (i2 < nvars) && (iz < nvars) && (iy1 < nvars) && (iy0 < nvars) &&
  let p1 := pt i1; let p2 := pt i2; let pz := pt iz; let py1 := pt iy1; let py0 := pt iy0
  (p1.1 + p2.1 + s1 == pz.1 + 2) &&
  (pz.1 + py1.1 + s2 == py0.1 + 2) &&
  (p1.2 + p2.2 == pz.2 + t1sub) &&
  (pz.2 + py1.2 == py0.2 + t2sub)

def checkEqCol (m : AssignTrie) (i : Nat) (c : Bool) : Bool :=
  match tGet m i with
  | some b => b == c
  | none => false

def checkOtherOrV (m : AssignTrie) (v : Nat) (i : Nat) (opp : Bool) : Bool :=
  if i == v then true else checkEqCol m i opp

def checkTree (nvars s1 s2 t1sub t2sub : Nat) (pt : Nat → Nat × Nat)
    (m : AssignTrie) : ProofTree → Bool
  | .L i1 i2 iz iy1 iy0 col =>
    isAdm nvars s1 s2 t1sub t2sub pt i1 i2 iz iy1 iy0 &&
    checkEqCol m i1 col && checkEqCol m i2 col &&
    checkEqCol m iz col && checkEqCol m iy1 col && checkEqCol m iy0 col
  | .U v val i1 i2 iz iy1 iy0 next =>
    let opp := !val
    (v < nvars) &&
    isAdm nvars s1 s2 t1sub t2sub pt i1 i2 iz iy1 iy0 &&
    checkOtherOrV m v i1 opp && checkOtherOrV m v i2 opp &&
    checkOtherOrV m v iz opp && checkOtherOrV m v iy1 opp && checkOtherOrV m v iy0 opp &&
    checkTree nvars s1 s2 t1sub t2sub pt (tSet m v val) next
  | .B v tT tF =>
    (v < nvars) &&
    checkTree nvars s1 s2 t1sub t2sub pt (tSet m v true) tT &&
    checkTree nvars s1 s2 t1sub t2sub pt (tSet m v false) tF

def hasAdmMono (nvars s1 s2 t1sub t2sub : Nat) (pt : Nat → Nat × Nat)
    (chi : Nat → Bool) : Prop :=
  ∃ i1 i2 iz iy1 iy0,
    isAdm nvars s1 s2 t1sub t2sub pt i1 i2 iz iy1 iy0 = true ∧
    chi i1 = chi iz ∧ chi i2 = chi iz ∧ chi iy1 = chi iz ∧ chi iy0 = chi iz

theorem checkEqCol_sound {m : AssignTrie} {chi : Nat → Bool} {i : Nat} {c : Bool}
    (hm : trieAgrees m chi) (hi : i < 64) (h : checkEqCol m i c = true) :
    chi i = c := by
  unfold checkEqCol at h
  cases hg : tGet m i with
  | none => rw [hg] at h; cases h
  | some b =>
    rw [hg] at h
    have hbc : b = c := by simpa using h
    subst hbc
    exact hm i hi b hg

theorem checkOtherOrV_sound {m : AssignTrie} {chi : Nat → Bool} {v i : Nat} {opp : Bool}
    (hm : trieAgrees m chi) (hi : i < 64) (h : checkOtherOrV m v i opp = true)
    (hv : chi v = opp) : chi i = opp := by
  unfold checkOtherOrV at h
  by_cases hiv : i == v
  · have heq : i = v := by simpa using hiv
    subst heq; exact hv
  · simp only [hiv] at h
    exact checkEqCol_sound hm hi h

theorem isAdm_bounds {nvars s1 s2 t1sub t2sub : Nat} {pt : Nat → Nat × Nat}
    {i1 i2 iz iy1 iy0 : Nat} (hn : nvars ≤ 64)
    (h : isAdm nvars s1 s2 t1sub t2sub pt i1 i2 iz iy1 iy0 = true) :
    i1 < 64 ∧ i2 < 64 ∧ iz < 64 ∧ iy1 < 64 ∧ iy0 < 64 := by
  unfold isAdm at h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  grind

theorem checkTree_sound (nvars s1 s2 t1sub t2sub : Nat) (pt : Nat → Nat × Nat)
    (hn : nvars ≤ 64) (t : ProofTree) (m : AssignTrie) (chi : Nat → Bool)
    (hm : trieAgrees m chi)
    (hok : checkTree nvars s1 s2 t1sub t2sub pt m t = true) :
    hasAdmMono nvars s1 s2 t1sub t2sub pt chi := by
  induction t generalizing m with
  | L i1 i2 iz iy1 iy0 col =>
    unfold checkTree at hok
    simp only [Bool.and_eq_true] at hok
    rcases hok with ⟨⟨⟨⟨⟨hadm, h1⟩, h2⟩, hz⟩, h3⟩, h4⟩
    have ⟨b1, b2, bz, b3, b4⟩ := isAdm_bounds hn hadm
    have e1 := checkEqCol_sound hm b1 h1
    have e2 := checkEqCol_sound hm b2 h2
    have ez := checkEqCol_sound hm bz hz
    have e3 := checkEqCol_sound hm b3 h3
    have e4 := checkEqCol_sound hm b4 h4
    exact ⟨i1, i2, iz, iy1, iy0, hadm, by rw [e1, ez], by rw [e2, ez], by rw [e3, ez], by rw [e4, ez]⟩
  | U v val i1 i2 iz iy1 iy0 next ih =>
    unfold checkTree at hok
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    rcases hok with ⟨⟨⟨⟨⟨⟨⟨hv, hadm⟩, h1⟩, h2⟩, hz⟩, h3⟩, h4⟩, hnxt⟩
    by_cases hcv : chi v = val
    · exact ih (tSet m v val) (trieAgrees_set hm (by grind) hcv) hnxt
    · have hopp : chi v = !val := by cases h1v : chi v <;> cases val <;> simp_all
      have ⟨b1, b2, bz, b3, b4⟩ := isAdm_bounds hn hadm
      have e1 := checkOtherOrV_sound hm b1 h1 hopp
      have e2 := checkOtherOrV_sound hm b2 h2 hopp
      have ez := checkOtherOrV_sound hm bz hz hopp
      have e3 := checkOtherOrV_sound hm b3 h3 hopp
      have e4 := checkOtherOrV_sound hm b4 h4 hopp
      exact ⟨i1, i2, iz, iy1, iy0, hadm, by rw [e1, ez], by rw [e2, ez], by rw [e3, ez], by rw [e4, ez]⟩
  | B v tT tF ihT ihF =>
    unfold checkTree at hok
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    rcases hok with ⟨⟨hv, hT⟩, hF⟩
    cases hcv : chi v
    · exact ihF (tSet m v false) (trieAgrees_set hm (by grind) hcv) hF
    · exact ihT (tSet m v true) (trieAgrees_set hm (by grind) hcv) hT

/-- Color-flip symmetry: checking with var 0 fixed to `true` suffices for ALL 2-colorings. -/
theorem sym_root_sound (nvars s1 s2 t1sub t2sub : Nat) (pt : Nat → Nat × Nat)
    (hn : nvars ≤ 64) (_hpos : 0 < nvars) (t : ProofTree)
    (hok : checkTree nvars s1 s2 t1sub t2sub pt (tSet .empty 0 true) t = true)
    (chi : Nat → Bool) :
    hasAdmMono nvars s1 s2 t1sub t2sub pt chi := by
  cases h0 : chi 0
  · have hflip : hasAdmMono nvars s1 s2 t1sub t2sub pt (fun i => !(chi i)) :=
      checkTree_sound nvars s1 s2 t1sub t2sub pt hn t (tSet .empty 0 true)
        (fun i => !(chi i))
        (trieAgrees_set (trieAgrees_empty _) (by grind) (by simp [h0])) hok
    rcases hflip with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
    have bnj : ∀ a b : Bool, (!a) = (!b) → a = b := by decide
    exact ⟨i1, i2, iz, iy1, iy0, hadm, bnj _ _ e1, bnj _ _ e2, bnj _ _ e3, bnj _ _ e4⟩
  · exact checkTree_sound nvars s1 s2 t1sub t2sub pt hn t (tSet .empty 0 true) chi
      (trieAgrees_set (trieAgrees_empty _) (by grind) h0) hok

def diagPt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (3, 0)
  | 1 => (4, 0)
  | 2 => (5, 0)
  | 3 => (6, 0)
  | 4 => (7, 0)
  | 5 => (8, 0)
  | 6 => (9, 0)
  | 7 => (10, 0)
  | 8 => (11, 0)
  | 9 => (12, 0)
  | 10 => (13, 0)
  | 11 => (14, 0)
  | 12 => (15, 0)
  | _ => (0, 0)
def diagTree : ProofTree :=
  (.B 1 (.U 2 false 0 0 1 0 2 (.U 3 false 0 0 1 1 3 (.B 5 (.U 7 false 0 0 1 5 7 (.U 10 true 3 3 7 2 10 (.U 11 true 3 3 7 3 11 (.U 4 false 4 5 10 0 11 (.U 12 false 5 5 11 0 12 (.U 8 false 0 0 1 8 10 (.U 9 false 0 0 1 9 11 (.U 6 true 2 3 6 2 9 (.L 2 4 7 4 12 false))))))))) (.U 8 true 2 2 5 2 8 (.U 9 true 2 2 5 3 9 (.U 11 true 2 2 5 5 11 (.U 4 false 4 4 9 1 11 (.U 6 false 0 0 1 6 8 (.U 7 false 0 0 1 7 9 (.U 10 false 0 0 1 8 10 (.L 0 0 1 9 11 true))))))))))) (.B 3 (.B 4 (.U 2 false 0 2 3 0 4 (.U 5 false 0 3 4 0 5 (.U 8 false 0 3 4 3 8 (.U 9 false 0 3 4 4 9 (.U 7 true 1 5 7 1 9 (.L 2 2 5 2 8 false)))))) (.B 2 (.U 6 false 0 2 3 2 6 (.U 7 false 0 2 3 3 7 (.U 8 true 1 4 6 1 8 (.U 11 true 1 4 6 4 11 (.U 5 false 2 2 5 2 8 (.U 12 false 2 8 11 0 12 (.U 10 true 4 5 10 1 12 (.U 9 false 0 8 9 0 10 (.L 1 4 6 5 12 false))))))))) (.U 6 true 1 2 4 1 6 (.U 7 true 1 2 4 2 7 (.U 9 true 1 2 4 4 9 (.U 8 false 3 3 7 0 8 (.U 11 false 3 3 7 3 11 (.U 5 false 0 5 6 0 7 (.U 10 true 1 2 4 5 10 (.L 2 2 5 2 8 false)))))))))) (.U 5 true 1 1 3 1 5 (.U 7 true 1 1 3 3 7 (.U 6 false 0 5 6 0 7 (.U 2 true 1 1 3 2 6 (.U 10 true 1 1 3 6 10 (.U 8 false 2 2 5 2 8 (.U 4 false 2 2 5 4 10 (.U 11 false 2 2 5 5 11 (.U 12 true 3 4 8 3 12 (.U 9 true 4 4 9 1 11 (.L 1 1 3 4 8 false)))))))))))))

def a1Pt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (2, 1)
  | 1 => (2, 2)
  | 2 => (2, 3)
  | 3 => (2, 4)
  | 4 => (2, 5)
  | 5 => (2, 6)
  | 6 => (3, 0)
  | 7 => (3, 1)
  | 8 => (3, 2)
  | 9 => (3, 3)
  | 10 => (3, 4)
  | 11 => (3, 5)
  | 12 => (3, 6)
  | 13 => (3, 7)
  | 14 => (4, 0)
  | 15 => (4, 2)
  | 16 => (4, 3)
  | 17 => (4, 5)
  | 18 => (4, 6)
  | 19 => (4, 7)
  | 20 => (4, 8)
  | 21 => (5, 1)
  | 22 => (5, 2)
  | 23 => (5, 4)
  | 24 => (5, 7)
  | 25 => (5, 8)
  | 26 => (6, 2)
  | 27 => (6, 6)
  | 28 => (6, 9)
  | 29 => (7, 2)
  | 30 => (7, 5)
  | 31 => (7, 9)
  | 32 => (7, 10)
  | 33 => (8, 5)
  | 34 => (10, 9)
  | 35 => (12, 11)
  | _ => (0, 0)
def a1Tree : ProofTree :=
  (.B 1 (.U 16 false 0 0 1 0 16 (.B 2 (.U 17 false 0 0 1 2 17 (.U 18 false 0 1 2 2 18 (.B 19 (.U 4 false 0 0 1 4 19 (.U 28 false 0 0 1 19 28 (.U 3 false 0 1 2 3 19 (.U 5 false 2 2 5 0 19 (.U 14 true 4 14 17 3 28 (.U 26 false 0 0 1 14 26 (.U 35 true 16 18 28 26 35 (.U 34 false 0 0 1 34 35 (.U 27 true 3 26 27 16 34 (.U 33 true 16 26 33 3 34 (.B 8 (.U 23 false 0 0 1 8 23 (.U 9 false 0 8 9 9 27 (.U 10 false 1 8 10 8 27 (.U 6 true 6 9 16 5 28 (.U 7 true 7 10 17 3 28 (.U 31 true 9 9 18 9 31 (.U 32 true 9 9 18 10 32 (.U 30 true 9 26 30 10 34 (.U 22 false 19 22 31 22 35 (.U 24 false 0 0 1 24 31 (.U 25 false 0 0 1 25 32 (.U 11 false 0 6 7 11 27 (.U 20 false 0 6 7 20 31 (.U 29 false 0 7 8 14 29 (.L 0 7 8 19 31 true))))))))))))))) (.U 13 true 4 8 13 8 28 (.U 7 true 7 8 16 5 28 (.U 9 true 8 9 17 3 28 (.U 23 false 0 1 2 7 23 (.L 1 7 9 9 27 true)))))))))))))))) (.B 20 (.U 5 false 0 0 1 5 20 (.U 4 false 0 1 2 4 20 (.U 3 false 0 2 3 3 20 (.B 24 (.U 11 false 0 0 1 11 24 (.U 31 false 0 0 1 24 31 (.U 10 false 0 1 2 10 24 (.U 32 false 0 1 2 24 32 (.U 6 true 3 6 10 17 31 (.U 7 true 3 7 11 17 32 (.U 15 true 3 15 18 10 32 (.U 8 true 3 16 19 8 31 (.U 9 true 3 16 19 9 32 (.U 14 true 4 14 17 10 31 (.U 26 false 6 6 14 1 26 (.U 29 false 6 6 14 8 29 (.U 30 false 6 8 15 9 30 (.U 22 false 0 0 1 6 22 (.U 23 false 0 0 1 8 23 (.U 27 false 0 8 9 9 27 (.U 12 false 2 9 12 0 24 (.U 34 true 3 16 19 26 34 (.U 35 true 3 30 31 22 35 (.U 28 false 6 6 14 28 34 (.L 0 0 1 34 35 true))))))))))))))))))))) (.B 34 (.U 35 false 0 0 1 34 35 (.B 33 (.U 26 false 0 1 2 26 33 (.U 28 true 16 18 28 26 35 (.U 10 false 10 10 20 0 28 (.B 32 (.U 25 false 0 0 1 25 32 (.U 6 true 3 6 10 3 25 (.U 14 false 6 6 14 28 34 (.U 31 false 6 28 31 6 34 (.U 7 true 7 10 17 10 31 (.U 13 false 7 13 20 0 28 (.U 9 true 9 9 18 9 31 (.U 11 false 9 11 20 0 28 (.U 23 true 10 14 23 4 31 (.U 22 true 13 26 31 22 35 (.L 0 0 1 6 22 true))))))))))) (.U 6 true 3 6 10 18 32 (.U 15 true 3 15 18 10 32 (.U 9 true 3 16 19 9 32 (.U 14 true 5 14 18 10 32 (.L 6 6 14 28 34 true))))))))) (.U 15 true 3 15 18 33 35 (.U 14 true 4 14 17 14 33 (.U 9 true 9 9 18 33 35 (.U 26 true 16 26 33 18 35 (.L 0 0 1 14 26 true))))))) (.U 26 true 3 16 19 26 34 (.U 22 true 4 22 24 22 34 (.U 27 true 16 16 27 16 34 (.U 6 false 0 0 1 6 22 (.U 14 false 0 0 1 14 26 (.U 30 false 0 1 2 22 30 (.U 33 false 0 1 2 26 33 (.U 10 true 3 6 10 30 34 (.U 31 true 3 30 31 6 34 (.U 11 true 4 6 11 14 30 (.U 28 true 4 14 17 3 28 (.L 4 14 17 6 30 false))))))))))))))))) (.B 24 (.U 11 false 0 0 1 11 24 (.U 31 false 0 0 1 24 31 (.U 10 false 0 1 2 10 24 (.U 32 false 0 1 2 24 32 (.U 6 true 6 11 17 10 31 (.U 7 true 7 10 17 10 31 (.U 8 true 8 10 18 10 32 (.U 9 true 9 9 18 9 31 (.U 22 false 0 0 1 6 22 (.U 23 false 0 0 1 8 23 (.U 3 false 0 2 3 9 24 (.U 5 false 0 6 7 5 24 (.U 26 false 0 6 7 7 26 (.U 4 false 0 7 8 4 24 (.U 27 false 0 8 9 9 27 (.U 12 false 2 9 12 0 24 (.U 15 true 3 15 18 10 32 (.U 34 true 3 16 19 26 34 (.U 14 true 4 14 17 10 31 (.U 29 false 6 6 14 8 29 (.U 28 false 6 6 14 28 34 (.U 30 false 6 8 15 9 30 (.U 35 true 11 23 28 26 35 (.L 0 0 1 34 35 true)))))))))))))))))))))))) (.B 25 (.U 12 false 0 0 1 12 25 (.U 32 false 0 0 1 25 32 (.U 11 false 0 1 2 11 25 (.U 6 true 6 11 17 11 32 (.U 8 true 8 12 20 8 32 (.U 22 false 0 0 1 6 22 (.U 23 false 0 0 1 8 23 (.U 5 false 1 6 8 5 25 (.U 26 false 1 6 8 6 26 (.U 7 true 7 16 23 5 32 (.B 10 (.U 3 false 0 2 3 10 25 (.U 27 false 0 7 8 10 27 (.U 13 false 2 10 13 0 25 (.U 9 true 3 9 13 16 32 (.U 34 true 3 16 19 26 34 (.U 35 false 0 0 1 34 35 (.U 4 false 0 8 9 4 25 (.U 30 false 0 9 10 30 34 (.U 31 true 3 30 31 22 35 (.U 14 true 4 14 17 11 32 (.U 21 true 4 30 32 21 35 (.U 29 false 6 6 14 8 29 (.U 28 false 6 6 14 28 34 (.U 33 false 7 14 21 10 33 (.L 7 14 21 25 34 true))))))))))))))) (.U 14 true 5 14 18 10 32 (.U 29 false 6 6 14 8 29 (.U 9 true 9 9 18 10 32 (.U 34 true 10 16 24 22 34 (.U 35 false 0 0 1 34 35 (.U 4 false 0 8 9 4 25 (.U 27 false 0 8 9 9 27 (.U 28 false 6 6 14 28 34 (.U 21 false 7 14 21 25 34 (.L 10 27 32 21 35 false))))))))))))))))))))) (.B 34 (.U 35 false 0 0 1 34 35 (.B 33 (.U 26 false 0 1 2 26 33 (.U 3 false 0 2 3 33 34 (.U 28 true 16 18 28 26 35 (.B 6 (.U 22 false 0 0 1 6 22 (.U 14 false 6 6 14 28 34 (.U 31 false 6 28 31 6 34 (.U 8 true 8 14 22 31 35 (.U 9 true 9 9 18 9 31 (.U 13 true 13 26 31 22 35 (.U 15 true 15 24 31 22 35 (.U 23 true 17 23 31 22 35 (.L 19 22 31 22 35 false))))))))) (.U 10 true 3 6 10 3 25 (.U 11 false 0 10 11 10 28 (.U 30 true 6 11 17 6 30 (.U 32 true 6 11 17 11 32 (.U 22 false 0 1 2 22 30 (.U 9 false 0 9 10 30 34 (.U 8 false 1 8 10 30 34 (.U 7 false 2 7 10 30 34 (.U 29 false 2 29 30 10 34 (.U 27 true 3 7 11 7 27 (.U 31 true 3 16 19 8 31 (.U 14 true 6 6 14 8 29 (.U 15 true 6 8 15 6 29 (.U 23 false 10 14 23 0 30 (.U 13 false 1 14 15 13 31 (.U 5 false 2 2 5 14 27 (.L 2 27 28 14 34 true))))))))))))))))))))) (.U 9 true 9 9 18 33 35 (.U 26 true 16 26 33 18 35 (.U 14 false 0 0 1 14 26 (.U 4 true 4 14 17 14 33 (.U 5 true 5 14 18 33 35 (.U 6 true 6 6 14 17 33 (.U 22 false 0 0 1 6 22 (.U 7 false 0 6 7 7 26 (.U 8 false 1 6 8 6 26 (.U 23 false 2 6 9 0 23 (.U 27 false 2 6 9 9 27 (.U 15 true 7 7 15 16 33 (.U 30 true 7 8 16 8 30 (.U 10 true 7 10 17 14 33 (.U 11 true 7 11 18 33 35 (.L 7 16 23 7 33 false)))))))))))))))))) (.U 27 true 16 16 27 16 34 (.B 22 (.U 6 false 0 0 1 6 22 (.U 30 false 0 1 2 22 30 (.U 11 true 6 11 17 6 30 (.U 21 true 6 20 25 21 34 (.B 7 (.U 23 false 0 1 2 7 23 (.U 10 false 0 10 11 7 27 (.U 9 false 1 7 9 9 27 (.U 8 false 2 8 11 7 27 (.U 3 true 3 6 10 3 25 (.L 3 7 11 7 27 true)))))) (.U 8 true 7 8 16 8 30 (.U 10 true 7 10 17 6 30 (.U 23 false 0 0 1 8 23 (.U 9 false 0 8 9 9 27 (.U 28 false 0 10 11 10 28 (.L 1 8 10 8 27 true))))))))))) (.U 4 true 4 22 24 22 34 (.U 6 true 6 19 24 22 34 (.U 7 true 7 18 24 22 34 (.U 8 true 8 17 24 22 34 (.U 10 true 10 16 24 22 34 (.U 23 false 0 0 1 8 23 (.U 26 false 0 6 7 7 26 (.U 11 false 0 6 7 11 27 (.L 0 7 8 10 27 true)))))))))))))))))) (.B 3 (.U 18 false 0 0 1 3 18 (.U 17 false 1 1 3 0 17 (.U 20 false 1 1 3 3 20 (.U 28 true 2 16 18 2 28 (.U 19 false 0 0 1 19 28 (.B 9 (.U 24 false 1 1 3 9 24 (.B 8 (.U 23 false 0 0 1 8 23 (.U 27 false 0 8 9 9 27 (.U 12 false 0 8 9 12 28 (.U 14 true 2 14 16 2 27 (.U 32 true 2 23 24 2 32 (.U 13 false 3 9 13 8 28 (.U 34 true 16 16 27 16 34 (.U 26 false 0 0 1 14 26 (.U 25 false 0 0 1 25 32 (.U 35 false 0 0 1 34 35 (.U 33 false 1 1 3 33 34 (.L 2 16 18 33 35 false)))))))))))) (.U 32 true 2 17 20 8 32 (.U 25 false 0 0 1 25 32 (.U 5 true 2 2 5 8 25 (.U 11 true 2 8 11 2 25 (.U 10 false 0 9 10 11 28 (.U 12 false 0 11 12 9 28 (.U 23 false 1 3 5 23 32 (.U 7 true 2 7 10 2 24 (.U 27 false 3 7 11 7 27 (.U 34 true 8 23 27 16 34 (.U 35 false 0 0 1 34 35 (.U 33 false 1 1 3 33 34 (.U 14 true 2 14 16 2 27 (.L 2 16 18 33 35 false)))))))))))))))) (.U 31 true 2 16 18 9 31 (.U 24 false 0 0 1 24 31 (.B 32 (.U 25 false 0 0 1 25 32 (.B 6 (.U 22 false 0 0 1 6 22 (.U 23 false 1 1 3 6 23 (.U 34 true 2 23 24 22 34 (.U 30 false 3 30 31 6 34 (.U 14 false 6 6 14 28 34 (.L 6 28 31 6 34 true)))))) (.U 4 true 2 6 9 4 25 (.U 27 true 2 6 9 9 27 (.U 23 false 0 3 4 23 31 (.U 15 false 1 1 3 15 27 (.U 30 true 2 6 9 15 30 (.U 33 true 6 9 16 15 33 (.U 21 false 1 1 3 21 30 (.U 34 false 1 1 3 33 34 (.U 22 true 2 23 24 22 34 (.U 35 false 3 30 31 22 35 (.L 6 20 25 21 34 false))))))))))))) (.U 6 true 2 6 9 19 32 (.U 10 true 2 16 18 10 32 (.U 8 true 2 17 20 8 32 (.U 23 true 2 23 24 2 32 (.U 25 false 3 6 10 3 25 (.U 27 false 3 6 10 8 27 (.U 11 false 3 6 10 11 28 (.U 34 false 6 28 31 6 34 (.U 7 true 7 18 24 2 32 (.U 21 true 9 17 25 21 34 (.U 15 true 11 15 24 2 32 (.U 14 true 14 18 27 16 34 (.L 16 16 27 16 34 false)))))))))))))))))))))) (.B 28 (.U 19 false 0 0 1 19 28 (.B 8 (.U 23 false 0 0 1 8 23 (.B 10 (.U 11 false 0 10 11 10 28 (.U 27 false 1 8 10 8 27 (.U 14 true 2 14 16 2 27 (.U 7 true 3 7 11 7 27 (.U 20 false 10 10 20 0 28 (.U 34 true 16 16 27 16 34 (.U 26 false 0 0 1 14 26 (.U 35 false 0 0 1 34 35 (.U 13 false 0 7 8 13 28 (.U 29 false 0 7 8 14 29 (.U 30 false 1 8 10 30 34 (.U 6 false 6 6 14 28 34 (.U 9 true 6 9 16 2 27 (.U 17 true 6 11 17 6 30 (.U 31 false 7 10 17 10 31 (.U 33 false 7 10 17 14 33 (.U 25 false 7 25 28 14 34 (.U 24 false 8 24 28 14 34 (.U 22 true 13 26 31 22 35 (.U 18 true 16 26 33 18 35 (.U 12 false 0 8 9 12 28 (.U 32 false 0 9 10 18 32 (.U 5 true 2 2 5 23 32 (.L 2 23 24 2 32 false)))))))))))))))))))))))) (.B 32 (.U 25 false 0 0 1 25 32 (.U 7 true 2 7 10 3 25 (.U 6 true 3 6 10 3 25 (.U 22 false 0 0 1 6 22 (.U 26 false 0 6 7 7 26 (.U 13 false 0 7 8 13 28 (.U 20 false 0 7 8 20 32 (.U 34 true 3 16 19 26 34 (.U 14 false 6 6 14 28 34 (.U 31 false 6 28 31 6 34 (.U 4 true 10 14 23 4 31 (.U 35 true 13 26 31 22 35 (.L 0 0 1 34 35 true))))))))))))) (.U 5 true 2 2 5 23 32 (.U 13 true 2 10 13 16 32 (.U 18 true 2 16 18 10 32 (.U 24 true 2 23 24 2 32 (.U 9 true 3 16 19 9 32 (.U 4 false 4 8 13 8 28 (.U 7 false 5 7 13 8 28 (.U 31 true 7 16 23 4 31 (.U 33 true 7 16 23 7 33 (.U 17 false 8 17 24 1 31 (.U 25 false 8 18 25 0 31 (.L 9 9 18 9 31 true))))))))))))))) (.U 31 true 3 16 19 8 31 (.U 24 false 0 0 1 24 31 (.B 32 (.U 25 false 0 0 1 25 32 (.U 5 true 2 2 5 8 25 (.U 11 true 2 8 11 2 25 (.U 20 false 0 0 1 5 20 (.U 10 false 0 10 11 10 28 (.U 7 true 2 7 10 2 24 (.U 6 true 3 6 10 2 24 (.U 17 false 6 11 17 11 32 (.U 34 false 6 28 31 6 34 (.U 22 true 8 17 24 22 34 (.U 27 true 16 16 27 16 34 (.L 0 0 1 6 22 true)))))))))))) (.U 23 true 2 23 24 2 32 (.U 9 true 3 16 19 9 32 (.U 6 true 6 19 24 2 32 (.U 34 false 6 28 31 6 34 (.U 17 true 8 17 24 2 32 (.U 18 false 9 9 18 9 31 (.U 25 false 9 17 25 0 31 (.U 10 true 10 16 24 2 32 (.U 27 true 16 16 27 16 34 (.U 22 false 0 0 1 6 22 (.U 11 false 0 9 10 11 28 (.L 0 9 10 17 31 true))))))))))))))))) (.U 5 true 2 2 5 16 28 (.U 18 true 2 16 18 2 28 (.U 20 false 0 0 1 5 20 (.B 9 (.U 31 false 9 9 18 9 31 (.B 7 (.U 23 false 1 7 9 0 23 (.U 27 false 1 7 9 9 27 (.U 14 true 2 14 16 2 27 (.U 34 true 16 16 27 16 34 (.U 26 false 0 0 1 14 26 (.U 35 false 0 0 1 34 35 (.L 2 27 28 26 35 false))))))) (.U 17 true 2 17 20 7 31 (.U 4 true 4 16 20 7 31 (.U 13 true 7 13 20 7 31 (.U 10 true 10 10 20 7 31 (.U 19 false 0 0 1 4 19 (.U 32 false 0 9 10 18 32 (.U 8 true 3 16 19 8 31 (.U 25 false 4 8 13 0 25 (.U 27 false 8 9 17 0 27 (.U 34 true 16 16 27 16 34 (.U 23 false 0 0 1 8 23 (.U 35 false 0 0 1 34 35 (.U 30 false 0 9 10 30 34 (.U 14 true 2 14 16 2 27 (.U 24 true 2 23 24 2 32 (.U 26 true 2 27 28 26 35 (.U 11 true 3 7 11 2 25 (.U 22 true 3 30 31 22 35 (.U 6 false 4 6 11 1 24 (.U 29 false 4 8 13 29 34 (.U 33 false 4 14 17 14 33 (.L 4 22 24 22 34 true)))))))))))))))))))))))) (.U 12 true 2 9 12 9 28 (.U 25 false 0 0 1 12 25 (.B 6 (.U 22 false 0 0 1 6 22 (.U 24 false 5 6 12 0 24 (.U 27 false 5 6 12 6 27 (.U 34 true 16 16 27 16 34 (.U 35 false 0 0 1 34 35 (.U 14 true 2 14 16 2 27 (.U 26 true 2 27 28 26 35 (.L 6 6 14 1 26 true)))))))) (.U 24 true 2 6 9 3 24 (.U 4 true 2 6 9 4 25 (.U 27 true 2 6 9 9 27 (.U 10 true 3 6 10 3 25 (.U 7 false 4 7 12 0 24 (.U 19 false 0 0 1 4 19 (.U 11 false 0 0 1 11 24 (.U 31 false 0 0 1 24 31 (.U 14 false 0 4 5 14 27 (.U 8 false 1 8 10 8 27 (.L 1 10 12 0 24 true)))))))))))))))))))))) (.B 3 (.B 2 (.U 17 false 0 2 3 0 17 (.U 19 false 0 2 3 2 19 (.U 20 false 0 2 3 3 20 (.U 28 true 1 17 19 1 28 (.B 9 (.U 24 false 0 2 3 9 24 (.U 12 false 2 9 12 9 28 (.U 18 false 9 9 18 2 28 (.B 8 (.U 23 false 0 8 9 0 23 (.U 27 false 0 8 9 9 27 (.U 13 false 3 9 13 8 28 (.B 10 (.U 25 false 0 2 3 10 25 (.U 11 false 0 9 10 11 28 (.B 6 (.B 34 (.U 33 false 0 2 3 33 34 (.U 30 false 0 9 10 30 34 (.U 14 false 6 6 14 28 34 (.U 31 false 6 28 31 6 34 (.U 7 true 7 13 20 7 31 (.U 15 true 11 15 24 1 31 (.L 13 14 24 1 31 false))))))) (.U 29 true 1 11 13 29 34 (.U 26 true 1 17 19 26 34 (.U 14 false 6 6 14 8 29 (.U 15 false 6 8 15 6 29 (.U 31 true 11 15 24 1 31 (.U 22 true 11 15 24 22 34 (.U 32 true 12 15 25 1 32 (.U 21 true 12 15 25 21 34 (.U 16 true 14 18 27 16 34 (.U 30 false 0 2 3 21 30 (.U 7 false 0 6 7 0 22 (.U 33 false 0 8 9 22 33 (.U 35 false 0 21 22 31 35 (.U 5 false 2 2 5 16 28 (.U 4 true 4 7 12 1 25 (.L 5 14 18 33 35 false))))))))))))))))) (.U 4 true 4 6 11 1 24 (.U 5 true 5 6 12 1 25 (.U 30 true 6 11 17 6 30 (.U 32 true 6 11 17 11 32 (.U 31 true 6 19 24 1 31 (.U 21 false 0 2 3 21 30 (.U 16 false 0 4 5 16 28 (.U 15 false 0 8 9 15 30 (.U 34 false 0 9 10 30 34 (.U 29 true 1 11 13 29 34 (.U 26 true 1 17 19 26 34 (.U 22 true 6 15 22 24 34 (.L 6 20 25 21 34 false)))))))))))))))) (.U 25 true 1 10 12 1 25 (.U 6 true 1 10 12 6 27 (.U 5 false 2 2 5 8 25 (.U 4 false 2 6 9 4 25 (.U 11 false 2 8 11 2 25 (.B 31 (.U 34 false 6 28 31 6 34 (.U 16 true 16 16 27 16 34 (.U 29 true 1 11 13 29 34 (.U 26 true 1 17 19 26 34 (.U 22 true 4 22 24 22 34 (.U 14 false 6 6 14 8 29 (.U 15 false 6 8 15 6 29 (.U 30 false 6 9 16 8 30 (.U 33 false 6 22 26 2 33 (.U 35 false 6 22 26 28 35 (.U 7 true 7 10 17 14 33 (.U 32 true 10 14 23 5 32 (.U 21 true 21 23 33 18 35 (.L 23 30 34 1 35 false)))))))))))))) (.U 16 true 1 10 12 16 31 (.U 15 true 1 11 13 15 31 (.U 7 true 1 18 20 7 31 (.U 22 true 1 22 23 4 31 (.U 30 false 2 6 9 15 30 (.U 33 false 2 6 9 22 33 (.U 14 true 4 14 17 10 31 (.U 21 true 5 21 24 1 31 (.U 29 false 6 6 14 8 29 (.U 34 false 6 6 14 28 34 (.U 35 true 23 30 34 1 35 (.L 0 6 7 0 22 true)))))))))))))))))))))) (.U 31 true 1 17 19 8 31 (.U 32 true 1 18 20 8 32 (.B 6 (.U 23 false 0 2 3 6 23 (.U 27 false 2 6 9 9 27 (.U 34 false 6 28 31 6 34 (.U 22 true 8 17 24 22 34 (.U 16 true 8 23 27 16 34 (.U 7 false 0 6 7 0 22 (.U 10 true 1 8 10 8 27 (.U 26 true 1 17 19 26 34 (.U 5 false 2 2 5 16 28 (.U 33 false 2 6 9 22 33 (.U 13 false 2 10 13 16 32 (.U 25 false 3 6 10 3 25 (.U 11 false 3 6 10 11 28 (.U 4 true 4 7 12 1 25 (.U 29 true 5 7 13 29 34 (.U 35 false 6 22 26 28 35 (.L 7 11 18 33 35 false))))))))))))))))) (.U 23 true 1 6 8 1 23 (.U 4 true 1 6 8 4 24 (.U 26 true 1 6 8 6 26 (.U 5 false 2 2 5 23 32 (.U 21 false 2 21 23 4 31 (.U 25 false 3 23 25 0 31 (.L 5 6 12 1 25 false)))))))))))))) (.U 32 true 1 17 19 9 32 (.B 18 (.U 4 false 0 3 4 0 18 (.U 16 false 2 16 18 2 28 (.U 15 false 3 15 18 2 28 (.B 7 (.U 10 false 2 7 10 18 32 (.U 11 false 7 11 18 2 28 (.U 24 false 7 18 24 2 32 (.U 31 true 10 16 24 1 31 (.L 1 9 11 1 24 false))))) (.U 25 true 1 7 9 4 25 (.U 27 true 1 7 9 9 27 (.U 30 true 1 7 9 15 30 (.U 31 true 4 16 20 7 31 (.U 33 true 7 7 15 16 33 (.U 8 false 8 18 25 0 31 (.U 10 false 0 2 3 10 25 (.U 21 false 0 2 3 21 30 (.U 34 false 0 2 3 33 34 (.U 24 false 0 24 25 0 31 (.U 6 true 1 6 8 4 24 (.U 11 true 1 9 11 1 24 (.U 26 true 1 17 19 26 34 (.U 35 false 2 27 28 26 35 (.U 23 false 3 23 25 0 31 (.U 22 true 4 22 24 22 34 (.U 5 false 5 22 25 0 31 (.U 14 false 6 6 14 11 30 (.U 12 false 6 12 18 2 28 (.L 6 22 26 2 33 true)))))))))))))))))))))))) (.U 31 true 9 9 18 9 31 (.B 23 (.U 6 false 0 2 3 6 23 (.U 4 false 0 3 4 23 31 (.U 5 false 2 2 5 23 32 (.U 24 false 2 23 24 2 32 (.U 25 false 3 23 25 0 31 (.U 11 true 4 6 11 1 24 (.U 12 true 5 6 12 1 25 (.U 10 false 0 10 11 10 28 (.U 16 false 0 11 12 16 31 (.U 8 true 1 6 8 4 24 (.U 7 true 1 7 9 4 25 (.U 30 true 1 16 17 6 30 (.U 27 false 2 8 11 7 27 (.U 14 false 2 8 11 14 30 (.U 21 false 2 21 23 0 30 (.U 33 true 4 14 17 14 33 (.U 26 true 6 6 14 1 26 (.L 6 6 14 5 27 false)))))))))))))))))) (.B 34 (.U 33 false 0 2 3 33 34 (.U 6 false 6 28 31 6 34 (.U 35 true 9 9 18 33 35 (.U 21 false 0 31 32 21 35 (.U 8 true 1 6 8 1 23 (.U 14 true 6 6 14 17 33 (.U 22 false 8 14 22 31 35 (.U 24 false 8 24 28 14 34 (.U 7 true 1 7 9 22 33 (.U 11 true 1 9 11 1 24 (.U 10 false 2 7 10 11 28 (.U 25 false 2 8 11 2 25 (.U 27 false 2 8 11 7 27 (.U 30 false 2 8 11 14 30 (.U 15 true 6 15 22 9 33 (.U 13 false 7 7 15 13 31 (.U 26 false 14 15 26 28 35 (.U 29 false 0 7 8 14 29 (.U 12 true 1 10 12 1 25 (.U 16 true 1 16 17 6 30 (.U 5 false 2 2 5 16 28 (.L 2 14 16 12 31 true)))))))))))))))))))))) (.U 26 true 1 17 19 26 34 (.B 35 (.U 21 false 0 31 32 21 35 (.U 27 false 2 27 28 26 35 (.U 25 true 9 17 25 21 34 (.U 16 true 16 16 27 16 34 (.U 10 false 0 2 3 10 25 (.U 24 false 0 24 25 0 31 (.U 7 true 1 7 9 9 27 (.U 8 true 1 8 10 8 27 (.U 11 true 1 9 11 1 24 (.U 5 false 2 2 5 8 25 (.L 2 8 11 2 25 true))))))))))) (.U 33 true 9 9 18 33 35 (.U 30 true 23 30 34 1 35 (.U 21 false 0 2 3 21 30 (.U 25 true 9 17 25 21 34 (.U 10 false 0 2 3 10 25 (.U 24 false 0 24 25 0 31 (.U 11 true 1 9 11 1 24 (.U 8 false 2 8 11 2 25 (.U 7 false 3 7 11 2 25 (.U 22 true 7 18 24 22 34 (.U 16 false 11 16 25 0 31 (.U 27 true 16 16 27 16 34 (.U 29 true 24 29 34 1 35 (.U 15 false 0 2 3 15 27 (.U 6 true 1 6 8 1 23 (.U 4 false 4 6 11 2 25 (.U 5 false 5 22 25 0 31 (.U 14 false 6 6 14 11 30 (.L 6 22 26 2 33 true))))))))))))))))))))))))))))))) (.B 4 (.U 18 false 0 3 4 0 18 (.B 9 (.U 25 false 0 3 4 9 25 (.B 8 (.U 24 false 0 3 4 8 24 (.U 23 false 0 8 9 0 23 (.U 27 false 0 8 9 9 27 (.U 31 true 2 23 24 1 31 (.U 32 true 2 23 24 2 32 (.U 19 false 0 8 9 19 32 (.B 16 (.U 12 false 3 8 12 16 31 (.U 13 false 3 9 13 16 32 (.U 20 false 4 16 20 8 32 (.U 10 true 1 10 12 1 25 (.U 5 true 2 2 5 1 20 (.U 17 false 8 9 17 10 31 (.U 28 false 0 4 5 16 28 (.L 1 17 19 1 28 false)))))))) (.U 14 true 2 14 16 2 27 (.U 28 true 2 16 18 2 28 (.U 12 false 3 8 12 9 28 (.U 13 false 3 9 13 8 28 (.U 17 false 4 14 17 3 28 (.U 34 true 16 16 27 16 34 (.U 10 true 1 10 12 1 25 (.U 6 false 6 6 14 28 34 (.U 20 false 10 10 20 0 28 (.U 11 false 0 9 10 11 28 (.U 30 false 0 9 10 30 34 (.L 1 16 17 6 30 false))))))))))))))))))) (.U 5 true 2 2 5 8 25 (.U 11 true 2 8 11 2 25 (.U 32 true 8 18 25 1 32 (.U 19 false 0 4 5 0 19 (.U 23 false 0 4 5 23 32 (.U 6 true 1 6 8 1 23 (.U 17 false 4 6 11 17 32 (.U 28 true 1 17 19 1 28 (.U 31 true 1 17 19 8 31 (.U 10 false 3 6 10 11 28 (.U 12 false 5 6 12 9 28 (.U 16 false 6 9 16 5 28 (.U 34 false 6 28 31 6 34 (.U 21 true 8 18 25 21 34 (.U 27 true 8 23 27 16 34 (.U 20 false 9 11 20 0 28 (.U 14 false 0 4 5 14 27 (.U 7 false 0 6 7 11 27 (.U 35 false 0 31 32 21 35 (.U 24 true 1 8 10 2 24 (.U 30 true 1 8 10 30 34 (.L 1 10 12 1 25 false)))))))))))))))))))))))) (.U 28 true 9 9 18 2 28 (.U 31 true 9 9 18 9 31 (.U 23 false 0 3 4 23 31 (.B 8 (.U 24 false 0 3 4 8 24 (.U 11 true 1 9 11 1 24 (.U 32 true 2 23 24 2 32 (.U 13 false 4 8 13 8 28 (.U 19 false 8 11 19 8 31 (.U 10 false 0 10 11 10 28 (.U 7 true 2 7 10 2 24 (.U 27 false 3 7 11 7 27 (.U 17 false 3 7 11 17 32 (.U 20 false 0 7 8 20 32 (.U 5 true 2 2 5 1 20 (.U 6 true 2 6 9 9 27 (.U 34 false 6 28 31 6 34 (.U 16 false 7 8 16 5 28 (.U 26 true 9 10 19 26 34 (.U 22 true 10 16 24 22 34 (.U 14 true 14 18 27 16 34 (.L 16 16 27 16 34 false)))))))))))))))))) (.U 6 true 1 6 8 1 23 (.U 34 false 6 28 31 6 34 (.B 10 (.U 11 false 0 10 11 10 28 (.U 24 true 1 9 11 1 24 (.U 25 true 1 9 11 2 25 (.L 3 6 10 3 25 true)))) (.U 24 true 1 8 10 2 24 (.U 27 true 1 8 10 8 27 (.U 32 true 1 8 10 18 32 (.U 30 true 1 8 10 30 34 (.U 25 false 0 24 25 0 31 (.U 11 true 1 9 11 2 25 (.U 12 true 1 10 12 1 25 (.U 5 true 2 2 5 8 25 (.U 7 false 3 7 11 7 27 (.U 14 false 4 6 11 14 30 (.U 17 false 4 6 11 17 32 (.L 5 6 12 0 24 true))))))))))))))))))))) (.U 19 true 1 2 4 1 19 (.U 20 true 1 2 4 2 20 (.U 28 false 0 19 20 0 28 (.B 8 (.U 32 false 0 19 20 8 32 (.B 9 (.U 23 false 0 8 9 0 23 (.U 24 false 0 8 9 3 24 (.U 27 false 0 8 9 9 27 (.U 31 true 1 2 4 23 31 (.U 5 true 2 2 5 23 32 (.L 2 23 24 2 32 false)))))) (.U 25 true 1 2 4 9 25 (.U 12 true 2 9 12 9 28 (.U 24 false 3 8 12 0 24 (.U 22 true 4 22 24 2 32 (.U 18 true 9 9 18 2 28 (.U 13 false 0 12 13 0 25 (.U 31 false 0 18 19 8 31 (.U 23 true 1 2 4 23 31 (.U 11 true 1 9 11 1 24 (.U 14 true 13 14 24 1 31 (.B 7 (.U 6 false 0 6 7 0 22 (.U 5 false 0 7 8 5 25 (.U 29 false 0 7 8 14 29 (.U 16 true 2 2 5 16 28 (.U 27 true 2 6 9 9 27 (.L 3 7 11 7 27 true)))))) (.U 27 true 1 7 9 9 27 (.U 5 true 2 2 5 7 24 (.U 10 true 2 7 10 2 24 (.U 6 false 3 6 10 3 25 (.U 16 true 6 9 16 13 32 (.U 34 true 6 28 31 6 34 (.U 15 true 7 7 15 13 31 (.U 26 false 8 11 19 26 34 (.U 30 false 8 15 23 0 30 (.U 21 false 8 18 25 21 34 (.L 8 23 27 16 34 true)))))))))))))))))))))))) (.U 24 true 1 2 4 8 24 (.U 13 true 4 8 13 8 28 (.B 25 (.U 12 false 0 12 13 0 25 (.U 31 false 0 24 25 0 31 (.U 23 true 1 2 4 23 31 (.U 9 true 2 9 12 9 28 (.L 3 9 13 0 25 true))))) (.U 9 true 1 2 4 9 25 (.U 5 true 2 2 5 8 25 (.U 11 true 2 8 11 2 25 (.U 12 false 0 11 12 0 24 (.U 10 true 1 10 12 1 25 (.U 7 true 4 7 12 1 25 (.U 31 false 7 13 20 7 31 (.U 32 false 9 10 19 9 32 (.U 15 true 12 15 25 1 32 (.U 6 false 0 6 7 5 24 (.U 27 false 0 10 11 7 27 (.U 23 true 1 2 4 23 31 (.U 26 true 1 6 8 6 26 (.U 18 true 6 12 18 2 28 (.U 34 true 6 28 31 6 34 (.U 30 false 7 7 15 9 30 (.U 22 false 7 18 24 22 34 (.U 21 false 7 21 26 19 34 (.U 14 true 8 14 22 2 30 (.L 9 10 19 26 34 true))))))))))))))))))))))))))))) (.U 18 true 1 1 3 1 18 (.U 20 true 1 1 3 3 20 (.B 28 (.U 19 false 0 19 20 0 28 (.U 2 true 1 1 3 2 19 (.U 16 false 2 16 18 2 28 (.U 17 false 2 17 20 0 28 (.U 9 false 9 9 18 2 28 (.U 10 false 10 10 20 0 28 (.U 24 true 1 1 3 9 24 (.U 25 true 1 1 3 10 25 (.U 31 true 1 16 17 10 31 (.U 32 true 1 17 19 9 32 (.U 23 false 2 23 24 2 32 (.U 6 false 6 20 25 0 31 (.U 7 false 7 18 24 2 32 (.U 8 false 8 18 25 0 31 (.L 0 24 25 0 31 true))))))))))))))) (.U 17 true 1 1 3 17 28 (.B 9 (.U 31 false 0 17 18 9 31 (.B 8 (.U 23 false 0 8 9 0 23 (.U 27 false 0 8 9 9 27 (.U 6 true 1 1 3 6 23 (.U 15 true 1 1 3 15 27 (.U 29 false 6 8 15 6 29 (.U 30 false 6 8 15 9 30 (.U 21 true 1 1 3 21 30 (.B 32 (.U 7 false 0 7 8 20 32 (.U 19 false 0 8 9 19 32 (.U 10 false 0 9 10 18 32 (.U 2 true 1 1 3 2 19 (.U 25 true 1 1 3 10 25 (.U 5 false 2 2 5 8 25 (.U 4 false 2 6 9 4 25 (.U 11 false 2 8 11 2 25 (.L 2 17 20 8 32 true))))))))) (.U 5 true 1 3 5 23 32 (.U 25 true 3 23 25 1 32 (.U 34 false 6 20 25 21 34 (.U 16 true 16 16 27 16 34 (.U 35 true 23 30 34 1 35 (.U 4 false 0 4 5 8 25 (.U 7 false 0 7 8 5 25 (.U 33 false 0 15 16 15 33 (.L 1 1 3 33 34 false))))))))))))))))) (.B 6 (.B 10 (.U 32 false 0 9 10 18 32 (.B 7 (.U 22 false 0 6 7 0 22 (.U 26 false 0 6 7 7 26 (.U 27 false 7 10 17 0 27 (.U 30 false 7 10 17 6 30 (.U 15 true 1 1 3 15 27 (.U 21 true 1 1 3 21 30 (.U 35 true 3 30 31 22 35 (.U 29 false 7 7 15 6 29 (.U 33 false 9 9 18 33 35 (.U 34 true 1 1 3 33 34 (.U 25 false 6 20 25 21 34 (.U 5 true 1 3 5 8 25 (.U 12 true 3 8 12 1 25 (.U 23 true 3 23 25 1 32 (.U 24 false 5 6 12 0 24 (.U 2 false 0 6 7 2 23 (.U 19 true 1 1 3 2 19 (.U 4 true 1 2 4 8 24 (.U 11 true 2 8 11 1 24 (.U 14 true 8 14 22 2 30 (.L 0 4 5 0 19 true))))))))))))))))))))) (.B 16 (.B 27 (.U 2 false 2 6 9 9 27 (.U 34 false 6 9 16 27 34 (.U 11 false 6 11 17 0 27 (.U 19 true 8 11 19 1 28 (.U 33 true 1 1 3 33 34 (.U 13 true 1 11 13 8 28 (.U 24 true 2 8 11 1 24 (.U 25 true 2 8 11 2 25 (.U 14 false 6 6 14 17 33 (.U 15 false 6 9 16 15 33 (.U 35 false 9 9 18 33 35 (.U 23 true 11 23 28 14 34 (.U 26 true 14 15 26 28 35 (.U 21 false 0 9 10 21 33 (.U 12 false 0 12 13 0 25 (.U 30 true 1 1 3 21 30 (.L 7 14 21 32 35 false))))))))))))))))) (.U 15 true 1 1 3 15 27 (.U 11 true 3 7 11 7 27 (.U 33 false 6 9 16 15 33 (.U 30 false 6 11 17 6 30 (.U 21 true 1 1 3 21 30 (.U 34 true 1 1 3 33 34 (.U 25 false 6 20 25 21 34 (.U 19 true 7 19 25 1 32 (.U 26 false 9 10 19 26 34 (.U 5 true 1 3 5 8 25 (.U 2 false 2 2 5 0 19 (.U 35 true 2 27 28 26 35 (.U 12 true 3 8 12 1 25 (.U 23 true 3 23 25 1 32 (.U 24 false 5 6 12 0 24 (.U 4 false 0 4 5 0 19 (.L 1 2 4 8 24 false)))))))))))))))))) (.U 5 true 1 3 5 16 28 (.U 12 true 3 8 12 16 31 (.U 19 true 3 16 19 1 28 (.U 24 false 5 6 12 0 24 (.U 27 false 5 6 12 6 27 (.U 15 true 7 7 15 3 27 (.U 2 true 7 8 16 2 27 (.U 30 true 7 8 16 8 30 (.U 13 true 7 8 16 13 32 (.U 34 true 7 8 16 27 34 (.U 26 false 9 10 19 26 34 (.U 4 false 0 4 5 0 19 (.L 0 9 10 30 34 true)))))))))))))))) (.U 25 true 1 1 3 10 25 (.U 27 true 1 8 10 8 27 (.U 11 true 1 8 10 11 28 (.U 2 false 2 6 9 9 27 (.U 13 true 2 10 13 8 28 (.L 6 11 17 0 27 true))))))) (.U 23 true 1 1 3 6 23 (.U 26 true 1 6 8 6 26 (.U 13 true 1 6 8 13 28 (.U 19 true 1 6 8 19 31 (.U 34 true 6 28 31 6 34 (.U 10 false 9 10 19 26 34 (.U 32 false 0 18 19 9 32 (.L 0 18 19 26 34 true))))))))))) (.U 24 true 1 1 3 9 24 (.B 10 (.U 32 false 0 17 18 10 32 (.B 7 (.U 2 false 2 7 10 2 24 (.U 12 true 2 9 12 9 28 (.U 4 false 4 7 12 0 24 (.U 27 false 7 10 17 0 27 (.U 31 false 7 10 17 10 31 (.U 11 false 0 11 12 0 24 (.U 19 true 1 1 3 2 19 (.U 15 true 1 1 3 15 27 (.U 25 true 1 2 4 9 25 (.U 23 true 1 2 4 23 31 (.U 6 true 2 6 9 9 27 (.U 5 false 5 6 12 0 24 (.U 29 false 7 7 15 6 29 (.U 30 false 7 10 17 6 30 (.U 22 false 0 6 7 0 22 (.U 26 false 0 6 7 7 26 (.U 33 false 0 6 7 23 33 (.U 13 false 0 12 13 0 25 (.U 21 true 1 1 3 21 30 (.U 34 true 1 1 3 33 34 (.U 14 true 1 3 5 14 27 (.U 16 true 1 3 5 16 28 (.U 8 true 1 11 13 8 28 (.U 35 true 2 27 28 26 35 (.L 6 20 25 21 34 true))))))))))))))))))))))))) (.U 27 true 1 7 9 9 27 (.U 12 true 1 7 9 12 28 (.U 19 true 1 7 9 19 32 (.U 11 false 0 11 12 0 24 (.B 25 (.U 13 false 0 12 13 0 25 (.U 31 false 0 24 25 0 31 (.U 8 true 1 11 13 8 28 (.U 15 true 1 11 13 15 31 (.U 16 true 1 11 13 16 32 (.U 2 false 2 15 17 0 27 (.U 34 false 16 16 27 16 34 (.U 30 false 0 15 16 8 30 (.U 33 false 0 15 16 15 33 (.U 21 true 1 1 3 21 30 (.L 1 1 3 33 34 false))))))))))) (.U 4 true 1 7 9 4 25 (.U 2 true 1 9 11 2 25 (.U 5 false 2 2 5 0 19 (.U 15 false 2 15 17 0 27 (.U 23 true 3 23 25 1 32 (.U 14 false 4 14 17 0 27 (.U 22 true 5 22 25 1 32 (.U 30 true 7 7 15 9 30 (.U 34 true 7 25 28 14 34 (.U 8 false 8 17 24 22 34 (.U 16 false 10 16 24 22 34 (.L 11 16 25 1 32 false))))))))))))))))))) (.U 25 true 1 1 3 10 25 (.U 11 true 1 9 11 10 28 (.U 12 true 1 10 12 9 28 (.U 19 true 9 10 19 1 28 (.L 0 11 12 0 24 true))))))))))))))

def a2Pt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (0, 3)
  | 1 => (0, 4)
  | 2 => (0, 5)
  | 3 => (0, 6)
  | 4 => (0, 8)
  | 5 => (0, 9)
  | 6 => (1, 2)
  | 7 => (1, 3)
  | 8 => (1, 5)
  | 9 => (1, 6)
  | 10 => (1, 7)
  | 11 => (2, 1)
  | 12 => (2, 2)
  | 13 => (2, 3)
  | 14 => (2, 4)
  | 15 => (2, 5)
  | 16 => (2, 6)
  | 17 => (2, 7)
  | 18 => (2, 9)
  | 19 => (2, 10)
  | 20 => (2, 11)
  | 21 => (3, 2)
  | 22 => (3, 3)
  | 23 => (3, 5)
  | 24 => (3, 7)
  | 25 => (3, 9)
  | 26 => (4, 0)
  | 27 => (4, 1)
  | 28 => (4, 2)
  | 29 => (4, 3)
  | 30 => (4, 4)
  | 31 => (4, 5)
  | 32 => (4, 6)
  | 33 => (4, 8)
  | 34 => (4, 9)
  | 35 => (5, 0)
  | 36 => (5, 9)
  | 37 => (6, 1)
  | 38 => (6, 4)
  | 39 => (6, 5)
  | 40 => (6, 6)
  | 41 => (6, 7)
  | 42 => (6, 10)
  | 43 => (10, 9)
  | 44 => (12, 11)
  | _ => (0, 0)
def a2Tree : ProofTree :=
  (.B 12 (.B 11 (.U 15 false 11 11 12 0 15 (.U 29 false 11 11 12 11 29 (.U 30 false 11 11 12 12 30 (.B 14 (.U 32 false 11 11 12 14 32 (.U 17 false 12 12 14 0 17 (.U 31 false 12 12 14 11 31 (.U 33 false 12 12 14 14 33 (.B 1 (.U 4 false 0 11 1 1 4 (.U 16 false 0 11 1 12 16 (.B 2 (.U 5 false 0 11 1 2 5 (.U 18 false 0 12 2 14 18 (.B 42 (.U 40 false 0 11 1 40 42 (.U 39 false 0 12 2 39 42 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))) (.U 27 true 4 27 18 27 42 (.U 39 false 12 12 14 27 39 (.U 13 true 13 13 16 30 42 (.U 26 true 15 26 31 15 42 (.U 21 true 21 21 30 16 42 (.U 24 false 0 12 2 21 24 (.U 38 false 0 26 13 27 38 (.B 6 (.U 9 false 0 11 1 6 9 (.U 10 false 0 12 2 6 10 (.U 23 false 0 26 13 6 23 (.B 40 (.U 37 false 0 12 2 37 40 (.U 28 false 0 27 14 28 40 (.U 22 false 6 27 22 22 40 (.U 7 true 7 9 5 37 42 (.U 8 true 8 28 24 22 42 (.U 25 false 11 13 14 8 25 (.U 43 true 15 29 33 37 43 (.U 44 true 15 39 42 37 44 (.U 3 true 28 28 38 3 42 (.U 19 false 0 13 3 14 19 (.L 11 11 12 43 44 true))))))))))) (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))))) (.U 10 true 6 15 10 6 18 (.U 22 true 6 22 15 6 24 (.U 23 true 6 23 17 29 42 (.U 34 true 6 31 24 6 34 (.U 7 false 7 14 10 21 34 (.U 35 true 7 35 29 17 42 (.U 8 false 8 12 10 21 34 (.U 9 false 9 11 10 21 34 (.U 25 false 11 11 12 10 25 (.U 36 false 11 13 14 23 36 (.U 40 false 11 21 22 22 40 (.U 41 false 12 22 23 21 41 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 1 22 10 21 34 true)))))))))))))))))))))))))) (.B 26 (.U 38 false 1 26 14 26 38 (.B 27 (.U 39 false 0 27 14 27 39 (.B 7 (.U 10 false 0 11 1 7 10 (.U 24 false 0 27 14 7 24 (.U 23 false 11 11 12 7 23 (.B 42 (.U 40 false 0 11 1 40 42 (.U 18 false 11 26 27 18 42 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.U 6 true 6 15 10 6 18 (.L 11 11 12 43 44 true)))))) (.U 28 true 2 28 17 29 42 (.U 35 true 2 35 23 23 42 (.U 6 true 6 23 17 29 42 (.U 40 false 6 35 28 14 40 (.U 13 true 13 13 16 30 42 (.U 21 true 21 21 30 16 42 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.U 9 false 0 11 1 6 9 (.U 41 false 6 35 28 41 43 (.L 11 11 12 43 44 true))))))))))))))) (.U 6 true 6 7 2 29 33 (.U 35 true 7 35 29 2 33 (.U 9 false 0 11 1 6 9 (.B 13 (.U 23 false 0 26 13 6 23 (.U 28 true 7 28 23 7 33 (.U 40 false 11 13 14 28 40 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.U 41 false 6 35 28 41 43 (.L 11 11 12 43 44 true))))))) (.U 20 true 2 13 4 13 20 (.U 18 true 7 13 9 7 18 (.U 25 true 7 13 9 13 25 (.U 21 true 7 13 9 21 33 (.U 36 true 7 13 9 29 36 (.U 5 false 11 11 12 5 20 (.U 10 false 11 11 12 10 25 (.U 24 false 11 11 12 24 36 (.U 42 false 11 26 27 18 42 (.U 8 false 12 12 14 8 25 (.U 23 false 12 12 14 23 36 (.U 34 true 13 13 16 13 34 (.L 13 13 16 30 42 false))))))))))))))))))) (.U 20 true 2 27 16 2 20 (.U 41 true 2 27 16 27 41 (.U 42 true 2 27 16 30 42 (.U 5 false 11 11 12 5 20 (.U 40 false 11 40 41 0 42 (.U 39 false 12 39 41 0 42 (.U 43 true 27 29 38 31 43 (.U 44 true 27 30 39 40 44 (.L 11 11 12 43 44 true))))))))))) (.U 13 true 2 13 4 26 33 (.U 19 true 2 26 15 2 19 (.U 39 true 2 26 15 26 39 (.U 42 true 2 26 15 31 42 (.U 28 false 11 12 13 28 39 (.U 3 false 11 13 14 3 19 (.U 27 false 11 13 14 27 39 (.U 40 false 11 39 40 1 42 (.U 41 false 12 39 41 0 42 (.U 37 true 26 27 37 2 40 (.U 43 true 26 32 40 29 43 (.L 0 11 1 37 39 true)))))))))))))))) (.U 20 true 1 29 17 1 20 (.U 42 true 1 29 17 29 42 (.U 6 true 6 6 1 30 33 (.U 5 false 11 11 12 5 20 (.U 21 true 21 21 30 1 33 (.B 2 (.U 4 false 0 12 2 0 4 (.U 10 false 0 12 2 6 10 (.U 16 false 0 12 2 11 16 (.U 18 false 0 12 2 14 18 (.U 24 false 0 12 2 21 24 (.U 39 false 0 12 2 39 42 (.U 27 true 1 27 15 1 18 (.B 40 (.U 37 false 0 12 2 37 40 (.U 28 false 0 27 14 28 40 (.U 34 false 0 40 34 11 42 (.U 26 true 1 15 5 26 34 (.U 19 true 1 28 16 1 19 (.U 13 true 1 28 16 13 34 (.L 1 37 31 1 34 false))))))) (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))))))))) (.B 26 (.U 38 false 6 21 14 26 38 (.U 23 false 6 26 21 0 23 (.B 27 (.U 39 false 0 27 14 27 39 (.U 18 false 11 26 27 18 42 (.B 24 (.U 8 false 0 21 8 12 24 (.U 7 false 0 27 14 7 24 (.U 35 true 2 35 23 7 33 (.U 9 false 6 14 9 11 24 (.U 22 false 6 27 22 24 42 (.U 13 true 7 13 9 7 18 (.U 28 true 7 28 23 7 33 (.U 36 false 11 11 12 24 36 (.U 16 false 11 12 13 0 16 (.U 4 false 11 12 13 4 20 (.U 40 false 11 13 14 28 40 (.U 34 false 21 24 34 11 42 (.L 22 22 32 7 36 false))))))))))))) (.B 40 (.U 28 false 0 27 14 28 40 (.U 34 false 0 40 34 11 42 (.U 37 true 1 37 31 1 34 (.U 22 false 6 27 22 22 40 (.U 7 true 7 28 23 7 33 (.U 41 false 11 40 41 0 42 (.U 16 false 12 14 16 26 40 (.U 13 true 13 13 16 13 34 (.U 44 false 14 40 42 37 44 (.U 35 true 24 35 41 38 44 (.U 43 true 28 28 38 31 43 (.L 28 28 38 41 44 false)))))))))))) (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))))) (.U 18 true 1 27 15 1 18 (.U 19 true 1 27 15 2 19 (.U 13 true 1 27 15 13 33 (.U 40 true 1 27 15 27 40 (.U 8 false 6 13 8 8 19 (.U 3 false 6 21 14 3 19 (.U 28 false 6 21 14 28 40 (.U 7 true 7 7 3 28 33 (.U 9 false 7 13 9 7 18 (.U 10 false 7 14 10 6 18 (.U 24 false 7 24 19 26 42 (.U 22 false 7 26 22 22 40 (.U 4 false 11 11 12 4 19 (.U 16 false 11 12 13 0 16 (.L 11 18 19 26 42 true)))))))))))))))))) (.U 34 true 1 15 5 26 34 (.U 41 true 1 29 17 26 41 (.U 18 true 2 26 15 1 18 (.U 19 true 2 26 15 2 19 (.U 13 true 2 26 15 13 33 (.U 39 true 2 26 15 26 39 (.U 8 false 6 13 8 8 19 (.U 3 false 6 21 14 3 19 (.U 27 false 6 21 14 27 39 (.U 7 true 7 7 3 26 32 (.U 9 false 7 13 9 7 18 (.U 10 false 7 14 10 6 18 (.U 4 false 11 11 12 4 19 (.U 23 false 11 11 12 7 23 (.U 16 false 11 12 13 0 16 (.U 28 false 11 12 13 28 39 (.U 24 false 11 13 14 7 24 (.U 22 false 11 21 22 21 39 (.U 40 false 11 40 41 0 42 (.L 12 39 41 0 42 true)))))))))))))))))))))))))))))))) (.B 1 (.U 4 false 0 11 1 1 4 (.U 16 false 0 11 1 12 16 (.B 13 (.U 17 false 0 11 1 13 17 (.U 31 false 11 11 12 13 31 (.U 32 false 11 12 13 13 32 (.B 42 (.U 40 false 0 11 1 40 42 (.U 33 false 11 11 12 33 42 (.U 43 true 29 29 40 29 43 (.U 44 false 11 11 12 43 44 (.U 39 true 29 29 40 39 44 (.U 37 false 0 11 1 37 39 (.U 2 false 0 12 2 39 42 (.U 34 false 1 39 34 11 42 (.U 26 true 2 26 15 14 34 (.U 28 false 11 12 13 28 39 (.U 41 false 12 39 41 0 42 (.U 38 true 16 37 41 38 44 (.U 21 true 21 21 30 2 34 (.U 3 false 0 13 3 38 42 (.U 27 false 0 26 13 27 38 (.U 20 true 2 27 16 2 20 (.L 2 27 16 27 41 false))))))))))))))))) (.U 26 true 14 26 30 16 42 (.U 27 true 14 27 31 15 42 (.U 28 true 14 28 32 14 42 (.U 21 true 21 21 30 16 42 (.U 22 true 22 22 32 14 42 (.U 24 false 0 11 1 22 24 (.U 38 false 0 26 13 27 38 (.U 39 false 0 26 13 28 39 (.U 40 false 11 21 22 22 40 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true)))))))))))))))) (.U 34 true 13 13 16 13 34 (.U 42 true 13 13 16 30 42 (.U 31 false 0 11 1 31 34 (.U 40 false 0 11 1 40 42 (.U 39 false 1 39 34 11 42 (.U 17 false 11 11 12 17 34 (.U 33 false 11 11 12 33 42 (.U 26 true 13 13 16 26 40 (.U 18 false 18 26 34 11 42 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))))))))))))) (.B 26 (.B 13 (.U 16 false 0 26 13 0 16 (.U 31 false 0 26 13 12 31 (.U 32 false 0 26 13 13 32 (.B 42 (.U 33 false 11 11 12 33 42 (.U 21 true 21 21 30 1 33 (.U 6 true 6 6 1 30 33 (.U 23 false 6 26 21 0 23 (.U 38 false 6 26 21 21 38 (.B 43 (.U 44 false 11 11 12 43 44 (.U 41 true 29 30 41 38 44 (.U 40 false 11 40 41 0 42 (.U 28 false 12 26 28 41 43 (.U 39 false 12 39 41 0 42 (.U 37 true 14 37 39 40 44 (.U 35 true 23 35 39 40 44 (.U 24 false 24 35 41 0 42 (.U 27 true 27 30 39 40 44 (.L 28 29 39 40 44 false)))))))))) (.U 37 true 1 37 31 38 43 (.U 27 true 14 27 31 38 43 (.U 5 false 26 27 37 5 42 (.U 44 false 26 27 37 42 44 (.U 28 true 28 28 38 31 43 (.U 40 true 29 29 40 29 43 (.U 41 true 29 30 41 38 44 (.U 2 false 0 12 2 37 40 (.U 3 false 0 13 3 37 41 (.U 39 false 0 26 13 28 39 (.U 34 false 0 40 34 11 42 (.U 22 false 6 27 22 22 40 (.U 7 true 7 7 3 29 34 (.U 18 false 11 26 27 18 42 (.L 11 40 41 0 42 true))))))))))))))))))))) (.U 27 true 1 27 15 31 42 (.U 28 true 1 28 16 30 42 (.U 17 true 1 29 17 29 42 (.U 37 true 1 37 31 15 42 (.U 2 false 11 11 12 2 17 (.U 34 false 11 11 12 17 34 (.U 38 false 11 11 12 28 38 (.U 39 false 11 12 13 28 39 (.U 21 true 21 21 30 2 34 (.U 22 true 22 22 32 14 42 (.U 40 true 29 29 40 1 42 (.U 3 false 0 13 3 11 17 (.U 35 false 0 35 22 22 40 (.U 23 true 2 35 23 23 42 (.U 6 true 6 6 1 31 34 (.U 7 false 6 11 7 12 23 (.U 8 false 6 13 8 6 17 (.U 19 false 6 23 17 0 19 (.U 25 false 6 23 17 6 25 (.U 33 false 6 23 17 11 33 (.U 36 false 6 23 17 21 36 (.U 41 false 6 23 17 26 41 (.L 6 26 21 0 23 true))))))))))))))))))))))))))) (.B 6 (.B 42 (.U 33 false 11 11 12 33 42 (.U 27 true 13 27 30 1 33 (.U 21 true 21 21 30 1 33 (.U 23 false 6 26 21 0 23 (.U 38 false 6 26 21 21 38 (.U 18 false 11 26 27 18 42 (.B 2 (.U 4 false 0 12 2 0 4 (.U 10 false 0 12 2 6 10 (.U 16 false 0 12 2 11 16 (.U 17 false 0 12 2 12 17 (.U 24 false 0 12 2 21 24 (.U 31 false 0 12 2 26 31 (.U 32 false 0 12 2 27 32 (.U 39 false 0 12 2 39 42 (.U 20 true 1 14 4 13 20 (.U 5 false 11 11 12 5 20 (.U 19 true 13 13 16 1 19 (.U 34 true 13 13 16 13 34 (.U 8 false 0 21 8 8 19 (.U 40 false 0 40 34 11 42 (.U 43 true 29 29 40 29 43 (.U 44 true 29 29 40 39 44 (.L 11 11 12 43 44 true))))))))))))))))) (.B 7 (.U 9 false 6 11 7 0 9 (.U 16 false 6 11 7 7 16 (.U 31 false 6 11 7 21 31 (.U 19 true 13 13 16 1 19 (.U 20 true 13 13 16 2 20 (.U 34 true 13 13 16 13 34 (.U 24 false 21 24 34 11 42 (.U 8 false 0 21 8 8 19 (.U 40 false 0 40 34 11 42 (.U 5 false 5 27 19 26 42 (.U 10 false 6 11 7 10 19 (.U 4 false 11 11 12 4 19 (.U 17 false 11 11 12 17 34 (.U 43 true 29 29 40 29 43 (.U 44 false 11 11 12 43 44 (.U 41 true 13 38 41 38 44 (.U 32 false 27 32 41 0 42 (.U 39 true 29 29 40 39 44 (.U 22 false 6 26 21 22 39 (.U 28 false 11 27 28 41 43 (.L 12 39 41 0 42 true))))))))))))))))))))) (.U 35 true 2 35 23 7 33 (.U 3 true 7 7 3 13 18 (.U 9 true 7 13 9 7 18 (.U 28 true 7 28 23 7 33 (.U 31 false 11 27 28 0 31 (.B 22 (.U 24 false 0 22 9 11 24 (.U 34 false 0 22 9 22 34 (.U 40 false 0 22 9 35 40 (.U 25 false 0 35 22 3 25 (.U 39 false 0 35 22 21 39 (.U 37 true 1 37 31 1 34 (.U 16 true 13 13 16 7 25 (.U 41 false 16 37 41 0 42 (.U 5 false 26 27 37 5 42 (.U 44 false 26 27 37 42 44 (.U 43 true 29 29 40 29 43 (.L 29 29 40 39 44 false)))))))))))) (.B 41 (.U 16 false 3 26 16 27 41 (.U 17 false 3 27 17 26 41 (.U 43 false 6 35 28 41 43 (.U 19 true 7 22 16 1 19 (.U 20 true 7 22 16 2 20 (.U 25 true 7 22 16 7 25 (.U 34 true 7 22 16 13 34 (.U 36 true 7 22 16 22 36 (.U 8 false 8 11 9 8 20 (.U 10 false 9 11 10 12 25 (.U 24 false 9 27 24 6 34 (.U 32 false 9 35 32 0 34 (.U 4 false 11 11 12 4 19 (.U 5 false 11 11 12 5 20 (.U 40 false 11 40 41 0 42 (.U 39 false 12 39 41 0 42 (.U 37 true 13 31 33 37 43 (.L 26 27 37 3 41 true)))))))))))))))))) (.U 44 true 13 38 41 38 44 (.U 37 false 26 27 37 42 44 (.U 34 true 1 37 31 1 34 (.U 43 true 1 37 31 38 43 (.U 4 false 3 12 4 27 34 (.U 17 false 3 27 17 12 34 (.U 10 false 6 26 21 10 34 (.U 19 true 7 14 10 7 19 (.U 24 false 9 27 24 6 34 (.U 32 false 9 35 32 0 34 (.L 11 11 12 43 44 true)))))))))))))))))))))))))) (.U 17 true 1 29 17 29 42 (.U 2 false 11 11 12 2 17 (.U 34 false 11 11 12 17 34 (.U 16 true 13 13 16 13 34 (.U 27 true 13 27 30 2 34 (.U 32 true 13 29 32 14 42 (.U 41 false 16 26 32 11 41 (.U 21 true 21 21 30 2 34 (.U 40 true 29 29 40 1 42 (.U 8 false 0 21 8 6 17 (.U 3 false 3 26 16 26 40 (.U 7 false 6 11 7 7 16 (.U 23 false 6 26 21 0 23 (.U 36 false 6 26 21 17 36 (.U 38 false 6 26 21 21 38 (.U 22 false 6 27 22 22 40 (.U 18 true 7 7 3 13 18 (.U 19 true 7 7 3 14 19 (.U 20 true 7 7 3 15 20 (.U 25 true 7 7 3 22 25 (.L 7 7 3 29 34 false)))))))))))))))))))))) (.U 4 true 6 6 1 1 4 (.U 9 true 6 6 1 6 9 (.U 17 true 6 6 1 13 17 (.U 18 true 6 6 1 15 18 (.U 33 true 6 6 1 30 33 (.U 2 false 11 11 12 2 17 (.U 19 false 11 11 12 4 19 (.U 16 false 11 11 12 16 33 (.U 34 false 11 11 12 17 34 (.U 42 false 11 11 12 33 42 (.L 13 13 16 1 19 false))))))))))))) (.U 33 true 1 26 14 14 33 (.U 34 true 1 26 14 15 34 (.U 38 true 1 26 14 26 38 (.U 41 true 1 26 14 29 41 (.U 6 true 6 6 1 26 30 (.U 16 false 11 11 12 16 33 (.U 17 false 11 11 12 17 34 (.U 28 false 11 11 12 28 38 (.U 31 false 11 11 12 31 41 (.U 42 false 11 11 12 33 42 (.U 13 true 13 13 16 30 42 (.U 37 false 13 37 38 0 41 (.U 44 false 13 38 41 38 44 (.U 19 true 14 16 19 26 42 (.L 14 26 30 16 42 false))))))))))))))))))))) (.B 14 (.U 17 false 12 12 14 0 17 (.U 32 false 12 12 14 12 32 (.U 33 false 12 12 14 14 33 (.U 16 true 11 16 17 11 33 (.U 18 false 12 14 16 0 18 (.B 2 (.U 4 false 0 12 2 0 4 (.U 20 false 0 12 2 16 20 (.B 1 (.U 5 false 0 12 2 1 5 (.U 19 true 4 11 5 11 19 (.U 6 false 6 6 1 12 16 (.U 9 true 6 9 4 11 18 (.U 23 true 6 23 17 11 33 (.U 3 false 12 12 14 3 19 (.U 36 false 12 12 14 23 36 (.L 12 14 16 1 19 true)))))))) (.U 29 true 1 29 17 1 20 (.U 6 true 6 6 1 1 4 (.U 41 false 12 12 14 29 41 (.U 22 true 22 22 32 11 41 (.U 10 false 0 12 2 6 10 (.U 36 false 0 29 16 22 36 (.U 31 true 11 31 32 11 41 (.U 26 false 0 12 2 26 31 (.U 35 false 0 35 22 6 31 (.U 5 true 4 11 5 35 36 (.U 27 false 6 27 22 6 31 (.U 9 true 9 11 10 35 41 (.U 34 true 11 26 27 4 34 (.U 42 true 11 26 27 18 42 (.U 28 true 11 27 28 1 32 (.U 15 false 12 12 14 15 34 (.U 40 false 12 12 14 28 40 (.U 13 false 12 14 16 13 34 (.U 30 false 12 14 16 30 42 (.U 23 false 12 22 23 23 42 (.U 21 true 13 21 23 21 41 (.L 13 27 30 1 33 false))))))))))))))))))))))))) (.U 3 true 2 11 3 11 17 (.U 28 true 2 28 17 11 33 (.U 19 false 12 12 14 3 19 (.U 40 false 12 12 14 28 40 (.B 1 (.U 5 false 1 12 3 0 5 (.U 4 true 4 11 5 11 19 (.U 6 false 6 6 1 1 4 (.U 10 true 6 10 5 11 19 (.U 23 true 6 23 17 11 33 (.U 36 false 12 12 14 23 36 (.U 7 true 6 11 7 32 36 (.U 25 false 7 14 10 12 25 (.U 42 false 7 28 23 23 42 (.U 26 true 11 18 19 26 42 (.U 34 true 11 33 34 11 42 (.U 24 false 12 12 14 7 24 (.U 15 false 12 12 14 15 34 (.U 38 false 12 12 14 26 38 (.U 13 false 12 14 16 13 34 (.U 31 false 12 26 28 0 31 (.U 29 false 1 12 3 29 34 (.U 27 false 1 14 4 27 34 (.U 30 true 2 30 18 27 42 (.U 8 true 6 13 8 6 17 (.U 22 true 6 22 15 2 19 (.L 6 24 18 27 42 false)))))))))))))))))))))) (.U 5 true 1 11 2 1 5 (.U 15 true 1 11 2 15 19 (.U 27 true 1 11 2 27 32 (.U 29 true 1 11 2 29 33 (.U 37 true 1 11 2 37 40 (.U 7 false 7 7 3 0 5 (.U 34 false 12 12 14 15 34 (.U 39 false 12 12 14 27 39 (.U 41 false 12 12 14 29 41 (.U 22 true 22 22 32 11 41 (.U 13 false 0 13 3 0 5 (.U 20 false 0 16 5 12 20 (.U 42 false 0 16 5 37 42 (.U 36 false 0 29 16 22 36 (.U 30 true 1 11 2 30 34 (.L 1 11 2 39 42 false))))))))))))))))))))))))))) (.B 13 (.B 26 (.U 16 false 0 26 13 0 16 (.U 31 false 0 26 13 12 31 (.U 32 false 0 26 13 13 32 (.U 15 true 11 14 15 11 32 (.U 41 true 11 31 32 11 41 (.U 42 true 11 31 32 14 42 (.U 33 false 12 13 15 13 33 (.U 39 false 12 13 15 26 39 (.U 28 false 12 13 15 28 41 (.U 17 false 12 15 17 26 41 (.U 38 false 13 38 41 0 42 (.U 19 false 15 15 19 26 42 (.U 43 true 28 28 38 31 43 (.U 30 false 0 26 13 30 41 (.U 1 true 1 28 16 1 19 (.U 2 true 2 28 17 11 33 (.L 11 16 17 11 33 false))))))))))))))))) (.B 15 (.U 33 false 12 13 15 13 33 (.U 1 true 1 26 14 14 33 (.U 18 false 12 13 15 1 18 (.B 6 (.U 4 false 6 6 1 1 4 (.U 9 false 6 6 1 6 9 (.U 16 false 6 6 1 12 16 (.U 17 false 6 6 1 13 17 (.L 11 16 17 11 33 false))))) (.U 21 true 6 21 14 14 33 (.B 7 (.B 42 (.U 31 false 7 21 15 31 42 (.U 23 false 13 21 23 23 42 (.U 17 true 6 23 17 11 33 (.U 19 false 12 15 17 0 19 (.U 20 false 12 15 17 1 20 (.U 34 false 12 15 17 12 34 (.U 36 false 12 15 17 21 36 (.U 29 false 12 15 17 29 42 (.U 2 false 0 12 2 12 17 (.U 3 true 2 11 3 14 19 (.U 5 true 2 14 5 11 19 (.U 35 true 2 35 23 14 36 (.U 37 false 3 13 5 37 42 (.U 9 true 6 14 9 29 36 (.L 6 29 23 14 36 false))))))))))))))) (.U 19 true 11 18 19 26 42 (.U 27 true 11 26 27 18 42 (.U 34 true 11 33 34 11 42 (.U 2 false 12 13 15 2 19 (.U 40 false 12 13 15 27 40 (.U 17 false 12 15 17 0 19 (.U 16 false 13 13 16 1 19 (.U 30 true 14 26 30 16 42 (.U 32 false 15 27 32 0 34 (.U 41 true 16 26 32 11 41 (.L 16 26 32 14 42 false)))))))))))) (.U 2 true 6 7 2 14 18 (.U 16 true 6 11 7 7 16 (.U 9 true 6 11 7 9 18 (.U 24 true 6 11 7 14 24 (.U 23 true 6 11 7 23 33 (.U 10 true 7 14 10 6 18 (.U 19 false 12 13 15 2 19 (.U 36 false 12 23 24 12 36 (.U 20 false 13 13 16 2 20 (.U 34 false 13 13 16 13 34 (.U 25 false 13 21 23 1 25 (.U 41 false 13 21 23 21 41 (.U 42 false 13 21 23 23 42 (.U 31 true 14 31 34 11 42 (.L 18 26 34 11 42 false))))))))))))))))))))) (.U 32 true 11 14 15 11 32 (.U 34 true 11 14 15 14 34 (.U 39 true 11 14 15 26 39 (.U 30 false 12 30 32 0 34 (.U 16 false 13 13 16 13 34 (.U 29 false 13 29 32 0 34 (.U 42 true 14 26 30 16 42 (.U 22 false 22 22 32 0 34 (.U 2 false 0 12 2 39 42 (.U 33 false 0 39 33 12 42 (.U 1 true 1 11 2 11 16 (.U 19 true 2 26 15 2 19 (.U 20 true 11 15 16 2 20 (.U 36 true 11 15 16 22 36 (.U 40 true 11 15 16 26 40 (.U 17 true 11 16 17 11 33 (.U 28 true 11 28 29 2 33 (.U 38 false 12 38 40 1 42 (.U 41 false 12 39 41 0 42 (.U 31 false 13 28 31 1 34 (.U 43 true 15 26 31 38 43 (.U 44 true 26 30 38 41 44 (.U 27 true 2 27 16 27 41 (.U 3 false 3 27 17 0 19 (.U 6 false 6 6 1 13 17 (.U 7 true 6 7 2 11 16 (.U 21 true 6 21 14 11 31 (.U 24 true 6 22 15 6 24 (.U 8 false 7 12 8 8 19 (.U 23 false 7 28 23 23 42 (.U 35 false 7 40 36 35 43 (.U 9 false 9 27 24 12 36 (.U 18 false 12 17 18 27 42 (.U 37 false 27 34 42 37 44 (.U 25 true 2 11 3 22 25 (.L 2 11 3 37 41 false)))))))))))))))))))))))))))))))))))))) (.U 31 true 11 13 14 11 31 (.U 33 true 11 13 14 14 33 (.U 29 false 12 29 31 0 33 (.U 41 true 11 13 14 29 41 (.B 28 (.U 15 false 0 28 15 28 41 (.U 34 true 11 13 14 15 34 (.U 32 true 11 14 15 11 32 (.U 26 false 12 26 28 0 31 (.U 30 false 12 30 32 0 34 (.U 42 false 12 32 33 12 42 (.U 16 true 13 13 16 30 42 (.U 17 true 13 14 17 29 42 (.U 38 true 13 26 29 11 38 (.U 40 true 13 26 29 13 40 (.U 39 true 14 26 30 11 39 (.U 19 true 15 15 19 26 42 (.U 22 false 22 22 32 0 34 (.L 28 28 38 0 41 true)))))))))))))) (.U 40 true 11 13 14 28 40 (.U 38 true 11 28 29 11 38 (.B 42 (.U 39 false 0 39 33 12 42 (.U 1 false 1 38 33 12 42 (.U 27 true 11 13 14 27 39 (.U 30 true 11 29 30 11 39 (.U 32 false 12 32 33 12 42 (.U 17 false 17 27 33 12 42 (.U 21 false 21 21 30 12 40 (.U 26 false 26 30 38 0 41 (.U 37 false 0 37 30 12 40 (.U 20 true 1 29 17 1 20 (.U 36 true 1 29 17 21 36 (.U 6 true 6 6 1 13 17 (.U 22 false 6 27 22 6 31 (.U 24 false 6 31 24 12 36 (.U 7 true 7 26 22 1 24 (.U 15 true 11 14 15 11 32 (.L 11 21 22 1 24 false))))))))))))))))) (.U 32 true 11 13 14 32 42 (.U 17 true 11 28 29 17 42 (.U 2 false 0 12 2 12 17 (.U 18 true 11 13 14 2 18 (.U 39 true 28 29 39 2 42 (.U 44 false 12 38 40 39 44 (.B 34 (.U 30 false 0 30 17 12 34 (.U 16 true 11 29 30 16 42 (.U 15 false 12 15 17 12 34 (.U 26 false 16 26 32 0 34 (.U 22 false 22 22 32 0 34 (.U 19 true 2 26 15 2 19 (.U 24 true 14 22 24 22 42 (.U 6 false 6 31 24 6 34 (.U 1 true 6 6 1 11 15 (.U 7 true 6 11 7 6 15 (.U 21 true 6 26 21 6 30 (.U 23 true 6 29 23 23 42 (.U 8 false 7 12 8 8 19 (.U 25 true 11 13 14 8 25 (.U 36 true 11 29 30 8 36 (.L 12 23 24 12 36 true)))))))))))))))) (.U 3 true 2 11 3 29 34 (.U 15 true 11 13 14 15 34 (.U 30 true 11 29 30 2 34 (.U 19 false 12 15 17 0 19 (.U 26 false 12 15 17 26 41 (.U 16 true 13 13 16 13 34 (.U 21 false 21 21 30 12 40 (.U 24 true 21 24 34 11 42 (.U 37 false 0 37 30 12 40 (.U 5 true 2 14 5 11 19 (.U 10 true 2 21 10 21 34 (.U 4 true 4 28 19 26 42 (.U 6 false 6 15 10 6 18 (.U 23 true 6 29 23 23 42 (.U 7 false 7 7 3 0 5 (.U 36 false 12 23 24 12 36 (.U 9 true 13 26 29 9 36 (.U 27 true 26 27 37 42 44 (.U 43 false 27 30 39 30 43 (.U 20 false 0 16 5 12 20 (.U 1 false 1 12 3 0 5 (.U 8 true 6 13 8 8 19 (.U 25 false 8 12 10 12 25 (.U 35 false 8 12 10 35 41 (.L 25 26 36 35 43 false))))))))))))))))))))))))))))))))))))))))))) (.B 11 (.B 1 (.U 4 false 0 11 1 1 4 (.U 15 false 0 11 1 11 15 (.B 14 (.B 13 (.U 17 false 0 11 1 13 17 (.U 31 false 11 13 14 11 31 (.U 33 false 11 13 14 14 33 (.U 34 true 12 15 17 12 34 (.U 16 false 13 13 16 13 34 (.B 42 (.U 40 false 0 11 1 40 42 (.U 39 false 1 39 34 11 42 (.U 32 false 11 13 14 32 42 (.B 26 (.U 30 false 0 11 1 26 30 (.U 38 false 1 26 14 26 38 (.U 28 true 12 28 30 12 40 (.U 44 true 12 38 40 39 44 (.U 18 false 18 26 34 11 42 (.U 21 true 21 21 30 12 40 (.U 24 false 21 24 34 11 42 (.U 23 false 13 21 23 23 42 (.U 36 true 12 23 24 12 36 (.B 29 (.U 3 false 0 13 3 29 34 (.U 9 false 1 21 9 29 36 (.U 41 false 1 26 14 29 41 (.U 19 true 3 12 4 12 19 (.U 8 false 0 21 8 8 19 (.U 7 true 7 12 8 12 24 (.U 10 false 7 14 10 7 19 (.U 6 true 8 12 10 6 18 (.U 25 true 8 12 10 12 25 (.U 35 true 8 12 10 35 41 (.U 43 false 25 26 36 35 43 (.U 27 true 27 30 39 30 43 (.U 37 false 27 34 42 37 44 (.U 5 false 5 27 19 26 42 (.L 12 32 33 37 43 false))))))))))))))) (.U 27 true 12 27 29 12 39 (.U 41 true 12 29 31 12 41 (.U 43 true 12 29 31 38 43 (.U 37 false 13 41 42 37 44 (.U 10 false 11 27 28 10 36 (.L 11 27 28 41 43 true)))))))))))))))) (.U 2 true 2 26 15 26 39 (.U 38 false 2 38 34 11 42 (.U 3 true 3 12 4 26 33 (.U 18 false 11 13 14 2 18 (.U 19 false 11 13 14 3 19 (.U 41 true 12 15 17 26 41 (.U 28 true 12 26 28 12 38 (.U 44 true 12 38 40 39 44 (.U 37 false 13 41 42 37 44 (.U 43 true 15 26 31 38 43 (.U 5 false 0 11 1 2 5 (.U 29 false 0 13 3 29 34 (.U 30 false 1 11 2 30 34 (.U 27 false 11 27 28 41 43 (.L 12 27 29 12 39 false))))))))))))))))))) (.U 29 true 12 15 17 29 42 (.U 32 true 12 32 33 12 42 (.U 26 false 13 26 29 0 32 (.L 13 29 32 0 34 true)))))))))) (.U 33 true 12 13 15 13 33 (.U 30 false 0 11 1 30 33 (.U 27 false 0 27 14 14 33 (.U 26 false 1 26 14 14 33 (.U 39 true 12 13 15 26 39 (.U 40 true 12 13 15 27 40 (.U 41 true 13 27 30 13 41 (.U 37 false 0 11 1 37 39 (.U 42 false 0 11 1 40 42 (.U 18 true 4 27 18 27 42 (.U 44 false 11 39 40 39 44 (.U 31 true 12 13 15 31 42 (.U 16 true 13 13 16 30 42 (.U 19 true 15 15 19 26 42 (.U 5 true 26 27 37 5 42 (.L 26 27 37 42 44 false))))))))))))))))) (.U 32 true 12 12 14 12 32 (.U 33 true 12 12 14 14 33 (.U 34 true 12 12 14 15 34 (.U 22 false 22 22 32 0 34 (.U 28 false 0 11 1 28 32 (.U 30 false 0 11 1 30 33 (.U 31 false 0 11 1 31 34 (.U 42 false 11 33 34 11 42 (.U 40 true 12 12 14 28 40 (.U 13 true 12 13 15 31 42 (.U 16 true 12 14 16 30 42 (.U 23 true 12 22 23 23 42 (.U 29 true 12 29 31 15 42 (.U 18 false 13 13 16 0 18 (.U 19 false 13 13 16 1 19 (.L 13 13 16 13 34 true))))))))))))))))))) (.B 14 (.B 13 (.U 17 false 11 13 14 0 17 (.U 31 false 11 13 14 11 31 (.U 33 false 11 13 14 14 33 (.B 6 (.B 15 (.U 7 false 6 11 7 6 15 (.U 34 false 11 13 14 15 34 (.U 24 false 11 14 15 6 24 (.U 32 false 11 14 15 11 32 (.U 29 true 12 29 31 1 34 (.U 42 true 12 32 33 12 42 (.U 37 true 1 37 31 1 34 (.U 23 false 6 29 23 23 42 (.U 8 true 7 12 8 12 24 (.U 28 true 7 28 23 7 33 (.U 25 false 11 13 14 8 25 (.U 40 false 11 13 14 28 40 (.U 41 false 11 13 14 29 41 (.U 38 false 11 28 29 11 38 (.U 22 true 12 22 23 1 25 (.U 36 true 12 23 24 12 36 (.U 16 false 13 13 16 22 36 (.U 9 false 0 22 9 29 36 (.U 30 false 0 37 30 8 36 (.U 21 true 1 21 9 21 33 (.U 19 false 6 13 8 8 19 (.U 10 false 6 15 10 28 36 (.U 39 false 11 21 22 21 39 (.U 44 true 12 38 40 39 44 (.U 18 false 18 37 42 37 44 (.B 3 (.U 5 false 0 13 3 0 5 (.U 20 false 0 13 3 15 20 (.L 7 9 5 12 20 false))) (.U 26 true 1 12 3 26 32 (.U 4 true 3 12 4 12 19 (.U 27 true 3 27 17 12 34 (.U 5 false 4 11 5 37 42 (.U 20 true 7 9 5 12 20 (.L 26 27 37 42 44 true)))))))))))))))))))))))))))))))) (.U 20 true 12 15 17 1 20 (.U 34 true 12 15 17 12 34 (.U 16 false 13 13 16 13 34 (.U 28 true 1 28 16 12 33 (.U 40 false 11 13 14 28 40 (.U 32 false 14 28 32 0 34 (.U 27 true 1 27 15 27 40 (.U 39 false 11 13 14 27 39 (.U 42 true 12 32 33 12 42 (.B 26 (.U 4 false 0 26 13 4 20 (.U 23 false 0 26 13 6 23 (.U 30 false 0 26 13 11 30 (.U 38 false 0 26 13 27 38 (.U 18 false 11 26 27 18 42 (.U 44 true 12 38 40 39 44 (.U 21 true 21 21 30 1 33 (.U 24 false 21 24 34 11 42 (.U 37 false 26 27 37 42 44 (.U 41 true 1 37 31 12 41 (.U 43 true 1 37 31 38 43 (.U 29 false 6 21 14 29 41 (.U 10 false 6 26 21 10 34 (.U 35 false 6 35 28 41 43 (.U 7 true 7 35 29 12 39 (.L 11 27 28 41 43 true)))))))))))))))) (.U 3 true 1 12 3 26 32 (.U 2 true 2 26 15 26 39 (.U 38 false 2 38 34 11 42 (.U 18 false 11 13 14 2 18 (.U 19 false 11 13 14 3 19 (.U 29 false 11 28 29 3 34 (.U 41 true 12 15 17 26 41 (.U 43 true 12 29 31 38 43 (.U 44 true 12 38 40 39 44 (.U 30 false 13 27 30 2 34 (.U 37 false 13 41 42 37 44 (.U 21 true 21 21 30 1 33 (.U 24 false 21 24 34 11 42 (.U 5 false 0 13 3 0 5 (.U 4 false 2 13 4 13 20 (.U 10 false 2 21 10 21 34 (.U 35 false 6 35 28 41 43 (.U 7 true 7 35 29 12 39 (.U 36 true 10 26 24 12 36 (.U 23 false 11 13 14 23 36 (.L 11 27 28 41 43 true)))))))))))))))))))))))))))))))) (.U 4 true 6 6 1 1 4 (.U 9 true 6 6 1 6 9 (.U 16 true 6 6 1 12 16 (.U 20 true 6 6 1 17 20 (.U 27 true 6 6 1 27 31 (.U 30 true 6 6 1 30 33 (.U 34 true 6 6 1 31 34 (.U 8 false 8 11 9 8 20 (.U 15 false 11 13 14 15 34 (.U 39 false 11 13 14 27 39 (.U 26 false 11 26 27 0 30 (.U 25 true 12 15 17 6 25 (.U 41 true 12 15 17 26 41 (.U 18 false 13 13 16 0 18 (.U 2 false 13 13 16 2 20 (.U 7 false 13 13 16 7 25 (.L 13 13 16 13 34 true))))))))))))))))))))) (.B 6 (.B 15 (.U 7 false 6 11 7 6 15 (.U 24 false 11 14 15 6 24 (.U 32 false 11 14 15 11 32 (.U 34 false 11 14 15 14 34 (.U 16 true 13 13 16 13 34 (.U 8 true 7 12 8 12 24 (.U 18 false 11 15 16 0 18 (.U 3 true 1 12 3 13 18 (.U 9 true 7 13 9 7 18 (.U 20 false 8 11 9 8 20 (.B 21 (.U 17 false 0 21 8 6 17 (.U 19 false 0 21 8 8 19 (.U 25 false 0 21 8 14 25 (.U 29 true 1 29 17 1 20 (.U 33 false 6 14 9 21 33 (.U 36 false 6 14 9 29 36 (.U 31 false 6 21 14 11 31 (.U 41 false 6 21 14 29 41 (.U 30 true 7 30 24 12 36 (.U 42 false 11 15 16 30 42 (.U 39 false 11 29 30 11 39 (.U 27 true 12 17 18 27 42 (.U 23 true 12 23 24 12 36 (.L 12 32 33 12 42 false)))))))))))))) (.B 27 (.U 17 false 0 27 14 0 17 (.U 19 false 0 27 14 3 19 (.U 25 false 0 27 14 8 25 (.U 31 false 0 27 14 11 31 (.U 33 false 0 27 14 14 33 (.U 39 false 0 27 14 27 39 (.U 29 true 1 29 17 1 20 (.U 37 true 1 37 31 1 34 (.U 36 false 6 14 9 29 36 (.U 30 true 7 30 24 12 36 (.U 40 false 11 14 15 27 40 (.U 41 false 11 15 16 27 41 (.U 42 false 11 15 16 30 42 (.U 26 false 11 26 27 0 30 (.U 23 true 12 23 24 12 36 (.U 28 true 12 26 28 1 32 (.L 12 32 33 12 42 false))))))))))))))))) (.B 30 (.U 42 false 11 15 16 30 42 (.U 17 true 12 17 18 27 42 (.U 33 true 12 32 33 12 42 (.U 23 true 13 21 23 23 42 (.U 19 false 0 30 17 0 19 (.U 25 false 0 30 17 6 25 (.L 0 30 17 11 33 true))))))) (.U 36 true 7 30 24 12 36 (.U 29 false 8 11 9 29 36 (.U 22 false 11 15 16 22 36 (.U 39 true 12 27 29 12 39 (.U 40 true 12 27 29 13 40 (.U 31 true 12 29 31 1 34 (.U 33 true 13 27 30 1 33 (.U 2 true 13 27 30 2 34 (.U 41 true 13 27 30 13 41 (.U 26 false 15 26 31 0 33 (.U 28 false 0 28 15 28 41 (.U 10 true 1 22 10 21 34 (.U 17 true 1 29 17 1 20 (.U 5 false 2 11 3 0 5 (.L 2 11 3 11 17 true)))))))))))))))))))))))))))) (.U 18 true 12 13 15 1 18 (.U 33 true 12 13 15 13 33 (.U 27 false 0 27 14 14 33 (.U 40 true 1 27 15 27 40 (.U 21 false 6 21 14 14 33 (.B 7 (.U 2 false 6 7 2 14 18 (.U 9 false 6 11 7 0 9 (.U 16 false 6 11 7 7 16 (.U 24 false 6 11 7 14 24 (.U 23 false 6 11 7 23 33 (.U 10 false 7 14 10 6 18 (.U 36 true 9 27 24 12 36 (.U 19 true 12 13 15 2 19 (.U 20 true 13 13 16 2 20 (.U 34 true 13 13 16 13 34 (.U 41 true 13 13 16 27 41 (.U 25 true 13 21 23 1 25 (.U 42 true 13 21 23 23 42 (.U 31 false 14 31 34 11 42 (.U 26 false 18 26 34 11 42 (.L 0 40 34 11 42 true)))))))))))))))) (.B 42 (.U 34 false 0 40 34 11 42 (.U 41 false 11 40 41 0 42 (.U 28 true 12 13 15 28 41 (.U 17 true 12 15 17 12 34 (.U 16 true 13 13 16 13 34 (.U 23 true 13 21 23 21 41 (.U 30 true 13 27 30 13 41 (.U 26 false 14 26 30 16 42 (.U 32 false 14 28 32 14 42 (.U 31 true 15 26 31 1 34 (.U 36 true 15 27 32 7 36 (.U 29 false 0 29 16 0 18 (.U 19 false 0 30 17 0 19 (.U 25 false 0 30 17 6 25 (.L 0 30 17 11 33 true))))))))))))))) (.U 31 true 1 27 15 31 42 (.U 30 false 11 30 31 0 33 (.U 16 true 13 13 16 30 42 (.U 23 true 13 21 23 23 42 (.U 41 true 13 27 30 13 41 (.U 29 false 0 29 16 0 18 (.U 17 true 1 29 17 29 42 (.U 19 false 6 23 17 0 19 (.U 25 false 6 23 17 6 25 (.L 6 23 17 11 33 true)))))))))))))))))) (.U 4 true 6 6 1 1 4 (.U 9 true 6 6 1 6 9 (.U 16 true 6 6 1 12 16 (.U 17 true 6 6 1 13 17 (.U 19 false 11 16 17 0 19 (.U 33 false 11 16 17 11 33 (.U 15 true 12 13 15 13 33 (.U 18 false 0 15 4 11 18 (.U 27 false 0 27 14 0 17 (.U 3 true 1 12 3 13 18 (.U 2 false 2 11 3 11 17 (.U 5 true 6 6 1 2 5 (.U 31 true 6 6 1 27 31 (.U 30 true 6 6 1 30 33 (.U 8 true 6 13 8 8 19 (.U 7 false 7 7 3 0 5 (.U 20 false 8 11 9 8 20 (.U 24 false 8 11 9 11 24 (.U 32 false 11 14 15 11 32 (.U 34 false 11 14 15 14 34 (.U 42 false 11 14 15 31 42 (.U 40 false 11 30 31 11 40 (.U 23 true 12 23 24 6 34 (.U 29 true 12 27 29 2 33 (.L 12 32 33 12 42 false))))))))))))))))))))))))))) (.U 32 true 12 12 14 12 32 (.U 33 true 12 12 14 14 33 (.B 26 (.U 13 false 0 26 13 13 32 (.B 34 (.U 31 false 11 31 32 0 34 (.U 42 false 11 33 34 11 42 (.U 15 true 12 13 15 31 42 (.U 27 false 15 27 32 0 34 (.U 16 false 16 26 32 0 34 (.U 22 false 22 22 32 0 34 (.U 40 true 27 31 40 1 42 (.U 4 false 0 15 4 26 33 (.U 28 false 0 28 15 11 32 (.U 19 true 1 14 4 12 19 (.U 20 true 1 14 4 13 20 (.U 36 true 1 28 16 22 36 (.U 41 true 1 28 16 27 41 (.U 30 true 1 28 16 30 42 (.U 18 true 1 31 18 27 42 (.U 2 false 2 26 15 2 19 (.U 6 true 6 6 1 1 4 (.U 7 false 6 11 7 6 15 (.U 10 false 6 15 10 6 18 (.U 21 false 6 26 21 6 30 (.U 25 true 7 14 10 12 25 (.U 23 true 7 28 23 23 42 (.U 24 true 12 12 14 7 24 (.U 39 true 12 12 14 27 39 (.U 38 false 26 30 38 0 41 (.U 44 false 26 32 40 39 44 (.U 3 true 28 28 38 3 42 (.U 43 true 28 28 38 31 43 (.U 29 false 29 29 40 29 43 (.U 37 true 31 31 42 37 44 (.U 17 false 0 30 17 0 19 (.U 8 false 0 37 30 8 36 (.L 0 37 30 11 39 true))))))))))))))))))))))))))))))))) (.U 15 true 12 12 14 15 34 (.U 16 true 12 14 16 13 34 (.U 17 true 13 14 17 12 34 (.U 31 false 15 26 31 0 33 (.U 41 false 16 26 32 11 41 (.U 4 false 0 15 4 26 33 (.U 28 false 0 28 15 11 32 (.U 30 false 0 30 17 11 33 (.U 19 true 1 14 4 12 19 (.U 20 true 1 14 4 13 20 (.U 27 true 1 14 4 27 34 (.U 37 true 1 37 31 1 34 (.U 2 false 2 26 15 2 19 (.U 3 false 3 27 17 0 19 (.U 6 true 6 6 1 1 4 (.U 7 false 6 11 7 6 15 (.U 22 false 6 22 15 11 32 (.U 23 false 6 23 17 0 19 (.U 18 true 7 7 3 13 18 (.U 25 true 7 7 3 22 25 (.U 29 true 7 7 3 29 34 (.U 9 true 7 13 9 22 34 (.U 36 true 7 28 23 14 36 (.U 21 true 7 28 23 21 41 (.U 42 true 7 28 23 23 42 (.U 8 false 8 11 9 8 20 (.U 35 true 8 35 31 1 34 (.U 10 false 9 11 10 6 18 (.L 11 15 16 0 18 true))))))))))))))))))))))))))))))) (.U 38 true 1 26 14 26 38 (.B 28 (.U 15 false 0 28 15 11 32 (.U 34 true 1 26 14 15 34 (.U 29 false 11 28 29 0 32 (.U 31 false 11 31 32 0 34 (.U 42 false 11 33 34 11 42 (.U 41 true 12 12 14 29 41 (.U 13 true 12 13 15 31 42 (.U 17 true 12 15 17 29 42 (.L 12 29 31 15 42 false))))))))) (.U 40 true 1 26 14 28 40 (.B 41 (.U 31 false 11 31 32 11 41 (.U 42 false 11 40 41 0 42 (.U 44 false 11 40 41 38 44 (.U 15 true 15 26 31 15 42 (.U 27 false 15 27 32 11 41 (.U 22 false 22 22 32 11 41 (.U 37 true 26 27 37 42 44 (.U 39 true 1 26 14 27 39 (.U 18 true 1 31 18 27 42 (.U 2 false 2 37 32 11 41 (.U 6 true 6 6 1 27 31 (.U 7 false 6 11 7 6 15 (.U 10 false 6 15 10 6 18 (.U 19 true 7 14 10 7 19 (.U 25 true 7 14 10 12 25 (.U 36 true 7 14 10 28 36 (.U 24 true 7 26 22 1 24 (.U 23 true 7 28 23 23 42 (.U 16 false 11 15 16 0 18 (.U 20 true 12 14 16 2 20 (.U 30 true 12 14 16 30 42 (.U 13 false 13 37 38 0 41 (.U 34 true 14 27 31 1 34 (.U 21 false 15 21 24 6 34 (.U 4 false 0 15 4 11 18 (.U 17 false 0 30 17 0 19 (.U 8 false 0 37 30 8 36 (.L 0 37 30 11 39 true)))))))))))))))))))))))))))) (.U 29 true 1 26 14 29 41 (.U 15 true 12 26 28 15 41 (.U 43 true 12 26 28 41 43 (.U 37 false 15 29 33 37 43 (.L 29 29 40 29 43 true)))))))))))))) (.U 29 true 11 11 12 11 29 (.U 30 true 11 11 12 12 30 (.B 13 (.B 16 (.U 26 false 0 26 13 0 16 (.U 18 false 0 29 16 0 18 (.U 34 false 0 29 16 13 34 (.U 42 false 0 29 16 30 42 (.U 17 true 11 11 12 17 34 (.U 33 true 11 11 12 33 42 (.U 19 true 11 18 19 26 42 (.U 27 true 11 26 27 18 42 (.U 1 false 13 13 16 1 19 (.U 41 false 13 13 16 27 41 (.U 14 false 13 14 17 0 19 (.U 31 true 14 31 34 11 42 (.L 18 26 34 11 42 false))))))))))))) (.U 1 true 11 11 12 1 16 (.U 33 true 11 11 12 16 33 (.U 27 false 13 27 30 1 33 (.U 21 false 21 21 30 1 33 (.U 37 false 0 37 30 1 33 (.U 6 false 6 6 1 30 33 (.U 7 true 6 11 7 7 16 (.B 26 (.U 17 false 0 26 13 1 17 (.U 32 false 0 26 13 13 32 (.U 15 false 0 26 13 15 33 (.U 40 false 0 26 13 29 40 (.U 41 false 0 26 13 30 41 (.U 14 false 1 26 14 14 33 (.U 2 true 2 27 16 27 41 (.U 31 true 6 21 14 11 31 (.L 6 21 14 12 32 false))))))))) (.U 38 true 6 26 21 21 38 (.U 41 true 11 26 27 16 41 (.U 42 false 13 38 41 0 42 (.U 44 false 13 38 41 38 44 (.U 18 true 18 37 42 37 44 (.U 5 true 26 27 37 5 42 (.L 26 27 37 42 44 false)))))))))))))))) (.U 31 true 11 11 12 13 31 (.U 32 true 11 12 13 13 32 (.B 16 (.U 18 false 0 29 16 0 18 (.U 42 false 0 29 16 30 42 (.U 33 true 11 11 12 33 42 (.U 3 true 11 12 13 3 18 (.B 26 (.U 40 false 0 29 16 26 40 (.U 7 false 7 7 3 26 32 (.U 9 true 7 13 9 7 18 (.U 23 true 11 11 12 7 23 (.U 15 false 15 26 31 0 33 (.U 34 false 16 26 32 0 34 (.U 6 true 6 11 7 6 15 (.U 21 false 6 26 21 0 23 (.U 1 true 7 21 15 1 18 (.U 14 true 7 21 15 14 34 (.U 27 true 7 21 15 27 40 (.U 17 true 11 11 12 17 34 (.U 22 true 11 21 22 22 40 (.L 14 26 30 1 33 true)))))))))))))) (.U 19 true 11 18 19 26 42 (.U 27 true 11 26 27 18 42 (.U 14 false 14 27 31 0 33 (.U 34 true 18 26 34 11 42 (.U 22 false 22 22 32 0 34 (.U 1 false 0 29 16 1 19 (.U 41 false 0 29 16 27 41 (.U 17 false 0 30 17 0 19 (.U 2 true 1 11 2 12 17 (.U 4 true 1 14 4 11 18 (.U 38 true 1 26 14 26 38 (.U 20 false 2 27 16 2 20 (.U 37 false 2 37 32 0 34 (.U 6 true 6 6 1 13 17 (.U 7 false 6 7 2 0 4 (.U 9 false 6 9 4 27 34 (.U 24 false 6 31 24 6 34 (.U 5 true 7 9 5 12 20 (.U 8 true 7 12 8 9 20 (.L 7 13 9 7 18 false))))))))))))))))))))))))) (.U 1 true 11 11 12 1 16 (.U 33 true 11 11 12 16 33 (.U 34 true 11 12 13 16 34 (.U 21 false 21 21 30 1 33 (.U 22 false 22 22 32 0 34 (.U 37 false 0 37 30 1 33 (.U 6 false 6 6 1 30 33 (.U 7 true 6 11 7 7 16 (.U 3 false 7 7 3 29 34 (.U 35 false 7 35 29 0 32 (.U 18 true 11 12 13 3 18 (.U 23 true 11 12 13 6 23 (.U 25 true 11 21 22 3 25 (.U 36 true 11 21 22 16 36 (.U 39 true 11 21 22 21 39 (.U 40 true 11 21 22 22 40 (.U 42 false 29 29 40 1 42 (.U 43 false 29 29 40 29 43 (.U 44 false 29 29 40 39 44 (.U 5 true 3 13 5 37 42 (.U 28 false 7 28 23 1 25 (.U 38 true 11 11 12 28 38 (.L 11 11 12 43 44 false)))))))))))))))))))))))))))))))

def b1Pt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (2, 1)
  | 1 => (2, 2)
  | 2 => (2, 3)
  | 3 => (2, 4)
  | 4 => (2, 5)
  | 5 => (2, 6)
  | 6 => (2, 7)
  | 7 => (3, 0)
  | 8 => (3, 1)
  | 9 => (3, 2)
  | 10 => (3, 3)
  | 11 => (3, 4)
  | 12 => (4, 0)
  | 13 => (4, 1)
  | 14 => (4, 2)
  | 15 => (4, 3)
  | 16 => (4, 4)
  | 17 => (4, 5)
  | 18 => (4, 6)
  | 19 => (4, 8)
  | 20 => (4, 12)
  | 21 => (5, 1)
  | 22 => (5, 4)
  | 23 => (5, 7)
  | 24 => (5, 10)
  | 25 => (6, 0)
  | 26 => (6, 1)
  | 27 => (6, 2)
  | 28 => (6, 4)
  | 29 => (6, 7)
  | 30 => (6, 8)
  | 31 => (6, 9)
  | 32 => (6, 10)
  | 33 => (6, 11)
  | 34 => (7, 0)
  | 35 => (8, 2)
  | 36 => (8, 4)
  | 37 => (8, 6)
  | 38 => (8, 9)
  | 39 => (8, 10)
  | 40 => (8, 11)
  | 41 => (9, 7)
  | 42 => (9, 12)
  | 43 => (10, 5)
  | 44 => (10, 8)
  | 45 => (10, 10)
  | 46 => (10, 12)
  | 47 => (11, 7)
  | 48 => (12, 11)
  | 49 => (12, 12)
  | _ => (0, 0)
def b1Tree : ProofTree :=
  (.B 14 (.U 15 false 0 0 14 0 15 (.U 28 false 0 0 14 14 28 (.B 30 (.U 18 false 0 0 14 18 30 (.U 39 false 0 0 14 30 39 (.U 2 true 2 2 18 28 39 (.U 9 true 9 9 28 18 39 (.U 17 false 0 0 14 2 17 (.U 22 false 0 0 14 9 22 (.U 16 false 0 2 16 16 30 (.U 1 true 1 1 16 1 18 (.B 45 (.U 49 false 0 0 14 45 49 (.U 46 false 14 30 45 1 46 (.U 37 true 15 15 37 18 46 (.U 38 true 15 18 38 15 46 (.U 27 true 16 18 39 27 49 (.U 44 true 16 28 44 16 49 (.U 12 false 0 0 14 12 27 (.U 36 false 0 0 14 27 36 (.U 29 false 0 0 14 29 38 (.L 0 0 14 37 44 true)))))))))) (.U 37 true 15 15 37 16 45 (.U 12 true 16 18 39 12 45 (.U 27 false 0 0 14 12 27 (.U 44 false 0 0 14 37 44 (.U 36 false 14 14 36 1 37 (.U 49 true 16 18 39 27 49 (.U 48 true 16 28 44 15 48 (.U 7 true 7 22 36 16 44 (.U 40 false 12 40 48 0 49 (.U 13 true 13 15 36 16 44 (.U 38 false 14 38 48 0 49 (.U 46 true 15 18 38 15 46 (.U 5 false 5 37 46 12 49 (.U 33 false 13 33 46 12 49 (.U 32 false 14 32 46 12 49 (.U 25 true 5 16 32 25 45 (.U 26 false 7 7 25 0 26 (.U 34 false 7 7 25 7 34 (.U 35 false 7 7 25 14 35 (.U 20 false 20 25 46 12 49 (.U 42 true 5 5 20 34 42 (.U 31 true 5 15 31 26 45 (.U 6 false 6 13 30 0 31 (.U 10 false 10 31 42 7 46 (.U 11 false 11 11 30 0 31 (.U 24 false 14 24 42 7 46 (.U 41 true 15 22 41 10 45 (.U 8 true 5 11 24 8 33 (.U 21 true 5 11 24 21 40 (.L 5 11 24 34 45 false))))))))))))))))))))))))))))))))))))))) (.B 3 (.U 18 false 0 0 14 3 18 (.B 1 (.U 16 false 0 0 14 1 16 (.B 46 (.U 39 false 0 0 14 39 46 (.U 2 true 2 2 18 28 39 (.U 9 true 9 9 28 18 39 (.U 17 false 0 0 14 2 17 (.U 22 false 0 0 14 9 22 (.B 19 (.U 5 false 0 0 14 5 19 (.U 32 false 0 0 14 19 32 (.U 20 false 3 3 19 3 20 (.U 24 false 3 3 19 9 24 (.U 36 false 3 3 19 36 46 (.U 12 true 5 16 32 12 39 (.U 7 true 7 22 36 5 39 (.U 13 true 13 15 36 5 39 (.U 27 false 0 0 14 12 27 (.U 31 false 3 3 19 13 31 (.U 49 true 5 28 39 27 49 (.U 8 true 8 8 27 5 30 (.U 33 false 13 33 46 12 49 (.U 45 false 0 0 14 45 49 (.U 40 false 0 40 46 12 49 (.U 38 false 2 38 46 12 49 (.U 4 true 4 15 30 15 40 (.U 26 true 5 15 31 26 45 (.U 25 true 5 16 32 25 45 (.L 7 7 25 0 26 true)))))))))))))))))))) (.B 44 (.U 37 false 0 0 14 37 44 (.U 36 false 3 36 44 3 46 (.U 45 true 15 15 37 16 45 (.U 49 false 0 0 14 45 49 (.U 38 false 0 38 45 1 46 (.U 4 true 4 15 30 36 49 (.U 7 true 7 22 36 30 49 (.U 11 true 11 11 30 36 49 (.U 12 true 12 16 36 30 49 (.U 32 false 12 32 45 1 46 (.U 13 true 13 15 36 30 49 (.U 29 false 13 29 44 1 45 (.U 31 false 13 31 45 1 46 (.U 27 true 16 18 39 27 49 (.L 0 0 14 12 27 true))))))))))))))) (.U 48 true 16 28 44 15 48 (.U 49 true 16 28 44 16 49 (.U 45 false 0 0 14 45 49 (.U 38 false 14 38 48 0 49 (.U 37 true 15 15 37 16 45 (.U 13 true 15 18 38 13 45 (.U 12 true 16 18 39 12 45 (.U 27 false 0 0 14 12 27 (.U 40 false 0 40 46 12 49 (.U 4 true 4 15 30 15 40 (.U 5 false 5 37 46 12 49 (.U 8 true 8 8 27 5 30 (.U 11 true 11 11 30 15 40 (.U 41 false 11 41 48 0 49 (.U 35 false 12 14 35 3 37 (.U 33 false 13 33 46 12 49 (.U 36 false 14 14 36 1 37 (.U 32 false 14 32 46 12 49 (.U 10 true 15 22 41 10 45 (.U 25 true 5 16 32 25 45 (.U 7 true 7 22 36 5 39 (.U 47 false 8 37 47 11 48 (.U 20 false 20 25 46 12 49 (.U 26 false 7 7 25 0 26 (.U 34 false 7 7 25 7 34 (.U 42 true 5 5 20 34 42 (.U 31 true 5 15 31 26 45 (.U 29 false 10 11 29 1 31 (.L 10 31 42 7 46 true)))))))))))))))))))))))))))))))))))) (.U 4 true 4 15 30 28 46 (.U 9 true 9 9 28 30 46 (.U 11 true 11 11 30 28 46 (.U 37 true 15 15 37 18 46 (.U 38 true 15 18 38 15 46 (.U 22 false 0 0 14 9 22 (.U 29 false 0 0 14 29 38 (.U 44 false 0 0 14 37 44 (.U 36 false 14 14 36 1 37 (.U 48 true 16 28 44 15 48 (.U 49 true 16 28 44 16 49 (.U 17 false 17 37 48 0 49 (.U 45 false 0 0 14 45 49 (.U 2 true 2 2 18 36 45 (.U 27 false 3 27 37 2 38 (.U 26 false 4 26 37 2 38 (.U 7 true 7 22 36 16 44 (.U 8 true 8 8 27 30 45 (.U 47 false 8 37 47 11 48 (.U 41 false 11 41 48 0 49 (.U 12 true 12 16 36 16 44 (.U 40 false 12 40 48 0 49 (.U 13 true 13 15 36 16 44 (.U 39 false 13 39 48 0 49 (.L 14 38 48 0 49 true))))))))))))))))))))))))))) (.U 16 true 1 1 16 1 18 (.U 32 true 1 18 30 1 32 (.U 40 true 1 18 30 15 40 (.U 46 true 1 18 30 28 46 (.U 19 false 3 3 19 14 32 (.U 31 false 0 0 14 31 40 (.U 39 false 0 0 14 39 46 (.U 17 false 0 3 17 17 32 (.U 13 false 0 32 40 13 46 (.U 2 true 1 2 17 2 19 (.U 5 true 1 5 19 13 31 (.U 29 true 1 17 29 1 31 (.U 38 true 1 18 30 13 38 (.L 2 16 29 2 32 true)))))))))))))))) (.U 12 true 3 12 28 3 30 (.U 9 true 9 9 28 3 30 (.U 22 false 0 0 14 9 22 (.U 27 false 0 0 14 12 27 (.U 7 true 3 7 22 7 28 (.B 16 (.U 1 false 0 0 14 1 16 (.U 8 true 8 8 27 1 28 (.B 18 (.B 37 (.U 44 false 0 0 14 37 44 (.U 25 false 7 7 25 18 37 (.U 11 true 11 11 30 25 44 (.U 41 false 12 18 37 8 41 (.U 45 false 12 18 37 16 45 (.U 46 false 12 18 37 18 46 (.U 10 true 15 22 41 10 45 (.U 48 true 15 22 41 22 48 (.U 29 true 15 29 45 1 46 (.U 19 true 19 25 44 1 45 (.L 22 22 44 1 45 false))))))))))) (.U 36 true 1 27 36 1 37 (.U 39 true 1 28 37 3 39 (.U 25 false 7 7 25 16 36 (.U 5 false 12 16 36 5 39 (.U 44 false 12 16 36 16 44 (.U 45 false 12 16 36 18 45 (.U 40 false 16 18 39 0 40 (.U 42 false 16 18 39 9 42 (.U 46 false 16 18 39 14 46 (.U 19 true 19 25 44 1 45 (.L 22 22 44 1 45 false)))))))))))) (.U 19 true 1 3 18 1 19 (.U 31 true 1 3 18 15 31 (.U 39 true 1 3 18 28 39 (.U 32 true 1 18 30 1 32 (.U 40 true 1 18 30 15 40 (.U 42 true 1 18 30 22 42 (.U 45 true 1 18 30 27 45 (.U 46 true 1 18 30 28 46 (.U 4 false 4 16 31 0 32 (.U 5 false 5 16 32 12 39 (.U 6 false 6 14 31 0 32 (.U 25 false 7 7 25 32 45 (.U 26 false 7 8 26 31 45 (.U 24 false 7 24 39 0 40 (.U 33 false 8 33 42 7 46 (.L 9 32 42 7 46 true))))))))))))))))))) (.U 1 true 1 1 16 16 30 (.U 40 true 3 16 30 15 40 (.U 42 true 3 16 30 22 42 (.U 45 true 3 16 30 27 45 (.U 46 true 3 16 30 28 46 (.U 32 false 9 32 42 7 46 (.U 24 false 14 24 42 7 46 (.U 31 false 0 0 14 31 40 (.U 39 false 0 0 14 39 46 (.U 49 false 0 0 14 45 49 (.U 38 false 0 38 45 1 46 (.U 19 true 3 3 19 27 39 (.U 29 true 3 15 29 15 39 (.U 13 true 3 16 30 13 38 (.U 36 true 3 16 30 36 49 (.U 37 true 3 27 37 3 39 (.U 5 true 5 28 39 27 49 (.L 5 36 45 1 46 true)))))))))))))))))))))))))))) (.B 1 (.B 16 (.U 15 false 0 1 15 0 16 (.U 17 false 1 1 16 0 17 (.U 18 false 1 1 16 1 18 (.U 30 false 1 1 16 16 30 (.U 2 true 2 2 18 14 30 (.B 36 (.U 25 false 0 2 16 25 36 (.U 44 false 0 2 16 36 44 (.U 4 true 4 15 30 25 44 (.U 5 true 5 14 30 25 44 (.U 7 true 7 7 25 30 44 (.U 11 true 11 11 30 25 44 (.U 37 true 15 15 37 14 44 (.U 22 false 0 2 16 7 22 (.U 27 false 0 2 16 27 37 (.U 45 false 0 2 16 37 45 (.U 26 false 2 26 36 1 37 (.U 8 true 8 8 27 30 45 (.U 12 false 12 16 36 1 37 (.U 48 true 12 30 44 15 48 (.U 49 true 14 30 45 14 49 (.U 39 true 17 17 39 12 45 (.U 29 false 2 16 29 36 48 (.U 3 true 3 15 29 26 44 (.U 43 false 5 43 48 0 49 (.U 6 true 6 12 29 26 44 (.U 47 false 8 37 47 11 48 (.U 41 false 11 41 48 0 49 (.U 35 true 12 14 35 15 43 (.U 23 true 12 23 41 12 47 (.U 13 false 13 13 35 1 36 (.U 38 true 15 18 38 13 45 (.U 10 true 15 22 41 10 45 (.L 15 22 41 12 47 false)))))))))))))))))))))))))))) (.U 45 true 14 14 36 18 45 (.U 49 true 14 14 36 30 49 (.U 37 false 0 2 16 37 45 (.U 44 false 0 2 16 44 49 (.U 48 false 0 45 48 0 49 (.U 3 true 3 36 44 15 48 (.U 12 true 12 18 37 14 44 (.U 13 true 13 17 37 14 44 (.U 29 true 14 14 36 29 48 (.L 15 15 37 14 44 false)))))))))))))))) (.B 37 (.B 36 (.U 27 false 1 27 36 1 37 (.B 15 (.U 17 false 0 1 15 1 17 (.U 26 false 0 1 15 26 36 (.U 13 false 13 15 36 1 37 (.B 39 (.U 29 false 0 1 15 29 39 (.U 3 false 15 15 37 3 39 (.B 38 (.U 46 false 0 1 15 38 46 (.U 30 false 0 30 38 0 39 (.U 45 true 3 16 30 27 45 (.U 28 true 3 16 30 28 46 (.U 40 true 3 29 40 13 46 (.U 4 false 4 28 38 0 39 (.U 5 false 5 28 39 0 40 (.U 8 true 8 8 27 4 29 (.U 44 true 13 29 44 3 46 (.U 2 false 15 15 37 2 38 (.U 41 false 15 15 37 8 41 (.U 18 false 15 18 38 0 39 (.U 22 false 22 22 44 1 45 (.U 48 false 0 1 15 44 48 (.U 12 false 0 15 28 12 36 (.L 0 15 28 28 44 true)))))))))))))))) (.U 2 true 2 16 29 14 38 (.U 19 true 3 3 19 26 38 (.U 30 true 3 16 30 13 38 (.U 4 true 4 14 29 14 38 (.U 31 false 4 15 30 0 31 (.U 32 false 4 15 30 1 32 (.U 33 false 4 15 30 2 33 (.U 40 false 4 15 30 15 40 (.U 49 false 4 15 30 36 49 (.U 5 true 5 13 29 3 33 (.U 6 true 6 14 31 14 40 (.U 35 true 13 13 35 32 49 (.U 44 true 13 29 44 16 49 (.U 45 true 13 31 45 14 49 (.U 48 true 16 17 38 27 48 (.U 18 true 17 18 40 26 49 (.U 25 false 19 25 44 1 45 (.U 22 false 22 22 44 1 45 (.L 0 1 15 2 18 true)))))))))))))))))))))) (.U 46 true 17 17 39 14 46 (.U 48 true 17 17 39 26 48 (.U 49 true 17 17 39 27 49 (.U 38 false 0 1 15 38 46 (.U 44 false 0 1 15 44 48 (.U 45 false 0 45 48 0 49 (.U 6 true 6 27 38 13 45 (.U 19 true 13 19 38 13 45 (.U 18 false 15 15 37 18 46 (.L 16 17 38 13 45 false)))))))))))))) (.B 3 (.U 25 false 3 25 36 1 37 (.B 18 (.U 17 false 0 3 17 0 18 (.U 19 false 1 3 18 1 19 (.U 45 false 1 3 18 36 45 (.U 46 false 1 3 18 37 46 (.U 39 true 14 19 39 14 46 (.U 38 true 16 17 38 15 46 (.U 49 true 19 27 45 14 49 (.U 30 false 0 30 38 0 39 (.U 28 false 1 3 18 28 39 (.U 29 false 1 29 38 0 39 (.U 2 true 2 17 30 27 45 (.U 26 false 2 26 36 1 37 (.U 4 true 4 15 30 27 45 (.U 5 true 5 14 30 27 45 (.U 8 true 8 8 27 30 45 (.U 9 true 9 9 28 30 46 (.U 22 false 9 22 37 2 38 (.U 23 false 9 23 38 0 39 (.U 11 true 11 11 30 27 45 (.U 12 false 12 18 37 2 38 (.U 20 false 0 4 18 5 20 (.U 24 false 0 4 18 11 24 (.U 35 true 12 14 35 19 45 (.U 13 false 13 13 35 1 36 (.U 48 true 14 30 45 13 48 (.U 40 true 15 19 40 13 46 (.U 44 false 0 4 18 35 44 (.U 43 false 0 4 18 43 48 (.U 31 false 0 31 39 0 40 (.U 32 false 3 18 32 35 49 (.U 6 true 6 12 29 26 44 (.U 7 true 7 7 25 30 44 (.U 21 false 8 21 35 1 36 (.U 47 false 8 37 47 11 48 (.U 41 false 11 41 48 0 49 (.U 10 true 12 23 41 10 45 (.L 12 23 41 12 47 false))))))))))))))))))))))))))))))))))))) (.B 44 (.U 45 false 1 37 44 1 45 (.U 46 false 1 37 44 3 46 (.U 38 true 15 18 38 15 46 (.U 39 true 16 18 39 14 46 (.U 30 false 0 30 38 0 39 (.U 28 false 1 28 37 3 39 (.U 29 false 1 29 38 0 39 (.U 2 true 2 2 18 14 30 (.U 26 false 2 26 36 1 37 (.U 4 true 4 15 30 27 45 (.U 5 true 5 14 30 27 45 (.U 8 true 8 8 27 30 45 (.U 9 true 9 9 28 30 46 (.U 22 false 9 22 37 2 38 (.U 23 false 9 23 38 0 39 (.U 11 true 11 11 30 27 45 (.U 49 true 14 30 45 14 49 (.U 43 false 0 36 43 2 44 (.U 48 false 2 44 48 0 49 (.U 13 true 13 28 43 18 48 (.U 41 true 15 22 41 22 48 (.U 6 true 15 27 43 6 46 (.L 15 27 43 18 48 false))))))))))))))))))))))) (.U 48 true 18 27 44 15 48 (.U 49 true 18 27 44 16 49 (.U 45 false 0 45 48 0 49 (.U 17 false 17 37 48 0 49 (.B 30 (.U 11 false 11 11 30 36 49 (.B 2 (.U 26 false 2 26 36 1 37 (.B 28 (.U 38 false 1 28 37 2 38 (.U 39 false 1 28 37 3 39 (.U 13 false 2 13 28 3 30 (.U 12 false 3 12 28 3 30 (.U 6 true 6 27 38 13 45 (.U 9 false 9 9 28 3 30 (.U 23 true 9 23 38 13 45 (.U 35 true 12 14 35 18 44 (.U 19 true 13 19 38 13 45 (.L 15 18 38 13 45 false)))))))))) (.U 7 true 7 11 28 28 44 (.U 22 false 7 22 36 1 37 (.U 9 true 9 9 28 28 44 (.B 39 (.U 38 false 0 30 38 0 39 (.U 40 false 1 30 39 0 40 (.U 42 false 1 30 39 9 42 (.U 13 false 13 39 48 0 49 (.U 10 true 15 18 38 10 42 (.L 15 18 38 13 45 false)))))) (.U 12 true 16 18 39 12 45 (.U 46 true 16 18 39 14 46 (.U 40 false 0 40 46 12 49 (.U 38 false 2 38 46 12 49 (.U 19 false 3 3 19 12 30 (.U 5 false 5 37 46 12 49 (.U 8 true 8 8 27 19 39 (.U 13 true 13 19 38 13 45 (.U 33 false 13 33 46 12 49 (.U 31 true 5 15 31 14 40 (.U 32 true 5 16 32 25 45 (.U 6 false 6 13 30 0 31 (.U 42 false 9 32 42 7 46 (.U 35 false 13 13 35 1 36 (.U 10 true 15 18 38 10 42 (.U 23 false 3 10 23 8 30 (.U 24 true 5 11 24 27 42 (.U 21 true 5 17 33 21 42 (.L 10 21 36 1 37 true))))))))))))))))))))))))) (.U 24 true 2 2 18 11 24 (.U 31 true 2 2 18 15 31 (.U 32 true 2 2 18 16 32 (.U 33 true 2 2 18 17 33 (.U 35 true 2 2 18 35 44 (.U 13 false 13 13 35 1 36 (.U 38 true 15 18 38 13 45 (.U 43 true 15 27 43 2 44 (.U 26 false 26 32 48 0 49 (.U 19 false 0 19 31 0 32 (.U 39 false 0 30 38 0 39 (.U 40 false 0 30 38 1 40 (.U 29 true 2 2 18 13 29 (.U 28 true 2 2 18 28 39 (.U 4 true 2 4 19 27 39 (.U 12 false 3 12 28 3 30 (.U 5 false 5 43 48 0 49 (.U 8 true 8 8 27 19 39 (.U 10 false 8 10 28 3 30 (.U 21 false 8 21 35 1 36 (.U 9 false 9 9 28 3 30 (.U 23 true 10 23 39 12 45 (.U 42 true 14 19 39 9 42 (.L 14 19 39 12 45 false)))))))))))))))))))))))))) (.U 2 true 2 2 18 14 30 (.U 26 false 2 26 36 1 37 (.U 4 true 4 15 30 25 44 (.U 5 true 5 14 30 25 44 (.U 43 false 5 43 48 0 49 (.U 7 true 7 7 25 30 44 (.U 22 false 7 22 36 1 37 (.U 8 true 8 8 27 30 45 (.U 11 true 11 11 30 25 44 (.U 41 false 11 41 48 0 49 (.U 10 true 15 22 41 10 45 (.U 47 false 8 37 47 11 48 (.U 29 false 10 11 29 36 48 (.U 21 false 10 21 36 1 37 (.U 12 true 15 22 41 12 47 (.U 9 true 15 27 43 9 47 (.U 28 false 3 12 28 12 36 (.U 46 false 5 37 46 12 49 (.U 34 false 7 12 34 11 36 (.U 40 false 12 40 48 0 49 (.U 38 true 15 18 38 15 46 (.U 6 true 15 27 43 6 46 (.U 39 true 16 18 39 14 46 (.U 13 true 17 18 40 13 46 (.U 23 false 9 23 38 0 39 (.U 35 false 13 13 35 1 36 (.U 19 false 13 19 38 0 39 (.L 13 39 48 0 49 true)))))))))))))))))))))))))))))))))))) (.B 30 (.B 29 (.U 18 false 0 18 29 0 30 (.U 17 false 1 17 29 0 30 (.B 39 (.U 38 false 0 30 38 0 39 (.U 40 false 1 30 39 0 40 (.U 31 true 3 17 31 14 40 (.U 11 false 11 11 30 0 31 (.U 46 true 15 18 38 15 46 (.U 48 true 15 18 38 27 48 (.U 26 false 0 31 39 26 48 (.U 19 true 3 3 19 26 38 (.U 49 true 17 18 40 26 49 (.U 28 false 28 29 48 0 49 (.U 6 false 0 6 19 36 46 (.U 32 false 0 19 31 0 32 (.U 33 false 0 19 31 1 33 (.U 13 false 0 19 31 13 39 (.U 35 false 0 19 31 35 48 (.U 45 false 0 45 48 0 49 (.U 5 false 1 5 19 36 46 (.U 12 false 1 39 46 12 49 (.U 2 true 2 2 18 16 32 (.U 4 false 2 4 19 36 46 (.U 44 false 2 44 48 0 49 (.L 3 12 28 5 32 false)))))))))))))))))))))) (.U 19 true 3 3 19 27 39 (.U 46 true 16 18 39 14 46 (.U 49 true 16 18 39 27 49 (.U 6 false 0 6 19 36 46 (.U 5 false 1 5 19 36 46 (.U 11 false 11 11 30 36 49 (.B 2 (.U 4 false 2 4 19 36 46 (.U 26 false 2 26 36 1 37 (.U 48 true 16 18 39 26 48 (.U 28 false 28 29 48 0 49 (.U 45 false 0 45 48 0 49 (.U 44 false 2 44 48 0 49 (.U 12 true 3 12 28 18 39 (.U 31 true 3 17 31 26 45 (.U 7 true 7 11 28 18 39 (.U 22 false 7 22 36 1 37 (.U 9 true 9 9 28 18 39 (.U 40 false 12 40 48 0 49 (.U 43 true 15 27 43 4 45 (.U 32 false 0 19 31 0 32 (.U 33 false 0 19 31 1 33 (.U 38 false 0 19 31 12 38 (.U 35 false 0 19 31 35 48 (.U 47 false 0 36 43 9 47 (.U 13 true 3 18 32 13 40 (.U 25 true 3 18 32 25 45 (.U 34 false 7 7 25 7 34 (.U 20 false 20 25 46 12 49 (.U 42 true 4 6 20 34 42 (.U 24 true 5 11 24 34 45 (.U 10 false 10 31 42 7 46 (.U 41 true 15 22 41 10 45 (.U 23 true 3 10 23 10 32 (.L 7 7 25 23 41 true)))))))))))))))))))))))))))) (.U 20 true 2 2 18 5 20 (.U 24 true 2 2 18 11 24 (.U 31 true 2 2 18 15 31 (.U 32 true 2 2 18 16 32 (.U 33 true 2 2 18 17 33 (.U 28 true 2 2 18 28 39 (.U 9 false 9 9 28 30 46 (.U 42 true 16 18 39 9 42 (.U 12 false 19 28 46 12 49 (.U 48 false 28 29 48 0 49 (.L 0 19 31 0 32 true))))))))))))))))))))) (.U 33 true 3 15 29 3 33 (.U 38 true 3 15 29 14 38 (.U 39 true 3 15 29 15 39 (.U 40 true 3 15 29 16 40 (.U 17 false 17 17 39 0 40 (.L 0 30 38 0 39 true))))))) (.U 39 true 3 16 30 14 39 (.U 40 true 3 16 30 15 40 (.U 45 true 3 16 30 27 45 (.U 17 false 17 17 39 0 40 (.U 31 false 0 31 39 0 40 (.U 44 false 1 37 44 1 45 (.U 25 true 3 16 30 25 44 (.U 35 false 1 25 35 1 36 (.U 48 true 3 17 31 35 48 (.U 7 false 7 7 25 40 48 (.U 32 false 0 32 40 25 48 (.U 49 false 0 45 48 0 49 (.U 19 true 3 3 19 14 32 (.U 18 true 3 18 32 35 49 (.U 4 true 4 17 32 35 49 (.U 26 false 4 26 37 4 40 (.U 5 true 5 16 32 35 49 (.L 5 25 37 4 40 true)))))))))))))))))))))) (.U 44 true 14 14 36 16 44 (.U 45 false 1 37 44 1 45 (.U 18 true 14 14 36 18 45 (.B 15 (.U 17 false 0 1 15 1 17 (.U 2 false 0 1 15 2 18 (.U 31 false 0 1 15 18 31 (.U 48 false 0 1 15 44 48 (.U 28 false 0 15 28 28 44 (.U 29 true 2 16 29 36 48 (.U 13 true 13 31 45 13 48 (.U 46 false 15 15 37 18 46 (.U 39 true 17 17 39 14 46 (.L 0 1 15 29 39 true)))))))))) (.B 3 (.U 17 false 0 3 17 0 18 (.U 19 false 1 3 18 1 19 (.U 25 false 1 3 18 25 37 (.U 35 false 1 3 18 35 44 (.U 46 false 1 3 18 37 46 (.U 7 true 7 7 25 14 35 (.U 12 true 12 14 35 19 45 (.U 39 false 12 18 37 3 39 (.U 13 true 13 13 35 19 45 (.U 5 true 14 14 36 5 39 (.L 14 14 36 19 46 false))))))))))) (.B 30 (.U 29 false 0 18 29 0 30 (.U 31 false 1 18 30 0 31 (.U 32 false 1 18 30 1 32 (.U 25 false 1 18 30 25 44 (.U 2 true 2 16 29 2 32 (.U 19 true 3 3 19 14 32 (.U 33 true 3 15 29 3 33 (.U 38 true 3 15 29 14 38 (.U 39 true 3 15 29 15 39 (.U 40 true 3 15 29 16 40 (.U 48 true 3 15 29 36 48 (.U 5 true 5 16 32 25 45 (.U 28 false 5 28 39 0 40 (.U 6 true 6 15 32 25 45 (.U 27 false 6 27 38 0 39 (.U 7 true 7 7 25 3 28 (.U 24 false 7 24 39 0 40 (.U 8 true 8 8 27 14 36 (.U 11 false 11 11 30 2 33 (.U 12 false 12 18 37 2 38 (.U 49 true 12 32 45 14 49 (.U 13 false 13 19 38 0 39 (.U 43 true 14 14 36 13 43 (.U 17 false 17 17 39 0 40 (.U 4 false 0 4 18 1 19 (.U 26 false 0 6 19 26 38 (.L 0 30 38 0 39 true))))))))))))))))))))))))))) (.U 39 true 3 16 30 14 39 (.U 40 true 3 16 30 15 40 (.U 27 true 3 16 30 27 45 (.U 49 true 3 16 30 36 49 (.U 8 false 8 8 27 39 49 (.U 17 false 17 17 39 0 40 (.U 13 false 0 13 27 39 49 (.U 31 false 0 31 39 0 40 (.U 12 false 1 12 27 39 49 (.U 19 true 3 3 19 12 30 (.U 28 true 3 12 28 3 30 (.U 38 true 3 16 30 13 38 (.U 26 true 3 17 31 26 45 (.U 4 false 4 26 37 4 40 (.U 5 false 5 28 39 0 40 (.U 48 true 5 36 45 13 48 (.U 6 false 6 27 38 0 39 (.U 9 false 9 9 28 18 39 (.U 43 true 12 16 36 13 43 (.U 32 false 26 32 48 0 49 (.U 29 false 28 29 48 0 49 (.U 35 false 0 26 35 18 44 (.U 2 false 1 28 37 2 38 (.U 46 false 1 28 37 18 46 (.L 2 16 29 2 32 false)))))))))))))))))))))))))))))))) (.U 44 true 14 16 37 14 44 (.U 45 true 14 16 37 16 45 (.U 22 false 22 22 44 1 45 (.B 18 (.U 27 false 18 27 44 1 45 (.U 8 true 8 8 27 16 37 (.B 3 (.U 17 false 0 3 17 0 18 (.U 19 false 1 3 18 1 19 (.U 23 false 1 3 18 8 23 (.U 35 false 1 3 18 35 44 (.U 36 false 1 3 18 36 45 (.U 46 true 14 14 36 19 46 (.U 28 false 18 28 45 1 46 (.U 38 false 0 38 45 1 46 (.U 9 true 9 9 28 14 37 (.U 4 true 14 14 36 4 38 (.U 2 true 14 16 37 2 38 (.U 48 true 16 17 38 27 48 (.U 15 false 0 1 15 2 18 (.U 43 false 0 4 18 43 48 (.U 49 false 0 45 48 0 49 (.U 12 true 12 14 35 15 43 (.U 30 false 12 30 44 1 45 (.U 32 false 12 32 45 1 46 (.U 13 true 13 13 35 15 43 (.U 29 false 13 29 44 1 45 (.U 31 false 13 31 45 1 46 (.L 14 14 36 30 49 false)))))))))))))))))))))) (.U 39 true 3 27 37 3 39 (.B 28 (.U 4 false 0 4 18 28 39 (.U 15 false 0 15 28 18 39 (.U 2 false 2 2 18 28 39 (.U 38 true 3 27 37 2 38 (.U 40 true 3 27 37 4 40 (.U 5 false 5 28 39 0 40 (.U 10 false 8 10 28 18 39 (.U 9 false 9 9 28 18 39 (.U 17 false 17 17 39 0 40 (.U 46 false 18 28 45 1 46 (.U 30 false 0 30 38 0 39 (.U 31 false 0 31 39 0 40 (.U 29 false 1 29 38 0 39 (.U 32 true 2 16 29 2 32 (.U 33 true 2 16 29 3 33 (.U 42 true 2 17 30 22 42 (.U 7 true 3 7 22 10 29 (.U 23 true 3 10 23 9 31 (.U 6 false 6 28 40 8 42 (.U 25 false 7 7 25 32 45 (.U 11 false 7 11 28 18 39 (.U 24 false 7 24 39 0 40 (.U 43 true 15 27 43 6 46 (.U 21 false 21 23 44 1 45 (.L 0 32 40 8 42 true))))))))))))))))))))))))) (.U 7 true 3 7 22 7 28 (.U 12 true 3 12 28 14 37 (.U 24 false 7 24 39 12 45 (.U 9 true 9 9 28 14 37 (.U 30 false 12 30 44 1 45 (.U 17 false 17 17 39 12 45 (.U 31 false 0 31 39 12 45 (.U 42 true 3 16 30 22 42 (.U 46 true 3 16 30 28 46 (.U 40 true 3 17 31 14 40 (.U 33 false 8 33 42 7 46 (.U 32 false 9 32 42 7 46 (.U 38 false 0 38 45 1 46 (.U 49 false 0 40 46 12 49 (.U 2 true 2 17 30 2 33 (.U 29 false 2 29 39 0 40 (.U 19 true 3 3 19 14 32 (.U 15 true 3 15 29 3 33 (.U 13 true 3 16 30 13 38 (.U 36 true 3 16 30 36 49 (.U 4 true 4 14 29 3 33 (.U 5 false 5 36 45 1 46 (.U 26 false 7 8 26 15 36 (.U 35 false 13 13 35 1 36 (.U 6 false 13 15 36 6 40 (.U 43 false 13 15 36 13 43 (.L 13 15 36 18 45 true)))))))))))))))))))))))))))))))) (.U 46 true 14 16 37 18 46 (.U 38 false 0 38 45 1 46 (.U 2 true 14 16 37 2 38 (.B 36 (.U 43 false 0 36 43 2 44 (.U 3 false 3 36 44 1 45 (.U 5 false 5 36 45 1 46 (.U 39 true 14 16 37 3 39 (.B 12 (.U 31 false 0 31 39 12 45 (.U 30 false 1 30 39 12 45 (.U 49 false 1 39 46 12 49 (.U 29 false 2 29 39 12 45 (.U 15 true 3 15 29 14 38 (.U 13 true 3 16 30 13 38 (.U 42 true 3 16 30 22 42 (.U 4 true 4 14 29 14 38 (.U 32 false 12 32 45 1 46 (.U 35 false 13 13 35 1 36 (.U 19 false 13 15 36 19 46 (.U 17 false 17 17 39 12 45 (.U 28 false 0 1 15 13 28 (.U 26 false 0 1 15 26 36 (.U 48 false 0 1 15 44 48 (.U 20 true 3 3 19 3 20 (.L 3 3 19 14 32 false))))))))))))))))) (.U 28 true 3 12 28 14 37 (.U 9 false 9 9 28 28 44 (.U 35 true 12 14 35 3 37 (.U 13 false 13 13 35 1 36 (.U 15 false 0 15 28 28 44 (.U 26 false 0 26 35 1 36 (.U 25 false 1 25 35 1 36 (.U 19 true 3 3 19 26 38 (.U 29 true 3 15 29 14 38 (.U 30 true 3 16 30 13 38 (.U 31 true 5 15 31 12 38 (.U 7 true 7 7 25 18 37 (.U 11 false 7 11 28 2 29 (.U 47 true 16 26 43 9 47 (.U 48 true 16 26 43 18 48 (.U 27 false 19 27 45 1 46 (.U 49 false 28 29 48 0 49 (.U 6 false 0 6 19 35 45 (.U 21 false 0 7 21 21 35 (.U 32 false 0 19 31 0 32 (.U 33 false 0 19 31 1 33 (.L 0 19 31 35 48 true))))))))))))))))))))))))))) (.U 4 true 14 14 36 4 38 (.B 15 (.U 17 false 0 1 15 1 17 (.U 19 false 0 1 15 4 19 (.U 48 false 0 1 15 44 48 (.U 28 false 0 15 28 28 44 (.U 9 true 9 9 28 14 37 (.U 29 true 14 14 36 29 48 (.L 15 29 45 1 46 true))))))) (.B 13 (.U 28 false 2 13 28 28 44 (.U 9 true 9 9 28 14 37 (.U 29 false 13 29 44 1 45 (.U 31 false 13 31 45 1 46 (.U 48 true 14 14 36 29 48 (.U 49 false 0 45 48 0 49 (.U 3 true 3 15 29 14 38 (.U 30 true 14 14 36 30 49 (.U 27 false 0 13 27 30 45 (.U 40 false 2 30 40 13 46 (.U 5 true 5 15 31 14 40 (.U 35 false 5 35 44 1 45 (.U 6 true 6 14 31 14 40 (.U 8 true 8 8 27 14 36 (.U 12 false 12 30 44 1 45 (.U 39 true 16 18 39 27 49 (.U 42 false 1 30 39 9 42 (.U 26 false 1 30 39 26 48 (.U 23 false 4 9 23 8 30 (.U 32 false 6 13 30 1 32 (.U 33 false 6 13 30 2 33 (.U 25 false 6 13 30 25 44 (.U 7 true 7 7 25 14 35 (.U 11 true 11 23 40 26 49 (.U 43 true 12 14 35 15 43 (.L 12 14 35 32 49 false)))))))))))))))))))))))))) (.U 43 true 13 15 36 13 43 (.U 35 false 2 35 43 2 44 (.U 3 true 13 13 35 3 37 (.U 6 true 13 13 35 6 38 (.B 17 (.U 19 false 0 3 17 2 19 (.U 20 false 0 3 17 6 20 (.U 32 false 0 3 17 17 32 (.U 49 true 13 13 35 32 49 (.U 25 false 17 25 43 2 44 (.U 48 false 0 45 48 0 49 (.U 7 true 7 7 25 14 35 (.U 31 true 13 13 35 31 48 (.U 29 true 13 15 36 29 48 (.U 27 true 13 19 38 27 48 (.U 40 true 15 19 40 25 48 (.U 41 true 15 22 41 22 48 (.U 39 false 17 17 39 0 40 (.U 12 false 17 29 46 12 49 (.U 30 false 1 17 29 0 30 (.L 1 17 29 1 31 true)))))))))))))))) (.B 48 (.U 49 false 0 45 48 0 49 (.U 32 true 13 13 35 32 49 (.U 30 true 13 15 36 30 49 (.U 11 false 11 11 30 1 32 (.U 12 false 12 30 44 1 45 (.B 7 (.U 25 false 7 7 25 30 44 (.B 8 (.U 23 false 6 7 23 8 30 (.U 26 false 7 8 26 6 30 (.U 27 false 8 8 27 30 45 (.U 40 true 11 23 40 26 49 (.U 39 true 16 18 39 27 49 (.U 31 false 0 31 39 0 40 (.U 42 false 0 32 40 8 42 (.L 1 30 39 0 40 true)))))))) (.U 27 true 8 8 27 12 35 (.U 41 true 12 18 37 8 41 (.U 19 false 19 27 45 1 46 (.U 9 false 7 9 27 30 45 (.U 28 true 9 9 28 12 36 (.U 10 false 10 28 41 10 45 (.U 42 true 13 19 38 10 42 (.U 34 false 6 34 41 4 42 (.U 29 false 7 29 41 4 42 (.L 10 11 29 14 38 false)))))))))))) (.U 25 true 7 7 25 14 35 (.U 28 true 7 11 28 12 36 (.U 34 true 7 12 34 11 36 (.U 9 false 9 9 28 3 30 (.U 19 false 19 25 44 1 45 (.U 40 false 0 32 40 25 48 (.U 27 true 7 9 27 12 35 (.U 8 false 8 8 27 1 28 (.U 41 true 9 22 37 8 41 (.U 10 false 10 28 41 10 45 (.U 42 true 13 19 38 10 42 (.U 26 true 15 19 40 26 49 (.U 39 false 1 30 39 26 48 (.U 20 false 4 6 20 34 42 (.L 6 34 41 4 42 true))))))))))))))))))))) (.U 31 true 13 13 35 31 48 (.U 29 true 13 15 36 29 48 (.U 27 true 15 18 38 27 48 (.U 41 true 15 22 41 22 48 (.U 19 false 19 27 45 1 46 (.U 12 false 1 12 27 4 29 (.U 8 false 8 8 27 4 29 (.B 7 (.U 23 false 6 7 23 7 29 (.U 25 false 7 7 25 1 27 (.U 9 false 7 9 27 4 29 (.U 42 false 7 29 41 4 42 (.U 10 false 7 29 41 10 45 (.U 28 true 8 10 28 12 36 (.L 9 23 38 10 42 false))))))) (.U 25 true 7 7 25 14 35 (.U 26 true 7 8 26 13 35 (.B 28 (.U 9 false 9 9 28 2 29 (.U 10 false 10 28 41 10 45 (.U 42 true 13 19 38 10 42 (.U 34 false 6 34 41 4 42 (.L 7 12 34 9 35 false))))) (.U 11 true 7 11 28 12 36 (.U 10 true 8 10 28 12 36 (.U 9 true 9 9 28 12 36 (.U 30 false 10 11 29 0 30 (.L 10 11 29 1 31 true))))))))))))))))))))))))))))))))))) (.B 28 (.B 16 (.B 2 (.U 17 false 0 2 16 0 17 (.U 12 false 0 2 16 12 28 (.U 30 false 0 2 16 16 30 (.B 29 (.U 15 false 0 2 16 15 29 (.U 40 false 0 2 16 29 40 (.U 18 true 1 18 30 15 40 (.U 13 false 2 2 18 13 29 (.U 32 false 2 2 18 16 32 (.U 39 false 2 2 18 28 39 (.U 4 true 4 15 30 1 32 (.U 5 true 5 14 30 1 32 (.U 6 true 6 13 30 1 32 (.U 9 false 9 9 28 2 29 (.U 11 true 11 11 30 1 32 (.U 42 true 17 17 39 9 42 (.U 45 true 17 17 39 12 45 (.U 46 true 17 17 39 14 46 (.U 37 false 0 2 16 37 45 (.U 20 false 0 4 18 5 20 (.U 24 false 0 4 18 11 24 (.U 36 false 0 4 18 36 45 (.U 27 true 1 12 27 14 36 (.U 19 true 1 19 32 12 39 (.U 35 false 2 4 19 35 45 (.U 7 false 7 11 28 2 29 (.U 34 true 7 12 34 9 35 (.U 22 true 7 22 36 1 37 (.U 8 false 8 8 27 4 29 (.U 21 true 8 21 35 1 36 (.L 12 14 35 1 36 false))))))))))))))))))))))))))) (.U 31 true 1 17 29 1 31 (.U 38 true 1 17 29 14 38 (.B 39 (.U 40 false 0 31 39 0 40 (.U 18 false 2 2 18 28 39 (.U 4 false 4 28 38 0 39 (.U 37 true 12 18 37 4 40 (.U 15 false 15 15 37 2 38 (.U 27 false 0 2 16 27 37 (.U 45 false 0 2 16 37 45 (.U 3 true 1 3 18 14 30 (.L 1 12 27 4 29 false))))))))) (.U 15 true 1 17 29 15 39 (.U 18 true 1 18 30 14 39 (.U 45 true 1 30 39 12 45 (.U 46 true 1 30 39 14 46 (.L 2 2 18 15 31 true)))))))))))) (.B 18 (.B 39 (.U 4 false 0 4 18 28 39 (.U 15 false 0 15 28 18 39 (.U 9 false 9 9 28 18 39 (.U 40 false 16 18 39 0 40 (.U 30 true 4 15 30 15 40 (.U 37 true 15 15 37 4 40 (.U 29 false 0 18 29 0 30 (.U 38 false 0 30 38 0 39 (.U 17 true 1 2 17 14 29 (.L 1 29 38 1 40 false)))))))))) (.B 30 (.U 29 false 0 18 29 0 30 (.U 17 true 1 2 17 14 29 (.U 46 true 2 29 39 14 46 (.U 3 false 3 16 30 28 46 (.U 9 false 9 9 28 30 46 (.U 11 false 11 11 30 28 46 (.U 15 false 0 15 28 30 46 (.U 42 true 2 29 39 9 42 (.U 31 true 3 15 29 1 31 (.U 32 true 3 15 29 2 32 (.U 33 true 3 15 29 3 33 (.U 38 true 3 15 29 14 38 (.L 3 15 29 15 39 false))))))))))))) (.U 46 true 1 30 39 14 46 (.U 17 true 2 17 30 14 39 (.U 5 true 5 14 30 14 39 (.U 11 true 11 11 30 14 39 (.U 3 false 0 3 17 0 18 (.B 15 (.U 32 false 0 15 28 5 32 (.U 38 false 0 15 28 17 38 (.U 44 false 0 15 28 28 44 (.U 19 true 3 3 19 14 32 (.U 37 false 15 15 37 18 46 (.U 45 true 1 37 44 1 45 (.U 27 true 3 27 37 2 38 (.U 36 true 14 14 36 1 37 (.U 4 false 0 4 18 36 45 (.U 6 false 0 6 19 36 46 (.U 12 false 0 15 28 12 36 (.U 29 true 4 14 29 2 32 (.U 26 true 4 26 37 2 38 (.U 31 false 5 15 31 26 45 (.U 33 false 5 17 33 26 46 (.U 13 true 6 13 30 1 32 (.L 6 14 31 1 33 false))))))))))))))))) (.U 29 true 3 15 29 15 39 (.U 4 true 4 15 30 14 39 (.U 37 true 15 15 37 3 39 (.U 20 false 0 4 18 5 20 (.U 24 false 0 4 18 11 24 (.U 13 false 0 4 18 13 29 (.U 32 false 0 4 18 16 32 (.U 33 false 0 4 18 17 33 (.U 25 false 0 4 18 25 37 (.L 0 4 18 37 46 true)))))))))))))))))) (.U 19 true 2 2 18 1 19 (.U 30 true 2 2 18 14 30 (.B 3 (.U 15 false 0 15 28 3 30 (.U 31 true 2 2 18 15 31 (.U 20 false 3 3 19 3 20 (.U 12 false 3 3 19 12 30 (.U 13 false 3 3 19 13 31 (.L 3 16 30 0 31 true)))))) (.B 31 (.U 32 false 0 19 31 0 32 (.U 17 true 1 2 17 17 32 (.U 11 false 11 11 30 0 31 (.U 24 true 1 3 18 11 24 (.B 13 (.U 6 false 0 6 19 13 31 (.U 39 false 0 19 31 13 39 (.U 12 true 3 18 32 12 39 (.U 38 false 0 19 31 12 38 (.B 36 (.U 15 false 0 15 28 12 36 (.U 29 true 3 15 29 2 32 (.U 5 false 5 13 29 0 30 (.U 9 false 9 9 28 12 36 (.U 43 false 12 16 36 13 43 (.U 44 false 12 16 36 16 44 (.U 46 false 12 16 36 19 46 (.U 48 false 12 16 36 29 48 (.U 49 false 12 16 36 30 49 (.U 37 true 15 15 37 2 38 (.U 40 true 15 18 38 1 40 (.L 15 18 38 15 46 false)))))))))))) (.U 45 true 1 3 18 36 45 (.U 35 false 13 13 35 19 45 (.U 37 false 13 17 37 16 45 (.U 48 false 13 31 45 13 48 (.L 14 14 36 1 37 false)))))))))) (.U 29 true 1 3 18 13 29 (.U 40 true 3 18 32 13 40 (.U 39 false 17 17 39 0 40 (.U 12 true 3 18 32 12 39 (.U 6 false 6 12 29 0 30 (.U 38 false 0 19 31 12 38 (.U 35 true 13 13 35 6 38 (.U 48 false 0 19 31 35 48 (.U 43 true 1 3 18 43 48 (.U 27 true 6 27 38 27 48 (.U 8 false 8 8 27 12 35 (.U 26 false 0 12 26 0 27 (.U 23 true 1 3 18 8 23 (.U 7 true 7 8 26 39 48 (.U 9 false 7 9 27 12 35 (.U 21 false 0 7 21 21 35 (.B 36 (.U 15 false 0 15 28 12 36 (.U 25 false 7 7 25 16 36 (.U 44 false 12 16 36 16 44 (.U 46 false 12 16 36 19 46 (.U 49 false 12 16 36 30 49 (.U 37 true 15 15 37 2 38 (.U 45 true 15 18 38 13 45 (.L 15 18 38 15 46 false)))))))) (.U 45 true 1 3 18 36 45 (.U 37 true 2 26 36 1 37 (.U 4 true 2 26 36 4 38 (.U 5 true 2 26 36 5 39 (.U 15 false 4 15 30 0 31 (.U 33 false 5 17 33 12 40 (.U 25 false 5 25 37 4 40 (.U 34 false 7 12 34 24 45 (.U 46 true 15 18 38 15 46 (.U 49 false 16 30 46 12 49 (.U 42 false 17 23 42 7 46 (.U 44 true 3 36 44 15 48 (.U 10 true 15 18 38 10 42 (.U 22 false 0 10 22 5 24 (.U 41 true 1 9 22 41 48 (.L 7 29 41 10 45 true)))))))))))))))))))))))))))))))))))))) (.U 15 true 1 3 18 15 31 (.U 33 true 2 18 31 1 33 (.U 40 true 2 18 31 14 40 (.U 4 false 4 15 30 15 40 (.U 11 false 11 11 30 15 40 (.U 6 false 0 6 19 15 33 (.U 44 false 0 15 28 28 44 (.U 46 false 0 15 28 30 46 (.U 24 true 1 3 18 11 24 (.U 35 true 1 3 18 35 44 (.U 37 true 1 3 18 37 46 (.U 36 true 3 36 44 3 46 (.U 29 true 4 14 29 1 31 (.U 45 false 15 15 37 16 45 (.U 27 true 18 27 44 1 45 (.U 22 true 22 22 44 1 45 (.U 10 false 0 10 22 10 29 (.U 13 false 0 13 27 16 37 (.U 12 false 0 15 28 12 36 (.U 38 true 2 18 31 12 38 (.U 39 true 2 18 31 13 39 (.U 26 true 2 18 31 26 45 (.U 5 false 5 28 39 0 40 (.U 7 false 7 24 39 0 40 (.U 8 false 8 8 27 16 37 (.U 42 true 10 31 42 7 46 (.U 32 true 12 32 45 1 46 (.L 13 31 45 1 46 false)))))))))))))))))))))))))))))))))) (.U 18 true 1 1 16 1 18 (.U 30 true 1 1 16 16 30 (.U 29 false 0 18 29 0 30 (.U 15 true 1 1 16 15 29 (.U 40 true 1 1 16 29 40 (.U 4 false 4 15 30 15 40 (.U 11 false 11 11 30 15 40 (.U 3 false 0 15 28 3 30 (.U 39 false 0 15 28 18 39 (.U 44 false 0 15 28 28 44 (.U 46 false 0 15 28 30 46 (.U 19 true 1 1 16 3 19 (.U 36 true 1 1 16 36 44 (.U 49 true 1 1 16 44 49 (.U 37 true 1 37 44 3 46 (.U 2 true 2 29 39 14 46 (.U 26 false 2 30 40 26 49 (.U 31 true 4 14 29 1 31 (.U 33 true 4 14 29 3 33 (.U 38 true 4 14 29 14 38 (.L 4 14 29 26 44 false)))))))))))))))))))))) (.U 37 true 1 14 28 14 37 (.U 44 true 1 14 28 28 44 (.B 30 (.B 18 (.U 29 false 0 18 29 0 30 (.U 2 true 1 14 28 2 29 (.U 25 false 2 2 18 25 37 (.U 35 false 2 2 18 35 44 (.U 46 false 2 2 18 37 46 (.U 7 true 7 7 25 14 35 (.U 16 false 0 2 16 16 30 (.U 12 true 1 1 16 12 28 (.U 15 true 1 1 16 15 29 (.U 36 true 1 1 16 25 36 (.U 40 true 1 1 16 29 40 (.U 31 false 2 2 18 15 31 (.U 45 false 2 2 18 36 45 (.U 17 false 2 17 30 15 40 (.U 4 true 4 14 29 1 31 (.U 33 false 4 15 30 2 33 (.L 4 15 30 15 40 true))))))))))))))))) (.U 16 true 1 1 16 1 18 (.U 39 true 1 14 28 18 39 (.U 2 false 0 2 16 16 30 (.U 38 false 0 30 38 0 39 (.U 17 true 1 2 17 28 38 (.U 29 true 1 14 28 2 29 (.U 19 true 2 2 18 1 19 (.U 40 false 17 17 39 0 40 (.U 31 true 2 18 31 14 40 (.U 3 false 3 16 30 0 31 (.U 4 true 4 28 38 1 40 (.U 11 false 11 11 30 0 31 (.U 15 true 15 18 38 1 40 (.U 32 false 0 19 31 0 32 (.U 13 false 0 19 31 13 39 (.U 24 true 1 3 18 11 24 (.U 5 true 1 14 28 5 32 (.L 3 18 32 13 40 false))))))))))))))))))) (.U 16 true 1 1 16 16 30 (.U 3 true 1 14 28 3 30 (.U 46 true 1 14 28 30 46 (.U 36 false 3 36 44 3 46 (.U 49 true 14 14 36 30 49 (.U 22 false 22 22 44 3 46 (.U 2 false 0 2 16 44 49 (.U 29 true 1 14 28 2 29 (.U 12 true 1 14 28 12 36 (.U 18 true 2 2 18 14 30 (.U 27 false 3 27 37 18 46 (.U 5 false 5 37 46 12 49 (.U 8 true 8 8 27 1 28 (.U 39 false 12 18 37 3 39 (.U 41 false 12 18 37 8 41 (.U 45 false 12 18 37 16 45 (.L 12 18 37 18 46 true)))))))))))))))))))))))

def b2Pt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (0, 3)
  | 1 => (0, 4)
  | 2 => (0, 5)
  | 3 => (0, 6)
  | 4 => (0, 7)
  | 5 => (0, 9)
  | 6 => (0, 10)
  | 7 => (1, 2)
  | 8 => (1, 3)
  | 9 => (1, 5)
  | 10 => (2, 1)
  | 11 => (2, 2)
  | 12 => (2, 4)
  | 13 => (2, 5)
  | 14 => (2, 8)
  | 15 => (2, 10)
  | 16 => (3, 1)
  | 17 => (3, 2)
  | 18 => (3, 3)
  | 19 => (3, 4)
  | 20 => (3, 5)
  | 21 => (3, 10)
  | 22 => (4, 0)
  | 23 => (4, 2)
  | 24 => (4, 3)
  | 25 => (4, 4)
  | 26 => (4, 6)
  | 27 => (4, 7)
  | 28 => (4, 9)
  | 29 => (4, 10)
  | 30 => (4, 11)
  | 31 => (5, 0)
  | 32 => (5, 1)
  | 33 => (5, 2)
  | 34 => (5, 7)
  | 35 => (5, 10)
  | 36 => (5, 11)
  | 37 => (6, 0)
  | 38 => (6, 1)
  | 39 => (6, 2)
  | 40 => (6, 7)
  | 41 => (6, 10)
  | 42 => (6, 11)
  | 43 => (6, 12)
  | 44 => (7, 12)
  | 45 => (8, 6)
  | 46 => (8, 11)
  | 47 => (8, 12)
  | 48 => (9, 12)
  | 49 => (10, 8)
  | 50 => (10, 12)
  | 51 => (12, 11)
  | 52 => (12, 12)
  | _ => (0, 0)
def b2Tree : ProofTree :=
  (.B 10 (.B 12 (.U 4 false 0 10 12 0 4 (.U 13 false 0 10 12 10 13 (.U 14 false 0 10 12 12 14 (.B 26 (.U 23 false 0 10 12 23 26 (.U 29 false 0 10 12 26 29 (.U 43 true 13 13 29 23 43 (.U 24 false 0 24 26 26 43 (.U 11 false 11 12 26 26 43 (.U 3 true 3 11 14 23 29 (.U 22 false 3 22 26 26 43 (.U 41 true 4 24 29 22 41 (.U 42 false 12 26 41 10 42 (.U 46 true 14 24 42 22 46 (.U 6 false 0 0 3 12 6 (.U 37 false 0 0 3 37 26 (.U 45 false 0 0 3 45 43 (.U 2 true 2 2 6 37 29 (.U 28 true 4 23 28 23 42 (.U 47 false 10 41 46 10 47 (.U 39 true 11 14 29 39 47 (.U 50 false 12 26 41 39 50 (.U 40 true 13 40 47 22 50 (.U 38 true 14 24 42 38 50 (.U 16 false 16 16 39 28 46 (.U 36 true 16 36 47 22 50 (.L 23 29 47 22 50 false))))))))))))))))))))))) (.B 25 (.U 22 false 0 10 12 22 25 (.B 27 (.U 24 false 0 10 12 24 27 (.U 30 false 0 10 12 27 30 (.U 15 false 0 25 27 0 15 (.U 42 false 0 25 27 25 42 (.U 2 true 2 26 30 22 42 (.U 3 true 3 22 26 13 30 (.U 46 true 13 26 42 22 46 (.U 47 false 25 27 46 10 47 (.U 50 true 26 26 47 22 50 (.U 6 false 0 0 3 12 6 (.U 38 false 0 0 3 38 27 (.U 5 false 0 10 12 2 5 (.U 49 false 0 10 12 49 50 (.U 23 true 5 23 30 22 42 (.U 9 true 9 9 15 38 42 (.U 11 false 10 10 23 11 25 (.U 39 true 11 22 39 5 30 (.U 16 false 16 16 39 2 27 (.U 28 false 2 25 28 39 46 (.U 40 false 2 39 40 25 46 (.U 37 true 4 37 40 38 49 (.U 21 true 5 16 21 16 30 (.L 5 22 28 11 30 false))))))))))))))))))))))) (.U 40 true 4 22 27 22 40 (.U 42 false 0 10 12 40 42 (.U 46 true 13 26 42 22 46 (.U 11 false 11 11 25 40 46 (.U 28 true 11 13 27 11 28 (.U 24 false 12 24 40 25 46 (.U 47 false 12 40 46 10 47 (.U 43 true 13 27 43 22 47 (.U 50 true 26 26 47 22 50 (.U 49 false 0 10 12 49 50 (.U 41 true 4 22 27 24 41 (.U 39 false 10 28 41 39 50 (.U 29 true 11 14 29 39 47 (.U 1 true 11 22 39 1 26 (.U 2 true 11 22 39 2 27 (.U 51 true 26 39 49 24 51 (.U 5 false 0 10 12 2 5 (.L 2 25 28 10 29 true)))))))))))))))))))) (.U 11 true 11 11 25 11 26 (.B 27 (.U 24 false 0 10 12 24 27 (.U 30 false 0 10 12 27 30 (.B 16 (.U 20 false 0 10 12 16 20 (.B 42 (.U 40 false 0 10 12 40 42 (.U 43 false 12 27 42 10 43 (.U 44 false 12 27 42 16 44 (.U 23 true 13 23 40 13 43 (.U 17 true 17 20 40 13 43 (.U 32 true 4 25 30 32 44 (.U 37 true 4 37 40 13 43 (.U 28 false 10 10 23 28 42 (.U 48 false 12 27 42 32 48 (.U 31 true 14 25 43 31 48 (.U 2 true 2 25 28 24 43 (.U 3 true 3 24 28 24 43 (.U 39 false 16 16 39 2 27 (.U 6 false 0 0 3 12 6 (.U 38 false 0 0 3 38 27 (.U 5 false 0 10 12 2 5 (.U 15 false 2 23 27 0 15 (.U 47 true 4 25 30 38 47 (.U 22 true 5 22 28 24 43 (.U 9 true 9 9 15 39 43 (.U 41 false 10 10 23 41 47 (.U 33 false 10 16 33 9 27 (.U 50 false 10 42 47 22 50 (.U 52 false 10 42 47 37 52 (.U 46 false 12 27 42 22 46 (.U 29 true 13 13 29 33 44 (.U 35 true 13 20 35 39 48 (.U 45 true 13 38 45 13 46 (.L 15 38 46 38 52 false))))))))))))))))))))))))))))) (.U 22 true 4 25 30 22 42 (.B 38 (.U 3 false 0 0 3 38 27 (.U 39 false 10 22 38 10 39 (.B 29 (.U 36 false 0 27 29 16 36 (.U 41 false 0 27 29 22 41 (.U 46 false 0 27 29 38 46 (.U 28 true 3 24 28 39 46 (.U 37 true 4 25 30 37 46 (.U 5 false 5 22 28 10 29 (.U 50 true 20 20 41 39 50 (.U 45 true 24 24 45 13 46 (.U 49 false 27 38 49 12 50 (.U 43 false 11 29 43 37 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.B 23 (.U 2 false 2 23 27 11 28 (.U 40 true 2 39 40 13 43 (.U 47 false 23 29 47 22 50 (.U 1 true 26 39 49 1 47 (.U 15 true 2 13 15 39 43 (.U 9 false 9 9 15 22 29 (.U 31 true 9 26 36 31 46 (.U 32 true 9 26 36 32 47 (.U 8 true 8 9 14 24 30 (.U 19 false 8 19 27 0 15 (.U 7 true 7 19 26 13 30 (.B 44 (.U 33 false 0 27 29 33 44 (.U 21 true 2 20 21 33 43 (.U 34 true 2 33 34 19 42 (.U 35 false 8 27 35 23 44 (.U 18 false 12 18 34 0 21 (.U 17 true 13 20 35 17 43 (.L 13 20 35 33 47 false))))))) (.U 21 true 2 20 21 39 44 (.U 17 true 20 20 41 17 44 (.B 33 (.U 48 false 29 33 48 31 52 (.U 35 false 33 35 50 22 52 (.L 13 20 35 39 48 false))) (.U 34 true 2 33 34 19 42 (.U 18 false 12 18 34 0 21 (.U 35 true 13 20 35 33 47 (.U 48 true 20 20 41 33 48 (.L 23 35 48 31 52 true)))))))))))))))))))) (.U 1 true 1 23 26 13 30 (.U 40 true 13 23 40 13 43 (.U 47 true 14 23 41 23 47 (.B 33 (.U 44 false 0 27 29 33 44 (.U 32 true 4 25 30 32 44 (.U 9 false 9 33 40 0 29 (.U 35 false 10 16 33 35 47 (.U 17 true 13 20 35 17 43 (.L 13 20 35 23 44 false)))))) (.U 31 true 5 33 36 31 46 (.U 48 true 14 23 41 33 48 (.B 44 (.U 9 false 9 40 44 22 48 (.U 35 false 11 35 44 22 48 (.U 17 true 13 20 35 17 43 (.U 32 true 13 20 35 32 46 (.L 17 29 44 22 48 true))))) (.U 32 true 4 25 30 32 44 (.U 35 true 13 20 35 23 44 (.U 17 true 14 23 41 17 44 (.L 17 35 47 22 50 true)))))))))))))))))))))))) (.U 47 true 3 25 29 39 47 (.B 46 (.U 52 false 10 22 38 46 52 (.U 41 false 10 41 46 10 47 (.U 40 false 12 40 46 10 47 (.U 15 false 15 38 46 10 47 (.U 35 false 16 35 46 10 47 (.U 50 true 20 20 41 39 50 (.U 49 true 26 39 49 25 52 (.L 27 38 49 0 46 true)))))))) (.U 28 true 3 24 28 39 46 (.U 37 true 4 25 30 37 46 (.U 45 true 24 24 45 13 46 (.B 23 (.U 2 false 2 23 27 11 28 (.U 40 true 2 39 40 25 46 (.U 41 false 10 10 23 41 47 (.U 49 false 10 10 23 45 49 (.U 50 true 20 20 41 39 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 36 false 16 36 47 22 50 (.U 43 false 22 43 50 22 52 (.U 15 true 2 13 15 39 43 (.B 8 (.U 19 false 8 19 27 0 15 (.U 7 true 7 19 26 13 30 (.B 33 (.U 9 false 0 7 9 33 27 (.U 35 false 7 22 33 35 47 (.U 31 true 9 26 36 31 46 (.U 17 true 13 20 35 17 43 (.U 32 true 13 20 35 32 46 (.U 48 true 13 20 35 39 48 (.U 44 false 15 33 44 22 48 (.U 21 false 21 33 47 22 50 (.L 2 20 21 39 44 false))))))))) (.U 21 true 2 20 21 33 43 (.U 34 true 2 33 34 19 42 (.U 44 true 3 25 29 33 44 (.U 35 false 8 27 35 23 44 (.U 9 false 9 23 34 0 21 (.U 31 true 9 26 36 31 46 (.U 18 false 12 18 34 0 21 (.U 17 true 13 20 35 17 43 (.U 32 true 13 20 35 32 46 (.U 48 true 13 20 35 39 48 (.L 21 23 44 22 48 true)))))))))))))) (.U 7 true 7 8 13 26 30 (.U 9 true 8 9 14 24 30 (.U 18 true 8 18 26 13 30 (.U 34 true 8 25 34 8 29 (.U 17 false 9 17 27 0 15 (.U 21 false 9 23 34 0 21 (.L 9 23 34 7 28 true)))))))))))))))))) (.U 1 true 1 23 26 13 30 (.U 43 true 3 25 29 23 43 (.U 41 false 10 28 41 11 43 (.U 49 false 11 45 49 1 47 (.U 40 true 13 23 40 25 46 (.U 50 true 14 23 41 39 50 (.U 36 false 16 36 47 22 50 (.U 52 false 22 43 50 22 52 (.U 51 true 26 39 49 24 51 (.L 26 39 49 25 52 false))))))))))))))))))) (.U 47 true 4 25 30 38 47 (.U 50 true 13 26 42 38 50 (.U 36 false 16 36 47 22 50 (.U 49 false 0 10 12 49 50 (.U 41 false 11 41 47 22 50 (.B 23 (.U 39 false 10 10 23 22 39 (.U 29 false 23 29 47 22 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 46 true 4 24 29 38 46 (.L 10 46 50 22 52 true)))))) (.U 1 true 1 23 26 13 30 (.U 28 true 4 23 28 23 42 (.U 40 true 13 23 40 38 49 (.U 45 true 13 38 45 23 49 (.U 3 false 3 45 47 22 50 (.U 46 false 12 40 46 10 47 (.U 29 true 13 13 29 38 46 (.U 39 false 16 16 39 29 47 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 37 true 4 25 30 37 46 (.U 5 false 5 22 28 10 29 (.U 43 false 11 29 43 22 47 (.B 33 (.U 44 false 0 27 29 33 44 (.U 32 true 4 25 30 32 44 (.U 17 true 5 38 41 17 44 (.U 9 false 9 17 27 11 28 (.U 34 true 9 23 34 20 43 (.U 31 true 9 26 36 31 46 (.U 48 true 9 26 36 38 48 (.U 35 false 10 16 33 35 47 (.L 13 20 35 23 44 false))))))))) (.U 31 true 5 33 36 31 46 (.U 48 true 5 33 36 38 48 (.B 44 (.U 9 false 9 40 44 22 48 (.U 35 false 11 35 44 22 48 (.U 17 true 13 20 35 17 43 (.U 32 true 13 20 35 32 46 (.L 17 29 44 22 48 true))))) (.U 32 true 4 25 30 32 44 (.U 17 true 5 38 41 17 44 (.U 9 false 9 17 27 11 28 (.U 34 true 9 23 34 20 43 (.U 35 true 13 20 35 23 44 (.L 17 35 47 22 50 true))))))))))))))))))))))))))))))))) (.U 7 true 7 16 24 14 30 (.U 9 true 9 16 26 13 30 (.U 6 false 0 7 9 9 6 (.U 33 false 0 7 9 33 27 (.B 20 (.U 15 false 0 7 9 20 15 (.U 22 false 0 7 9 22 20 (.U 17 false 0 17 20 17 27 (.U 1 true 1 22 25 1 14 (.U 2 true 2 2 6 22 15 (.U 3 true 3 22 26 13 30 (.U 42 true 4 25 30 22 42 (.U 5 false 7 7 12 2 5 (.U 40 false 7 7 12 40 42 (.U 18 false 7 10 18 11 20 (.U 19 false 7 11 19 10 20 (.U 28 false 7 20 27 11 28 (.U 8 true 8 16 25 13 28 (.U 23 false 10 10 23 8 20 (.U 43 false 12 27 42 10 43 (.U 29 true 13 13 29 23 43 (.L 13 23 40 13 43 false))))))))))))))))) (.U 1 true 1 16 20 16 26 (.B 42 (.U 40 false 0 10 12 40 42 (.U 8 true 8 16 25 24 40 (.U 43 false 12 27 42 10 43 (.U 23 true 13 23 40 13 43 (.U 39 true 16 16 39 13 40 (.U 17 true 17 20 40 13 43 (.U 34 false 0 7 9 39 34 (.U 2 true 2 33 34 20 43 (.U 31 true 4 31 34 20 43 (.U 37 true 4 37 40 13 43 (.U 5 false 7 7 12 2 5 (.L 7 31 39 2 27 true)))))))))))) (.U 22 true 4 25 30 22 42 (.U 35 true 13 20 35 16 42 (.U 44 true 13 26 42 16 44 (.U 18 false 7 10 18 27 35 (.U 8 true 8 18 26 13 30 (.U 36 false 8 27 35 10 36 (.U 23 false 8 27 35 23 44 (.U 48 false 11 35 44 22 48 (.U 29 true 13 13 29 16 36 (.U 32 true 13 26 42 32 48 (.U 43 true 14 18 36 16 43 (.U 38 true 14 18 36 38 48 (.U 41 true 14 23 41 33 48 (.U 15 false 15 22 41 11 43 (.U 3 false 0 0 3 38 27 (.L 0 27 29 22 41 true)))))))))))))))))))))))))) (.B 22 (.B 23 (.U 24 false 10 10 23 10 24 (.U 39 false 10 10 23 22 39 (.B 16 (.U 20 false 0 10 12 16 20 (.B 42 (.U 40 false 0 10 12 40 42 (.U 28 false 10 10 23 28 42 (.B 7 (.U 19 false 10 10 23 7 19 (.B 43 (.U 29 false 10 10 23 29 43 (.U 47 true 13 13 29 39 47 (.U 15 false 15 23 43 22 47 (.U 21 false 16 21 42 10 43 (.U 35 false 7 35 43 22 47 (.U 8 true 8 19 27 8 21 (.U 41 false 10 10 23 41 47 (.U 30 false 10 30 43 22 47 (.U 50 false 10 42 47 22 50 (.U 48 true 13 20 35 39 48 (.L 20 20 41 39 50 false))))))))))) (.U 2 true 2 25 28 24 43 (.U 3 true 3 24 28 24 43 (.U 37 true 4 37 40 13 43 (.U 5 false 7 7 12 2 5 (.U 6 false 7 7 12 3 6 (.U 9 true 9 19 28 24 43 (.U 17 true 17 20 40 13 43 (.U 18 true 18 19 40 13 43 (.B 34 (.U 36 false 0 10 12 34 36 (.U 35 false 0 34 35 16 42 (.U 1 true 1 24 27 19 36 (.U 41 false 7 10 18 34 41 (.U 8 true 8 19 27 19 36 (.U 21 false 9 23 34 0 21 (.U 29 false 9 23 34 8 29 (.U 47 true 13 13 29 39 47 (.U 48 true 13 20 35 39 48 (.U 50 true 20 20 41 39 50 (.U 49 false 0 10 12 49 50 (.U 45 false 3 45 47 22 50 (.U 38 false 10 22 38 42 50 (.L 10 42 47 22 50 true)))))))))))))) (.U 31 true 4 31 34 20 43 (.U 8 true 8 25 34 20 43 (.B 15 (.U 29 false 3 12 15 22 29 (.U 35 false 3 12 15 31 35 (.U 41 false 3 12 15 37 41 (.U 38 false 3 12 15 38 42 (.U 46 true 4 24 29 38 46 (.U 47 true 4 24 29 39 47 (.U 50 true 5 38 41 39 50 (.U 49 false 7 7 12 49 50 (.U 30 false 10 15 30 22 42 (.L 10 42 47 22 50 true)))))))))) (.B 50 (.U 49 false 0 10 12 49 50 (.U 38 false 10 22 38 42 50 (.U 47 false 10 42 47 22 50 (.U 29 true 13 13 29 39 47 (.U 44 false 17 29 44 31 50 (.U 1 true 26 39 49 1 47 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 37 42 51 10 52 true))))))))) (.U 41 true 20 20 41 39 50 (.U 45 true 24 24 45 26 50 (.U 47 false 10 10 23 41 47 (.U 49 false 10 10 23 45 49 (.U 29 true 13 13 29 39 47 (.U 1 true 26 39 49 1 47 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 37 42 51 10 52 true)))))))))))))))))))))))) (.U 8 true 7 8 13 25 28 (.U 17 true 7 17 25 13 28 (.U 41 true 7 20 27 24 41 (.U 31 true 7 31 39 4 28 (.U 34 false 8 34 41 10 42 (.U 47 false 10 10 23 41 47 (.U 29 true 13 13 29 39 47 (.U 15 false 15 22 41 10 42 (.U 6 false 6 22 29 22 41 (.U 43 false 10 10 23 29 43 (.U 44 false 10 29 42 16 44 (.U 46 false 10 29 42 22 46 (.U 45 true 24 24 45 13 46 (.U 2 true 2 13 15 39 43 (.U 3 true 3 24 28 24 43 (.U 37 true 4 37 40 13 43 (.U 21 true 7 14 21 39 44 (.U 19 true 7 19 26 26 43 (.U 9 true 9 9 15 39 43 (.U 49 false 10 10 23 45 49 (.U 33 false 19 33 45 2 42 (.U 1 true 26 39 49 1 47 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 37 42 51 10 52 true)))))))))))))))))))))))))))) (.U 1 true 1 24 27 25 42 (.U 7 true 7 20 27 25 42 (.U 19 false 10 10 23 7 19 (.U 8 true 8 19 27 25 42 (.B 50 (.U 49 false 0 10 12 49 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 46 false 10 46 50 22 52 (.U 43 false 22 43 50 22 52 (.U 41 false 23 41 50 22 52 (.U 45 true 24 24 45 13 46 (.B 17 (.B 2 (.U 5 false 0 10 12 2 5 (.B 48 (.B 44 (.U 35 false 10 10 23 35 44 (.U 36 false 10 36 44 22 48 (.U 32 true 13 20 35 32 46 (.U 30 false 16 30 44 22 48 (.U 29 false 17 29 44 22 48 (.U 21 false 21 23 44 22 48 (.U 38 true 4 24 29 38 46 (.U 47 true 4 24 29 39 47 (.U 37 true 4 25 30 37 46 (.U 3 false 3 45 47 22 50 (.U 31 true 3 19 21 31 41 (.U 33 true 3 19 21 33 43 (.U 28 true 3 24 28 24 43 (.U 15 false 15 33 44 22 48 (.U 18 false 18 28 44 22 48 (.U 34 false 2 33 34 7 28 (.U 9 true 9 9 15 39 43 (.U 40 false 9 40 44 22 48 (.L 18 19 40 13 43 false))))))))))))))))))) (.B 3 (.U 6 false 0 0 3 12 6 (.U 47 false 3 45 47 22 50 (.U 29 true 4 24 29 39 47 (.U 15 false 3 12 15 22 29 (.U 9 true 9 9 15 39 43 (.U 34 false 9 23 34 8 29 (.U 31 true 4 31 34 19 42 (.U 35 false 23 35 48 31 52 (.U 33 false 29 33 48 31 52 (.U 32 true 5 32 35 32 46 (.L 13 20 35 33 47 false))))))))))) (.U 21 true 3 19 21 39 44 (.U 28 true 3 24 28 24 43 (.B 34 (.U 36 false 0 10 12 34 36 (.U 33 false 2 33 34 0 21 (.U 29 true 3 25 29 33 44 (.U 31 true 5 33 36 31 46 (.U 9 false 9 23 34 0 21 (.U 40 true 9 33 40 13 43 (.U 18 false 12 18 34 0 21 (.U 47 false 23 29 47 22 50 (.U 35 false 23 35 48 31 52 (.U 6 false 2 2 6 31 21 (.U 32 true 5 32 35 32 46 (.U 15 true 9 9 15 39 43 (.L 13 20 35 33 47 false))))))))))))) (.U 32 true 3 32 34 19 42 (.U 31 true 4 31 34 19 42 (.U 35 false 23 35 48 31 52 (.U 30 false 30 32 48 31 52 (.U 36 false 32 36 50 22 52 (.U 6 false 2 2 6 31 21 (.U 37 true 4 25 30 37 46 (.B 29 (.U 47 false 23 29 47 22 50 (.U 33 false 29 33 48 31 52 (.U 38 true 4 25 30 38 47 (.L 13 20 35 33 47 false)))) (.U 33 true 3 25 29 33 44 (.U 38 true 3 25 29 38 46 (.U 47 true 3 25 29 39 47 (.L 21 33 47 22 50 true))))))))))))))))) (.U 32 true 5 39 42 32 48 (.U 35 true 13 20 35 39 48 (.U 31 true 13 27 43 31 48 (.U 47 false 17 35 47 22 50 (.U 33 true 20 20 41 33 48 (.U 36 false 32 36 50 22 52 (.L 33 35 50 22 52 true))))))))) (.U 15 true 2 13 15 39 43 (.U 28 true 2 25 28 24 43 (.U 40 true 2 39 40 13 43 (.B 29 (.U 3 false 3 12 15 22 29 (.U 5 false 5 10 15 22 29 (.U 9 false 9 9 15 22 29 (.U 47 false 23 29 47 22 50 (.B 32 (.U 36 false 32 36 50 22 52 (.U 31 true 9 26 36 31 46 (.U 44 false 17 29 44 31 50 (.U 21 true 2 20 21 39 44 (.B 30 (.U 6 false 6 22 29 10 30 (.U 48 false 30 32 48 31 52 (.U 38 false 30 38 50 22 52 (.U 33 true 5 33 36 38 48 (.L 9 26 36 38 48 false))))) (.U 37 true 2 26 30 37 46 (.U 38 true 2 26 30 38 47 (.B 33 (.U 48 false 29 33 48 31 52 (.U 35 false 33 35 50 22 52 (.L 13 20 35 39 48 false))) (.U 34 true 2 33 34 19 42 (.U 18 false 12 18 34 0 21 (.U 35 true 13 20 35 33 47 (.U 48 true 20 20 41 33 48 (.L 23 35 48 31 52 true))))))))))))) (.U 21 true 2 20 21 32 42 (.U 34 true 3 32 34 19 42 (.U 35 true 5 32 35 32 46 (.U 48 true 5 39 42 32 48 (.U 36 false 7 7 12 34 36 (.U 31 true 9 26 36 31 46 (.L 9 26 36 32 47 false)))))))))))) (.U 38 true 4 24 29 38 46 (.U 47 true 4 24 29 39 47 (.U 30 false 10 15 30 38 47 (.U 36 false 16 36 47 22 50 (.U 35 false 17 35 47 22 50 (.U 37 true 2 26 30 37 46 (.U 3 false 3 45 47 22 50 (.U 32 true 13 20 35 32 46 (.U 48 true 13 20 35 39 48 (.B 33 (.U 44 false 15 33 44 22 48 (.U 21 false 21 33 47 22 50 (.U 31 true 2 20 21 31 41 (.L 2 20 21 39 44 false)))) (.U 21 true 2 20 21 33 43 (.U 34 true 2 33 34 19 42 (.U 44 true 3 25 29 33 44 (.U 9 false 9 23 34 0 21 (.U 31 true 9 26 36 31 46 (.U 18 false 12 18 34 0 21 (.L 21 23 44 22 48 true)))))))))))))))))))))) (.U 9 true 9 17 27 24 41 (.U 34 true 13 17 34 19 42 (.U 35 true 13 20 35 17 43 (.U 40 true 17 20 40 13 43 (.U 44 true 20 20 41 17 44 (.U 33 false 33 35 50 22 52 (.U 6 false 0 7 9 9 6 (.U 36 false 0 10 12 34 36 (.L 0 34 35 23 44 true))))))))))))))))) (.U 38 true 13 26 42 38 50 (.U 41 true 20 20 41 39 50 (.U 45 true 24 24 45 26 50 (.U 47 false 10 10 23 41 47 (.U 49 false 10 10 23 45 49 (.U 29 true 13 13 29 39 47 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 38 41 51 10 52 true)))))))))))))))) (.U 1 true 16 16 39 1 26 (.U 2 true 16 16 39 2 27 (.U 28 true 16 16 39 4 28 (.U 40 true 16 16 39 13 40 (.U 41 true 16 16 39 14 41 (.U 45 true 16 16 39 25 45 (.U 5 false 0 10 12 2 5 (.U 42 false 0 10 12 40 42 (.U 43 false 0 40 41 11 43 (.U 47 false 0 40 41 23 47 (.U 29 true 4 24 29 39 47 (.U 44 true 5 39 42 16 44 (.U 6 false 6 22 29 22 41 (.U 8 true 8 16 25 27 42 (.U 9 true 9 16 26 26 43 (.U 19 false 9 19 28 10 29 (.U 20 false 9 20 29 22 41 (.U 34 false 9 23 34 8 29 (.U 33 false 9 33 40 0 29 (.U 48 false 9 40 44 22 48 (.U 35 false 10 10 23 35 44 (.U 49 false 10 10 23 45 49 (.U 17 false 10 28 41 17 44 (.L 13 17 34 19 42 false))))))))))))))))))))))))))) (.B 43 (.B 41 (.U 40 false 0 40 41 11 43 (.U 28 false 10 28 41 11 43 (.U 46 true 13 23 40 25 46 (.U 15 false 15 22 41 11 43 (.U 20 false 20 20 41 11 43 (.U 1 true 1 23 26 1 15 (.U 42 true 4 23 28 23 42 (.U 29 false 10 29 42 10 43 (.U 47 false 10 41 46 10 47 (.U 39 true 13 13 29 39 47 (.U 44 true 13 23 40 20 44 (.U 5 false 5 39 42 10 43 (.U 38 false 10 22 38 10 39 (.U 21 false 11 22 39 21 44 (.U 50 false 11 22 39 41 50 (.U 45 false 12 39 45 1 41 (.U 49 true 13 23 40 38 49 (.L 13 38 45 26 50 false)))))))))))))))))) (.U 1 true 1 23 26 25 41 (.U 47 true 14 23 41 23 47 (.U 30 false 10 30 43 22 47 (.U 29 false 11 29 43 22 47 (.B 16 (.U 20 false 0 10 12 16 20 (.B 42 (.U 40 false 0 10 12 40 42 (.U 50 false 10 42 47 22 50 (.U 28 false 11 28 42 10 43 (.U 44 true 13 23 40 20 44 (.U 46 true 13 23 40 25 46 (.U 39 true 14 23 41 39 50 (.U 15 false 16 16 39 15 43 (.U 21 false 16 16 39 21 44 (.U 35 false 16 35 46 10 47 (.U 45 true 23 25 45 26 50 (.U 3 false 0 0 3 45 43 (.U 2 false 2 45 46 10 47 (.U 5 false 5 39 42 10 43 (.U 6 false 6 39 43 22 47 (.U 38 false 10 22 38 10 39 (.U 49 false 11 45 49 0 46 (.U 8 true 13 23 40 8 35 (.L 13 23 40 38 49 false)))))))))))))))))) (.U 2 true 2 23 27 25 42 (.U 40 false 2 40 43 22 47 (.U 28 true 4 23 28 23 42 (.U 7 true 7 20 27 25 42 (.U 36 false 7 28 36 16 43 (.U 35 false 7 35 43 22 47 (.U 24 false 10 11 24 28 43 (.U 44 true 13 20 35 23 44 (.U 8 true 13 23 40 8 35 (.U 46 true 13 23 40 25 46 (.U 39 false 16 16 39 28 46 (.U 50 true 20 20 41 39 50 (.U 52 false 22 43 50 22 52 (.U 49 true 26 39 49 25 52 (.U 5 false 0 10 12 2 5 (.L 0 10 12 49 50 true)))))))))))))))))) (.U 8 true 8 16 25 26 41 (.U 9 true 9 16 26 13 30 (.U 34 false 9 34 43 22 47 (.U 36 true 13 13 29 16 36 (.U 39 true 16 16 39 14 41 (.U 6 false 6 39 43 22 47 (.U 15 false 9 9 15 39 43 (.U 38 false 10 22 38 10 39 (.U 46 true 13 13 29 38 46 (.U 2 true 2 2 6 38 30 (.U 40 false 2 40 43 22 47 (.U 45 false 2 45 46 10 47 (.U 28 false 11 22 39 28 46 (.U 49 true 13 23 40 38 49 (.U 50 true 13 38 45 26 50 (.U 52 false 22 43 50 22 52 (.U 5 false 0 10 12 2 5 (.L 0 10 12 49 50 true)))))))))))))))))))))))) (.U 1 true 1 23 26 26 43 (.U 29 true 13 13 29 23 43 (.U 40 true 13 23 40 13 43 (.U 42 false 0 10 12 40 42 (.U 2 true 2 23 27 25 42 (.U 39 false 2 39 40 0 29 (.U 28 true 4 23 28 23 42 (.U 5 false 5 22 28 10 29 (.U 24 false 12 24 40 0 29 (.B 16 (.U 20 false 0 10 12 16 20 (.U 7 true 7 20 27 25 42 (.B 50 (.U 49 false 0 10 12 49 50 (.U 45 true 23 25 45 23 49 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 46 false 10 46 50 22 52 (.B 6 (.U 3 false 0 0 3 12 6 (.U 9 false 0 7 9 9 6 (.U 15 false 2 2 6 22 15 (.U 37 false 2 2 6 37 29 (.U 30 true 4 25 30 37 46 (.L 6 22 29 10 30 true)))))) (.B 34 (.U 36 false 0 10 12 34 36 (.U 33 false 2 33 34 7 28 (.U 31 true 5 33 36 31 46 (.U 18 false 12 18 34 7 28 (.U 21 true 4 18 21 33 43 (.U 8 true 8 18 26 20 36 (.B 32 (.U 3 false 3 32 34 0 21 (.B 41 (.U 44 false 7 41 44 31 50 (.U 47 false 11 41 47 22 50 (.U 35 true 13 20 35 23 44 (.U 38 false 38 41 51 10 52 (.U 30 true 4 25 30 38 47 (.U 48 true 5 33 36 38 48 (.U 17 false 17 41 48 31 52 (.L 30 32 48 31 52 true)))))))) (.U 47 true 14 23 41 23 47 (.U 48 true 14 23 41 33 48 (.U 30 false 30 32 48 31 52 (.U 37 true 4 25 30 37 46 (.B 17 (.U 44 false 17 29 44 22 48 (.U 35 false 17 35 47 22 50 (.L 13 20 35 23 44 false))) (.U 9 true 9 17 27 24 41 (.U 19 false 9 19 28 10 29 (.U 44 false 9 40 44 22 48 (.U 35 true 13 20 35 17 43 (.L 14 23 41 17 44 false)))))))))))) (.U 35 true 5 32 35 32 46 (.U 47 true 5 33 36 32 47 (.U 48 true 5 39 42 32 48 (.U 44 false 11 35 44 22 48 (.U 41 false 11 41 47 22 50 (.U 17 true 14 23 41 17 44 (.L 17 35 47 22 50 true)))))))))))))) (.U 31 true 4 31 34 20 43 (.U 8 true 8 25 34 20 43 (.U 9 true 9 23 34 20 43 (.U 33 false 9 33 40 0 29 (.U 44 false 9 40 44 31 50 (.U 17 true 13 17 34 20 43 (.U 35 true 13 20 35 23 44 (.U 47 false 17 35 47 22 50 (.U 41 true 20 20 41 23 47 (.U 38 false 38 41 51 10 52 (.U 30 true 4 25 30 38 47 (.U 15 false 9 9 15 22 29 (.U 19 false 9 19 28 10 29 (.U 48 false 17 41 48 31 52 (.U 36 true 5 33 36 38 48 (.U 32 true 5 39 42 32 48 (.L 32 36 50 22 52 true)))))))))))))))))))))))) (.U 38 true 5 39 42 38 50 (.U 46 false 10 22 38 29 46 (.U 49 false 10 22 38 40 49 (.U 37 true 13 27 43 37 50 (.U 41 true 14 23 41 39 50 (.U 45 true 23 25 45 13 46 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 38 41 51 10 52 true)))))))))))) (.U 44 true 5 39 42 16 44 (.U 8 true 8 16 25 27 42 (.U 9 true 9 16 26 26 43 (.U 19 false 9 19 28 10 29 (.U 33 false 9 33 40 0 29 (.U 48 false 9 40 44 22 48 (.U 32 true 13 26 42 32 48 (.U 31 true 13 27 43 31 48 (.U 41 true 14 23 41 33 48 (.U 30 true 16 16 39 5 30 (.U 15 true 16 16 39 15 43 (.U 45 true 16 16 39 25 45 (.U 35 true 16 16 39 35 48 (.U 20 false 20 32 45 1 41 (.U 46 true 25 27 46 16 48 (.U 34 false 0 34 35 32 46 (.U 17 false 0 40 41 17 44 (.U 6 false 2 2 6 22 15 (.U 47 false 2 45 46 10 47 (.U 3 false 3 12 15 22 29 (.U 21 true 3 19 21 33 43 (.U 36 true 5 33 36 16 43 (.U 7 true 7 16 24 7 20 (.L 7 28 36 31 46 true)))))))))))))))))))))))))))))))))))) (.U 1 true 1 22 25 1 14 (.U 40 true 4 22 27 22 40 (.U 42 true 4 22 27 25 42 (.U 7 false 7 7 12 40 42 (.U 33 true 7 22 33 7 25 (.U 9 false 9 33 40 12 42 (.U 24 false 12 24 40 12 42 (.L 0 10 12 40 42 true)))))))))))))))) (.B 23 (.U 13 false 10 10 23 0 13 (.U 24 false 10 10 23 10 24 (.B 7 (.U 19 false 10 10 23 7 19 (.B 43 (.U 29 false 10 10 23 29 43 (.B 26 (.U 1 false 1 23 26 26 43 (.U 18 false 7 10 18 18 26 (.B 41 (.U 47 false 10 10 23 41 47 (.U 39 true 13 13 29 39 47 (.U 22 false 10 10 23 22 39 (.B 40 (.U 42 false 0 40 41 10 42 (.U 11 false 0 40 41 11 43 (.U 50 false 0 40 41 39 50 (.U 34 true 12 18 34 19 42 (.U 28 true 24 28 47 22 50 (.U 9 false 0 7 9 39 34 (.U 46 false 0 26 28 39 46 (.U 15 true 9 9 15 22 29 (.U 20 false 10 10 23 20 34 (.U 27 true 12 27 42 22 46 (.U 38 true 13 13 29 38 46 (.U 14 true 14 24 42 22 46 (.U 16 false 16 16 39 14 41 (.U 21 true 16 21 42 22 46 (.U 36 true 16 36 47 22 50 (.U 45 true 24 24 45 13 46 (.U 3 false 0 0 3 23 14 (.U 25 false 0 25 27 0 15 (.U 17 false 0 26 28 17 36 (.U 35 false 0 34 35 10 36 (.L 1 16 20 20 29 false))))))))))))))))))))) (.U 25 true 1 22 25 24 40 (.U 27 true 1 24 27 22 40 (.U 17 false 7 17 25 26 41 (.U 11 false 10 10 23 11 25 (.U 30 true 12 24 40 1 30 (.U 42 true 12 24 40 12 42 (.U 50 true 13 40 47 22 50 (.U 14 false 14 23 41 10 42 (.U 16 false 16 16 39 41 50 (.U 20 false 20 20 41 10 42 (.U 45 false 23 25 45 26 50 (.U 46 true 24 24 45 13 46 (.U 49 false 26 39 49 0 46 (.U 15 false 0 25 27 0 15 (.L 0 25 27 25 42 true))))))))))))))))))) (.U 27 true 1 24 27 24 41 (.U 34 true 12 18 34 18 41 (.U 22 true 13 13 29 22 41 (.U 45 true 24 24 45 1 41 (.U 3 false 0 0 3 45 43 (.U 20 false 10 10 23 20 34 (.U 39 false 10 10 23 22 39 (.U 49 false 10 10 23 45 49 (.U 47 true 13 13 29 39 47 (.U 15 false 15 23 43 22 47 (.U 50 true 20 20 41 39 50 (.L 22 26 45 26 50 true))))))))))))))) (.U 11 true 11 12 26 12 29 (.U 25 false 10 10 23 11 25 (.B 41 (.U 40 false 0 40 41 11 43 (.U 47 false 10 10 23 41 47 (.U 28 false 10 28 41 11 43 (.U 42 true 12 24 40 12 42 (.U 46 true 12 24 40 25 46 (.U 39 true 13 13 29 39 47 (.U 14 false 14 23 41 10 42 (.U 20 false 20 20 41 10 42 (.U 5 false 5 39 42 10 43 (.U 22 false 10 10 23 22 39 (.U 44 true 12 24 40 20 44 (.U 50 true 13 40 47 22 50 (.U 16 false 16 16 39 41 50 (.U 1 true 1 16 20 16 26 (.U 3 true 3 22 26 12 29 (.U 35 true 5 22 28 16 35 (.U 31 false 7 31 39 41 50 (.U 37 false 7 35 43 37 50 (.U 8 true 8 16 25 13 28 (.U 27 false 8 27 35 23 44 (.U 34 false 8 34 41 10 42 (.U 9 true 9 16 26 12 29 (.L 10 10 23 35 44 true))))))))))))))))))))))) (.U 22 true 13 13 29 22 41 (.U 39 false 10 10 23 22 39 (.U 50 true 12 26 41 39 50 (.U 47 true 13 13 29 39 47 (.U 15 false 15 23 43 22 47 (.U 52 false 22 43 50 22 52 (.U 49 true 26 39 49 25 52 (.U 35 false 7 35 43 22 47 (.U 45 false 10 10 23 45 49 (.U 30 false 10 30 43 22 47 (.U 42 false 10 42 47 22 50 (.U 40 true 12 24 40 12 42 (.U 1 true 12 39 45 1 41 (.U 2 true 12 39 45 2 42 (.U 46 true 12 39 45 13 46 (.U 16 true 16 16 39 25 45 (.U 36 false 16 36 47 22 50 (.U 28 false 23 28 46 10 47 (.U 27 false 2 23 27 22 40 (.L 2 40 43 22 47 true))))))))))))))))))))))))) (.U 28 true 12 13 28 24 43 (.U 40 true 12 24 40 13 43 (.U 42 false 10 10 23 28 42 (.B 26 (.U 29 false 0 26 28 10 29 (.U 18 false 7 10 18 18 26 (.U 34 true 12 18 34 19 42 (.U 9 false 9 23 34 7 28 (.U 20 false 10 10 23 20 34 (.B 35 (.U 16 false 0 26 28 16 35 (.U 36 false 0 34 35 10 36 (.U 44 false 0 34 35 23 44 (.U 1 true 1 16 20 20 29 (.U 15 false 1 23 26 1 15 (.U 27 false 1 23 26 10 27 (.U 4 true 4 24 29 16 36 (.U 31 false 4 31 34 7 28 (.U 8 true 8 19 27 19 36 (.U 25 false 8 25 34 7 28 (.U 22 true 9 9 15 22 29 (.U 32 true 9 9 15 32 36 (.U 38 true 9 9 15 38 42 (.U 39 true 9 9 15 39 43 (.U 17 true 9 17 27 19 36 (.L 9 20 29 16 36 false)))))))))))))))) (.U 16 true 13 20 35 16 42 (.U 17 true 13 20 35 17 43 (.U 36 false 0 26 28 17 36 (.U 1 false 1 23 26 16 34 (.U 27 true 1 24 27 18 35 (.B 25 (.U 15 false 0 25 27 0 15 (.U 11 false 0 25 27 11 28 (.U 22 false 0 25 27 22 40 (.U 14 true 1 12 14 11 15 (.U 2 true 2 13 15 22 29 (.U 33 false 2 33 34 7 28 (.U 3 true 3 12 15 22 29 (.U 32 false 3 32 34 7 28 (.U 41 false 7 17 25 26 41 (.U 46 false 7 17 25 40 46 (.U 8 true 8 11 20 9 15 (.U 21 false 8 25 34 0 21 (.L 8 25 34 7 28 true))))))))))))) (.B 22 (.U 2 false 2 23 27 22 40 (.U 3 false 3 22 26 10 27 (.U 4 false 4 22 27 22 40 (.U 39 false 10 10 23 22 39 (.U 45 true 12 39 45 2 42 (.U 47 true 13 13 29 39 47 (.U 48 true 13 20 35 39 48 (.U 49 false 22 26 45 23 49 (.U 50 false 22 26 45 26 50 (.U 46 false 23 28 46 10 47 (.U 41 false 0 40 41 23 47 (.U 14 true 1 12 14 39 41 (.U 15 true 2 13 15 39 43 (.U 38 true 3 25 29 38 46 (.U 30 false 10 15 30 38 47 (.U 32 true 13 20 35 32 46 (.U 11 true 20 20 41 11 43 (.L 20 20 41 39 50 false)))))))))))))))))) (.U 14 true 1 22 25 1 14 (.U 15 true 9 9 15 22 29 (.U 21 true 9 13 21 22 35 (.U 41 true 9 20 29 22 41 (.U 3 false 10 10 23 3 14 (.U 47 false 10 10 23 41 47 (.U 44 false 10 28 41 17 44 (.U 11 true 11 29 43 22 47 (.U 33 true 13 13 29 33 44 (.U 39 true 13 13 29 39 47 (.U 48 false 14 23 41 33 48 (.U 50 false 14 23 41 39 50 (.U 2 false 16 16 39 2 27 (.U 4 false 16 16 39 4 28 (.L 16 16 39 14 41 true)))))))))))))))))))))))))))) (.U 11 true 11 12 26 26 43 (.U 25 false 10 10 23 11 25 (.B 34 (.U 9 false 9 23 34 7 28 (.U 20 false 10 10 23 20 34 (.U 16 true 9 16 26 26 43 (.B 14 (.U 3 false 0 0 3 23 14 (.U 22 true 3 22 26 26 43 (.U 29 false 10 10 23 14 29 (.U 39 false 10 10 23 22 39 (.U 30 false 10 14 28 11 30 (.U 35 false 10 14 28 16 35 (.U 45 true 12 39 45 3 43 (.U 47 true 13 13 29 39 47 (.U 17 true 13 20 35 17 43 (.U 48 true 13 20 35 39 48 (.U 41 false 14 23 41 23 47 (.U 50 true 20 20 41 39 50 (.U 46 false 23 28 46 10 47 (.U 15 true 3 12 15 39 43 (.U 38 true 3 25 29 38 46 (.U 4 false 4 10 14 11 15 (.U 37 true 4 25 30 37 46 (.U 36 false 7 28 36 38 48 (.U 31 true 9 26 36 31 46 (.U 49 false 10 10 23 45 49 (.U 32 true 13 20 35 32 46 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.B 44 (.U 33 false 15 33 44 22 48 (.U 18 false 18 28 44 22 48 (.U 21 false 21 23 44 22 48 (.U 2 true 2 20 21 33 43 (.U 27 false 2 23 27 0 15 (.L 3 19 21 33 43 false)))))) (.U 21 true 3 19 21 39 44 (.U 33 true 3 25 29 33 44 (.L 21 33 47 22 50 true))))))))))))))))))))))))))) (.B 22 (.U 39 false 10 10 23 22 39 (.U 15 true 9 9 15 39 43 (.B 41 (.U 47 false 0 40 41 23 47 (.U 18 false 7 10 18 34 41 (.U 8 true 8 18 26 26 43 (.U 29 true 9 20 29 39 47 (.U 27 false 0 27 29 22 41 (.U 1 true 1 24 27 25 42 (.U 4 false 4 23 28 10 29 (.U 5 false 5 10 15 22 29 (.U 6 false 6 22 29 22 41 (.U 17 true 9 17 27 25 42 (.U 44 false 10 28 41 17 44 (.U 21 true 4 18 21 39 44 (.B 48 (.U 33 false 0 40 41 33 48 (.U 46 false 10 41 46 16 48 (.U 45 true 12 39 45 13 46 (.U 35 true 13 20 35 33 47 (.U 36 false 0 34 35 10 36 (.U 31 true 5 33 36 31 46 (.U 32 true 5 33 36 32 47 (.U 49 false 10 10 23 45 49 (.U 52 false 17 41 48 31 52 (.U 38 true 25 27 46 38 52 (.U 37 true 26 26 47 37 52 (.U 50 true 26 39 49 12 50 (.U 51 true 26 39 49 24 51 (.L 26 39 49 25 52 false)))))))))))))) (.U 32 true 5 39 42 32 48 (.U 31 true 6 39 43 31 48 (.U 35 true 13 20 35 39 48 (.U 36 false 0 34 35 10 36 (.U 46 false 0 34 35 32 46 (.U 3 false 3 32 34 0 21 (.U 38 true 9 26 36 38 48 (.U 49 false 10 22 38 40 49 (.U 45 true 12 39 45 3 43 (.U 50 true 26 39 49 12 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 30 false 30 38 50 22 52 (.U 33 false 33 35 50 22 52 (.L 38 41 51 10 52 true)))))))))))))))))))))))))))) (.U 1 true 1 12 14 39 41 (.U 8 true 8 9 14 39 41 (.U 50 true 12 26 41 39 50 (.B 4 (.U 3 false 0 0 3 10 4 (.U 5 false 0 1 4 11 5 (.U 6 false 0 4 6 22 15 (.U 27 false 4 22 27 0 15 (.U 29 false 4 23 28 10 29 (.U 30 false 4 23 28 11 30 (.U 35 false 4 23 28 16 35 (.U 31 false 4 31 34 7 28 (.U 17 true 6 31 35 17 43 (.U 48 true 6 31 35 39 48 (.U 21 true 9 13 21 31 41 (.U 47 true 9 20 29 39 47 (.U 45 true 12 39 45 3 43 (.U 36 false 16 36 47 22 50 (.U 44 false 21 23 44 22 48 (.U 33 false 21 33 47 22 50 (.U 46 false 23 28 46 10 47 (.L 3 25 29 33 44 false)))))))))))))))))) (.B 35 (.U 36 false 0 34 35 10 36 (.U 44 false 0 34 35 23 44 (.U 5 false 5 22 28 16 35 (.U 21 true 9 13 21 39 44 (.U 17 true 12 26 41 17 44 (.U 47 false 17 35 47 22 50 (.U 29 true 4 24 29 39 47 (.U 32 true 9 26 36 32 47 (.U 46 false 0 34 35 32 46 (.U 3 false 3 32 34 0 21 (.U 31 true 9 26 36 31 46 (.U 45 true 12 39 45 3 43 (.U 49 false 10 10 23 45 49 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 33 false 33 35 50 22 52 (.U 48 true 12 26 41 33 48 (.L 23 35 48 31 52 true)))))))))))))))))) (.U 17 true 13 20 35 17 43 (.U 48 true 13 20 35 39 48 (.U 46 false 23 28 46 16 48 (.U 45 true 24 24 45 13 46 (.U 49 false 10 10 23 45 49 (.U 32 true 13 20 35 32 46 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 36 false 32 36 50 22 52 (.U 3 false 3 32 34 7 28 (.U 31 true 9 26 36 31 46 (.U 30 false 30 32 48 31 52 (.U 37 true 4 25 30 37 46 (.B 29 (.U 5 false 5 10 15 22 29 (.U 44 false 17 29 44 22 48 (.U 47 false 23 29 47 22 50 (.U 33 false 29 33 48 31 52 (.U 21 true 3 19 21 33 43 (.U 38 true 4 25 30 38 47 (.L 13 20 35 33 47 false))))))) (.U 38 true 3 25 29 38 46 (.U 47 true 3 25 29 39 47 (.B 44 (.U 33 false 15 33 44 22 48 (.U 18 false 18 28 44 22 48 (.U 21 false 21 23 44 22 48 (.U 2 true 2 20 21 33 43 (.U 27 false 2 23 27 0 15 (.L 3 19 21 33 43 false)))))) (.U 21 true 3 19 21 39 44 (.U 33 true 3 25 29 33 44 (.L 21 33 47 22 50 true)))))))))))))))))))))))))))) (.U 1 true 1 22 25 1 14 (.U 3 true 3 22 26 26 43 (.U 32 false 3 32 34 7 28 (.U 21 true 9 13 21 32 42 (.U 46 true 13 26 42 22 46 (.U 48 true 13 26 42 32 48 (.U 47 true 14 25 43 22 47 (.U 39 false 16 16 39 28 46 (.U 35 false 16 35 46 10 47 (.L 23 28 46 10 47 true))))))))))))))) (.U 8 true 8 25 34 19 42 (.U 20 false 10 10 23 8 20 (.U 18 true 12 18 34 19 42 (.U 17 true 13 17 34 19 42 (.B 14 (.U 3 false 0 0 3 23 14 (.U 9 false 0 7 9 18 14 (.U 22 true 3 22 26 26 43 (.U 32 true 3 32 34 19 42 (.U 16 true 9 16 26 16 34 (.U 29 false 10 10 23 14 29 (.U 39 false 10 10 23 22 39 (.U 30 false 10 14 28 11 30 (.U 35 false 10 14 28 16 35 (.U 36 false 10 14 28 17 36 (.U 45 true 12 39 45 3 43 (.U 47 true 13 13 29 39 47 (.U 48 true 13 20 35 39 48 (.U 41 false 14 23 41 23 47 (.U 44 false 18 28 44 22 48 (.U 50 true 20 20 41 39 50 (.U 46 false 23 28 46 10 47 (.U 15 true 3 12 15 39 43 (.U 21 true 3 19 21 39 44 (.U 33 true 3 25 29 33 44 (.U 38 true 3 25 29 38 46 (.U 4 false 4 10 14 11 15 (.U 37 true 4 25 30 37 46 (.U 31 true 4 31 34 12 36 (.U 49 false 10 10 23 45 49 (.L 21 33 47 22 50 true)))))))))))))))))))))))))) (.B 22 (.U 39 false 10 10 23 22 39 (.B 16 (.B 4 (.U 3 false 0 0 3 10 4 (.U 9 false 0 7 9 7 4 (.U 15 true 3 12 15 39 43 (.U 32 true 3 32 34 19 42 (.U 27 false 4 22 27 0 15 (.U 29 false 4 23 28 10 29 (.U 30 false 4 23 28 11 30 (.U 35 false 4 23 28 16 35 (.U 36 false 4 23 28 17 36 (.U 47 true 9 20 29 39 47 (.U 41 false 10 10 23 41 47 (.U 50 true 12 26 41 39 50 (.U 45 true 12 39 45 3 43 (.U 48 true 13 20 35 39 48 (.U 44 false 18 28 44 22 48 (.U 46 false 23 28 46 10 47 (.U 6 false 0 4 6 22 15 (.U 1 true 1 12 14 24 30 (.U 21 true 3 19 21 39 44 (.U 33 true 3 25 29 33 44 (.U 38 true 3 25 29 38 46 (.U 31 true 9 26 36 31 46 (.U 49 false 10 10 23 45 49 (.L 21 33 47 22 50 true)))))))))))))))))))))))) (.U 31 true 4 31 34 19 42 (.B 50 (.U 44 false 18 28 44 31 50 (.B 47 (.U 41 false 0 40 41 23 47 (.U 1 true 1 12 14 39 41 (.U 36 false 16 36 47 22 50 (.U 35 false 17 35 47 22 50 (.U 46 false 23 28 46 10 47 (.U 29 false 23 29 47 22 50 (.U 45 true 24 24 45 13 46 (.U 3 false 3 45 47 22 50 (.U 33 true 4 24 29 33 44 (.U 38 true 4 24 29 38 46 (.U 49 false 10 10 23 45 49 (.U 30 false 10 22 38 30 47 (.U 32 true 13 20 35 32 46 (.U 48 true 13 20 35 39 48 (.U 21 false 21 33 47 22 50 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 2 true 2 20 21 39 44 (.U 27 false 2 23 27 11 28 (.U 15 true 3 12 15 39 43 (.L 3 19 21 39 44 false))))))))))))))))))))) (.U 29 true 4 24 29 39 47 (.U 5 false 5 22 28 10 29 (.B 27 (.U 30 false 0 27 29 10 30 (.U 36 false 0 27 29 16 36 (.U 41 false 0 27 29 22 41 (.U 1 true 1 12 14 24 30 (.U 2 false 2 23 27 11 28 (.U 32 true 2 26 30 32 44 (.U 38 true 2 26 30 38 47 (.U 33 true 2 33 34 12 36 (.U 3 false 3 38 40 0 29 (.U 35 false 7 10 18 27 35 (.U 9 false 7 22 33 9 27 (.U 15 true 9 9 15 39 43 (.U 21 true 9 13 21 39 44 (.U 46 false 10 22 38 29 46 (.U 49 false 10 22 38 40 49 (.U 45 true 12 39 45 2 42 (.U 48 true 13 20 35 39 48 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.L 29 33 48 31 52 true)))))))))))))))))))) (.U 1 true 1 24 27 25 42 (.B 32 (.B 52 (.U 49 false 1 49 50 22 52 (.U 46 false 10 46 50 22 52 (.U 45 true 12 39 45 13 46 (.U 41 false 23 41 50 22 52 (.U 51 true 26 39 49 24 51 (.U 36 false 32 36 50 22 52 (.B 33 (.U 9 false 9 33 40 0 29 (.U 48 false 29 33 48 31 52 (.U 35 false 33 35 50 22 52 (.U 15 true 9 9 15 39 43 (.U 21 true 9 13 21 39 44 (.U 38 true 9 26 36 38 48 (.L 13 20 35 39 48 false))))))) (.U 2 true 2 33 34 12 36 (.U 48 true 12 26 41 33 48 (.U 35 true 13 20 35 33 47 (.L 23 35 48 31 52 true))))))))))) (.U 37 true 20 34 47 37 52 (.U 49 true 26 39 49 25 52 (.U 45 false 10 10 23 45 49 (.U 38 false 10 22 38 40 49 (.U 2 true 12 39 45 2 42 (.U 3 true 12 39 45 3 43 (.U 46 true 12 39 45 13 46 (.U 48 false 23 28 46 16 48 (.U 51 false 23 28 46 37 51 (.U 6 false 1 3 6 37 29 (.U 30 true 4 25 30 38 47 (.U 36 false 7 28 36 31 46 (.U 9 true 9 26 36 38 48 (.U 33 false 9 33 40 0 29 (.U 15 false 10 15 30 37 46 (.U 41 true 12 26 41 33 48 (.U 35 true 13 20 35 33 47 (.L 5 33 36 38 48 false))))))))))))))))))) (.U 3 true 3 32 34 19 42 (.U 38 false 3 38 40 0 29 (.U 30 true 4 25 30 32 44 (.U 48 true 5 39 42 32 48 (.U 6 false 6 22 29 10 30 (.U 36 true 6 32 36 32 47 (.U 46 false 7 28 36 31 46 (.U 45 true 12 39 45 13 46 (.U 35 true 13 20 35 32 46 (.U 52 true 19 34 46 38 52 (.L 23 35 48 31 52 true)))))))))))))))))) (.U 41 true 12 26 41 39 50 (.U 45 true 12 39 45 26 50 (.U 38 true 13 26 42 38 50 (.U 37 true 14 25 43 37 50 (.U 49 true 26 39 49 12 50 (.U 44 false 0 40 41 17 44 (.U 47 false 0 40 41 23 47 (.U 3 false 3 38 40 38 49 (.U 29 true 4 24 29 39 47 (.U 5 false 5 22 28 10 29 (.U 6 false 6 22 29 22 41 (.L 10 10 23 45 49 true))))))))))))))) (.U 1 true 1 16 20 16 26 (.U 9 true 9 16 26 16 34 (.U 27 false 9 17 27 11 28 (.U 44 true 12 27 42 16 44 (.U 35 true 13 20 35 16 42 (.U 2 true 16 16 39 2 27 (.U 41 true 16 16 39 14 41 (.U 15 true 16 16 39 15 43 (.U 45 true 16 16 39 25 45 (.U 48 false 18 28 44 22 48 (.U 46 true 19 34 46 16 48 (.U 47 false 23 28 46 10 47 (.U 4 false 0 7 9 7 4 (.U 6 false 0 7 9 9 6 (.L 0 40 41 17 44 true))))))))))))))))) (.U 1 true 1 22 25 1 14 (.U 3 true 3 22 26 26 43 (.U 46 true 13 26 42 22 46 (.U 47 true 14 25 43 22 47 (.L 23 28 46 10 47 true)))))))))))))))))))) (.U 14 true 7 7 12 12 14 (.U 27 true 7 7 12 24 27 (.U 3 false 10 10 23 3 14 (.U 29 false 10 10 23 14 29 (.U 6 true 7 7 12 3 6 (.U 26 true 7 7 12 26 29 (.U 1 false 1 23 26 10 27 (.B 42 (.U 25 false 0 25 27 25 42 (.U 28 false 0 26 28 23 42 (.U 22 true 1 22 25 13 28 (.U 43 true 3 24 28 24 43 (.U 38 false 6 38 42 10 43 (.U 8 true 7 8 13 25 28 (.U 17 true 7 17 25 13 28 (.U 19 false 8 10 19 17 26 (.U 18 false 8 18 26 10 27 (.U 35 false 8 27 35 17 43 (.U 20 false 10 10 23 8 20 (.U 39 false 10 10 23 22 39 (.U 11 true 11 11 25 13 28 (.U 16 true 12 13 28 16 35 (.U 46 true 12 13 28 39 46 (.U 34 true 12 18 34 7 28 (.U 47 true 13 13 29 39 47 (.U 48 true 13 20 35 39 48 (.U 41 false 14 23 41 10 42 (.U 15 false 15 23 43 22 47 (.U 21 false 16 21 42 10 43 (.U 50 true 20 20 41 39 50 (.U 45 false 22 26 45 26 50 (.U 30 false 22 30 46 10 47 (.U 52 false 22 43 50 22 52 (.L 24 24 45 1 41 false)))))))))))))))))))))))))) (.U 40 true 7 7 12 40 42 (.B 22 (.U 25 false 0 25 27 22 40 (.U 2 false 2 23 27 22 40 (.U 4 false 4 22 27 22 40 (.U 5 true 7 7 12 2 5 (.U 39 false 10 10 23 22 39 (.U 45 true 12 39 45 2 42 (.U 47 true 13 13 29 39 47 (.U 41 false 14 23 41 23 47 (.U 49 false 22 26 45 23 49 (.U 50 false 22 26 45 26 50 (.L 7 7 12 49 50 false))))))))))) (.U 15 true 3 12 15 22 29 (.U 25 true 7 7 12 22 25 (.U 11 false 10 10 23 11 25 (.U 46 false 10 26 40 25 46 (.U 28 true 11 28 42 22 46 (.U 41 true 13 13 29 22 41 (.U 38 true 13 13 29 38 46 (.U 47 false 14 23 41 23 47 (.U 45 true 24 24 45 13 46 (.L 0 25 27 0 15 true))))))))))))))))))))))) (.B 26 (.B 13 (.U 27 false 10 13 26 10 27 (.U 30 false 10 13 26 13 30 (.U 43 false 10 13 26 26 43 (.U 2 true 2 23 27 12 30 (.U 7 true 7 7 12 27 30 (.U 18 false 7 10 18 7 13 (.B 1 (.U 5 false 1 10 13 1 5 (.U 6 false 1 10 13 2 6 (.U 15 false 1 10 13 13 15 (.B 16 (.U 20 false 1 16 20 16 26 (.U 34 false 10 13 26 16 34 (.U 11 true 11 20 34 20 43 (.U 36 true 12 18 34 12 36 (.U 41 true 12 18 34 18 41 (.L 12 18 34 20 43 false)))))) (.U 21 true 5 16 21 16 30 (.U 36 true 15 16 36 16 43 (.U 39 true 16 16 39 5 30 (.U 20 false 1 10 13 20 21 (.U 40 false 1 10 13 39 40 (.U 31 false 7 31 39 1 26 (.U 34 true 12 18 34 20 43 (.U 17 false 13 17 34 0 21 (.U 48 true 15 23 43 31 48 (.U 42 true 17 20 40 12 42 (.U 44 true 17 20 40 20 44 (.U 9 false 0 7 9 39 34 (.U 35 false 0 34 35 10 36 (.U 33 false 1 10 13 33 34 (.U 38 false 1 34 36 38 48 (.U 3 true 3 12 15 31 35 (.U 19 false 3 19 21 39 44 (.U 32 false 3 32 34 0 21 (.U 47 true 5 23 30 38 47 (.L 5 32 35 17 43 false)))))))))))))))))))))))) (.U 24 true 1 24 27 12 30 (.B 22 (.U 14 false 0 22 24 2 14 (.U 20 false 0 22 24 7 20 (.U 25 false 0 22 24 10 25 (.U 29 true 1 12 14 23 29 (.U 15 false 2 13 15 22 29 (.U 38 false 10 22 38 2 26 (.U 40 false 10 26 40 0 29 (.U 11 true 11 11 25 1 14 (.U 34 true 12 18 34 20 43 (.U 41 false 13 13 29 22 41 (.U 47 true 14 23 41 23 47 (.U 17 true 17 20 40 1 30 (.U 19 true 18 19 40 1 30 (.U 46 false 19 34 46 10 47 (.U 45 true 23 25 45 1 41 (.U 42 false 24 24 45 2 42 (.U 50 false 24 24 45 26 50 (.U 52 true 25 27 46 38 52 (.U 37 false 26 26 47 37 52 (.U 49 true 27 38 49 12 50 (.U 6 false 0 11 13 2 6 (.U 33 false 0 11 13 33 34 (.U 16 false 0 16 19 17 26 (.L 0 22 24 19 34 true)))))))))))))))))))))))) (.U 42 true 1 27 30 22 42 (.U 4 true 4 22 27 12 30 (.U 45 false 24 24 45 2 42 (.U 3 false 0 0 3 10 4 (.U 9 false 0 7 9 7 4 (.U 17 true 9 17 27 12 30 (.U 39 true 12 39 45 3 43 (.U 25 true 23 25 45 3 43 (.U 41 false 0 24 26 25 41 (.U 16 false 7 16 24 10 25 (.U 11 false 7 17 25 11 26 (.U 28 false 7 17 25 13 28 (.U 40 false 7 17 25 24 40 (.U 19 true 9 19 28 11 30 (.U 34 true 9 23 34 18 41 (.U 33 true 9 33 40 1 30 (.U 35 false 10 13 26 19 35 (.U 21 false 13 17 34 0 21 (.L 13 17 34 19 42 true)))))))))))))))))))))))))))) (.B 40 (.U 29 false 10 26 40 0 29 (.U 43 true 13 13 29 23 43 (.U 24 false 0 24 26 26 43 (.B 7 (.U 18 false 7 10 18 18 26 (.U 19 false 7 19 26 26 43 (.B 41 (.U 42 false 0 40 41 10 42 (.U 11 false 0 40 41 11 43 (.U 28 true 12 13 28 23 42 (.U 34 true 12 18 34 19 42 (.B 16 (.U 35 false 0 26 28 16 35 (.U 36 false 7 28 36 16 43 (.U 9 false 9 16 26 16 34 (.U 27 true 11 13 27 18 35 (.B 20 (.U 17 false 0 17 20 16 26 (.U 1 false 1 16 20 16 26 (.U 15 false 7 20 27 0 15 (.U 22 false 7 20 27 22 40 (.L 9 9 15 22 29 false))))) (.U 8 true 8 11 20 20 29 (.U 25 false 8 16 25 26 41 (.U 44 true 13 20 35 23 44 (.U 17 false 0 40 41 17 44 (.B 39 (.U 46 false 0 26 28 39 46 (.U 50 false 0 40 41 39 50 (.U 38 true 9 20 29 38 46 (.U 22 false 10 22 38 10 39 (.U 49 false 10 26 40 38 49 (.U 52 true 11 11 25 49 52 (.U 45 true 11 45 49 12 50 (.U 32 true 13 20 35 32 46 (.U 14 true 14 24 42 22 46 (.U 1 false 16 16 39 1 26 (.U 2 false 16 16 39 2 27 (.U 4 false 16 16 39 4 28 (.L 16 16 39 14 41 true))))))))))))) (.U 47 true 9 20 29 39 47 (.U 46 false 10 41 46 10 47 (.U 45 true 11 11 25 39 45 (.U 38 true 13 13 29 38 46 (.U 32 true 13 20 35 32 46 (.U 48 true 13 20 35 39 48 (.U 3 false 0 0 3 38 27 (.U 33 false 0 40 41 33 48 (.U 14 true 3 11 14 23 29 (.U 22 false 7 41 44 22 48 (.U 15 true 9 9 15 22 29 (.U 21 true 9 13 21 22 35 (.U 30 false 10 15 30 32 44 (.U 49 false 10 26 40 38 49 (.U 52 true 11 11 25 49 52 (.U 5 true 11 22 39 5 30 (.U 37 false 26 26 47 37 52 (.U 51 false 38 41 51 10 52 (.U 4 true 4 25 30 22 42 (.U 31 false 4 31 34 0 21 (.L 22 30 46 37 51 false))))))))))))))))))))))))))))))) (.U 36 true 13 13 29 16 36 (.U 17 false 0 26 28 17 36 (.U 35 false 0 34 35 10 36 (.U 27 true 11 13 27 18 35 (.U 20 true 13 20 35 16 42 (.U 14 true 14 17 35 16 42 (.U 15 false 7 20 27 0 15 (.U 22 false 7 20 27 22 40 (.U 9 true 9 9 15 22 29 (.U 44 false 10 26 40 20 44 (.U 48 true 11 35 44 22 48 (.U 33 true 13 13 29 33 44 (.U 21 true 16 21 42 16 44 (.L 20 20 41 33 48 true))))))))))))))))))) (.U 34 true 12 18 34 18 41 (.U 22 true 13 13 29 22 41 (.U 3 false 3 22 26 26 43 (.B 20 (.U 9 false 0 7 9 22 20 (.U 17 false 0 17 20 34 43 (.U 27 false 7 20 27 22 40 (.U 33 false 7 22 33 0 20 (.U 8 true 8 19 27 24 41 (.U 25 false 8 25 34 20 43 (.U 30 true 9 17 27 12 30 (.U 35 true 9 17 27 18 35 (.U 36 true 9 17 27 19 36 (.L 9 17 27 24 41 false)))))))))) (.U 47 true 20 20 41 23 47 (.U 50 false 26 26 47 22 50 (.U 2 false 2 40 43 22 47 (.U 35 false 7 35 43 22 47 (.U 9 false 9 34 43 22 47 (.U 30 false 10 30 43 22 47 (.U 44 true 13 20 35 23 44 (.U 39 true 20 20 41 39 50 (.U 27 true 2 23 27 12 30 (.U 4 false 4 22 27 22 40 (.U 6 false 6 39 43 22 47 (.U 38 false 10 22 38 10 39 (.U 46 true 13 13 29 38 46 (.U 25 false 25 27 46 10 47 (.U 49 false 26 39 49 0 46 (.U 28 false 0 26 28 39 46 (.U 1 true 1 3 6 38 30 (.U 42 false 1 40 42 10 43 (.U 37 true 2 2 6 37 29 (.L 2 2 6 38 30 false))))))))))))))))))))))))))) (.U 14 true 7 7 12 12 14 (.U 27 true 7 7 12 24 27 (.B 22 (.U 25 false 0 25 27 22 40 (.U 3 false 3 22 26 10 27 (.U 4 false 4 22 27 22 40 (.U 6 true 7 7 12 3 6 (.B 16 (.U 9 false 9 16 26 10 27 (.B 39 (.U 47 false 6 39 43 22 47 (.U 38 false 10 22 38 10 39 (.U 46 true 13 13 29 38 46 (.U 1 false 16 16 39 1 26 (.U 2 false 16 16 39 2 27 (.U 41 false 16 16 39 14 41 (.U 15 false 16 16 39 15 43 (.U 28 false 16 16 39 28 46 (.U 20 true 20 20 41 23 47 (.U 45 true 23 25 45 1 41 (.U 49 false 26 39 49 0 46 (.U 19 false 0 16 19 10 20 (.U 17 false 0 17 20 16 26 (.U 5 true 1 2 5 38 29 (.U 37 true 2 13 15 37 41 (.U 42 true 2 13 15 38 42 (.U 36 true 2 25 28 17 36 (.U 30 true 4 25 30 38 47 (.U 21 false 5 16 21 16 30 (.U 33 false 5 33 36 16 43 (.L 5 39 42 10 43 true))))))))))))))))))))) (.U 47 true 3 25 29 39 47 (.U 30 false 10 30 43 22 47 (.U 50 false 26 26 47 22 50 (.U 2 false 2 40 43 22 47 (.U 5 true 7 7 12 2 5 (.U 49 true 7 7 12 49 50 (.U 38 false 10 22 38 40 49 (.U 46 true 13 13 29 38 46 (.U 35 false 16 35 46 10 47 (.U 41 false 10 41 46 10 47 (.U 20 true 20 20 41 39 50 (.U 19 false 0 16 19 10 20 (.U 17 false 0 17 20 16 26 (.U 1 false 1 16 20 16 26 (.U 15 true 7 17 25 3 15 (.U 28 true 7 17 25 13 28 (.U 45 true 7 17 25 39 45 (.U 31 true 7 31 39 41 50 (.U 33 false 10 16 33 0 20 (.U 44 false 10 26 40 20 44 (.U 11 false 11 45 49 0 46 (.L 13 13 29 33 44 false)))))))))))))))))))))))) (.U 36 true 3 25 29 16 36 (.U 20 true 7 7 12 16 20 (.U 15 true 7 16 24 4 15 (.U 44 false 10 26 40 20 44 (.U 33 true 13 13 29 33 44 (.U 17 false 0 17 20 17 27 (.U 2 false 2 2 6 22 15 (.U 5 true 7 7 12 2 5 (.U 28 true 7 17 25 13 28 (.U 32 false 5 10 15 32 36 (.U 39 false 5 10 15 39 43 (.U 45 true 7 17 25 39 45 (.U 47 true 13 13 29 39 47 (.U 21 true 16 16 39 21 44 (.U 50 false 21 33 47 22 50 (.U 30 true 4 25 30 32 44 (.U 11 false 5 22 28 11 30 (.U 49 true 7 7 12 49 50 (.U 42 false 10 15 30 22 42 (.U 38 false 10 15 30 38 47 (.U 1 false 10 26 40 1 30 (.L 10 30 43 22 47 true))))))))))))))))))))))))))) (.U 25 true 7 7 12 22 25 (.U 46 false 10 26 40 25 46 (.U 11 false 11 11 25 11 26 (.U 41 true 13 13 29 22 41 (.U 38 true 13 13 29 38 46 (.U 45 true 24 24 45 13 46 (.U 3 false 0 0 3 38 27 (.U 15 false 0 25 27 0 15 (.U 42 false 0 25 27 25 42 (.U 2 true 2 13 15 22 29 (.L 3 12 15 22 29 false)))))))))))))))))) (.U 42 true 13 23 40 12 42 (.U 43 true 13 23 40 13 43 (.U 24 false 0 24 26 26 43 (.U 29 false 10 29 42 10 43 (.B 16 (.U 9 false 9 16 26 26 43 (.U 21 false 16 21 42 10 43 (.B 20 (.U 19 false 0 16 19 10 20 (.U 17 false 0 17 20 16 26 (.U 1 false 1 16 20 16 26 (.U 33 false 10 16 33 0 20 (.U 30 true 12 24 40 1 30 (.U 44 true 13 13 29 33 44 (.U 41 false 20 20 41 10 42 (.U 45 true 24 24 45 1 41 (.U 3 false 0 0 3 45 43 (.U 14 true 1 12 14 17 21 (.U 27 true 1 24 27 24 41 (.U 31 true 3 19 21 31 41 (.U 48 false 10 30 43 31 48 (.U 22 true 13 13 29 22 41 (.U 50 false 16 30 44 31 50 (.U 2 false 22 26 45 2 42 (.U 25 false 0 25 27 25 42 (.U 7 true 7 17 25 24 40 (.U 15 false 7 20 27 0 15 (.U 37 true 9 9 15 37 41 (.U 46 true 9 33 40 25 46 (.U 47 false 10 30 43 22 47 (.U 11 true 11 11 25 3 15 (.U 34 false 11 20 34 20 43 (.U 28 false 11 28 42 10 43 (.U 49 false 11 45 49 0 46 (.U 36 true 12 13 28 17 36 (.U 18 true 12 18 34 18 41 (.U 38 true 12 24 40 38 49 (.U 39 true 13 13 29 39 47 (.U 8 true 13 17 34 8 29 (.L 14 18 36 16 43 true)))))))))))))))))))))))))))))))) (.U 44 true 12 24 40 20 44 (.B 8 (.U 18 false 8 18 26 26 43 (.B 41 (.U 25 false 8 16 25 26 41 (.U 34 false 8 34 41 10 42 (.U 36 true 9 23 34 12 36 (.U 28 false 10 28 41 10 42 (.U 11 true 11 11 25 13 28 (.U 7 true 12 18 34 7 28 (.U 46 true 12 24 40 25 46 (.U 15 false 15 16 36 16 43 (.U 19 false 7 19 26 26 43 (.U 22 true 9 9 15 22 29 (.U 48 false 10 36 44 22 48 (.U 47 false 10 41 46 10 47 (.U 39 true 13 13 29 39 47 (.U 1 false 16 16 39 1 26 (.U 14 false 16 16 39 14 41 (.U 50 false 16 16 39 41 50 (.U 30 true 18 19 40 1 30 (.U 49 false 26 39 49 0 46 (.U 32 true 32 34 49 1 47 (.U 17 true 1 12 14 17 21 (.L 1 12 14 23 29 false))))))))))))))))))))) (.U 31 true 9 13 21 31 41 (.U 22 true 9 20 29 22 41 (.U 34 true 9 23 34 18 41 (.U 47 true 20 20 41 23 47 (.U 50 false 26 26 47 22 50 (.U 19 false 0 16 19 34 42 (.U 35 false 0 34 35 16 42 (.U 3 false 3 22 26 16 34 (.U 30 false 10 30 43 22 47 (.U 1 true 12 24 40 1 30 (.U 39 false 16 16 39 1 26 (.L 20 20 41 39 50 false)))))))))))))) (.U 7 true 7 8 13 20 21 (.U 18 false 7 10 18 18 26 (.U 19 false 7 19 26 26 43 (.U 14 true 8 9 14 23 29 (.U 11 true 8 11 20 13 21 (.U 27 true 8 19 27 8 21 (.U 34 true 9 23 34 8 29 (.U 25 false 11 11 25 11 26 (.U 28 false 11 28 42 10 43 (.U 35 true 12 24 40 8 35 (.U 46 true 12 24 40 25 46 (.U 17 false 14 17 35 16 42 (.U 47 false 16 35 46 10 47 (.U 48 false 16 35 46 16 48 (.U 41 true 20 20 41 23 47 (.U 36 false 0 34 35 10 36 (.L 0 34 35 16 42 true)))))))))))))))))))))) (.U 36 true 13 13 29 16 36 (.U 39 true 16 16 39 13 40 (.U 5 false 5 39 42 10 43 (.B 7 (.U 18 false 7 10 18 18 26 (.U 19 false 7 19 26 26 43 (.B 46 (.U 28 false 0 26 28 39 46 (.U 35 true 12 13 28 16 35 (.U 49 false 26 39 49 0 46 (.U 34 false 0 34 35 10 36 (.U 8 true 12 18 34 8 29 (.U 41 true 12 18 34 18 41 (.U 38 true 12 24 40 38 49 (.U 20 false 20 20 41 10 42 (.U 45 true 24 24 45 23 49 (.U 3 false 0 0 3 45 43 (.U 1 true 1 16 20 19 28 (.U 6 false 6 38 42 10 43 (.U 31 false 7 31 39 1 26 (.U 27 false 8 27 35 10 36 (.U 22 false 10 22 38 10 39 (.U 47 false 10 41 46 10 47 (.U 52 false 10 41 46 38 52 (.U 11 true 11 13 27 11 28 (.U 44 true 12 24 40 20 44 (.U 50 true 13 40 47 22 50 (.U 37 true 13 40 47 37 52 (.U 48 true 20 40 48 31 52 (.U 2 true 2 23 27 22 40 (.U 30 false 2 26 30 37 46 (.U 51 false 2 45 46 37 51 (.U 15 true 3 12 15 22 29 (.U 21 true 3 19 21 16 30 (.U 4 true 4 22 27 12 30 (.U 14 false 7 14 21 39 44 (.L 7 35 43 37 50 true)))))))))))))))))))))))))))))) (.U 25 true 12 24 40 25 46 (.U 48 true 12 40 46 16 48 (.U 38 true 13 13 29 38 46 (.U 45 true 24 24 45 13 46 (.U 3 false 0 0 3 45 43 (.U 27 false 0 25 27 25 42 (.U 6 false 6 38 42 10 43 (.U 17 false 7 17 25 39 45 (.U 28 false 7 28 36 38 48 (.U 31 false 7 31 39 25 45 (.U 9 false 9 26 36 38 48 (.U 21 false 10 21 36 38 48 (.U 22 false 10 22 38 0 25 (.U 11 false 11 11 25 11 26 (.U 8 true 11 13 27 8 21 (.L 11 13 27 11 28 false))))))))))))))))))) (.U 2 true 7 7 12 2 5 (.U 14 true 7 7 12 12 14 (.U 20 true 7 7 12 16 20 (.U 27 true 7 7 12 24 27 (.U 25 true 7 16 24 25 40 (.U 11 false 11 11 25 11 26 (.U 41 false 20 20 41 10 42 (.U 17 false 0 17 20 17 27 (.U 15 false 0 25 27 0 15 (.U 19 false 0 25 27 19 36 (.L 0 25 27 25 42 true)))))))))))))))))))))) (.U 7 true 7 7 12 23 26 (.B 11 (.B 20 (.U 18 false 7 10 18 11 20 (.U 19 false 7 11 19 10 20 (.U 24 false 10 11 24 7 20 (.B 34 (.U 21 false 11 20 34 0 21 (.U 28 false 11 20 34 7 28 (.U 43 false 11 20 34 20 43 (.U 13 true 12 13 28 24 43 (.U 15 false 0 11 13 13 15 (.U 33 false 0 11 13 33 34 (.U 1 true 1 23 26 1 15 (.U 3 true 3 19 21 33 43 (.U 4 true 4 18 21 33 43 (.U 8 true 8 18 26 26 43 (.U 9 true 9 19 28 24 43 (.U 29 false 11 20 34 8 29 (.L 0 0 3 10 4 true))))))))))))) (.U 36 true 12 18 34 12 36 (.U 41 true 12 18 34 18 41 (.U 42 true 12 18 34 19 42 (.L 20 20 41 10 42 true)))))))) (.B 1 (.B 13 (.U 5 false 0 11 13 1 5 (.U 15 false 0 11 13 13 15 (.U 18 false 7 10 18 7 13 (.B 25 (.U 28 false 0 11 13 25 28 (.U 24 false 10 11 24 10 25 (.U 14 false 11 11 25 1 14 (.B 43 (.U 40 false 0 11 13 40 43 (.U 42 true 12 24 40 12 42 (.U 44 true 12 24 40 20 44 (.U 27 false 0 25 27 25 42 (.U 29 false 10 29 42 10 43 (.U 8 true 8 18 26 12 29 (.B 34 (.U 33 false 0 11 13 33 34 (.U 19 false 7 11 19 34 42 (.U 21 false 8 25 34 0 21 (.U 41 false 8 34 41 10 42 (.U 47 true 12 26 41 23 47 (.U 48 true 12 26 41 33 48 (.U 22 false 13 34 44 22 48 (.U 2 true 2 23 27 22 40 (.U 3 true 3 12 15 22 29 (.U 4 true 4 22 27 22 40 (.U 6 true 6 22 29 22 41 (.U 38 false 6 38 42 10 43 (.L 7 8 13 2 6 true))))))))))))) (.U 36 true 12 18 34 12 36 (.U 41 true 12 18 34 18 41 (.B 22 (.U 33 false 7 22 33 7 25 (.U 48 false 7 41 44 22 48 (.U 38 false 10 22 38 0 25 (.U 49 true 12 24 40 38 49 (.U 52 false 1 22 25 49 52 (.U 46 true 12 40 46 38 52 (.U 31 true 20 40 48 31 52 (.U 45 false 0 11 13 45 46 (.U 50 false 7 41 44 31 50 (.U 21 false 10 21 36 31 46 (.U 47 false 10 41 46 10 47 (.U 39 true 12 39 45 26 50 (.U 19 true 19 33 45 26 50 (.U 32 true 20 32 45 26 50 (.U 37 true 20 34 47 37 52 (.L 24 24 45 26 50 false)))))))))))))))) (.U 2 true 2 23 27 22 40 (.U 3 true 3 12 15 22 29 (.U 4 true 4 22 27 22 40 (.U 6 false 7 8 13 2 6 (.U 9 true 9 9 15 22 29 (.L 0 0 3 10 4 true)))))))))))))))) (.U 3 true 3 24 28 24 43 (.U 4 true 4 23 28 24 43 (.U 22 true 5 22 28 24 43 (.U 33 false 7 22 33 7 25 (.U 8 true 8 18 26 26 43 (.U 38 false 10 22 38 0 25 (.U 34 true 12 18 34 20 43 (.L 0 0 3 10 4 true)))))))))))) (.B 34 (.U 33 false 0 11 13 33 34 (.B 41 (.B 43 (.U 40 false 0 11 13 40 43 (.U 8 false 8 34 41 11 43 (.U 28 false 10 28 41 11 43 (.U 29 true 8 18 26 12 29 (.U 36 true 8 18 26 20 36 (.U 42 false 10 29 42 10 43 (.U 24 true 12 24 40 12 42 (.U 30 false 13 13 29 10 30 (.U 16 false 13 13 29 16 36 (.U 22 false 13 13 29 22 41 (.U 39 true 16 16 39 5 30 (.U 17 true 17 20 40 12 42 (.U 19 true 18 19 40 12 42 (.U 45 false 24 24 45 1 41 (.U 9 false 0 7 9 39 34 (.U 14 false 0 13 14 39 41 (.U 35 false 0 34 35 10 36 (.U 27 false 1 24 27 19 36 (.U 2 true 2 23 27 12 30 (.U 4 true 4 22 27 12 30 (.U 47 false 4 24 29 39 47 (.U 21 true 5 16 21 16 30 (.L 5 22 28 16 35 false))))))))))))))))))))))) (.U 8 true 8 18 26 26 43 (.U 42 false 8 34 41 10 42 (.B 39 (.U 9 false 0 7 9 39 34 (.U 40 false 0 11 13 39 40 (.U 14 false 0 13 14 39 41 (.U 50 false 8 34 41 39 50 (.U 38 true 9 9 15 38 42 (.U 16 true 9 16 26 26 43 (.U 29 true 9 20 29 23 43 (.L 9 33 40 12 42 false)))))))) (.U 3 true 3 12 15 39 43 (.U 9 true 9 9 15 39 43 (.U 16 true 16 16 39 15 43 (.U 4 false 0 0 3 10 4 (.U 6 false 0 7 9 9 6 (.U 21 true 4 18 21 33 43 (.U 28 true 4 23 28 23 42 (.U 30 false 9 13 21 16 30 (.U 31 false 9 13 21 31 41 (.U 27 false 11 13 27 8 21 (.U 17 false 13 17 34 0 21 (.U 48 true 15 23 43 31 48 (.U 40 true 17 20 40 12 42 (.U 2 true 2 23 27 12 30 (.U 32 false 3 32 34 0 21 (.U 22 true 4 22 27 12 30 (.U 44 true 4 25 30 32 44 (.U 35 true 5 32 35 17 43 (.U 14 false 7 14 21 22 35 (.L 7 41 44 22 48 true)))))))))))))))))))))))) (.U 8 true 8 18 26 25 41 (.U 47 true 12 26 41 23 47 (.U 48 true 12 26 41 33 48 (.B 39 (.U 9 false 0 7 9 39 34 (.U 40 false 0 11 13 39 40 (.U 35 false 0 34 35 39 48 (.U 31 true 9 9 15 31 35 (.U 37 true 9 9 15 37 41 (.U 16 true 9 16 26 25 41 (.U 42 true 9 33 40 12 42 (.U 44 true 9 33 40 20 44 (.U 46 true 9 33 40 25 46 (.U 29 false 10 29 42 16 44 (.U 52 false 10 42 47 37 52 (.U 28 false 11 28 42 16 44 (.U 22 false 13 34 44 22 48 (.U 50 false 13 34 44 31 50 (.U 21 false 16 16 39 21 44 (.U 19 false 19 34 46 10 47 (.U 45 true 22 26 45 26 50 (.U 43 true 22 43 50 22 52 (.L 23 41 50 22 52 false))))))))))))))))))) (.U 50 true 12 26 41 39 50 (.B 43 (.U 40 false 0 11 13 40 43 (.B 42 (.U 19 false 7 11 19 34 42 (.U 29 false 10 29 42 10 43 (.U 22 false 10 42 47 22 50 (.U 28 false 11 28 42 10 43 (.U 44 true 18 19 40 20 44 (.U 46 true 18 19 40 25 46 (.U 45 false 0 11 13 45 46 (.U 3 true 3 12 15 22 29 (.U 6 true 6 22 29 22 41 (.U 38 false 6 38 42 10 43 (.U 2 false 7 8 13 2 6 (.U 9 true 9 9 15 22 29 (.U 31 false 9 34 43 31 48 (.U 37 false 9 34 43 37 50 (.U 49 true 12 39 45 23 49 (.U 16 true 16 16 39 25 45 (.U 21 false 16 21 42 10 43 (.U 35 false 16 35 46 10 47 (.U 32 false 32 34 49 0 46 (.U 4 false 0 0 3 10 4 (.L 0 7 9 9 6 true))))))))))))))))))))) (.U 2 true 2 39 40 12 42 (.U 6 false 7 8 13 2 6 (.U 9 true 9 33 40 12 42 (.U 22 false 9 34 43 22 47 (.U 31 false 9 34 43 31 48 (.U 37 false 9 34 43 37 50 (.U 24 true 12 24 40 12 42 (.U 17 true 17 20 40 12 42 (.U 19 true 18 19 40 12 42 (.U 46 false 19 34 46 10 47 (.U 4 false 0 7 9 7 4 (.U 16 false 0 16 19 24 34 (.U 35 false 0 34 35 17 43 (.U 3 true 3 12 15 31 35 (.U 28 false 3 24 28 24 43 (.U 21 true 4 18 21 22 35 (.U 27 true 4 22 27 18 35 (.L 4 23 28 16 35 false)))))))))))))))))))) (.U 3 true 3 12 15 39 43 (.U 9 true 9 9 15 39 43 (.U 16 true 16 16 39 15 43 (.U 4 false 0 0 3 10 4 (.U 6 false 0 7 9 9 6 (.U 21 true 4 18 21 33 43 (.U 30 false 9 13 21 16 30 (.U 27 false 11 13 27 8 21 (.U 17 false 13 17 34 0 21 (.U 44 true 20 20 41 17 44 (.U 2 true 2 23 27 12 30 (.U 32 false 3 32 34 0 21 (.U 22 true 4 22 27 12 30 (.U 35 true 5 32 35 17 43 (.U 14 false 7 14 21 22 35 (.L 9 13 21 22 35 true)))))))))))))))))))))))) (.U 36 true 12 18 34 12 36 (.U 41 true 12 18 34 18 41 (.U 43 true 12 18 34 20 43 (.U 40 false 0 11 13 40 43 (.U 28 false 10 28 41 11 43 (.B 42 (.U 29 false 10 29 42 10 43 (.U 8 true 12 18 34 8 29 (.B 27 (.U 24 false 1 24 27 24 41 (.U 19 false 7 11 19 27 36 (.U 35 false 8 27 35 10 36 (.U 21 false 11 13 27 8 21 (.U 44 true 12 24 40 20 44 (.U 46 true 12 24 40 25 46 (.U 45 false 0 11 13 45 46 (.U 47 false 10 41 46 10 47 (.U 49 true 23 25 45 23 49 (.U 50 true 23 25 45 26 50 (.U 38 false 27 38 49 0 46 (.U 30 true 5 23 30 38 47 (.U 31 false 7 41 44 31 50 (.U 9 true 9 9 15 31 35 (.U 37 false 10 30 43 37 50 (.U 52 true 20 34 47 37 52 (.U 22 false 22 43 50 22 52 (.U 4 false 0 7 9 7 4 (.U 6 false 0 7 9 9 6 (.U 33 false 0 7 9 33 27 (.U 32 false 1 27 30 32 44 (.U 2 true 2 2 6 22 15 (.U 3 true 3 12 15 22 29 (.L 4 18 21 22 35 false)))))))))))))))))))))))) (.B 46 (.U 45 false 0 11 13 45 46 (.U 47 false 10 41 46 10 47 (.U 49 true 23 25 45 23 49 (.U 50 true 23 25 45 26 50 (.B 22 (.U 52 false 1 49 50 22 52 (.U 38 false 10 22 38 42 50 (.U 39 false 11 22 39 41 50 (.U 37 true 15 39 47 37 52 (.U 16 true 16 16 39 25 45 (.U 21 false 16 21 42 10 43 (.U 3 true 3 25 29 39 47 (.U 30 true 5 23 30 38 47 (.U 6 false 6 37 41 10 42 (.U 35 false 7 35 43 37 50 (.U 9 true 9 20 29 39 47 (.L 10 30 43 37 50 true)))))))))))) (.U 2 true 2 23 27 22 40 (.U 3 true 3 12 15 22 29 (.U 4 true 4 22 27 22 40 (.U 6 false 7 8 13 2 6 (.U 9 true 9 9 15 22 29 (.L 0 0 3 10 4 true))))))))))) (.U 24 true 12 24 40 25 46 (.U 14 false 14 24 42 10 43 (.U 17 true 17 20 40 25 46 (.U 19 true 18 19 40 25 46 (.U 45 false 24 24 45 1 41 (.U 49 true 23 25 45 23 49 (.U 50 true 23 25 45 26 50 (.U 51 false 10 11 24 49 51 (.U 37 true 12 40 46 37 51 (.U 21 false 17 21 43 37 50 (.U 6 false 6 37 41 10 42 (.U 35 false 7 35 43 37 50 (.U 30 false 10 30 43 37 50 (.U 2 true 2 23 27 12 30 (.U 16 true 5 16 21 16 30 (.U 32 true 5 32 35 32 46 (.U 39 false 16 16 39 41 50 (.U 4 true 4 23 28 39 46 (.U 22 true 5 22 28 39 46 (.U 38 false 10 22 38 42 50 (.U 47 false 10 42 47 22 50 (.U 52 true 12 40 46 38 52 (.L 22 43 50 22 52 true))))))))))))))))))))))))))) (.U 2 true 2 25 28 23 42 (.U 4 true 4 23 28 23 42 (.U 22 true 5 22 28 23 42 (.U 19 true 12 18 34 19 42 (.U 24 true 12 24 40 12 42 (.U 29 false 13 13 29 22 41 (.U 17 true 17 20 40 12 42 (.U 45 false 24 24 45 1 41 (.U 3 false 0 0 3 10 4 (.U 9 false 0 7 9 7 4 (.U 6 false 0 11 13 2 6 (.U 14 false 0 22 24 2 14 (.U 27 false 0 22 24 27 41 (.U 38 true 3 12 15 38 42 (.U 8 true 8 9 14 23 29 (.U 16 true 9 16 26 12 29 (.U 33 true 9 33 40 12 42 (.U 21 false 10 16 33 21 43 (.U 48 false 10 16 33 41 48 (.U 39 false 10 22 38 10 39 (.U 32 true 12 27 42 32 48 (.U 49 true 12 39 45 23 49 (.U 50 true 12 39 45 26 50 (.U 47 false 16 36 47 22 50 (.U 52 false 22 43 50 22 52 (.U 37 true 23 29 47 37 52 (.U 51 false 0 22 24 49 51 (.L 3 25 29 39 47 false))))))))))))))))))))))))))))))))))))))) (.B 40 (.B 25 (.U 24 false 10 11 24 10 25 (.U 14 false 11 11 25 1 14 (.U 46 false 11 11 25 40 46 (.U 45 true 24 24 45 13 46 (.U 39 false 11 11 25 39 45 (.U 28 true 12 13 28 39 46 (.U 27 false 0 25 27 11 28 (.B 41 (.U 42 false 0 40 41 10 42 (.U 43 false 0 40 41 11 43 (.U 22 true 12 27 42 22 46 (.U 29 true 13 13 29 23 43 (.U 2 false 2 25 28 10 29 (.U 3 false 3 25 29 22 41 (.U 5 false 5 22 28 10 29 (.U 6 false 6 22 29 22 41 (.U 33 false 7 22 33 7 25 (.U 38 false 10 22 38 0 25 (.U 50 true 12 27 42 38 50 (.U 16 true 16 16 39 2 27 (.U 30 true 2 2 6 38 30 (.U 15 true 2 13 15 38 42 (.U 21 true 2 20 21 33 43 (.U 34 true 2 33 34 20 43 (.U 18 false 7 10 18 16 25 (.U 8 true 8 18 26 26 43 (.L 8 25 34 0 21 true))))))))))))))))))) (.U 2 true 2 23 27 24 41 (.U 29 false 2 25 28 10 29 (.U 30 false 2 25 28 11 30 (.U 47 true 12 26 41 23 47 (.U 50 true 12 26 41 39 50 (.U 22 true 13 13 29 22 41 (.U 43 true 13 13 29 23 43 (.U 38 true 13 13 29 38 46 (.U 16 true 16 16 39 14 41 (.U 36 false 16 36 47 22 50 (.U 52 false 22 43 50 22 52 (.U 3 false 0 0 3 45 43 (.U 42 false 1 40 42 10 43 (.U 35 false 2 25 28 16 35 (.L 2 40 43 22 47 true))))))))))))))))))))))) (.B 41 (.U 42 false 0 40 41 10 42 (.U 43 false 0 40 41 11 43 (.U 28 true 12 13 28 23 42 (.U 29 true 13 13 29 23 43 (.U 14 false 10 14 28 10 29 (.B 22 (.U 27 false 0 27 29 22 41 (.U 2 true 2 23 27 25 42 (.U 39 false 2 39 40 0 29 (.U 5 false 5 22 28 10 29 (.U 6 false 6 22 29 22 41 (.B 48 (.U 33 false 0 40 41 33 48 (.U 44 false 7 41 44 22 48 (.U 16 true 12 27 42 16 44 (.U 35 true 13 20 35 23 44 (.U 46 false 16 35 46 16 48 (.U 45 true 23 25 45 13 46 (.U 24 false 24 24 45 1 41 (.B 50 (.U 47 false 11 41 47 22 50 (.B 9 (.U 4 false 0 7 9 7 4 (.U 15 false 9 9 15 22 29 (.U 19 false 9 19 28 10 29 (.U 3 true 3 12 15 39 43 (.U 38 false 3 38 40 0 29 (.U 30 true 4 25 30 38 47 (.U 8 true 8 19 27 25 42 (.U 52 true 15 38 46 38 52 (.U 49 false 1 49 50 22 52 (.U 51 true 26 39 49 24 51 (.B 34 (.U 36 false 0 34 35 10 36 (.U 32 false 3 32 34 7 28 (.U 31 true 5 33 36 31 46 (.L 5 33 36 32 47 false)))) (.U 31 true 4 31 34 19 42 (.U 18 true 12 18 34 19 42 (.U 17 true 13 17 34 19 42 (.L 17 41 48 31 52 true))))))))))))))) (.U 15 true 9 9 15 39 43 (.U 21 true 9 13 21 33 43 (.U 17 true 9 17 27 25 42 (.U 34 true 9 23 34 20 43 (.U 36 false 0 34 35 10 36 (.U 31 true 5 33 36 31 46 (.U 32 true 5 33 36 32 47 (.U 18 false 7 10 18 34 41 (.U 8 true 8 18 26 20 36 (.U 52 false 17 41 48 31 52 (.U 38 true 25 27 46 38 52 (.U 37 true 26 26 47 37 52 (.U 49 true 26 39 49 25 52 (.U 3 false 3 32 34 0 21 (.U 4 false 4 31 34 0 21 (.L 10 22 38 40 49 true)))))))))))))))))) (.U 38 true 5 39 42 38 50 (.U 37 true 6 39 43 37 50 (.U 36 false 7 28 36 38 48 (.U 49 false 10 22 38 40 49 (.U 31 true 20 27 44 31 50 (.L 26 39 49 12 50 false)))))))))))))) (.U 32 true 5 39 42 32 48 (.U 31 true 6 39 43 31 48 (.U 35 true 13 20 35 39 48 (.B 50 (.U 44 false 7 41 44 31 50 (.U 47 false 11 41 47 22 50 (.U 16 true 12 27 42 16 44 (.B 34 (.U 36 false 0 34 35 10 36 (.U 46 false 0 34 35 32 46 (.U 33 false 2 33 34 7 28 (.U 3 false 3 32 34 7 28 (.U 4 false 4 31 34 7 28 (.U 38 true 5 33 36 38 48 (.U 18 false 7 10 18 34 41 (.U 8 true 8 18 26 20 36 (.U 49 false 10 22 38 40 49 (.U 45 true 12 39 45 3 43 (.U 24 false 24 24 45 1 41 (.U 51 true 26 39 49 24 51 (.U 52 true 26 39 49 25 52 (.U 30 false 30 38 50 22 52 (.L 38 41 51 10 52 true))))))))))))))) (.U 8 true 8 25 34 20 43 (.U 9 true 9 23 34 20 43 (.U 33 false 9 33 40 0 29 (.U 18 true 12 18 34 20 43 (.U 17 true 13 17 34 20 43 (.U 19 false 18 19 40 0 29 (.U 4 false 0 7 9 7 4 (.U 15 false 9 9 15 22 29 (.U 3 true 3 12 15 39 43 (.U 24 false 3 24 28 10 29 (.U 38 false 3 38 40 0 29 (.U 30 true 4 25 30 38 47 (.U 36 true 5 33 36 38 48 (.U 46 false 7 28 36 31 46 (.U 45 true 12 39 45 13 46 (.U 52 true 15 38 46 38 52 (.L 32 36 50 22 52 true))))))))))))))))))))) (.U 38 true 5 39 42 38 50 (.U 37 true 6 39 43 37 50 (.U 46 false 10 22 38 29 46 (.U 49 false 10 22 38 40 49 (.U 45 true 12 39 45 13 46 (.U 24 false 24 24 45 1 41 (.U 16 true 25 27 46 16 48 (.L 26 39 49 12 50 false)))))))))))))))))) (.U 3 true 3 22 26 26 43 (.U 24 false 3 24 28 10 29 (.U 38 false 3 38 40 0 29 (.U 46 true 13 26 42 22 46 (.U 50 true 13 26 42 38 50 (.U 47 true 14 25 43 22 47 (.U 4 false 0 0 3 10 4 (.U 39 false 0 40 41 39 50 (.U 27 true 4 22 27 25 42 (.U 30 true 4 25 30 22 42 (.L 10 41 46 10 47 true))))))))))))))))) (.U 47 true 12 26 41 23 47 (.B 45 (.U 49 false 11 45 49 1 47 (.B 39 (.B 29 (.U 27 false 0 27 29 39 47 (.U 2 false 2 39 40 0 29 (.U 31 false 7 31 39 29 47 (.U 14 false 11 14 29 39 47 (.U 22 false 11 22 39 29 47 (.U 16 false 16 16 39 29 47 (.U 21 true 2 20 21 31 41 (.U 30 true 2 23 27 12 30 (.U 24 true 2 23 27 24 41 (.U 42 true 2 23 27 25 42 (.U 3 true 3 22 26 25 41 (.U 28 false 3 24 28 10 29 (.U 38 false 3 38 40 0 29 (.U 4 false 4 24 29 10 30 (.U 8 true 8 16 25 13 28 (.U 9 true 9 16 26 25 41 (.U 33 false 9 33 40 0 29 (.U 43 false 10 29 42 10 43 (.U 35 true 12 13 28 16 35 (.U 48 true 12 26 41 33 48 (.U 50 true 27 38 49 12 50 (.U 52 true 27 38 49 25 52 (.U 5 false 0 3 5 39 30 (.U 6 false 0 7 9 9 6 (.U 34 false 0 7 9 39 34 (.U 32 false 1 40 42 32 48 (.U 15 true 2 2 6 22 15 (.U 36 true 2 33 34 12 36 (.U 18 true 2 33 34 18 41 (.L 2 33 34 20 43 false)))))))))))))))))))))))))))))) (.U 22 true 13 13 29 22 41 (.U 43 true 13 13 29 23 43 (.U 3 false 0 0 3 45 43 (.U 42 false 1 40 42 10 43 (.U 2 false 2 40 43 22 47 (.U 6 false 6 39 43 22 47 (.U 35 false 7 35 43 22 47 (.U 38 false 10 22 38 10 39 (.U 30 false 10 30 43 22 47 (.U 15 false 11 22 39 15 43 (.U 28 true 12 13 28 23 42 (.U 46 true 13 13 29 38 46 (.U 16 true 13 20 35 16 42 (.U 44 true 13 20 35 23 44 (.U 50 true 13 26 42 38 50 (.U 4 false 16 16 39 4 28 (.U 21 false 16 16 39 21 44 (.L 16 16 39 28 46 true))))))))))))))))))) (.U 50 true 12 26 41 39 50 (.U 52 true 26 39 49 25 52 (.B 22 (.U 3 false 3 45 47 22 50 (.U 42 false 10 42 47 22 50 (.U 46 false 10 46 50 22 52 (.U 28 true 12 13 28 23 42 (.U 43 false 22 43 50 22 52 (.U 24 false 24 28 47 22 50 (.U 51 true 26 39 49 24 51 (.U 15 true 3 12 15 39 43 (.U 29 true 3 25 29 23 43 (.U 5 false 5 10 15 22 29 (.U 9 false 9 9 15 22 29 (.U 16 true 9 16 26 25 41 (.U 34 true 9 23 34 20 43 (.U 14 false 10 14 28 10 29 (.U 36 false 16 36 47 22 50 (.U 8 true 8 9 14 39 41 (.U 31 true 9 26 36 31 46 (.U 4 false 4 31 34 7 28 (.B 33 (.U 35 false 0 34 35 33 47 (.U 2 false 2 33 34 7 28 (.U 32 true 5 32 35 32 46 (.U 44 false 7 22 33 29 44 (.U 21 true 9 13 21 39 44 (.U 17 true 12 26 41 17 44 (.L 13 20 35 23 44 false))))))) (.U 21 true 9 13 21 33 43 (.U 48 true 12 26 41 33 48 (.B 44 (.U 35 false 11 35 44 22 48 (.U 17 true 13 20 35 17 43 (.U 32 true 13 20 35 32 46 (.U 30 false 16 30 44 22 48 (.L 17 29 44 22 48 true))))) (.U 17 true 12 26 41 17 44 (.U 35 true 13 20 35 23 44 (.L 17 35 47 22 50 true))))))))))))))))))))))))) (.U 3 true 3 22 26 25 41 (.U 37 false 3 45 47 37 52 (.U 29 true 13 13 29 22 41 (.U 4 false 0 0 3 10 4 (.U 43 false 0 0 3 45 43 (.U 38 false 3 38 40 0 29 (.B 28 (.U 24 false 3 24 28 10 29 (.U 27 true 4 22 27 24 41 (.U 14 false 10 14 28 10 29 (.U 16 true 16 16 39 14 41 (.U 51 true 26 39 49 24 51 (.U 30 false 0 27 29 10 30 (.U 36 false 0 27 29 16 36 (.U 42 true 4 25 30 22 42 (.U 46 true 4 25 30 37 46 (.U 44 false 10 29 42 16 44 (.U 17 true 12 26 41 17 44 (.U 35 true 13 20 35 23 44 (.L 16 35 46 10 47 true))))))))))))) (.U 42 true 4 23 28 23 42 (.U 24 true 4 23 28 24 43 (.U 46 true 4 23 28 39 46 (.U 16 true 16 16 39 4 28 (.U 35 false 16 35 46 10 47 (.U 2 false 24 24 45 2 42 (.U 44 false 1 40 42 16 44 (.U 15 true 2 13 15 37 41 (.U 21 true 2 20 21 22 35 (.U 14 false 3 11 14 11 15 (.U 17 true 12 26 41 17 44 (.L 13 20 35 23 44 false)))))))))))))))))))))))) (.U 46 true 23 25 45 13 46 (.U 49 true 23 25 45 23 49 (.U 50 true 23 25 45 26 50 (.B 22 (.U 42 false 1 40 42 22 46 (.U 52 false 1 49 50 22 52 (.U 38 false 10 22 38 40 49 (.U 28 true 12 13 28 23 42 (.U 2 true 13 38 45 2 42 (.U 30 false 22 30 46 10 47 (.U 24 false 24 28 47 22 50 (.U 43 false 2 40 43 22 47 (.U 39 false 11 22 39 28 46 (.U 3 true 12 39 45 3 43 (.U 29 true 13 13 29 23 43 (.U 16 true 16 16 39 25 45 (.U 35 false 16 35 46 10 47 (.U 36 false 16 36 47 22 50 (.U 4 false 0 0 3 10 4 (.U 5 false 5 22 28 10 29 (.U 14 false 10 14 28 10 29 (.U 17 true 13 20 35 17 43 (.U 44 true 13 20 35 23 44 (.U 48 true 13 20 35 39 48 (.L 17 29 44 22 48 true))))))))))))))))))))) (.U 3 true 3 22 26 25 41 (.U 38 false 3 38 40 38 49 (.U 29 true 13 13 29 22 41 (.U 4 false 0 0 3 10 4 (.B 42 (.U 43 false 1 40 42 10 43 (.B 34 (.U 19 false 7 11 19 34 42 (.U 32 false 32 34 49 0 46 (.B 16 (.U 35 false 0 34 35 16 42 (.U 44 false 1 40 42 16 44 (.U 30 true 4 25 30 32 44 (.U 5 true 5 32 35 23 44 (.U 14 false 11 14 29 10 30 (.U 17 true 12 26 41 17 44 (.L 13 20 35 23 44 false))))))) (.U 8 true 8 16 25 26 41 (.U 9 true 9 16 26 25 41 (.U 33 false 9 33 40 0 29 (.U 48 true 12 26 41 33 48 (.U 39 true 16 16 39 25 45 (.U 6 false 0 7 9 9 6 (.L 0 7 9 39 34 true)))))))))) (.U 31 true 4 31 34 20 43 (.U 39 false 7 31 39 29 47 (.U 8 true 8 25 34 20 43 (.U 9 true 9 23 34 20 43 (.U 33 false 9 33 40 0 29 (.U 44 false 9 40 44 31 50 (.U 18 true 12 18 34 18 41 (.U 17 true 12 26 41 17 44 (.U 48 true 12 26 41 33 48 (.U 35 true 13 20 35 23 44 (.U 16 true 16 16 39 25 45 (.L 16 35 46 10 47 true)))))))))))))) (.U 27 true 4 22 27 25 42 (.U 28 true 4 23 28 23 42 (.U 30 true 4 25 30 22 42 (.U 14 false 10 14 28 10 29 (.U 2 true 13 38 45 2 42 (.L 0 27 29 10 30 true))))))))))))))))))) (.U 42 true 13 23 40 12 42 (.U 43 true 13 23 40 13 43 (.U 44 true 13 23 40 20 44 (.U 29 false 10 29 42 10 43 (.U 28 false 11 28 42 10 43 (.B 16 (.U 21 false 16 21 42 10 43 (.B 25 (.U 27 false 0 25 27 25 42 (.U 18 false 7 10 18 16 25 (.U 24 false 7 16 24 10 25 (.U 8 true 8 18 26 12 29 (.U 33 false 10 16 33 7 25 (.U 14 false 11 11 25 1 14 (.B 41 (.U 34 false 8 34 41 10 42 (.U 36 true 12 18 34 12 36 (.U 15 false 15 16 36 16 43 (.B 22 (.U 48 false 7 41 44 22 48 (.U 38 false 10 22 38 0 25 (.U 49 true 12 24 40 38 49 (.U 46 true 13 13 29 38 46 (.U 52 false 1 22 25 49 52 (.U 47 false 10 41 46 10 47 (.U 45 false 11 45 49 0 46 (.U 39 true 13 13 29 39 47 (.U 35 true 13 20 35 33 47 (.U 50 true 13 38 45 26 50 (.U 37 true 13 40 47 37 52 (.L 16 16 39 41 50 true)))))))))))) (.U 2 true 2 13 15 22 29 (.U 3 true 3 12 15 22 29 (.U 4 true 4 22 27 22 40 (.U 9 true 9 9 15 22 29 (.L 0 0 3 10 4 true))))))))) (.U 2 true 2 23 27 24 41 (.U 34 true 12 18 34 18 41 (.U 47 true 12 26 41 23 47 (.U 48 true 12 26 41 33 48 (.U 22 true 13 13 29 22 41 (.U 30 false 16 30 44 22 48 (.U 19 false 0 16 19 34 42 (.U 35 false 0 34 35 16 42 (.U 36 false 1 34 36 16 43 (.U 9 false 9 34 43 22 47 (.U 38 false 10 22 38 0 25 (.U 50 false 10 42 47 22 50 (.U 17 true 12 13 28 17 36 (.U 49 true 12 24 40 38 49 (.U 39 true 12 26 41 39 50 (.U 46 true 13 13 29 38 46 (.U 45 true 13 38 45 26 50 (.U 15 false 16 16 39 15 43 (.L 16 16 39 25 45 true)))))))))))))))))))))))))) (.U 46 true 13 23 40 25 46 (.B 41 (.U 47 false 10 41 46 10 47 (.U 48 false 10 41 46 16 48 (.U 39 true 13 13 29 39 47 (.U 14 false 16 16 39 14 41 (.U 15 false 16 16 39 15 43 (.U 50 false 16 16 39 41 50 (.U 45 true 23 25 45 26 50 (.U 22 true 23 29 47 22 50 (.U 24 false 24 24 45 1 41 (.U 3 false 0 0 3 45 43 (.U 5 false 5 39 42 10 43 (.U 38 false 10 22 38 10 39 (.U 49 false 11 45 49 0 46 (.L 12 24 40 38 49 false)))))))))))))) (.U 47 true 12 26 41 23 47 (.U 22 true 13 13 29 22 41 (.U 35 false 16 35 46 10 47 (.U 30 false 22 30 46 10 47 (.U 50 false 10 42 47 22 50 (.U 39 true 12 26 41 39 50 (.U 8 true 13 23 40 8 35 (.U 15 false 16 16 39 15 43 (.U 45 true 23 25 45 26 50 (.U 3 false 0 0 3 45 43 (.U 2 false 2 45 46 10 47 (.U 31 true 3 12 15 31 35 (.U 37 true 3 12 15 37 41 (.U 5 false 5 39 42 10 43 (.U 6 false 6 39 43 22 47 (.U 38 false 10 22 38 10 39 (.U 52 false 10 42 47 37 52 (.U 49 false 11 45 49 0 46 (.U 24 true 12 24 40 38 49 (.L 13 23 40 38 49 false)))))))))))))))))))))))) (.U 9 true 9 16 26 12 29 (.U 35 true 12 13 28 16 35 (.U 36 true 13 13 29 16 36 (.U 39 true 16 16 39 13 40 (.U 4 false 0 7 9 7 4 (.U 6 false 0 7 9 9 6 (.U 34 false 0 7 9 39 34 (.U 5 false 5 39 42 10 43 (.U 15 false 9 9 15 39 43 (.B 22 (.U 47 false 7 35 43 22 47 (.U 38 false 10 22 38 10 39 (.U 48 false 10 36 44 22 48 (.U 21 false 11 22 39 21 44 (.U 41 true 12 26 41 23 47 (.U 46 true 12 40 46 16 48 (.U 49 true 13 23 40 38 49 (.U 30 true 5 16 21 16 30 (.U 14 false 11 22 39 14 41 (.U 50 false 11 22 39 41 50 (.U 45 false 11 45 49 0 46 (.L 13 38 45 26 50 false)))))))))))) (.U 2 true 2 2 6 22 15 (.U 3 true 3 12 15 22 29 (.U 27 true 4 22 27 22 40 (.U 41 true 6 22 29 22 41 (.U 18 false 7 10 18 27 35 (.U 19 false 7 11 19 27 36 (.U 31 false 7 31 39 2 27 (.U 8 true 8 18 26 12 29 (.L 8 27 35 10 36 true))))))))))))))))))))))))))) (.U 16 true 1 16 20 16 26 (.U 15 true 1 23 26 1 15 (.U 29 true 1 23 26 12 29 (.U 36 true 1 23 26 20 36 (.U 43 true 1 23 26 26 43 (.U 28 false 7 28 36 16 43 (.U 21 false 10 21 36 16 43 (.U 42 false 10 29 42 10 43 (.U 14 false 11 14 29 16 36 (.U 13 true 12 13 28 23 42 (.U 30 false 13 13 29 10 30 (.L 13 13 29 16 36 true)))))))))))))) (.U 25 true 11 11 25 11 26 (.U 29 true 11 12 26 12 29 (.U 43 true 11 12 26 26 43 (.U 42 false 10 29 42 10 43 (.B 13 (.U 18 false 7 10 18 7 13 (.U 30 false 13 13 29 10 30 (.B 22 (.U 24 false 0 22 24 10 25 (.U 33 false 7 22 33 7 25 (.U 38 false 10 22 38 0 25 (.U 40 true 12 24 40 12 42 (.U 41 false 13 13 29 22 41 (.U 27 false 0 25 27 22 40 (.U 1 false 1 10 13 40 43 (.U 14 true 1 12 14 24 30 (.U 15 true 1 23 26 1 15 (.U 28 true 1 24 27 11 28 (.L 1 24 27 12 30 false))))))))))) (.U 2 true 2 26 30 22 42 (.U 5 true 5 23 30 22 42 (.U 1 false 1 10 13 1 5 (.U 15 true 1 23 26 1 15 (.U 27 true 1 27 30 22 42 (.U 39 false 2 13 15 39 43 (.U 28 false 2 25 28 10 29 (.U 4 true 4 23 28 11 30 (.U 8 false 7 8 13 13 15 (.U 20 false 7 20 27 0 15 (.U 14 true 8 11 20 8 14 (.U 16 true 8 11 20 16 26 (.U 19 true 8 11 20 19 28 (.U 34 true 8 11 20 23 34 (.U 36 true 8 11 20 26 36 (.U 33 false 10 16 33 7 25 (.U 21 false 10 21 36 16 43 (.L 11 22 39 1 26 false))))))))))))))))))))) (.U 30 true 11 12 26 13 30 (.U 28 true 12 13 28 23 42 (.U 40 true 13 23 40 12 42 (.U 27 false 0 27 29 10 30 (.U 2 false 2 25 28 10 29 (.U 3 false 3 25 29 10 30 (.U 14 false 10 14 28 10 29 (.U 15 true 3 11 14 11 15 (.B 22 (.U 24 false 0 22 24 10 25 (.U 41 true 2 23 27 24 41 (.U 5 false 5 10 15 22 29 (.U 6 false 6 22 29 10 30 (.U 33 false 7 22 33 7 25 (.U 9 false 9 9 15 22 29 (.U 38 false 10 22 38 0 25 (.U 47 false 10 30 43 22 47 (.U 50 true 12 27 42 38 50 (.U 45 true 13 38 45 2 42 (.U 39 false 15 22 41 39 50 (.U 16 true 16 16 39 2 27 (.U 52 false 22 43 50 22 52 (.U 37 true 26 26 47 37 52 (.U 35 true 3 11 14 33 35 (.U 4 false 4 37 40 0 29 (.U 18 false 7 10 18 16 25 (.U 36 false 7 28 36 16 43 (.L 7 35 43 37 50 true))))))))))))))))))) (.U 39 true 11 22 39 2 27 (.U 46 true 12 27 42 22 46 (.U 16 false 16 16 39 15 43 (.U 45 true 22 26 45 2 42 (.U 34 true 3 22 26 16 34 (.U 5 false 5 10 15 39 43 (.U 18 false 7 10 18 25 34 (.U 17 false 7 17 25 39 45 (.U 31 false 7 31 39 15 43 (.U 8 false 8 25 34 7 28 (.U 35 true 8 27 35 16 42 (.U 9 false 9 9 15 39 43 (.U 21 true 9 17 27 8 21 (.U 37 false 10 15 30 37 46 (.U 44 true 12 27 42 16 44 (.U 36 false 0 34 35 10 36 (.U 32 false 0 34 35 32 46 (.U 48 false 0 34 35 39 48 (.U 19 true 2 23 27 19 36 (.U 20 true 3 22 26 20 36 (.U 47 true 9 26 36 32 47 (.U 38 true 9 26 36 38 48 (.L 10 15 30 38 47 true)))))))))))))))))))))))))))))))))))))))))) (.B 23 (.B 26 (.B 43 (.U 24 false 0 24 26 26 43 (.U 1 false 1 23 26 26 43 (.B 13 (.U 29 false 13 13 29 23 43 (.U 40 false 13 23 40 13 43 (.B 11 (.U 15 false 0 11 13 13 15 (.U 27 false 0 11 13 23 27 (.U 30 false 0 11 13 26 30 (.U 12 true 1 24 27 12 30 (.U 22 true 1 24 27 22 40 (.U 41 true 1 24 27 24 41 (.U 3 false 3 22 26 26 43 (.U 28 true 3 24 28 10 29 (.U 25 true 3 25 29 10 30 (.U 38 true 3 38 40 1 30 (.U 4 true 4 24 29 10 30 (.U 5 false 5 38 41 11 43 (.U 7 false 7 7 12 0 4 (.L 11 11 25 11 26 true)))))))))))))) (.U 25 true 10 11 24 10 25 (.B 27 (.U 15 false 0 25 27 0 15 (.U 42 false 0 25 27 25 42 (.U 4 true 10 11 24 4 15 (.U 12 true 12 24 40 12 42 (.U 30 false 0 25 27 12 30 (.U 7 false 7 7 12 0 4 (.U 20 true 10 11 24 7 20 (.U 14 true 10 11 24 14 30 (.U 22 true 10 15 30 22 42 (.U 47 false 13 27 43 22 47 (.U 3 false 0 0 3 23 14 (.U 17 false 0 17 20 17 27 (.U 28 true 3 24 28 10 29 (.U 38 true 3 38 40 1 30 (.B 16 (.U 19 false 0 16 19 20 28 (.U 35 false 0 26 28 16 35 (.U 18 true 7 10 18 10 19 (.U 34 true 7 11 19 24 34 (.U 8 false 8 16 25 13 28 (.U 9 false 9 16 26 16 34 (.U 33 true 9 33 40 1 30 (.U 21 false 12 18 34 0 21 (.U 36 false 12 18 34 12 36 (.U 41 false 12 18 34 18 41 (.L 12 18 34 20 43 true))))))))))) (.U 44 true 1 40 42 16 44 (.U 35 false 13 20 35 23 44 (.U 39 true 16 16 39 29 47 (.U 46 true 16 35 46 10 47 (.U 48 false 20 27 44 22 48 (.U 45 false 22 26 45 13 46 (.U 52 false 23 28 46 38 52 (.U 41 true 24 24 45 1 41 (.U 2 true 24 24 45 2 42 (.U 49 false 26 39 49 0 46 (.L 0 13 14 39 41 true)))))))))))))))))))))))))) (.U 28 true 1 24 27 11 28 (.U 22 true 1 24 27 22 40 (.U 41 true 1 24 27 24 41 (.U 3 false 3 22 26 25 41 (.U 12 true 10 11 24 12 27 (.U 42 false 12 13 28 23 42 (.U 47 false 12 26 41 23 47 (.U 7 false 7 7 12 22 25 (.U 20 true 10 11 24 7 20 (.B 16 (.U 19 false 0 16 19 20 28 (.U 17 false 0 17 20 16 26 (.U 35 false 0 26 28 16 35 (.U 18 true 1 24 27 18 35 (.U 36 true 1 24 27 19 36 (.U 34 true 7 11 19 24 34 (.U 8 false 8 16 25 13 28 (.U 21 true 8 19 27 8 21 (.U 33 true 8 27 35 33 47 (.U 9 false 9 13 21 33 43 (.L 12 18 34 0 21 true))))))))))) (.U 44 true 1 40 42 16 44 (.U 17 false 12 26 41 17 44 (.U 35 false 13 20 35 23 44 (.U 14 true 14 17 35 16 42 (.U 39 true 16 16 39 29 47 (.U 46 true 16 35 46 10 47 (.U 50 false 20 20 41 39 50 (.U 45 false 22 26 45 13 46 (.U 2 true 24 24 45 2 42 (.U 49 false 26 39 49 0 46 (.U 38 true 27 38 49 1 47 (.L 0 13 14 39 41 true))))))))))))))))))))))))))) (.U 5 true 1 10 13 1 5 (.U 15 true 1 10 13 13 15 (.B 25 (.U 3 false 0 0 3 25 15 (.U 27 false 0 25 27 0 15 (.U 41 true 1 24 27 24 41 (.U 11 false 11 11 25 11 26 (.U 28 true 11 13 27 11 28 (.U 42 false 0 26 28 23 42 (.U 12 true 10 11 24 12 27 (.U 47 false 12 26 41 23 47 (.U 7 false 7 7 12 23 26 (.U 18 true 7 10 18 7 13 (.U 8 false 8 18 26 25 41 (.U 20 true 10 11 24 7 20 (.U 21 true 11 13 27 8 21 (.U 34 false 12 18 34 0 21 (.U 33 true 1 10 13 33 34 (.U 2 false 2 20 21 33 43 (.U 4 false 4 18 21 33 43 (.U 16 false 5 16 21 33 43 (.U 6 true 7 8 13 2 6 (.U 19 true 7 11 19 24 34 (.U 14 true 7 16 24 2 14 (.U 35 true 8 27 35 16 42 (.U 48 false 12 26 41 33 48 (.U 17 false 14 17 35 17 43 (.U 39 true 16 16 39 2 27 (.U 50 false 20 20 41 39 50 (.U 45 true 24 24 45 2 42 (.U 46 false 0 26 28 39 46 (.U 9 false 9 9 15 39 43 (.U 22 true 10 42 47 22 50 (.U 49 false 12 39 45 23 49 (.U 29 true 13 17 34 8 29 (.U 40 false 18 19 40 0 29 (.U 38 true 27 38 49 1 47 (.U 32 true 32 34 49 1 47 (.U 44 true 1 40 42 16 44 (.U 30 false 5 23 30 32 44 (.L 5 32 35 23 44 true)))))))))))))))))))))))))))))))))))))) (.U 28 true 1 10 13 25 28 (.U 11 true 10 11 24 10 25 (.U 12 false 11 12 26 26 43 (.U 30 false 0 26 28 11 30 (.U 42 false 0 26 28 23 42 (.U 14 true 1 12 14 24 30 (.U 27 true 1 24 27 12 30 (.U 2 false 2 23 27 0 15 (.U 3 false 3 11 14 11 15 (.U 29 true 3 25 29 10 30 (.U 7 true 7 7 12 10 13 (.U 19 false 7 19 26 26 43 (.U 20 false 7 20 27 0 15 (.U 8 true 8 10 19 10 20 (.U 18 false 8 18 26 26 43 (.L 11 14 29 23 43 true)))))))))))))))))))))) (.B 42 (.U 28 false 0 26 28 23 42 (.B 24 (.B 45 (.U 37 false 0 24 26 37 45 (.U 50 false 0 24 26 45 50 (.U 30 true 10 30 43 37 50 (.U 2 false 24 24 45 2 42 (.U 49 false 24 24 45 23 49 (.U 13 false 0 24 26 13 30 (.U 40 true 2 40 43 37 50 (.U 12 false 12 24 40 12 42 (.U 27 true 13 27 43 37 50 (.U 25 false 0 25 27 25 42 (.U 1 true 1 10 13 25 28 (.U 15 false 1 23 26 1 15 (.U 22 false 1 24 27 22 40 (.U 41 false 1 24 27 24 41 (.U 6 true 2 2 6 22 15 (.U 29 true 2 13 15 22 29 (.L 2 13 15 37 41 false))))))))))))))))) (.B 25 (.U 41 false 0 24 26 25 41 (.U 27 false 0 25 27 25 42 (.U 11 true 10 28 41 11 43 (.L 11 11 25 11 26 true)))) (.B 13 (.U 30 false 0 24 26 13 30 (.B 11 (.U 15 false 0 11 13 13 15 (.U 27 false 0 11 13 23 27 (.B 16 (.U 34 false 0 24 26 16 34 (.U 44 false 13 26 42 16 44 (.U 32 true 10 15 30 32 44 (.U 48 false 13 26 42 32 48 (.U 31 true 10 30 43 31 48 (.B 20 (.U 21 false 0 11 13 20 21 (.U 17 false 0 17 20 16 26 (.U 36 false 0 24 26 20 36 (.U 1 false 1 16 20 16 26 (.U 38 true 1 34 36 38 48 (.U 2 true 2 25 28 17 36 (.U 7 false 7 16 24 7 20 (.U 14 true 7 17 25 1 14 (.U 3 true 7 17 25 3 15 (.U 18 true 7 17 25 18 34 (.U 39 true 7 17 25 39 45 (.U 8 false 8 11 20 8 14 (.U 19 true 8 19 27 8 21 (.L 8 25 34 7 28 false)))))))))))))) (.U 8 true 8 25 34 20 43 (.U 22 true 20 27 44 22 48 (.U 46 false 13 26 42 22 46 (.U 47 true 25 27 46 10 47 (.U 50 false 26 26 47 22 50 (.U 37 true 10 15 30 37 46 (.U 52 false 26 26 47 37 52 (.U 3 false 0 0 3 37 26 (.U 29 true 3 25 29 10 30 (.U 12 false 11 12 26 12 29 (.U 39 false 11 22 39 29 47 (.U 18 true 12 18 34 20 43 (.L 12 39 45 3 43 false))))))))))))))))))) (.U 36 true 15 16 36 16 43 (.U 39 true 16 16 39 15 43 (.U 40 false 0 11 13 39 40 (.U 20 false 0 24 26 20 36 (.U 33 true 10 16 33 20 40 (.U 34 false 0 11 13 33 34 (.U 1 true 1 16 20 34 43 (.U 8 true 8 25 34 20 43 (.U 22 false 11 22 39 1 26 (.U 5 false 0 11 13 1 5 (.U 4 true 4 22 27 22 40 (.U 29 true 5 10 15 22 29 (.U 21 true 5 16 21 16 30 (.U 35 true 5 22 28 16 35 (.U 7 true 7 20 27 22 40 (.U 31 false 7 31 39 1 26 (.U 47 true 10 30 43 22 47 (.U 48 true 10 30 43 31 48 (.U 12 false 11 12 26 12 29 (.U 14 false 11 14 29 39 47 (.U 18 true 12 18 34 20 43 (.U 44 false 13 13 29 33 44 (.L 13 13 29 39 47 true)))))))))))))))))))))))))) (.U 2 true 2 25 28 11 30 (.U 14 true 10 14 28 11 30 (.U 41 true 10 28 41 11 43 (.U 39 true 11 11 25 39 45 (.U 47 false 14 23 41 23 47 (.U 50 false 14 23 41 39 50 (.U 16 false 16 16 39 14 41 (.U 3 false 0 0 3 23 14 (.U 29 false 0 13 14 23 29 (.L 0 13 14 39 41 true)))))))))))) (.U 1 true 1 10 13 25 28 (.U 15 false 1 23 26 1 15 (.U 11 true 11 11 25 13 28 (.B 16 (.U 34 false 0 24 26 16 34 (.U 20 false 1 16 20 16 26 (.U 8 true 8 25 34 20 43 (.U 17 true 13 17 34 20 43 (.U 39 false 16 16 39 1 26 (.U 19 false 0 16 19 17 26 (.U 2 true 2 13 15 39 43 (.U 5 true 5 10 15 39 43 (.U 9 true 9 9 15 39 43 (.U 4 false 0 1 4 11 5 (.U 31 true 4 31 34 20 43 (.B 12 (.U 29 false 0 24 26 12 29 (.U 7 false 7 7 12 2 5 (.U 18 true 7 10 18 7 13 (.U 14 true 10 14 28 10 29 (.U 40 false 12 24 40 12 42 (.U 30 true 13 13 29 10 30 (.U 47 true 13 13 29 39 47 (.U 35 false 14 17 35 16 42 (.U 41 false 14 23 41 23 47 (.U 44 false 14 24 42 16 44 (.U 50 true 20 20 41 39 50 (.U 22 false 26 26 47 22 50 (.U 3 false 0 0 3 23 14 (.U 21 false 1 12 14 17 21 (.L 1 12 14 24 30 true))))))))))))))) (.U 3 true 3 12 15 39 43 (.U 7 true 7 7 12 10 13 (.U 14 false 7 16 24 2 14 (.U 29 true 10 14 28 10 29 (.U 46 true 10 14 28 39 46 (.U 18 true 12 18 34 20 43 (.U 37 false 0 0 3 37 26 (.U 38 false 0 3 5 38 29 (.U 6 false 0 7 9 9 6 (.U 32 false 0 7 9 32 26 (.U 36 false 1 26 29 16 36 (.U 41 true 4 10 14 39 41 (.U 40 true 4 37 40 13 43 (.U 21 false 5 16 21 31 41 (.U 47 true 6 32 36 32 47 (.U 48 true 6 32 36 38 48 (.U 50 true 6 39 43 37 50 (.U 27 false 7 16 24 27 41 (.U 44 false 7 41 44 31 50 (.U 33 false 9 33 40 0 29 (.U 30 true 10 15 30 32 44 (.U 22 true 10 22 38 10 39 (.L 11 41 47 22 50 true))))))))))))))))))))))))))))))))))) (.U 8 true 8 16 25 13 28 (.U 36 true 15 16 36 16 43 (.U 39 true 16 16 39 15 43 (.U 20 false 0 24 26 20 36 (.U 22 false 11 22 39 1 26 (.B 29 (.U 12 false 0 24 26 12 29 (.U 47 false 1 26 29 39 47 (.U 7 true 7 7 12 10 13 (.U 31 false 7 31 39 1 26 (.U 30 true 10 30 43 22 47 (.U 35 true 12 13 28 16 35 (.U 27 true 13 27 43 22 47 (.U 14 true 14 25 43 22 47 (.U 3 false 0 0 3 23 14 (.U 19 false 0 24 26 19 35 (.U 21 false 1 24 27 8 21 (.U 18 false 1 24 27 18 35 (.U 41 false 1 24 27 24 41 (.U 2 true 2 20 21 31 41 (.U 40 false 2 39 40 0 29 (.U 37 true 3 12 15 37 41 (.L 3 19 21 31 41 false))))))))))))))))) (.U 2 true 2 13 15 22 29 (.U 5 true 5 10 15 22 29 (.U 9 true 9 9 15 22 29 (.U 14 true 10 14 28 10 29 (.U 12 true 12 13 28 10 29 (.U 40 false 12 24 40 12 42 (.U 30 true 13 13 29 10 30 (.U 41 true 13 13 29 22 41 (.U 47 false 14 23 41 23 47 (.U 50 false 14 23 41 39 50 (.U 17 true 17 20 40 13 43 (.U 34 true 20 34 47 22 50 (.U 52 true 22 43 50 22 52 (.U 3 false 0 0 3 23 14 (.U 4 false 0 1 4 11 5 (.U 7 false 0 7 9 39 34 (.L 1 2 5 39 30 true)))))))))))))))))))))))))))))) (.U 3 true 3 24 28 24 43 (.U 11 true 10 11 24 28 43 (.U 14 true 10 14 28 24 43 (.U 25 false 11 11 25 11 26 (.L 0 0 3 23 14 true))))))) (.U 29 true 10 29 42 10 43 (.B 12 (.U 24 false 0 24 26 12 29 (.U 1 false 1 23 26 12 29 (.U 40 true 1 40 42 10 43 (.U 7 false 7 7 12 23 26 (.U 11 false 11 12 26 12 29 (.U 28 true 11 28 42 10 43 (.U 13 false 13 23 40 0 29 (.U 14 true 14 24 42 10 43 (.U 3 false 0 0 3 23 14 (.U 5 true 1 10 13 1 5 (.U 15 true 1 10 13 13 15 (.U 18 true 7 10 18 7 13 (.U 8 false 8 18 26 12 29 (.U 20 true 10 11 24 7 20 (.U 25 true 10 11 24 10 25 (.U 17 false 17 20 40 0 29 (.U 19 false 18 19 40 0 29 (.U 45 true 24 24 45 3 43 (.U 27 false 0 25 27 0 15 (.U 21 true 1 24 27 8 21 (.U 36 true 1 24 27 19 36 (.U 41 true 1 24 27 24 41 (.U 34 true 7 11 19 24 34 (.U 35 true 8 27 35 17 43 (.U 9 false 9 23 34 0 21 (.L 12 18 34 0 21 true)))))))))))))))))))))))))) (.U 27 true 12 27 42 10 43 (.B 13 (.U 11 false 0 11 13 23 27 (.U 14 false 0 13 14 23 29 (.U 7 true 7 7 12 12 14 (.U 8 false 7 8 13 23 27 (.U 20 true 8 11 20 8 14 (.U 28 true 11 28 42 10 43 (.U 40 false 13 23 40 0 29 (.U 24 true 14 24 42 10 43 (.U 17 false 0 17 20 17 27 (.U 22 false 0 22 24 7 20 (.U 30 false 0 24 26 13 30 (.U 36 false 0 24 26 20 36 (.U 1 true 1 40 42 10 43 (.U 16 false 7 16 24 7 20 (.U 15 false 7 20 27 0 15 (.U 41 false 7 20 27 24 41 (.U 9 true 8 9 14 11 15 (.U 34 true 8 34 41 10 42 (.U 21 false 9 23 34 0 21 (.L 9 23 34 7 28 true)))))))))))))))))))) (.U 7 true 7 7 12 10 13 (.B 1 (.U 15 false 1 23 26 1 15 (.B 39 (.U 47 false 0 27 29 39 47 (.U 31 false 7 31 39 1 26 (.U 16 false 16 16 39 1 26 (.U 21 true 16 21 42 10 43 (.U 36 true 15 16 36 16 43 (.U 20 false 1 23 26 20 36 (.U 35 true 13 20 35 16 42 (.U 41 true 20 20 41 10 42 (.U 22 false 0 27 29 22 41 (.U 19 false 1 23 26 19 35 (.U 25 false 1 23 26 25 41 (.U 24 false 1 24 27 24 41 (.U 8 true 8 10 19 10 20 (.U 44 false 8 27 35 23 44 (.U 48 false 8 27 35 39 48 (.U 11 true 10 11 24 10 25 (.U 30 true 10 15 30 22 42 (.U 38 true 10 22 38 15 42 (.U 50 true 10 42 47 22 50 (.U 28 true 12 13 28 24 43 (.U 40 true 12 24 40 12 42 (.U 34 true 13 34 44 22 48 (.U 14 false 14 23 41 39 50 (.L 14 24 42 10 43 false)))))))))))))))))))))))) (.U 2 true 2 13 15 39 43 (.U 3 true 3 12 15 39 43 (.U 5 true 5 10 15 39 43 (.U 9 true 9 9 15 39 43 (.U 16 true 16 16 39 15 43 (.U 14 false 0 0 3 23 14 (.U 37 false 0 0 3 37 26 (.U 38 false 0 0 3 38 27 (.U 4 false 0 7 9 7 4 (.U 6 false 0 7 9 9 6 (.U 32 false 0 7 9 32 26 (.U 33 false 0 7 9 33 27 (.U 36 false 0 27 29 16 36 (.U 20 false 1 16 20 16 26 (.U 34 false 1 23 26 16 34 (.U 11 true 4 10 14 11 15 (.U 35 true 4 10 14 33 35 (.U 41 true 4 10 14 39 41 (.U 31 true 4 31 34 12 36 (.U 40 true 4 37 40 12 42 (.U 21 false 5 16 21 31 41 (.U 47 true 6 32 36 32 47 (.U 48 true 6 32 36 38 48 (.L 6 38 42 10 43 false)))))))))))))))))))))))))) (.U 5 true 1 10 13 1 5 (.U 15 true 1 10 13 13 15 (.U 40 true 1 10 13 40 43 (.U 2 false 2 23 27 0 15 (.U 20 false 7 20 27 0 15 (.U 41 true 20 20 41 10 42 (.U 25 false 0 25 27 0 15 (.U 22 false 0 27 29 22 41 (.U 47 false 0 40 41 23 47 (.U 6 true 1 10 13 2 6 (.U 21 true 1 10 13 20 21 (.U 28 true 1 10 13 25 28 (.U 14 true 1 22 25 1 14 (.U 31 false 7 14 21 31 41 (.U 30 true 10 30 43 22 47 (.U 50 true 10 42 47 22 50 (.U 39 false 14 23 41 39 50 (.U 3 false 0 0 3 23 14 (.U 9 false 0 7 9 9 6 (.U 11 false 0 26 28 11 30 (.U 45 true 1 22 25 39 45 (.U 16 false 5 16 21 16 30 (.U 19 false 7 19 26 45 50 (.U 8 true 8 10 19 10 20 (.U 18 false 8 18 26 45 50 (.U 34 true 9 34 43 22 47 (.U 24 true 10 11 24 10 25 (.U 38 true 10 22 38 10 39 (.U 35 true 13 20 35 16 42 (.U 49 false 24 24 45 23 49 (.L 24 24 45 26 50 true))))))))))))))))))))))))))))))))))))))) (.B 13 (.B 11 (.U 15 false 0 11 13 13 15 (.U 27 false 0 11 13 23 27 (.B 40 (.U 39 false 0 11 13 39 40 (.U 43 false 0 11 13 40 43 (.U 5 true 5 10 15 39 43 (.U 9 true 9 9 15 39 43 (.U 29 false 13 23 40 0 29 (.U 16 true 16 16 39 15 43 (.U 1 false 0 11 13 1 5 (.U 30 true 1 26 29 10 30 (.U 47 true 1 26 29 39 47 (.U 21 false 5 16 21 16 30 (.U 38 false 5 23 30 38 47 (.U 22 true 10 22 38 10 39 (.U 42 true 10 29 42 10 43 (.U 12 false 13 23 40 12 42 (.U 50 false 13 40 47 22 50 (.U 49 true 26 39 49 12 50 (.U 41 false 0 40 41 23 47 (.U 14 true 1 12 14 39 41 (.U 24 true 1 24 27 24 41 (.U 46 true 1 26 29 38 46 (.U 3 false 3 11 14 24 30 (.U 37 true 3 12 15 37 41 (.L 3 12 15 39 43 false))))))))))))))))))))))) (.B 22 (.B 29 (.U 14 false 0 13 14 23 29 (.U 41 false 13 13 29 22 41 (.U 43 false 13 13 29 23 43 (.B 39 (.U 47 false 11 22 39 29 47 (.U 46 true 10 41 46 10 47 (.U 28 false 11 22 39 28 46 (.U 38 false 13 13 29 38 46 (.U 45 false 0 11 13 45 46 (.U 24 true 10 14 28 24 43 (.U 30 true 10 15 30 38 47 (.U 49 true 10 26 40 38 49 (.U 42 true 10 28 41 10 42 (.U 5 false 11 22 39 5 30 (.U 51 false 0 22 24 49 51 (.U 37 true 5 10 15 37 41 (.U 52 true 38 41 51 10 52 (.U 25 false 11 11 25 49 52 (.U 50 false 29 39 50 22 52 (.B 16 (.U 36 false 13 13 29 16 36 (.U 21 false 16 21 42 22 46 (.U 48 false 22 30 46 16 48 (.U 32 true 5 10 15 32 36 (.U 33 true 5 33 36 38 48 (.U 7 true 7 28 36 38 48 (.U 9 true 9 26 36 38 48 (.U 17 true 10 14 28 17 36 (.L 10 21 36 38 48 false))))))))) (.U 8 true 8 16 25 26 41 (.U 9 true 9 16 26 10 27 (.U 34 false 9 23 34 8 29 (.U 35 true 10 14 28 16 35 (.U 48 false 11 22 39 35 48 (.U 31 true 14 25 43 31 48 (.U 36 true 15 16 36 16 43 (.U 33 true 5 38 41 33 48 (.U 20 false 8 11 20 20 29 (.U 21 false 9 13 21 22 35 (.U 44 true 10 26 40 20 44 (.L 13 13 29 33 44 true)))))))))))))))))))))))))))) (.U 4 true 4 10 14 39 41 (.U 5 true 5 10 15 39 43 (.U 9 true 9 9 15 39 43 (.U 16 true 16 16 39 14 41 (.U 1 false 0 1 4 11 5 (.U 7 false 0 7 9 7 4 (.U 12 true 1 12 14 39 41 (.U 24 true 1 24 27 24 41 (.U 42 true 1 40 42 10 43 (.U 28 false 4 23 28 23 42 (.U 36 false 4 24 29 16 36 (.U 30 false 5 23 30 22 42 (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 1 15 (.U 31 true 7 31 39 1 26 (.U 34 false 9 23 34 19 42 (.U 17 true 10 14 28 17 36 (.U 46 true 10 14 28 39 46 (.L 10 26 40 1 30 false))))))))))))))))))))))) (.B 7 (.B 20 (.U 9 false 0 7 9 22 20 (.U 21 false 0 11 13 20 21 (.U 24 false 0 22 24 7 20 (.U 33 false 7 22 33 0 20 (.U 16 true 9 16 26 10 27 (.U 12 false 7 7 12 16 20 (.U 42 true 9 33 40 12 42 (.U 35 false 13 20 35 16 42 (.U 31 true 9 9 15 31 35 (.U 8 true 9 33 40 8 35 (.U 14 false 8 11 20 8 14 (.U 34 false 8 11 20 23 34 (.U 28 true 10 14 28 10 29 (.U 25 false 11 11 25 13 28 (.U 44 false 11 28 42 16 44 (.U 46 false 11 28 42 22 46 (.L 12 24 40 25 46 false))))))))))))))))) (.U 44 true 10 26 40 20 44 (.B 16 (.B 42 (.U 28 false 11 28 42 16 44 (.U 21 false 16 21 42 16 44 (.U 14 true 10 14 28 10 29 (.U 24 false 14 24 42 16 44 (.U 3 false 0 0 3 23 14 (.L 3 24 28 10 29 false)))))) (.U 12 true 10 26 40 12 42 (.U 43 true 10 29 42 10 43 (.U 41 true 20 20 41 10 42 (.U 4 false 7 7 12 0 4 (.U 14 false 7 7 12 12 14 (.U 25 false 7 7 12 22 25 (.U 48 false 7 41 44 22 48 (.U 28 true 10 14 28 10 29 (.U 46 true 10 26 40 25 46 (.U 32 true 10 29 42 32 48 (.U 39 false 11 22 39 28 46 (.U 30 false 12 13 28 11 30 (.U 35 false 12 13 28 16 35 (.U 24 false 12 13 28 24 43 (.U 17 true 14 17 35 39 48 (.U 45 false 0 11 13 45 46 (.U 1 true 1 24 27 25 42 (.U 3 true 3 25 29 10 30 (.U 34 false 3 32 34 7 28 (.L 4 10 14 24 30 false))))))))))))))))))))) (.U 1 true 1 16 20 16 26 (.U 9 true 9 16 26 10 27 (.U 33 true 10 16 33 20 40 (.U 4 false 0 7 9 7 4 (.U 6 false 0 7 9 9 6 (.U 5 false 0 11 13 1 5 (.U 34 false 0 11 13 33 34 (.U 25 false 7 22 33 7 25 (.U 8 true 8 25 34 8 29 (.U 46 true 10 26 40 25 46 (.U 45 false 0 11 13 45 46 (.U 39 true 16 16 39 25 45 (.U 21 false 9 13 21 39 44 (.U 28 false 11 22 39 28 46 (.U 2 true 2 25 28 10 29 (.U 30 true 5 16 21 16 30 (.U 14 true 10 14 28 10 29 (.U 41 false 11 22 39 14 41 (.U 42 true 20 20 41 10 42 (.U 3 false 0 0 3 23 14 (.U 18 false 0 7 9 18 14 (.U 24 false 0 13 14 24 30 (.U 35 false 0 13 14 33 35 (.L 3 24 28 10 29 false))))))))))))))))))))))))))) (.U 12 true 7 7 12 26 29 (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 10 27 (.B 34 (.U 33 false 0 11 13 33 34 (.U 24 false 0 22 24 19 34 (.U 25 false 11 11 25 18 34 (.U 21 false 12 18 34 0 21 (.U 36 false 12 18 34 12 36 (.U 41 false 12 18 34 18 41 (.U 42 false 12 18 34 19 42 (.U 20 true 20 20 41 10 42 (.U 17 false 0 17 20 23 34 (.U 1 true 1 24 27 24 41 (.U 16 true 7 16 24 10 25 (.U 3 true 7 17 25 3 15 (.L 7 17 25 24 40 false))))))))))))) (.B 28 (.U 25 false 0 11 13 25 28 (.U 8 true 8 25 34 8 29 (.U 46 true 10 26 40 25 46 (.U 39 false 11 22 39 28 46 (.U 42 false 11 28 42 22 46 (.U 30 false 12 13 28 11 30 (.U 45 false 0 11 13 45 46 (.U 1 true 1 26 29 10 30 (.U 3 true 3 25 29 10 30 (.U 17 true 7 17 25 27 42 (.U 20 true 7 20 27 25 42 (.U 31 true 7 31 39 25 45 (.U 14 false 8 11 20 8 14 (.U 21 false 8 11 20 13 21 (.L 8 11 20 19 28 true))))))))))))))) (.U 14 true 10 14 28 10 29 (.U 3 false 0 0 3 23 14 (.U 24 true 3 24 28 10 29 (.U 32 true 3 32 34 7 28 (.U 30 false 0 13 14 24 30 (.U 2 false 0 22 24 2 14 (.U 1 true 1 26 29 10 30 (.U 25 true 2 25 28 10 29 (.U 33 true 2 33 34 7 28 (.L 11 11 25 1 14 true))))))))))))))))) (.U 3 true 3 22 26 10 27 (.U 4 true 4 22 27 22 40 (.U 14 false 0 0 3 23 14 (.B 7 (.U 9 false 0 7 9 7 4 (.U 12 false 7 7 12 0 4 (.U 29 true 9 9 15 22 29 (.U 16 true 9 16 26 10 27 (.U 17 true 9 17 27 22 40 (.U 42 true 10 26 40 12 42 (.U 36 false 13 13 29 16 36 (.U 43 false 13 13 29 23 43 (.U 20 false 0 17 20 20 29 (.U 28 false 4 23 28 23 42 (.U 32 true 9 9 15 32 36 (.U 39 true 9 9 15 39 43 (.U 24 true 10 14 28 24 43 (.U 44 true 10 26 40 20 44 (.U 33 false 13 13 29 33 44 (.U 47 false 13 13 29 39 47 (.U 25 true 14 25 43 22 47 (.U 21 false 16 16 39 21 44 (.U 45 false 16 16 39 25 45 (.U 50 true 21 33 47 22 50 (.U 2 true 2 20 21 33 43 (.U 30 false 4 25 30 32 44 (.U 5 false 5 39 42 16 44 (.U 1 true 9 33 40 1 30 (.U 34 true 9 34 43 22 47 (.U 38 true 10 15 30 38 47 (.L 10 30 43 22 47 false))))))))))))))))))))))))))) (.U 12 true 7 7 12 12 14 (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 10 27 (.U 20 true 7 20 27 22 40 (.U 6 false 0 0 3 12 6 (.U 21 false 0 11 13 20 21 (.U 2 true 2 2 6 22 15 (.U 35 true 7 14 21 22 35 (.U 44 false 13 20 35 23 44 (.U 39 true 7 14 21 39 44 (.U 48 false 13 20 35 39 48 (.U 33 true 15 33 44 22 48 (.U 34 false 0 11 13 33 34 (.U 41 true 7 41 44 22 48 (.U 9 true 9 40 44 22 48 (.U 36 true 10 36 44 22 48 (.U 47 false 13 20 35 33 47 (.U 43 false 20 20 41 11 43 (.U 50 false 20 20 41 39 50 (.U 45 true 22 26 45 26 50 (.U 52 true 22 43 50 22 52 (.L 26 26 47 22 50 false)))))))))))))))))))))))))))))) (.U 25 true 11 11 25 11 26 (.B 29 (.U 14 false 0 13 14 23 29 (.U 43 false 13 13 29 23 43 (.U 40 false 13 23 40 0 29 (.U 12 true 11 12 26 26 43 (.B 28 (.U 42 false 12 13 28 23 42 (.U 24 true 14 24 42 10 43 (.U 1 true 1 40 42 10 43 (.U 22 false 1 22 25 13 28 (.U 3 true 3 22 26 26 43 (.U 6 false 0 0 3 12 6 (.U 15 false 0 0 3 25 15 (.U 2 true 2 2 6 22 15 (.U 4 true 4 10 14 11 15 (.U 38 true 6 38 42 10 43 (.U 7 false 7 7 12 0 4 (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 26 43 (.U 30 true 10 15 30 22 42 (.U 39 true 11 22 39 15 43 (.U 46 false 12 13 28 39 46 (.U 47 false 13 13 29 39 47 (.U 41 true 15 22 41 10 42 (.U 16 false 16 16 39 4 28 (.U 21 true 16 21 42 10 43 (.U 35 true 16 35 46 10 47 (.U 45 false 23 25 45 1 41 (.U 50 true 26 26 47 22 50 (.U 27 false 0 0 3 38 27 (.L 0 1 4 39 28 true))))))))))))))))))))))))) (.U 24 true 10 11 24 28 43 (.U 30 true 10 14 28 11 30 (.U 41 true 10 28 41 11 43 (.U 42 true 11 28 42 10 43 (.U 22 false 13 13 29 22 41 (.U 27 false 0 25 27 12 30 (.U 3 true 3 22 26 10 27 (.U 4 true 4 22 27 11 28 (.U 7 false 7 7 12 0 4 (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 10 27 (.U 20 true 7 20 27 11 28 (.U 34 false 12 18 34 18 41 (.U 47 false 20 20 41 23 47 (.U 50 true 26 26 47 22 50 (.U 6 false 0 0 3 12 6 (.U 15 false 0 0 3 25 15 (.U 17 false 0 17 20 20 29 (.U 2 true 2 2 6 22 15 (.U 39 true 6 39 43 22 47 (.U 35 true 7 35 43 22 47 (.U 9 true 9 17 27 11 28 (.U 36 true 10 14 28 17 36 (.U 45 false 12 39 45 2 42 (.U 16 false 13 13 29 16 36 (.U 44 false 13 20 35 23 44 (.U 48 false 13 20 35 39 48 (.U 33 true 15 33 44 22 48 (.U 21 true 17 21 43 22 47 (.L 20 20 41 39 50 true))))))))))))))))))))))))))))))))))) (.U 12 true 11 12 26 12 29 (.B 7 (.U 4 false 7 7 12 0 4 (.U 14 false 7 7 12 12 14 (.U 22 false 7 7 12 22 25 (.U 28 true 10 14 28 10 29 (.U 30 true 11 14 29 10 30 (.U 41 true 11 14 29 22 41 (.U 42 false 12 13 28 23 42 (.U 27 false 0 25 27 12 30 (.U 3 true 3 22 26 10 27 (.U 15 true 4 10 14 11 15 (.U 40 true 4 22 27 22 40 (.U 6 false 7 7 12 3 6 (.U 8 false 7 8 13 13 15 (.U 17 false 7 17 25 3 15 (.U 19 true 8 10 19 17 26 (.U 20 true 8 11 20 8 14 (.U 18 true 8 18 26 10 27 (.U 43 true 10 29 42 10 43 (.U 46 true 10 29 42 22 46 (.U 24 false 12 13 28 24 43 (.U 39 false 12 13 28 39 46 (.U 34 false 12 18 34 7 28 (.U 1 false 13 23 40 1 30 (.L 13 23 40 13 43 true)))))))))))))))))))))))) (.U 18 true 7 10 18 18 26 (.B 19 (.B 27 (.U 16 false 0 16 19 18 27 (.U 15 false 0 25 27 0 15 (.U 30 false 0 25 27 12 30 (.U 35 false 0 25 27 18 35 (.U 36 false 0 25 27 19 36 (.U 42 false 0 25 27 25 42 (.U 1 true 1 26 29 10 30 (.U 22 true 10 15 30 22 42 (.U 43 true 10 29 42 10 43 (.U 44 true 10 29 42 16 44 (.U 14 true 11 14 29 10 30 (.U 40 false 13 23 40 13 43 (.U 47 false 13 27 43 22 47 (.U 32 true 15 16 36 32 47 (.U 39 true 16 16 39 29 47 (.U 46 true 16 35 46 10 47 (.U 45 false 23 25 45 13 46 (.U 3 false 0 0 3 23 14 (.U 41 false 0 13 14 39 41 (.U 24 false 0 22 24 12 27 (.L 1 22 25 1 14 true))))))))))))))))))))) (.B 40 (.U 42 false 13 23 40 12 42 (.U 43 false 13 23 40 13 43 (.U 46 false 13 23 40 25 46 (.L 10 29 42 10 43 false)))) (.B 20 (.B 34 (.U 17 false 0 17 20 23 34 (.U 21 false 12 18 34 0 21 (.U 36 false 12 18 34 12 36 (.U 41 false 12 18 34 18 41 (.U 42 false 12 18 34 19 42 (.U 43 false 12 18 34 20 43 (.U 16 true 16 21 42 10 43 (.U 28 false 0 16 19 20 28 (.U 24 false 0 16 19 24 34 (.U 1 false 1 16 20 23 34 (.U 8 true 1 24 27 8 21 (.L 1 24 27 11 28 false)))))))))))) (.B 28 (.U 16 false 0 16 19 20 28 (.U 17 false 0 17 20 19 28 (.U 9 true 9 16 26 10 27 (.U 42 false 9 19 28 23 42 (.U 43 true 10 29 42 10 43 (.U 44 true 10 29 42 16 44 (.U 24 false 12 13 28 24 43 (.U 35 false 13 20 35 23 44 (.U 14 true 14 17 35 16 42 (.U 3 false 0 0 3 23 14 (.U 22 true 3 22 26 10 27 (.U 41 true 7 16 24 27 41 (.U 8 true 8 27 35 16 42 (.U 47 false 14 23 41 23 47 (.U 39 true 16 16 39 29 47 (.U 46 true 16 35 46 10 47 (.U 48 false 18 28 44 22 48 (.U 50 false 20 20 41 39 50 (.U 45 false 23 25 45 13 46 (.U 2 true 24 24 45 2 42 (.L 24 24 45 26 50 false))))))))))))))))))))) (.U 14 true 10 14 28 10 29 (.U 3 false 0 0 3 23 14 (.U 22 true 3 22 26 10 27 (.U 24 true 3 24 28 10 29 (.U 32 true 3 32 34 7 28 (.U 30 false 0 13 14 24 30 (.U 2 false 0 22 24 2 14 (.U 1 false 1 22 25 1 14 (.L 1 26 29 10 30 false))))))))))) (.U 28 true 7 20 27 11 28 (.U 22 true 7 20 27 22 40 (.U 8 true 8 11 20 20 29 (.U 16 false 8 16 25 13 28 (.U 9 true 9 16 26 10 27 (.U 42 false 9 19 28 23 42 (.U 24 true 10 11 24 7 20 (.U 33 true 10 16 33 20 40 (.U 44 true 10 26 40 20 44 (.U 43 true 10 29 42 10 43 (.L 12 13 28 24 43 true)))))))))))))) (.U 20 true 7 11 19 10 20 (.U 17 true 7 11 19 17 26 (.U 35 true 7 11 19 26 35 (.U 27 true 7 19 26 10 27 (.U 43 true 7 19 26 26 43 (.U 8 false 8 27 35 17 43 (.U 9 false 9 17 27 18 35 (.U 28 true 9 19 28 10 29 (.U 16 false 12 13 28 16 35 (.U 36 false 12 13 28 17 36 (.U 42 false 12 13 28 23 42 (.U 24 false 12 13 28 24 43 (.U 34 false 12 18 34 20 43 (.L 13 20 35 17 43 true))))))))))))))))))))) (.U 27 true 10 13 26 10 27 (.U 30 true 10 13 26 13 30 (.U 43 true 10 13 26 26 43 (.U 29 false 0 27 29 23 43 (.U 12 true 10 13 26 12 29 (.U 25 false 0 25 27 12 30 (.U 2 false 2 23 27 12 30 (.U 28 true 2 25 28 10 29 (.U 7 false 7 7 12 27 30 (.U 18 true 7 10 18 7 13 (.U 41 true 10 13 26 25 41 (.U 11 true 11 11 25 11 26 (.U 34 false 12 18 34 18 41 (.U 14 false 14 23 41 11 43 (.U 20 false 20 20 41 11 43 (.U 40 false 0 40 41 11 43 (.U 4 false 4 23 28 11 30 (.U 8 true 8 25 34 8 29 (.U 16 true 10 13 26 16 34 (.U 36 true 10 13 26 20 36 (.U 44 true 10 26 40 20 44 (.U 46 true 10 26 40 25 46 (.U 42 false 11 28 42 16 44 (.U 15 false 15 16 36 16 43 (.U 39 false 16 16 39 28 46 (.U 48 false 23 28 46 16 48 (.U 19 false 0 16 19 18 27 (.U 1 true 1 10 13 13 15 (.U 24 false 1 24 27 11 28 (.U 32 false 1 27 30 32 44 (.U 37 false 1 27 30 37 46 (.U 6 true 2 2 6 37 29 (.U 22 true 2 13 15 22 29 (.U 38 true 2 13 15 38 42 (.U 21 true 2 20 21 32 42 (.U 33 true 2 33 34 19 42 (.U 3 true 3 32 34 19 42 (.U 47 true 4 24 29 39 47 (.U 31 true 4 31 34 19 42 (.U 5 false 5 16 21 16 30 (.U 35 true 5 32 35 39 48 (.L 5 39 42 32 48 false)))))))))))))))))))))))))))))))))))))))))))) (.U 24 true 10 10 23 10 24 (.B 26 (.U 43 false 0 24 26 26 43 (.U 29 true 10 10 23 29 43 (.U 12 false 0 24 26 12 29 (.B 13 (.U 30 false 0 24 26 13 30 (.B 22 (.U 41 false 13 13 29 22 41 (.U 47 true 10 10 23 41 47 (.U 39 false 13 13 29 39 47 (.U 50 false 26 26 47 22 50 (.U 28 true 10 28 41 39 50 (.U 37 true 10 30 43 37 50 (.U 14 true 14 23 41 39 50 (.U 16 true 16 16 39 41 50 (.U 20 true 20 20 41 39 50 (.U 52 false 24 28 47 37 52 (.U 3 false 0 0 3 37 26 (.U 19 false 0 16 19 20 28 (.U 17 false 0 17 20 16 26 (.U 2 false 0 22 24 2 14 (.U 7 false 0 22 24 7 20 (.U 34 false 0 24 26 16 34 (.U 36 false 0 24 26 20 36 (.U 45 false 0 24 26 37 45 (.U 35 false 0 26 28 16 35 (.U 1 false 1 16 20 16 26 (.U 27 true 2 23 27 12 30 (.U 33 true 2 33 34 12 36 (.U 40 true 2 39 40 1 30 (.U 15 true 3 12 15 39 43 (.U 32 true 3 32 34 12 36 (.U 4 false 4 22 27 0 15 (.U 31 true 4 31 34 12 36 (.U 5 true 7 7 12 2 5 (.U 6 true 7 7 12 3 6 (.L 7 7 12 34 36 false)))))))))))))))))))))))))))))) (.U 39 true 10 10 23 22 39 (.U 47 true 10 30 43 22 47 (.L 13 13 29 39 47 true))))) (.U 7 true 7 7 12 10 13 (.U 27 true 10 10 23 13 27 (.U 40 true 13 23 40 13 43 (.B 20 (.U 17 false 0 17 20 17 27 (.U 22 false 0 22 24 7 20 (.U 36 false 0 24 26 20 36 (.U 16 false 7 16 24 7 20 (.U 15 false 7 20 27 0 15 (.U 41 false 7 20 27 24 41 (.U 39 true 10 10 23 22 39 (.U 47 true 10 10 23 41 47 (.U 21 true 10 21 36 16 43 (.U 28 true 12 13 28 17 36 (.U 34 true 13 17 34 12 36 (.L 15 16 36 16 43 false)))))))))))) (.U 8 true 10 10 23 8 20 (.U 34 true 10 10 23 20 34 (.U 16 false 0 24 26 16 34 (.U 25 false 8 25 34 8 29 (.U 11 true 10 10 23 11 25 (.U 19 false 7 11 19 24 34 (.B 1 (.U 15 false 0 24 26 1 15 (.U 21 false 1 24 27 8 21 (.U 28 false 1 24 27 11 28 (.U 22 false 1 24 27 22 40 (.U 41 false 1 24 27 24 41 (.U 39 true 10 10 23 22 39 (.U 42 true 10 10 23 28 42 (.U 47 true 10 10 23 41 47 (.U 33 true 10 16 33 21 43 (.U 36 true 10 21 36 16 43 (.U 14 false 11 14 29 39 47 (.U 35 true 12 13 28 16 35 (.U 49 false 26 39 49 1 47 (.U 9 false 0 7 9 33 27 (.U 44 false 0 27 29 33 44 (.L 0 27 29 39 47 true)))))))))))))))) (.U 5 true 1 10 13 1 5 (.U 15 true 1 10 13 13 15 (.U 21 true 1 10 13 20 21 (.U 28 true 1 10 13 25 28 (.U 30 false 0 26 28 11 30 (.B 22 (.U 4 false 0 22 24 4 15 (.U 41 false 0 22 24 27 41 (.U 9 false 9 9 15 22 29 (.U 47 true 10 10 23 41 47 (.U 39 false 11 22 39 29 47 (.U 45 true 12 39 45 1 41 (.U 14 true 16 16 39 14 41 (.U 50 true 16 16 39 41 50 (.U 42 true 20 20 41 10 42 (.U 33 false 21 33 47 22 50 (.U 2 false 22 26 45 2 42 (.L 22 26 45 26 50 true)))))))))))) (.U 14 true 1 22 25 1 14 (.U 3 false 3 11 14 11 15 (.U 9 false 8 9 14 11 15 (.U 39 true 10 10 23 22 39 (.U 47 true 10 30 43 22 47 (.L 11 14 29 39 47 true))))))))))))))))))))))))))) (.U 12 true 10 10 23 12 26 (.B 27 (.U 22 false 0 22 24 12 27 (.U 7 false 7 7 12 24 27 (.U 18 true 7 10 18 18 26 (.U 19 true 10 10 23 7 19 (.U 39 true 10 10 23 22 39 (.U 16 false 0 16 19 18 27 (.B 25 (.U 15 false 0 25 27 0 15 (.U 30 false 0 25 27 12 30 (.U 35 false 0 25 27 18 35 (.U 36 false 0 25 27 19 36 (.U 41 false 0 25 27 24 41 (.U 42 false 0 25 27 25 42 (.U 1 true 1 23 26 1 15 (.U 2 true 2 26 30 22 42 (.U 5 true 5 23 30 22 42 (.U 28 true 10 10 23 28 42 (.U 44 true 10 10 23 35 44 (.U 47 true 10 10 23 41 47 (.U 13 true 10 13 26 13 30 (.L 10 15 30 22 42 false)))))))))))))) (.U 33 true 7 22 33 7 25 (.U 11 true 10 10 23 11 25 (.B 13 (.U 15 false 0 11 13 13 15 (.U 34 false 0 11 13 33 34 (.U 40 false 0 11 13 39 40 (.U 1 true 1 23 26 1 15 (.U 28 false 1 24 27 11 28 (.U 30 false 1 24 27 12 30 (.U 35 false 1 24 27 18 35 (.U 36 false 1 24 27 19 36 (.U 41 false 1 24 27 24 41 (.U 2 true 2 25 28 16 35 (.U 3 true 3 22 26 16 34 (.U 4 true 4 23 28 16 35 (.U 5 true 5 22 28 16 35 (.U 17 true 7 17 25 26 41 (.U 43 true 7 28 36 16 43 (.U 8 true 8 16 25 26 41 (.U 21 false 8 19 27 8 21 (.U 9 true 9 16 26 16 34 (.U 20 true 10 10 23 20 34 (.U 42 true 10 10 23 28 42 (.U 44 true 10 10 23 35 44 (.U 47 true 10 10 23 41 47 (.U 14 true 10 14 28 16 35 (.U 46 true 10 26 40 25 46 (.U 29 false 11 14 29 33 44 (.U 45 false 12 39 45 2 42 (.U 49 true 22 26 45 23 49 (.U 50 true 22 26 45 26 50 (.U 38 false 27 38 49 0 46 (.U 6 false 0 0 3 12 6 (.L 0 1 4 11 5 true))))))))))))))))))))))))))))))) (.U 30 true 10 13 26 13 30 (.U 34 true 10 13 26 16 34 (.U 41 true 10 13 26 25 41 (.U 43 true 10 13 26 26 43 (.U 20 false 11 20 34 18 41 (.U 21 false 12 18 34 0 21 (.U 36 false 12 18 34 12 36 (.L 12 18 34 18 41 true)))))))))))))))))) (.U 1 true 1 23 26 10 27 (.U 13 true 10 10 23 13 27 (.B 7 (.U 4 false 7 7 12 0 4 (.U 14 false 7 7 12 12 14 (.U 3 true 10 10 23 3 14 (.U 29 true 10 10 23 14 29 (.U 40 false 12 24 40 0 29 (.U 6 false 0 0 3 12 6 (.U 22 true 4 22 27 22 40 (.U 25 false 7 7 12 22 25 (.U 11 true 10 10 23 11 25 (.U 46 true 10 26 40 25 46 (.U 41 false 13 13 29 22 41 (.U 38 false 13 13 29 38 46 (.U 42 true 14 23 41 10 42 (.U 47 true 14 23 41 23 47 (.U 45 false 24 24 45 13 46 (.U 5 false 0 11 13 1 5 (.U 15 false 0 11 13 13 15 (.U 20 false 0 22 24 7 20 (.U 39 true 4 10 14 39 41 (.U 37 true 5 10 15 37 41 (.U 31 false 7 31 39 29 47 (.U 8 true 10 10 23 8 20 (.U 34 true 10 10 23 20 34 (.U 49 true 10 10 23 45 49 (.U 44 true 10 26 40 20 44 (.U 9 false 11 22 39 9 34 (.U 21 false 11 22 39 21 44 (.U 28 false 11 22 39 28 46 (.L 11 22 39 29 47 true))))))))))))))))))))))))))))) (.U 18 true 7 10 18 18 26 (.U 19 true 7 19 26 10 27 (.B 40 (.U 29 false 12 24 40 0 29 (.U 30 false 12 24 40 1 30 (.U 42 false 12 24 40 12 42 (.U 43 false 12 24 40 13 43 (.U 14 true 10 10 23 14 29 (.U 28 true 10 10 23 28 42 (.L 10 10 23 29 43 false))))))) (.B 22 (.U 34 false 0 22 24 19 34 (.U 20 true 10 10 23 20 34 (.B 28 (.U 16 false 0 16 19 20 28 (.U 17 false 0 17 20 19 28 (.U 43 false 0 22 24 28 43 (.U 25 false 1 22 25 13 28 (.U 11 true 7 17 25 11 26 (.U 41 true 7 17 25 26 41 (.U 42 true 7 17 25 27 42 (.U 46 true 7 17 25 40 46 (.U 8 false 8 11 20 19 28 (.U 29 true 8 25 34 8 29 (.U 35 true 8 27 35 17 43 (.U 9 true 9 16 26 10 27 (.U 30 false 9 19 28 11 30 (.U 39 false 9 19 28 39 46 (.L 9 20 29 22 41 true))))))))))))))) (.U 9 true 9 23 34 7 28 (.U 42 true 10 10 23 28 42 (.B 14 (.U 30 false 0 13 14 24 30 (.U 2 false 0 22 24 2 14 (.U 25 false 1 22 25 1 14 (.U 11 true 2 23 27 11 28 (.U 29 true 2 25 28 10 29 (.U 33 true 2 33 34 7 28 (.U 8 false 8 11 20 8 14 (.L 8 25 34 7 28 false)))))))) (.U 3 true 10 10 23 3 14 (.U 29 true 10 10 23 14 29 (.U 41 false 13 13 29 22 41 (.U 47 true 14 23 41 23 47 (.U 6 false 0 0 3 12 6 (.U 17 false 0 17 20 20 29 (.U 16 false 1 16 20 20 29 (.U 15 false 3 12 15 22 29 (.U 25 true 7 17 25 26 41 (.U 39 false 9 20 29 39 47 (.U 35 true 10 14 28 16 35 (.U 36 true 10 14 28 17 36 (.U 46 true 10 14 28 39 46 (.U 44 true 10 28 41 17 44 (.U 50 true 10 28 41 39 50 (.U 33 false 13 13 29 33 44 (.U 38 false 13 13 29 38 46 (.U 32 false 13 20 35 32 46 (.U 48 true 14 23 41 33 48 (.U 2 true 16 16 39 2 27 (.U 4 true 16 16 39 4 28 (.L 16 16 39 14 41 false)))))))))))))))))))))))))))) (.U 2 true 2 23 27 22 40 (.U 3 true 3 22 26 10 27 (.U 4 true 4 22 27 22 40 (.U 20 true 7 20 27 22 40 (.U 39 true 10 10 23 22 39 (.U 6 false 0 0 3 12 6 (.U 15 false 0 1 4 24 15 (.U 28 false 0 1 4 39 28 (.U 42 true 10 10 23 28 42 (.U 34 false 12 18 34 19 42 (.U 45 false 12 39 45 2 42 (.U 49 true 22 26 45 23 49 (.U 50 true 22 26 45 26 50 (.U 9 true 9 23 34 7 28 (.U 41 false 20 20 41 39 50 (.U 29 true 6 22 29 22 41 (.U 47 false 9 20 29 39 47 (.L 10 10 23 41 47 false)))))))))))))))))))))))))))))))

def n2aPt (i : Nat) : Nat × Nat :=
  match i with
  | 0 => (2, 1)
  | 1 => (2, 2)
  | 2 => (2, 3)
  | 3 => (2, 4)
  | 4 => (2, 5)
  | 5 => (3, 1)
  | 6 => (3, 2)
  | 7 => (3, 3)
  | 8 => (3, 4)
  | 9 => (3, 5)
  | 10 => (4, 1)
  | 11 => (4, 2)
  | 12 => (4, 3)
  | 13 => (4, 4)
  | 14 => (4, 5)
  | 15 => (5, 1)
  | 16 => (5, 2)
  | 17 => (5, 3)
  | 18 => (5, 4)
  | 19 => (5, 5)
  | 20 => (6, 1)
  | 21 => (6, 2)
  | 22 => (6, 3)
  | 23 => (6, 4)
  | 24 => (6, 5)
  | 25 => (7, 1)
  | 26 => (7, 2)
  | 27 => (7, 3)
  | 28 => (7, 4)
  | 29 => (7, 5)
  | 30 => (8, 1)
  | 31 => (8, 2)
  | 32 => (8, 3)
  | 33 => (8, 4)
  | 34 => (8, 5)
  | 35 => (9, 1)
  | 36 => (9, 2)
  | 37 => (9, 3)
  | 38 => (9, 4)
  | 39 => (9, 5)
  | 40 => (10, 1)
  | 41 => (10, 2)
  | 42 => (10, 3)
  | 43 => (10, 4)
  | 44 => (10, 5)
  | 45 => (11, 1)
  | 46 => (11, 2)
  | 47 => (11, 3)
  | 48 => (11, 4)
  | 49 => (11, 5)
  | 50 => (12, 1)
  | 51 => (12, 2)
  | 52 => (12, 3)
  | 53 => (12, 4)
  | 54 => (12, 5)
  | _ => (0, 0)
def n2aTree : ProofTree :=
  (.B 1 (.U 11 false 0 1 0 0 11 (.U 12 false 0 1 0 1 12 (.U 13 false 1 1 1 1 13 (.B 6 (.U 17 false 0 1 0 6 17 (.U 18 false 1 1 1 6 18 (.U 23 false 1 6 6 6 23 (.B 5 (.U 16 false 0 1 0 5 16 (.U 21 false 0 6 5 5 21 (.U 22 false 0 6 5 6 22 (.U 43 true 11 11 21 11 43 (.U 44 true 11 11 21 12 44 (.U 48 true 11 11 21 16 48 (.U 49 true 11 11 21 17 49 (.U 53 true 11 11 21 21 53 (.U 54 true 11 11 21 22 54 (.U 32 false 0 1 0 32 43 (.U 33 false 0 1 0 33 44 (.U 37 false 0 1 0 37 48 (.U 38 false 0 1 0 38 49 (.U 42 false 0 1 0 42 53 (.L 0 1 0 43 54 true))))))))))))))) (.U 33 true 5 13 17 5 33 (.U 39 true 5 13 17 11 39 (.U 22 false 0 1 0 22 33 (.U 28 false 0 1 0 28 39 (.U 44 false 0 1 0 33 44 (.U 21 false 1 1 1 21 33 (.U 27 false 1 1 1 27 39 (.U 16 false 1 6 6 16 33 (.U 2 true 2 11 12 5 28 (.U 7 true 5 7 11 5 27 (.U 8 true 5 8 12 5 28 (.U 15 true 5 11 15 18 44 (.U 32 true 5 12 16 5 32 (.U 38 true 5 12 16 11 38 (.U 43 true 5 12 16 16 43 (.L 5 12 16 17 44 false)))))))))))))))))))) (.U 28 true 6 6 11 6 28 (.U 33 true 6 6 11 11 33 (.U 34 true 6 6 11 12 34 (.U 17 false 0 1 0 17 28 (.U 22 false 0 1 0 22 33 (.U 23 false 0 1 0 23 34 (.U 39 false 0 1 0 28 39 (.U 44 false 0 1 0 33 44 (.U 16 false 1 1 1 16 28 (.U 21 false 1 1 1 21 33 (.U 2 true 2 11 12 16 39 (.U 5 true 5 12 16 12 39 (.U 38 true 6 6 11 16 38 (.L 6 6 11 17 39 false)))))))))))))))))) (.U 13 true 1 1 1 1 13 (.B 5 (.B 6 (.U 16 false 0 6 5 0 16 (.U 21 false 0 6 5 5 21 (.U 22 false 0 6 5 6 22 (.U 29 false 0 6 5 13 29 (.U 10 true 1 1 1 10 22 (.U 28 true 1 1 1 16 28 (.U 17 true 1 1 1 17 29 (.U 33 true 1 1 1 21 33 (.U 34 true 1 1 1 22 34 (.U 2 true 1 2 2 16 29 (.U 43 true 1 16 16 16 43 (.U 48 true 1 16 16 21 48 (.U 49 true 1 16 16 22 49 (.U 53 true 1 21 21 21 53 (.U 54 true 1 21 21 22 54 (.L 2 5 6 0 17 true)))))))))))))))) (.U 18 true 1 1 1 6 18 (.U 23 true 1 6 6 6 23 (.U 12 false 0 13 12 0 23 (.U 24 true 1 1 1 12 24 (.U 29 true 1 6 6 12 29 (.U 9 false 5 9 13 0 24 (.U 14 false 5 14 18 0 29 (.U 7 false 7 7 13 0 24 (.U 19 false 0 19 18 0 29 (.U 34 false 0 24 23 0 34 (.U 39 false 0 24 23 5 39 (.U 2 true 1 1 1 2 14 (.L 1 1 1 7 19 false)))))))))))))) (.U 17 true 1 1 1 5 17 (.U 21 true 1 5 5 5 21 (.B 11 (.U 10 false 0 11 10 0 21 (.U 22 true 1 1 1 10 22 (.U 26 true 1 5 5 10 26 (.U 31 true 1 10 10 10 31 (.U 6 false 6 6 11 0 22 (.U 32 false 11 11 21 0 32 (.U 43 false 11 11 21 11 43 (.U 49 false 11 11 21 17 49 (.U 53 false 11 11 21 21 53 (.U 54 false 11 11 21 22 54 (.U 42 false 11 21 31 0 42 (.U 12 false 0 12 11 0 22 (.U 20 false 0 21 20 0 31 (.U 18 true 1 1 1 6 18 (.U 24 true 1 1 1 12 24 (.L 1 1 1 20 32 false)))))))))))))))) (.U 23 true 1 1 1 11 23 (.U 27 true 1 5 5 11 27 (.U 33 true 1 11 11 11 33 (.U 44 false 13 21 33 0 44 (.U 12 false 0 13 12 0 23 (.U 16 false 0 17 16 0 27 (.U 22 false 0 23 22 0 33 (.U 10 true 1 1 1 10 22 (.U 24 true 1 1 1 12 24 (.U 28 true 1 1 1 16 28 (.U 34 true 1 1 1 22 34 (.U 32 true 1 1 1 32 44 (.U 6 true 1 5 5 6 22 (.U 38 true 1 5 5 22 38 (.L 1 11 11 22 44 false)))))))))))))))))))))

def n2bTree : ProofTree :=
  (.B 1 (.U 11 false 0 0 11 1 11 (.U 12 false 0 1 12 1 12 (.U 13 false 1 1 13 1 13 (.B 5 (.U 16 false 0 5 16 1 16 (.U 17 false 1 5 17 1 17 (.U 21 false 5 5 21 1 21 (.B 54 (.U 43 false 0 43 54 1 54 (.U 42 false 1 42 54 1 54 (.U 38 false 5 38 54 1 54 (.U 6 true 6 21 38 6 43 (.U 37 false 6 37 54 1 54 (.U 33 true 11 11 33 11 43 (.U 48 true 11 16 38 11 48 (.U 49 true 11 16 38 12 49 (.U 53 true 11 16 38 16 53 (.U 22 false 0 22 33 1 33 (.U 44 false 0 33 44 1 44 (.U 18 false 1 6 18 1 18 (.U 36 false 1 36 48 1 48 (.U 41 false 1 41 53 1 53 (.U 32 false 5 32 48 1 48 (.L 5 33 49 0 48 true)))))))))))))))) (.U 34 true 11 12 34 21 54 (.U 38 true 11 16 38 17 54 (.U 39 true 11 17 39 16 54 (.U 43 true 11 21 43 12 54 (.U 44 true 12 21 44 11 54 (.U 23 false 0 23 34 1 34 (.U 27 false 0 27 38 1 38 (.U 28 false 0 28 39 0 38 (.U 32 false 0 32 43 1 43 (.U 33 false 0 33 44 0 43 (.U 49 false 0 38 49 1 49 (.U 22 false 1 22 34 1 34 (.U 26 false 1 26 38 1 38 (.U 31 false 1 31 43 1 43 (.U 18 false 5 18 34 1 34 (.U 6 true 6 6 23 6 28 (.U 10 true 10 11 32 18 49 (.U 48 true 11 11 33 16 48 (.L 11 11 33 17 49 false))))))))))))))))))))))) (.B 21 (.U 10 false 0 10 21 1 21 (.U 32 false 0 21 32 1 32 (.U 33 false 1 21 33 1 33 (.U 28 true 5 12 28 5 32 (.U 29 true 5 13 29 5 33 (.U 2 true 10 11 32 2 33 (.U 36 true 10 11 32 5 36 (.U 41 true 10 11 32 10 41 (.U 42 true 10 11 32 11 42 (.U 43 true 10 11 32 12 43 (.U 44 true 10 11 32 13 44 (.U 37 true 10 12 33 5 37 (.U 15 false 15 15 41 1 41 (.U 16 false 16 16 43 0 42 (.U 53 false 21 21 53 1 53 (.U 17 false 0 17 28 1 28 (.U 18 false 0 18 29 0 28 (.U 25 false 0 25 36 1 36 (.U 26 false 0 26 37 0 36 (.U 39 false 0 28 39 1 39 (.U 30 false 0 30 41 1 41 (.U 31 false 0 31 42 0 41 (.U 47 false 0 36 47 1 47 (.U 48 false 0 37 48 1 48 (.U 52 false 0 41 52 1 52 (.U 54 false 0 43 54 1 54 (.U 14 false 1 2 14 1 14 (.U 49 false 1 37 49 1 49 (.U 34 false 2 21 34 1 34 (.U 3 true 3 25 39 10 48 (.L 5 10 26 5 30 false))))))))))))))))))))))))))))))) (.U 25 true 5 5 21 5 25 (.U 31 true 5 5 21 11 31 (.U 32 true 5 5 21 12 32 (.U 33 true 5 5 21 13 33 (.U 41 true 5 5 21 21 41 (.U 10 false 10 10 31 1 31 (.U 15 false 15 15 41 1 41 (.U 20 false 0 20 31 1 31 (.U 22 false 0 22 33 0 32 (.U 36 false 0 25 36 1 36 (.U 30 false 0 30 41 1 41 (.U 42 false 0 31 42 0 41 (.U 43 false 0 32 43 1 43 (.U 44 false 0 33 44 1 44 (.U 52 false 0 41 52 1 52 (.U 37 false 1 25 37 1 37 (.U 53 false 1 41 53 1 53 (.U 2 true 2 30 43 2 44 (.U 54 false 2 41 54 1 54 (.U 3 true 3 30 44 10 53 (.L 5 5 21 10 30 false)))))))))))))))))))))))))) (.U 13 true 1 1 13 1 13 (.B 11 (.U 10 false 0 0 11 0 10 (.U 3 false 0 0 11 3 13 (.U 21 false 0 0 11 11 21 (.U 23 false 0 0 11 13 23 (.U 22 true 1 10 22 1 22 (.U 33 true 1 21 33 1 33 (.U 2 true 2 10 23 1 23 (.U 24 true 3 10 24 1 24 (.U 5 true 5 5 21 1 21 (.U 29 false 5 13 29 5 33 (.U 6 true 6 6 23 1 23 (.U 28 false 6 11 28 6 33 (.U 7 true 7 10 28 1 28 (.U 8 true 8 10 29 1 29 (.U 31 true 10 10 31 1 31 (.U 42 true 10 21 42 1 42 (.U 44 true 10 23 44 1 44 (.U 49 true 10 28 49 1 49 (.U 32 false 11 11 33 0 32 (.U 34 false 11 11 33 2 34 (.U 37 false 11 11 33 5 37 (.U 38 false 11 11 33 6 38 (.U 39 false 11 11 33 7 39 (.U 43 false 11 11 33 11 43 (.U 12 false 11 11 33 12 44 (.U 17 false 11 11 33 17 49 (.U 54 false 11 11 33 22 54 (.U 20 false 11 20 42 8 49 (.U 48 false 11 22 44 5 48 (.L 11 22 44 6 49 true)))))))))))))))))))))))))))))) (.U 23 true 1 11 23 1 23 (.U 33 true 11 11 33 1 33 (.U 24 false 0 13 24 0 23 (.U 34 false 0 23 34 0 33 (.U 12 true 1 12 24 1 24 (.U 22 true 1 22 34 1 34 (.U 2 true 2 11 24 1 24 (.U 6 false 6 6 23 0 22 (.U 7 true 6 7 24 1 24 (.U 28 true 6 11 28 1 28 (.U 17 true 6 17 34 1 34 (.L 0 2 13 0 12 true)))))))))))))))


/-- =========================================================================
    THEOREM 5: DIAGONAL BASE CERTIFICATE R2(S3(0, 0)) <= 13
    ========================================================================= -/
theorem diag_base_tree_ok :
    checkTree 13 0 0 0 0 diagPt (tSet .empty 0 true) diagTree = true := by
  decide

theorem diag_pt_bounds (i : Nat) (hi : i < 13) :
    1 ≤ ((diagPt i).1 : Int) - 2 ∧ ((diagPt i).1 : Int) - 2 ≤ 13 := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 => decide
  | n + 13 => grind

theorem diag_base_upper_13 (chi : Int → Bool) : hasMonoS3 0 0 13 chi := by
  have hm := sym_root_sound 13 0 0 0 0 diagPt (by grind) (by grind) diagTree
    diag_base_tree_ok (fun i => chi (((diagPt i).1 : Int) - 2))
  rcases hm with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
  unfold isAdm at hadm
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
  rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, _⟩, _⟩⟩
  have b1 := diag_pt_bounds i1 hi1
  have b2 := diag_pt_bounds i2 hi2
  have bz := diag_pt_bounds iz hiz
  have b3 := diag_pt_bounds iy1 hiy1
  have b4 := diag_pt_bounds iy0 hiy0
  exact ⟨((diagPt i1).1 : Int) - 2, ((diagPt i2).1 : Int) - 2, ((diagPt iz).1 : Int) - 2,
         ((diagPt iy1).1 : Int) - 2, ((diagPt iy0).1 : Int) - 2,
         b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
         by grind, by grind, e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 6: ALL NONNEGATIVE DIAGONAL c >= 0 => R2(S3(c, c)) <= 12c + 13
    Exact forward affine homomorphism phi(t) = t*(c + 1) - c.
    ========================================================================= -/
theorem diag_nonneg_upper_all (c : Int) (hc : 0 ≤ c) (chi : Int → Bool) :
    hasMonoS3 c c (12 * c + 13) chi := by
  have hbase := diag_base_upper_13 (fun t => chi (t * (c + 1) - c))
  rcases hbase with ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
                     he1, he2, e1, e2, e3, e4⟩
  have mul_lo : ∀ t : Int, 1 ≤ t → 1 ≤ t * (c + 1) - c := by
    intro t ht
    have : 0 ≤ (t - 1) * (c + 1) := Int.mul_nonneg (by grind) (by grind)
    have hmul : (t - 1) * (c + 1) = t * (c + 1) - (c + 1) := by rw [Int.sub_mul, Int.one_mul]
    grind
  have mul_hi : ∀ t : Int, t ≤ 13 → t * (c + 1) - c ≤ 12 * c + 13 := by
    intro t ht
    have : 0 ≤ (13 - t) * (c + 1) := Int.mul_nonneg (by grind) (by grind)
    have hmul : (13 - t) * (c + 1) = 13 * (c + 1) - t * (c + 1) := by rw [Int.sub_mul]
    have h13 : 13 * (c + 1) = 13 * c + 13 := by grind
    grind
  have he1' : (x1 * (c + 1) - c) + (x2 * (c + 1) - c) + c = z * (c + 1) - c := by
    have hsum : x1 * (c + 1) + x2 * (c + 1) = (x1 + x2) * (c + 1) := (Int.add_mul x1 x2 (c + 1)).symm
    have hxz : x1 + x2 = z := by grind
    rw [hxz] at hsum; grind
  have he2' : (z * (c + 1) - c) + (y1 * (c + 1) - c) + c = y0 * (c + 1) - c := by
    have hsum : z * (c + 1) + y1 * (c + 1) = (z + y1) * (c + 1) := (Int.add_mul z y1 (c + 1)).symm
    have hzy : z + y1 = y0 := by grind
    rw [hzy] at hsum; grind
  exact ⟨x1 * (c + 1) - c, x2 * (c + 1) - c, z * (c + 1) - c, y1 * (c + 1) - c, y0 * (c + 1) - c,
         mul_lo x1 hx1l, mul_hi x1 hx1u, mul_lo x2 hx2l, mul_hi x2 hx2u,
         mul_lo z hzl, mul_hi z hzu, mul_lo y1 hy1l, mul_hi y1 hy1u,
         mul_lo y0 hy0l, mul_hi y0 hy0u, he1', he2', e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 7: ALL NEGATIVE DIAGONAL s = -c >= 1 => R2(S3(-s, -s)) <= floor(12s/13) + 1
    Self-solution v = s for 1 <= s <= 13; backward affine reflection psi(t) = s - t*d for s >= 14.
    ========================================================================= -/
theorem diag_neg_upper_all (s : Int) (hs : 1 ≤ s) (chi : Int → Bool) :
    hasMonoS3 (-s) (-s) ((12 * s) / 13 + 1) chi := by
  by_cases hsmall : s ≤ 13
  · refine ⟨s, s, s, s, s, hs, by grind, hs, by grind, hs, by grind, hs, by grind, hs, by grind,
            by grind, by grind, rfl, rfl, rfl, rfl⟩
  · let d : Int := (s - 1) / 13
    have hd_pos : 1 ≤ d := by grind
    have hd_lo : 13 * d ≤ s - 1 := by grind
    have hd_hi : s - d ≤ (12 * s) / 13 + 1 := by grind
    have hbase := diag_base_upper_13 (fun t => chi (s - t * d))
    rcases hbase with ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
                       he1, he2, e1, e2, e3, e4⟩
    have refl_lo : ∀ t : Int, t ≤ 13 → 1 ≤ s - t * d := by
      intro t ht
      have : 0 ≤ (13 - t) * d := Int.mul_nonneg (by grind) (by grind)
      have hmul : (13 - t) * d = 13 * d - t * d := Int.sub_mul 13 t d
      grind
    have refl_hi : ∀ t : Int, 1 ≤ t → s - t * d ≤ (12 * s) / 13 + 1 := by
      intro t ht
      have : 0 ≤ (t - 1) * d := Int.mul_nonneg (by grind) (by grind)
      have hmul : (t - 1) * d = t * d - d := by rw [Int.sub_mul, Int.one_mul]
      grind
    have he1' : (s - x1 * d) + (s - x2 * d) + (-s) = s - z * d := by
      have hsum : x1 * d + x2 * d = (x1 + x2) * d := (Int.add_mul x1 x2 d).symm
      have hxz : x1 + x2 = z := by grind
      rw [hxz] at hsum; grind
    have he2' : (s - z * d) + (s - y1 * d) + (-s) = s - y0 * d := by
      have hsum : z * d + y1 * d = (z + y1) * d := (Int.add_mul z y1 d).symm
      have hzy : z + y1 = y0 := by grind
      rw [hzy] at hsum; grind
    exact ⟨s - x1 * d, s - x2 * d, s - z * d, s - y1 * d, s - y0 * d,
           refl_lo x1 hx1u, refl_hi x1 hx1l, refl_lo x2 hx2u, refl_hi x2 hx2l,
           refl_lo z hzu, refl_hi z hzl, refl_lo y1 hy1u, refl_hi y1 hy1l,
           refl_lo y0 hy0u, refl_hi y0 hy0l, he1', he2', e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 8: UNIVERSAL REGIME A LOWER BOUND (-1 <= c < k => R2 >= 5c + 5k + 11)
    Explicit 3-block coloring R^M B^(3M) R^M on [1, 5M] where M = c + k + 2.
    ========================================================================= -/
def regimeALowerColor (c k v : Int) : Bool :=
  let M := c + k + 2
  (v ≤ M) || (4 * M + 1 ≤ v)

theorem regimeA_lower_all (c k : Int) (hc : -1 ≤ c) (hlt : c < k) :
    ¬ hasMonoS3 c k (5 * c + 5 * k + 10) (regimeALowerColor c k) := by
  intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
         he1, he2, hc1, hc2, hc3, hc4⟩
  unfold regimeALowerColor at hc1 hc2 hc3 hc4
  dsimp only at hc1 hc2 hc3 hc4
  cases hcz : ((z ≤ c + k + 2) || (4 * (c + k + 2) + 1 ≤ z))
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_false_iff, decide_eq_false_iff_not, Int.not_le] at hcz hc1 hc2 hc3 hc4
    grind
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
    rcases hc1 with h1 | h1 <;>
    rcases hc2 with h2 | h2 <;>
    rcases hcz with hz | hz <;>
    rcases hc3 with h3 | h3 <;>
    rcases hc4 with h4 | h4 <;>
    grind

/-- =========================================================================
    THEOREM 9: UNIVERSAL REGIME B LOWER BOUND (-1 <= k < c => R2 >= 5c + 6k + 12)
    Explicit 5-block coloring R^M B^(2M-p) R^M B^(M+p) R^p on [1, 5M+p]
    where p = k + 1, M = c + k + 2.
    ========================================================================= -/
def regimeBLowerColor (c k v : Int) : Bool :=
  let M := c + k + 2
  let p := k + 1
  (v ≤ M) || (3 * M - p + 1 ≤ v && v ≤ 4 * M - p) || (5 * M + 1 ≤ v)

theorem regimeB_lower_all (c k : Int) (hk : -1 ≤ k) (hlt : k < c) :
    ¬ hasMonoS3 c k (5 * c + 6 * k + 11) (regimeBLowerColor c k) := by
  intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
         he1, he2, hc1, hc2, hc3, hc4⟩
  unfold regimeBLowerColor at hc1 hc2 hc3 hc4
  dsimp only at hc1 hc2 hc3 hc4
  cases hcz : ((z ≤ c + k + 2) ||
               (3 * (c + k + 2) - (k + 1) + 1 ≤ z && z ≤ 4 * (c + k + 2) - (k + 1)) ||
               (5 * (c + k + 2) + 1 ≤ z))
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_false_iff, Bool.and_eq_false_iff, decide_eq_false_iff_not,
               Int.not_le] at hcz hc1 hc2 hc3 hc4
    have hx1_gt : c + k + 2 < x1 := hc1.1.1
    have hx2_gt : c + k + 2 < x2 := hc2.1.1
    have hy1_gt : c + k + 2 < y1 := hc3.1.1
    have hy0_lt : y0 < 5 * (c + k + 2) + 1 := hc4.2
    rcases hcz.1.2 with hz1 | hz2 <;> grind
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
    rcases hcz with (hz | ⟨hza, hzb⟩) | hz
    · -- z in R1: z <= M, so x1+x2+c=z => z >= 2+c; y0 = z+y1+k
      rcases hc3 with (h3 | ⟨h3a, h3b⟩) | h3 <;>
      rcases hc4 with (h4 | ⟨h4a, h4b⟩) | h4 <;> grind
    · -- z in R2: 3M - p + 1 <= z <= 4M - p
      rcases hc3 with (h3 | ⟨h3a, h3b⟩) | h3
      · rcases hc4 with (h4 | ⟨h4a, h4b⟩) | h4
        · grind
        · rcases hc1 with (h1 | ⟨h1a, h1b⟩) | h1 <;>
          rcases hc2 with (h2 | ⟨h2a, h2b⟩) | h2 <;> grind
        · grind
      · grind
      · grind
    · -- z in R3: 5M + 1 <= z => y0 = z + y1 + k >= 5M + k + 2 > 5M + p
      grind

/-- Helper: affine evaluation of shifted label (a_s, b) at (d, g) with offset c_off:
    val = (a_s - 2)*d + b*g - c_off. -/
def evalPt (pt : Nat → Nat × Nat) (d g off : Int) (i : Nat) : Int :=
  (((pt i).1 : Int) - 2) * d + ((pt i).2 : Int) * g - off

theorem cone_bounds_linear (a b d g Bmax : Int)
    (_hd : 0 ≤ d) (hg : 0 ≤ g) (h1 : g ≤ d)
    (hr1l : 0 ≤ a) (hr1u : a ≤ 10)
    (hr2l : 1 ≤ a + b) (hr2u : a + b ≤ 10 + Bmax) :
    g ≤ a * d + b * g ∧ a * d + b * g ≤ 10 * d + Bmax * g := by
  have hlo : 0 ≤ a * (d - g) := Int.mul_nonneg hr1l (by grind)
  have hhi : 0 ≤ (10 - a) * (d - g) := Int.mul_nonneg (by grind) (by grind)
  have hlo2 : 0 ≤ (a + b - 1) * g := Int.mul_nonneg (by grind) hg
  have hhi2 : 0 ≤ (10 + Bmax - a - b) * g := Int.mul_nonneg (by grind) hg
  have e1 : a * (d - g) + (a + b - 1) * g = a * d + b * g - g := by
    simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, Int.one_mul]; grind
  have e2 : (10 - a) * (d - g) + (10 + Bmax - a - b) * g = 10 * d + Bmax * g - (a * d + b * g) := by
    simp only [Int.mul_sub, Int.sub_mul, Int.add_mul]; grind
  grind

theorem cone2_bounds_linear (a b d g Bmax : Int)
    (_hd : 0 ≤ d) (hlo_g : d ≤ g) (hhi_g : g ≤ 2 * d)
    (hr1l : 1 ≤ a + b) (hr1u : a + b ≤ 10 + Bmax)
    (hr2l : 2 ≤ a + 2 * b) (hr2u : a + 2 * b ≤ 10 + 2 * Bmax) :
    g ≤ a * d + b * g ∧ a * d + b * g ≤ 10 * d + Bmax * g := by
  let u := 2 * d - g
  let w := g - d
  have hu : 0 ≤ u := by grind
  have hw : 0 ≤ w := by grind
  have h1 : 0 ≤ (a + b - 1) * u := Int.mul_nonneg (by grind) hu
  have h2 : 0 ≤ (a + 2 * b - 2) * w := Int.mul_nonneg (by grind) hw
  have h3 : 0 ≤ (10 + Bmax - a - b) * u := Int.mul_nonneg (by grind) hu
  have h4 : 0 ≤ (10 + 2 * Bmax - a - 2 * b) * w := Int.mul_nonneg (by grind) hw
  have e_lo : (a + b - 1) * u + (a + 2 * b - 2) * w = a * d + b * g - g := by
    dsimp only [u, w]
    simp only [Int.sub_mul, Int.add_mul, Int.mul_sub, Int.one_mul]
    have h2b1 : 2 * b * g = 2 * (b * g) := Int.mul_assoc 2 b g
    have h2b2 : 2 * b * d = 2 * (b * d) := Int.mul_assoc 2 b d
    have ha2 : a * (2 * d) = 2 * (a * d) := Int.mul_left_comm a 2 d
    have hb2 : b * (2 * d) = 2 * (b * d) := Int.mul_left_comm b 2 d
    grind
  have e_hi : (10 + Bmax - a - b) * u + (10 + 2 * Bmax - a - 2 * b) * w =
      10 * d + Bmax * g - (a * d + b * g) := by
    dsimp only [u, w]
    simp only [Int.sub_mul, Int.add_mul, Int.mul_sub]
    have h2b1 : 2 * b * g = 2 * (b * g) := Int.mul_assoc 2 b g
    have h2b2 : 2 * b * d = 2 * (b * d) := Int.mul_assoc 2 b d
    have h2B1 : 2 * Bmax * g = 2 * (Bmax * g) := Int.mul_assoc 2 Bmax g
    have h2B2 : 2 * Bmax * d = 2 * (Bmax * d) := Int.mul_assoc 2 Bmax d
    have ha2 : a * (2 * d) = 2 * (a * d) := Int.mul_left_comm a 2 d
    have hb2 : b * (2 * d) = 2 * (b * d) := Int.mul_left_comm b 2 d
    have hB2 : Bmax * (2 * d) = 2 * (Bmax * d) := Int.mul_left_comm Bmax 2 d
    grind
  grind

/-- =========================================================================
    THEOREM 10: REGIME A UPPER BOUND IN CONE 1 (gamma <= delta, k >= 3c + 2)
    ========================================================================= -/
theorem a1_tree_ok :
    checkTree 36 0 2 0 0 a1Pt (tSet .empty 0 true) a1Tree = true := by
  decide

def checkCone1Pts (n Bmax : Nat) (pt : Nat → Nat × Nat) : Bool :=
  let rec go : Nat → Bool
    | 0 => true
    | k + 1 =>
      let p := pt k
      let ok := (2 ≤ p.1) && (p.1 ≤ 12) && (3 ≤ p.1 + p.2) && (p.1 + p.2 ≤ 12 + Bmax)
      ok && go k
  go n

theorem checkCone1Pts_sound (n Bmax : Nat) (pt : Nat → Nat × Nat)
    (hok : checkCone1Pts n Bmax pt = true) (i : Nat) (hi : i < n) :
    let a := ((pt i).1 : Int) - 2
    let b := ((pt i).2 : Int)
    0 ≤ a ∧ a ≤ 10 ∧ 1 ≤ a + b ∧ a + b ≤ 10 + (Bmax : Int) := by
  unfold checkCone1Pts at hok
  induction n with
  | zero => grind
  | succ m ih =>
    dsimp only [checkCone1Pts.go] at hok
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    rcases hok with ⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, hrest⟩
    by_cases him : i = m
    · subst him; grind
    · exact ih hrest (by grind)

theorem a1_pts_valid : checkCone1Pts 36 11 a1Pt = true := by decide

theorem regimeA_upper_cone1 (c k : Int) (hc : -1 ≤ c) (hpar : (k - c) % 2 = 0)
    (hcone : 3 * c + 2 ≤ k) (chi : Int → Bool) :
    hasMonoS3 c k (5 * c + 5 * k + 11) chi := by
  let g : Int := c + 1
  let d : Int := (k - c) / 2
  have hkd : k = c + 2 * d := by grind
  have hg : 0 ≤ g := by grind
  have hgd : g ≤ d := by grind
  have hd : 0 ≤ d := by grind
  have hm := sym_root_sound 36 0 2 0 0 a1Pt (by grind) (by grind) a1Tree a1_tree_ok
    (fun i => chi (evalPt a1Pt d g c i))
  rcases hm with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
  unfold isAdm at hadm
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
  rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
  have mkB : ∀ j, j < 36 → 1 ≤ evalPt a1Pt d g c j ∧ evalPt a1Pt d g c j ≤ 5 * c + 5 * k + 11 := by
    intro j hj
    have hv := checkCone1Pts_sound 36 11 a1Pt a1_pts_valid j hj
    have hcb := cone_bounds_linear (((a1Pt j).1 : Int) - 2) ((a1Pt j).2 : Int) d g 11
      hd hg hgd hv.1 hv.2.1 hv.2.2.1 hv.2.2.2
    unfold evalPt
    grind
  have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
  have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
  have heq1 : evalPt a1Pt d g c i1 + evalPt a1Pt d g c i2 + c = evalPt a1Pt d g c iz := by
    unfold evalPt
    have ha : (((a1Pt i1).1 : Int) - 2) + (((a1Pt i2).1 : Int) - 2) = (((a1Pt iz).1 : Int) - 2) := by grind
    have hb : ((a1Pt i1).2 : Int) + ((a1Pt i2).2 : Int) = ((a1Pt iz).2 : Int) := by grind
    have hda := congrArg (· * d) ha
    have hgb := congrArg (· * g) hb
    rw [Int.add_mul] at hda hgb
    grind
  have heq2 : evalPt a1Pt d g c iz + evalPt a1Pt d g c iy1 + k = evalPt a1Pt d g c iy0 := by
    unfold evalPt
    have ha : (((a1Pt iz).1 : Int) - 2) + (((a1Pt iy1).1 : Int) - 2) + 2 = (((a1Pt iy0).1 : Int) - 2) := by grind
    have hb : ((a1Pt iz).2 : Int) + ((a1Pt iy1).2 : Int) = ((a1Pt iy0).2 : Int) := by grind
    have hda := congrArg (· * d) ha
    have hgb := congrArg (· * g) hb
    rw [Int.add_mul, Int.add_mul] at hda
    rw [Int.add_mul] at hgb
    grind
  exact ⟨evalPt a1Pt d g c i1, evalPt a1Pt d g c i2, evalPt a1Pt d g c iz,
         evalPt a1Pt d g c iy1, evalPt a1Pt d g c iy0,
         b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
         heq1, heq2, e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 11: REGIME A UPPER BOUND IN CONE 2 (delta <= gamma <= 2*delta, 2c+1 <= k <= 3c+2)
    ========================================================================= -/
theorem a2_tree_ok :
    checkTree 45 0 2 0 0 a2Pt (tSet .empty 0 true) a2Tree = true := by
  decide

def checkCone2Pts (n Bmax : Nat) (pt : Nat → Nat × Nat) : Bool :=
  let rec go : Nat → Bool
    | 0 => true
    | k + 1 =>
      let p := pt k
      let ok := (3 ≤ p.1 + p.2) && (p.1 + p.2 ≤ 12 + Bmax) &&
                (4 ≤ p.1 + 2 * p.2) && (p.1 + 2 * p.2 ≤ 12 + 2 * Bmax)
      ok && go k
  go n

theorem checkCone2Pts_sound (n Bmax : Nat) (pt : Nat → Nat × Nat)
    (hok : checkCone2Pts n Bmax pt = true) (i : Nat) (hi : i < n) :
    let a := ((pt i).1 : Int) - 2
    let b := ((pt i).2 : Int)
    1 ≤ a + b ∧ a + b ≤ 10 + (Bmax : Int) ∧
    2 ≤ a + 2 * b ∧ a + 2 * b ≤ 10 + 2 * (Bmax : Int) := by
  unfold checkCone2Pts at hok
  induction n with
  | zero => grind
  | succ m ih =>
    dsimp only [checkCone2Pts.go] at hok
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    rcases hok with ⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, hrest⟩
    by_cases him : i = m
    · subst him; grind
    · exact ih hrest (by grind)

theorem a2_pts_valid : checkCone2Pts 45 11 a2Pt = true := by decide

theorem regimeA_upper_cone2 (c k : Int) (_hc : 0 ≤ c) (hpar : (k - c) % 2 = 0)
    (hlo : 2 * c + 1 ≤ k) (hhi : k ≤ 3 * c + 2) (chi : Int → Bool) :
    hasMonoS3 c k (5 * c + 5 * k + 11) chi := by
  let g : Int := c + 1
  let d : Int := (k - c) / 2
  have hkd : k = c + 2 * d := by grind
  have hd : 0 ≤ d := by grind
  have hdg : d ≤ g := by grind
  have hg2d : g ≤ 2 * d := by grind
  have hm := sym_root_sound 45 0 2 0 0 a2Pt (by grind) (by grind) a2Tree a2_tree_ok
    (fun i => chi (evalPt a2Pt d g c i))
  rcases hm with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
  unfold isAdm at hadm
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
  rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
  have mkB : ∀ j, j < 45 → 1 ≤ evalPt a2Pt d g c j ∧ evalPt a2Pt d g c j ≤ 5 * c + 5 * k + 11 := by
    intro j hj
    have hv := checkCone2Pts_sound 45 11 a2Pt a2_pts_valid j hj
    have hcb := cone2_bounds_linear (((a2Pt j).1 : Int) - 2) ((a2Pt j).2 : Int) d g 11
      hd hdg hg2d hv.1 hv.2.1 hv.2.2.1 hv.2.2.2
    unfold evalPt
    grind
  have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
  have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
  have heq1 : evalPt a2Pt d g c i1 + evalPt a2Pt d g c i2 + c = evalPt a2Pt d g c iz := by
    unfold evalPt
    have ha : (((a2Pt i1).1 : Int) - 2) + (((a2Pt i2).1 : Int) - 2) = (((a2Pt iz).1 : Int) - 2) := by grind
    have hb : ((a2Pt i1).2 : Int) + ((a2Pt i2).2 : Int) = ((a2Pt iz).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul] at hda hgb; grind
  have heq2 : evalPt a2Pt d g c iz + evalPt a2Pt d g c iy1 + k = evalPt a2Pt d g c iy0 := by
    unfold evalPt
    have ha : (((a2Pt iz).1 : Int) - 2) + (((a2Pt iy1).1 : Int) - 2) + 2 = (((a2Pt iy0).1 : Int) - 2) := by grind
    have hb : ((a2Pt iz).2 : Int) + ((a2Pt iy1).2 : Int) = ((a2Pt iy0).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul, Int.add_mul] at hda; rw [Int.add_mul] at hgb; grind
  exact ⟨evalPt a2Pt d g c i1, evalPt a2Pt d g c i2, evalPt a2Pt d g c iz,
         evalPt a2Pt d g c iy1, evalPt a2Pt d g c iy0,
         b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
         heq1, heq2, e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 12: REGIME B UPPER BOUND IN CONE 1 (gamma <= delta, c >= 3k + 2)
    ========================================================================= -/
theorem b1_tree_ok :
    checkTree 50 2 0 0 0 b1Pt (tSet .empty 0 true) b1Tree = true := by
  decide

theorem b1_pts_valid : checkCone1Pts 50 12 b1Pt = true := by decide

theorem regimeB_upper_cone1 (c k : Int) (hk : -1 ≤ k) (hpar : (c - k) % 2 = 0)
    (hcone : 3 * k + 2 ≤ c) (chi : Int → Bool) :
    hasMonoS3 c k (5 * c + 6 * k + 12) chi := by
  let g : Int := k + 1
  let d : Int := (c - k) / 2
  have hcd : c = k + 2 * d := by grind
  have hg : 0 ≤ g := by grind
  have hgd : g ≤ d := by grind
  have hd : 0 ≤ d := by grind
  have hm := sym_root_sound 50 2 0 0 0 b1Pt (by grind) (by grind) b1Tree b1_tree_ok
    (fun i => chi (evalPt b1Pt d g k i))
  rcases hm with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
  unfold isAdm at hadm
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
  rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
  have mkB : ∀ j, j < 50 → 1 ≤ evalPt b1Pt d g k j ∧ evalPt b1Pt d g k j ≤ 5 * c + 6 * k + 12 := by
    intro j hj
    have hv := checkCone1Pts_sound 50 12 b1Pt b1_pts_valid j hj
    have hcb := cone_bounds_linear (((b1Pt j).1 : Int) - 2) ((b1Pt j).2 : Int) d g 12
      hd hg hgd hv.1 hv.2.1 hv.2.2.1 hv.2.2.2
    unfold evalPt
    grind
  have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
  have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
  have heq1 : evalPt b1Pt d g k i1 + evalPt b1Pt d g k i2 + c = evalPt b1Pt d g k iz := by
    unfold evalPt
    have ha : (((b1Pt i1).1 : Int) - 2) + (((b1Pt i2).1 : Int) - 2) + 2 = (((b1Pt iz).1 : Int) - 2) := by grind
    have hb : ((b1Pt i1).2 : Int) + ((b1Pt i2).2 : Int) = ((b1Pt iz).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul, Int.add_mul] at hda; rw [Int.add_mul] at hgb; grind
  have heq2 : evalPt b1Pt d g k iz + evalPt b1Pt d g k iy1 + k = evalPt b1Pt d g k iy0 := by
    unfold evalPt
    have ha : (((b1Pt iz).1 : Int) - 2) + (((b1Pt iy1).1 : Int) - 2) = (((b1Pt iy0).1 : Int) - 2) := by grind
    have hb : ((b1Pt iz).2 : Int) + ((b1Pt iy1).2 : Int) = ((b1Pt iy0).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul] at hda hgb; grind
  exact ⟨evalPt b1Pt d g k i1, evalPt b1Pt d g k i2, evalPt b1Pt d g k iz,
         evalPt b1Pt d g k iy1, evalPt b1Pt d g k iy0,
         b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
         heq1, heq2, e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 13: REGIME B UPPER BOUND IN CONE 2 (delta <= gamma <= 2*delta, 2k+1 <= c <= 3k+2)
    ========================================================================= -/
theorem b2_tree_ok :
    checkTree 53 2 0 0 0 b2Pt (tSet .empty 0 true) b2Tree = true := by
  decide

theorem b2_pts_valid : checkCone2Pts 53 12 b2Pt = true := by decide

theorem regimeB_upper_cone2 (c k : Int) (_hk : 0 ≤ k) (hpar : (c - k) % 2 = 0)
    (hlo : 2 * k + 1 ≤ c) (hhi : c ≤ 3 * k + 2) (chi : Int → Bool) :
    hasMonoS3 c k (5 * c + 6 * k + 12) chi := by
  let g : Int := k + 1
  let d : Int := (c - k) / 2
  have hcd : c = k + 2 * d := by grind
  have hd : 0 ≤ d := by grind
  have hdg : d ≤ g := by grind
  have hg2d : g ≤ 2 * d := by grind
  have hm := sym_root_sound 53 2 0 0 0 b2Pt (by grind) (by grind) b2Tree b2_tree_ok
    (fun i => chi (evalPt b2Pt d g k i))
  rcases hm with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
  unfold isAdm at hadm
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
  rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
  have mkB : ∀ j, j < 53 → 1 ≤ evalPt b2Pt d g k j ∧ evalPt b2Pt d g k j ≤ 5 * c + 6 * k + 12 := by
    intro j hj
    have hv := checkCone2Pts_sound 53 12 b2Pt b2_pts_valid j hj
    have hcb := cone2_bounds_linear (((b2Pt j).1 : Int) - 2) ((b2Pt j).2 : Int) d g 12
      hd hdg hg2d hv.1 hv.2.1 hv.2.2.1 hv.2.2.2
    unfold evalPt
    grind
  have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
  have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
  have heq1 : evalPt b2Pt d g k i1 + evalPt b2Pt d g k i2 + c = evalPt b2Pt d g k iz := by
    unfold evalPt
    have ha : (((b2Pt i1).1 : Int) - 2) + (((b2Pt i2).1 : Int) - 2) + 2 = (((b2Pt iz).1 : Int) - 2) := by grind
    have hb : ((b2Pt i1).2 : Int) + ((b2Pt i2).2 : Int) = ((b2Pt iz).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul, Int.add_mul] at hda; rw [Int.add_mul] at hgb; grind
  have heq2 : evalPt b2Pt d g k iz + evalPt b2Pt d g k iy1 + k = evalPt b2Pt d g k iy0 := by
    unfold evalPt
    have ha : (((b2Pt iz).1 : Int) - 2) + (((b2Pt iy1).1 : Int) - 2) = (((b2Pt iy0).1 : Int) - 2) := by grind
    have hb : ((b2Pt iz).2 : Int) + ((b2Pt iy1).2 : Int) = ((b2Pt iy0).2 : Int) := by grind
    have hda := congrArg (· * d) ha; have hgb := congrArg (· * g) hb
    rw [Int.add_mul] at hda hgb; grind
  exact ⟨evalPt b2Pt d g k i1, evalPt b2Pt d g k i2, evalPt b2Pt d g k iz,
         evalPt b2Pt d g k iy1, evalPt b2Pt d g k iy0,
         b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
         heq1, heq2, e1, e2, e3, e4⟩

/-- =========================================================================
    THEOREM 14: SHARP METATHEORETIC BARRIER FOR PURE 2-PARAMETER LABELING
    Any finite label set in Z x {1..12} admits the b-projection avoiding coloring.
    ========================================================================= -/
def projBarrierColor (_a b : Int) : Bool :=
  (b ≤ 2) || (6 ≤ b && b ≤ 7) || (11 ≤ b)

theorem two_param_labeling_barrier (a1 a2 az ay1 ay0 b1 b2 bz by1 by0 : Int)
    (hb1 : 1 ≤ b1 ∧ b1 ≤ 12) (hb2 : 1 ≤ b2 ∧ b2 ≤ 12) (hbz : 1 ≤ bz ∧ bz ≤ 12)
    (hby1 : 1 ≤ by1 ∧ by1 ≤ 12) (hby0 : 1 ≤ by0 ∧ by0 ≤ 12)
    (he1 : b1 + b2 = bz) (he2 : bz + by1 = by0) :
    ¬ (projBarrierColor a1 b1 = projBarrierColor az bz ∧
       projBarrierColor a2 b2 = projBarrierColor az bz ∧
       projBarrierColor ay1 by1 = projBarrierColor az bz ∧
       projBarrierColor ay0 by0 = projBarrierColor az bz) := by
  intro ⟨hc1, hc2, hc3, hc4⟩
  unfold projBarrierColor at hc1 hc2 hc3 hc4
  cases hcz : ((bz ≤ 2) || (6 ≤ bz && bz ≤ 7) || (11 ≤ bz))
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_false_iff, Bool.and_eq_false_iff, decide_eq_false_iff_not,
               Int.not_le] at hcz hc1 hc2 hc3 hc4
    grind
  · rw [hcz] at hc1 hc2 hc3 hc4
    simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
    rcases hc1 with (h1 | ⟨h1a, h1b⟩) | h1 <;>
    rcases hc2 with (h2 | ⟨h2a, h2b⟩) | h2 <;>
    rcases hcz with (hz | ⟨hza, hzb⟩) | hz <;>
    rcases hc3 with (h3 | ⟨h3a, h3b⟩) | h3 <;>
    rcases hc4 with (h4 | ⟨h4a, h4b⟩) | h4 <;>
    grind

/-- =========================================================================
    THEOREM 15: SMALLEST-BLUE BARRIER IN THE NEAR-DIAGONAL STRIP (gamma >= 2*delta >= 2)
    Any avoiding 2-coloring of [g, 11g + 10d] for S3'^A with chi(g) = true and
    smallest Blue element t MUST satisfy t <= 2g (both t >= 2g + 2d and
    2g + 1 <= t <= 2g + 2d - 1 yield zero-branch algebraic contradictions).
    ========================================================================= -/
def avoidsS3A_V (g d : Int) (chi : Int → Bool) : Prop :=
  ∀ x1 x2 z y1 y0,
    g ≤ x1 ∧ x1 ≤ 11 * g + 10 * d →
    g ≤ x2 ∧ x2 ≤ 11 * g + 10 * d →
    g ≤ z  ∧ z  ≤ 11 * g + 10 * d →
    g ≤ y1 ∧ y1 ≤ 11 * g + 10 * d →
    g ≤ y0 ∧ y0 ≤ 11 * g + 10 * d →
    x1 + x2 = z → z + y1 + 2 * d = y0 →
    ¬ (chi x1 = chi z ∧ chi x2 = chi z ∧ chi y1 = chi z ∧ chi y0 = chi z)

set_option maxHeartbeats 4000000 in
theorem smallest_blue_barrier_regimeA (g d t : Int)
    (hd : 1 ≤ d) (hg : 2 * d ≤ g)
    (chi : Int → Bool) (hav : avoidsS3A_V g d chi)
    (ht_lo : g < t) (ht_hi : t ≤ 3 * g + 2 * d)
    (hR : ∀ v, g ≤ v → v < t → chi v = true)
    (hB : chi t = false) :
    t ≤ 2 * g := by
  by_cases hle : t ≤ 2 * g
  · exact hle
  · exfalso
    have ht2g : 2 * g + 1 ≤ t := by grind
    have forceB : ∀ x1 x2 z y1 y0,
        g ≤ x1 ∧ x1 ≤ 11 * g + 10 * d → g ≤ x2 ∧ x2 ≤ 11 * g + 10 * d →
        g ≤ z  ∧ z  ≤ 11 * g + 10 * d → g ≤ y1 ∧ y1 ≤ 11 * g + 10 * d →
        g ≤ y0 ∧ y0 ≤ 11 * g + 10 * d →
        x1 + x2 = z → z + y1 + 2 * d = y0 →
        chi x1 = true → chi x2 = true → chi z = true → chi y1 = true →
        chi y0 = false := by
      intro x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2 c1 c2 cz c3
      cases cy0 : chi y0
      · rfl
      · exfalso; exact hav x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2
          ⟨by rw [c1, cz], by rw [c2, cz], by rw [c3, cz], by rw [cy0, cz]⟩
    have forceR_y0 : ∀ x1 x2 z y1 y0,
        g ≤ x1 ∧ x1 ≤ 11 * g + 10 * d → g ≤ x2 ∧ x2 ≤ 11 * g + 10 * d →
        g ≤ z  ∧ z  ≤ 11 * g + 10 * d → g ≤ y1 ∧ y1 ≤ 11 * g + 10 * d →
        g ≤ y0 ∧ y0 ≤ 11 * g + 10 * d →
        x1 + x2 = z → z + y1 + 2 * d = y0 →
        chi x1 = false → chi x2 = false → chi z = false → chi y1 = false →
        chi y0 = true := by
      intro x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2 c1 c2 cz c3
      cases cy0 : chi y0
      · exfalso; exact hav x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2
          ⟨by rw [c1, cz], by rw [c2, cz], by rw [c3, cz], by rw [cy0, cz]⟩
      · rfl
    have forceR_z : ∀ x1 x2 z y1 y0,
        g ≤ x1 ∧ x1 ≤ 11 * g + 10 * d → g ≤ x2 ∧ x2 ≤ 11 * g + 10 * d →
        g ≤ z  ∧ z  ≤ 11 * g + 10 * d → g ≤ y1 ∧ y1 ≤ 11 * g + 10 * d →
        g ≤ y0 ∧ y0 ≤ 11 * g + 10 * d →
        x1 + x2 = z → z + y1 + 2 * d = y0 →
        chi x1 = false → chi x2 = false → chi y1 = false → chi y0 = false →
        chi z = true := by
      intro x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2 c1 c2 c3 c4
      cases cz : chi z
      · exfalso; exact hav x1 x2 z y1 y0 b1 b2 bz b3 b4 e1 e2
          ⟨by rw [c1, cz], by rw [c2, cz], by rw [c3, cz], by rw [c4, cz]⟩
      · rfl
    by_cases hcase : 2 * g + 2 * d ≤ t
    · -- Part 1: 2g + 2d <= t <= 3g + 2d (6-line elementary contradiction!)
      have hR_g : chi g = true := hR g (by grind) (by grind)
      have hB_2t : chi (2 * t) = false := by
        have hx2 := hR (t - d - g) (by grind) (by grind)
        have hz  := hR (t - d) (by grind) (by grind)
        exact forceB g (t - d - g) (t - d) (t - d) (2 * t)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hR_g hx2 hz hz
      have hR_3t2d : chi (3 * t + 2 * d) = true :=
        forceR_y0 t t (2 * t) t (3 * t + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB hB_2t hB
      have hB_tg : chi (t + g) = false := by
        have hz  := hR (t - 2 * d) (by grind) (by grind)
        have hx1 := hR (t - 2 * d - g) (by grind) (by grind)
        exact forceB g (t - 2 * d - g) (t - 2 * d) g (t + g)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hR_g hx1 hz hR_g
      have hB_t2g2d : chi (t + 2 * g + 2 * d) = false := by
        have hz  := hR (t - 1) (by grind) (by grind)
        have hx1a := hR (t - 1 - g) (by grind) (by grind)
        have hy1a := hR (2 * g + 1) (by grind) (by grind)
        exact forceB g (t - 1 - g) (t - 1) (2 * g + 1) (t + 2 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hR_g hx1a hz hy1a
      have hR_z : chi (3 * t + g + 2 * d) = true :=
        forceR_y0 t t (2 * t) (t + g) (3 * t + g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB hB_2t hB_tg
      have hR_y0 : chi (3 * t + 2 * g + 4 * d) = true :=
        forceR_y0 t t (2 * t) (t + 2 * g + 2 * d) (3 * t + 2 * g + 4 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB hB_2t hB_t2g2d
      exact hav (3 * t + 2 * d) g (3 * t + g + 2 * d) g (3 * t + 2 * g + 4 * d)
        ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
        ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
        ⟨by rw [hR_3t2d, hR_z], by rw [hR_g, hR_z], by rw [hR_g, hR_z], by rw [hR_y0, hR_z]⟩
    · -- Part 2: 2g + 1 <= t <= 2g + 2d - 1 (11-step zero-branch algebraic contradiction!)
      have ht_ub : t ≤ 2 * g + 2 * d - 1 := by grind
      have r_g     : chi g = true := hR g (by grind) (by grind)
      have r_2g    : chi (2 * g) = true := hR (2 * g) (by grind) (by grind)
      have r_2g2d  : chi (2 * g - 2 * d) = true := hR (2 * g - 2 * d) (by grind) (by grind)
      have r_t2d   : chi (t - 2 * d) = true := hR (t - 2 * d) (by grind) (by grind)
      have r_2t2g  : chi (2 * t - 2 * g - 2 * d) = true := hR (2 * t - 2 * g - 2 * d) (by grind) (by grind)
      have b_2t : chi (2 * t) = false :=
        forceB g g (2 * g) (2 * t - 2 * g - 2 * d) (2 * t)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_g r_g r_2g r_2t2g
      have b_t2g : chi (t + 2 * g) = false :=
        forceB g g (2 * g) (t - 2 * d) (t + 2 * g)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_g r_g r_2g r_t2d
      have b_4g : chi (4 * g) = false :=
        forceB g g (2 * g) (2 * g - 2 * d) (4 * g)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_g r_g r_2g r_2g2d
      have b_4g2d : chi (4 * g + 2 * d) = false :=
        forceB g g (2 * g) (2 * g) (4 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_g r_g r_2g r_2g
      have r_3t2d : chi (3 * t + 2 * d) = true :=
        forceR_y0 t t (2 * t) t (3 * t + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB b_2t hB
      have r_3t2g2d : chi (3 * t + 2 * g + 2 * d) = true :=
        forceR_y0 t t (2 * t) (t + 2 * g) (3 * t + 2 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB b_2t b_t2g
      have r_2t4g2d : chi (2 * t + 4 * g + 2 * d) = true :=
        forceR_y0 t t (2 * t) (4 * g) (2 * t + 4 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB hB b_2t b_4g
      have b_3t4g2d : chi (3 * t + 4 * g + 2 * d) = false :=
        forceB (2 * g) (3 * t + 2 * d) (3 * t + 2 * g + 2 * d) (2 * g - 2 * d) (3 * t + 4 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_2g r_3t2d r_3t2g2d r_2g2d
      have r_t4g : chi (t + 4 * g) = true :=
        forceR_z t (4 * g) (t + 4 * g) (2 * t) (3 * t + 4 * g + 2 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          hB b_4g b_2t b_3t4g2d
      have b_2t6g4d : chi (2 * t + 6 * g + 4 * d) = false :=
        forceB g g (2 * g) (2 * t + 4 * g + 2 * d) (2 * t + 6 * g + 4 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          r_g r_g r_2g r_2t4g2d
      have r_t6g2d : chi (t + 6 * g + 2 * d) = true :=
        forceR_z (4 * g + 2 * d) (t + 2 * g) (t + 6 * g + 2 * d) t (2 * t + 6 * g + 4 * d)
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
          ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
          b_4g2d b_t2g hB b_2t6g4d
      exact hav g g (2 * g) (t + 4 * g) (t + 6 * g + 2 * d)
        ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ ⟨by grind, by grind⟩
        ⟨by grind, by grind⟩ ⟨by grind, by grind⟩ (by grind) (by grind)
        ⟨by rw [r_g, r_2g], by rw [r_g, r_2g], by rw [r_t4g, r_2g], by rw [r_t6g2d, r_2g]⟩

/-- =========================================================================
    THEOREM 16: NEGATIVE-SHIFT SYMMETRY RESTORATION AT c = -2 OR k = -2
    For ALL m >= 0, R2(S3(-2, 2m)) = R2(S3(2m, -2)) = 10m + 5.
    ========================================================================= -/
def neg2LowerColor (m v : Int) : Bool :=
  (v ≤ 2 * m + 1) || (8 * m + 4 ≤ v)

theorem n2a_tree_ok :
    checkTree 55 0 2 2 0 n2aPt (tSet .empty 0 true) n2aTree = true := by
  decide

theorem n2b_tree_ok :
    checkTree 55 2 0 0 2 n2aPt (tSet .empty 0 true) n2bTree = true := by
  decide

def checkNeg2Pts (n : Nat) (pt : Nat → Nat × Nat) : Bool :=
  let rec go : Nat → Bool
    | 0 => true
    | k + 1 =>
      let p := pt k
      let ok := (2 ≤ p.1) && (p.1 ≤ 12) && (1 ≤ p.2) && (p.2 ≤ 5)
      ok && go k
  go n

theorem checkNeg2Pts_sound (n : Nat) (pt : Nat → Nat × Nat)
    (hok : checkNeg2Pts n pt = true) (i : Nat) (hi : i < n) :
    let a := ((pt i).1 : Int) - 2
    let b := ((pt i).2 : Int)
    0 ≤ a ∧ a ≤ 10 ∧ 1 ≤ b ∧ b ≤ 5 := by
  unfold checkNeg2Pts at hok
  induction n with
  | zero => grind
  | succ k ih =>
    dsimp only [checkNeg2Pts.go] at hok
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    rcases hok with ⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, hrest⟩
    by_cases hik : i = k
    · subst hik; grind
    · exact ih hrest (by grind)

theorem n2a_pts_valid : checkNeg2Pts 55 n2aPt = true := by decide

theorem neg2_symmetry_restoration (m : Int) (hm : 0 ≤ m) :
    (¬ hasMonoS3 (-2) (2 * m) (10 * m + 4) (neg2LowerColor m)) ∧
    (¬ hasMonoS3 (2 * m) (-2) (10 * m + 4) (neg2LowerColor m)) ∧
    (∀ chi : Int → Bool, hasMonoS3 (-2) (2 * m) (10 * m + 5) chi) ∧
    (∀ chi : Int → Bool, hasMonoS3 (2 * m) (-2) (10 * m + 5) chi) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Lower bound for (-2, 2m)
    intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
           he1, he2, hc1, hc2, hc3, hc4⟩
    unfold neg2LowerColor at hc1 hc2 hc3 hc4
    cases hcz : ((z ≤ 2 * m + 1) || (8 * m + 4 ≤ z))
    · rw [hcz] at hc1 hc2 hc3 hc4
      simp only [Bool.or_eq_false_iff, decide_eq_false_iff_not, Int.not_le] at hcz hc1 hc2 hc3 hc4
      grind
    · rw [hcz] at hc1 hc2 hc3 hc4
      simp only [Bool.or_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
      rcases hc1 with h1 | h1 <;> rcases hc2 with h2 | h2 <;> rcases hcz with hz | hz <;>
      rcases hc3 with h3 | h3 <;> rcases hc4 with h4 | h4 <;> grind
  · -- Lower bound for (2m, -2)
    intro ⟨x1, x2, z, y1, y0, hx1l, hx1u, hx2l, hx2u, hzl, hzu, hy1l, hy1u, hy0l, hy0u,
           he1, he2, hc1, hc2, hc3, hc4⟩
    unfold neg2LowerColor at hc1 hc2 hc3 hc4
    cases hcz : ((z ≤ 2 * m + 1) || (8 * m + 4 ≤ z))
    · rw [hcz] at hc1 hc2 hc3 hc4
      simp only [Bool.or_eq_false_iff, decide_eq_false_iff_not, Int.not_le] at hcz hc1 hc2 hc3 hc4
      grind
    · rw [hcz] at hc1 hc2 hc3 hc4
      simp only [Bool.or_eq_true, decide_eq_true_eq] at hcz hc1 hc2 hc3 hc4
      rcases hc1 with h1 | h1 <;> rcases hc2 with h2 | h2 <;> rcases hcz with hz | hz <;>
      rcases hc3 with h3 | h3 <;> rcases hc4 with h4 | h4 <;> grind
  · -- Upper bound for (-2, 2m)
    intro chi
    have hsym := sym_root_sound 55 0 2 2 0 n2aPt (by grind) (by grind) n2aTree n2a_tree_ok
      (fun i => chi (evalPt n2aPt m 1 0 i))
    rcases hsym with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
    unfold isAdm at hadm
    simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
    rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
    have mkB : ∀ j, j < 55 → 1 ≤ evalPt n2aPt m 1 0 j ∧ evalPt n2aPt m 1 0 j ≤ 10 * m + 5 := by
      intro j hj
      have hv := checkNeg2Pts_sound 55 n2aPt n2a_pts_valid j hj
      unfold evalPt
      have hlo : 0 ≤ (((n2aPt j).1 : Int) - 2) * m := Int.mul_nonneg hv.1 hm
      have hhi : 0 ≤ (10 - (((n2aPt j).1 : Int) - 2)) * m := Int.mul_nonneg (by grind) hm
      have hsub : (10 - (((n2aPt j).1 : Int) - 2)) * m = 10 * m - (((n2aPt j).1 : Int) - 2) * m := Int.sub_mul _ _ _
      grind
    have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
    have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
    have heq1 : evalPt n2aPt m 1 0 i1 + evalPt n2aPt m 1 0 i2 + (-2) = evalPt n2aPt m 1 0 iz := by
      unfold evalPt
      have ha : (((n2aPt i1).1 : Int) - 2) + (((n2aPt i2).1 : Int) - 2) = (((n2aPt iz).1 : Int) - 2) := by grind
      have hda := congrArg (· * m) ha; rw [Int.add_mul] at hda; grind
    have heq2 : evalPt n2aPt m 1 0 iz + evalPt n2aPt m 1 0 iy1 + 2 * m = evalPt n2aPt m 1 0 iy0 := by
      unfold evalPt
      have ha : (((n2aPt iz).1 : Int) - 2) + (((n2aPt iy1).1 : Int) - 2) + 2 = (((n2aPt iy0).1 : Int) - 2) := by grind
      have hda := congrArg (· * m) ha; rw [Int.add_mul, Int.add_mul] at hda; grind
    exact ⟨evalPt n2aPt m 1 0 i1, evalPt n2aPt m 1 0 i2, evalPt n2aPt m 1 0 iz,
           evalPt n2aPt m 1 0 iy1, evalPt n2aPt m 1 0 iy0,
           b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
           heq1, heq2, e1, e2, e3, e4⟩
  · -- Upper bound for (2m, -2)
    intro chi
    have hsym := sym_root_sound 55 2 0 0 2 n2aPt (by grind) (by grind) n2bTree n2b_tree_ok
      (fun i => chi (evalPt n2aPt m 1 0 i))
    rcases hsym with ⟨i1, i2, iz, iy1, iy0, hadm, e1, e2, e3, e4⟩
    unfold isAdm at hadm
    simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hadm
    rcases hadm with ⟨⟨⟨⟨⟨hi1, hi2⟩, hiz⟩, hiy1⟩, hiy0⟩, ⟨⟨⟨ha1, ha2⟩, hb1⟩, hb2⟩⟩
    have mkB : ∀ j, j < 55 → 1 ≤ evalPt n2aPt m 1 0 j ∧ evalPt n2aPt m 1 0 j ≤ 10 * m + 5 := by
      intro j hj
      have hv := checkNeg2Pts_sound 55 n2aPt n2a_pts_valid j hj
      unfold evalPt
      have hlo : 0 ≤ (((n2aPt j).1 : Int) - 2) * m := Int.mul_nonneg hv.1 hm
      have hhi : 0 ≤ (10 - (((n2aPt j).1 : Int) - 2)) * m := Int.mul_nonneg (by grind) hm
      have hsub : (10 - (((n2aPt j).1 : Int) - 2)) * m = 10 * m - (((n2aPt j).1 : Int) - 2) * m := Int.sub_mul _ _ _
      grind
    have b1 := mkB i1 hi1; have b2 := mkB i2 hi2; have bz := mkB iz hiz
    have b3 := mkB iy1 hiy1; have b4 := mkB iy0 hiy0
    have heq1 : evalPt n2aPt m 1 0 i1 + evalPt n2aPt m 1 0 i2 + 2 * m = evalPt n2aPt m 1 0 iz := by
      unfold evalPt
      have ha : (((n2aPt i1).1 : Int) - 2) + (((n2aPt i2).1 : Int) - 2) + 2 = (((n2aPt iz).1 : Int) - 2) := by grind
      have hda := congrArg (· * m) ha; rw [Int.add_mul, Int.add_mul] at hda; grind
    have heq2 : evalPt n2aPt m 1 0 iz + evalPt n2aPt m 1 0 iy1 + (-2) = evalPt n2aPt m 1 0 iy0 := by
      unfold evalPt
      have ha : (((n2aPt iz).1 : Int) - 2) + (((n2aPt iy1).1 : Int) - 2) = (((n2aPt iy0).1 : Int) - 2) := by grind
      have hda := congrArg (· * m) ha; rw [Int.add_mul] at hda; grind
    exact ⟨evalPt n2aPt m 1 0 i1, evalPt n2aPt m 1 0 i2, evalPt n2aPt m 1 0 iz,
           evalPt n2aPt m 1 0 iy1, evalPt n2aPt m 1 0 iy0,
           b1.1, b1.2, b2.1, b2.2, bz.1, bz.2, b3.1, b3.2, b4.1, b4.2,
           heq1, heq2, e1, e2, e3, e4⟩

end ChainedShiftedSchur

-- Audit all 16 core theorems (zero sorryAx, zero Lean.ofReduceBool)
#print axioms ChainedShiftedSchur.parity_obstruction_S3
#print axioms ChainedShiftedSchur.diag_nonneg_lower_S3
#print axioms ChainedShiftedSchur.diag_neg_lower_S3
#print axioms ChainedShiftedSchur.checkTree_sound
#print axioms ChainedShiftedSchur.diag_base_upper_13
#print axioms ChainedShiftedSchur.diag_nonneg_upper_all
#print axioms ChainedShiftedSchur.diag_neg_upper_all
#print axioms ChainedShiftedSchur.regimeA_lower_all
#print axioms ChainedShiftedSchur.regimeB_lower_all
#print axioms ChainedShiftedSchur.regimeA_upper_cone1
#print axioms ChainedShiftedSchur.regimeA_upper_cone2
#print axioms ChainedShiftedSchur.regimeB_upper_cone1
#print axioms ChainedShiftedSchur.regimeB_upper_cone2
#print axioms ChainedShiftedSchur.two_param_labeling_barrier
#print axioms ChainedShiftedSchur.smallest_blue_barrier_regimeA
#print axioms ChainedShiftedSchur.neg2_symmetry_restoration
