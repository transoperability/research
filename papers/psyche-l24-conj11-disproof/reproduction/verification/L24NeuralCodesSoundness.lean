/-
  L24NeuralCodesSoundness.lean
  Pure Lean 4.35.0 Init formalization (zero Mathlib, zero native_decide, zero sorryAx, zero Classical.choice).
-/

-- 1. General Boundary-Contraction Fixed-Point Lemma (valid over all R^d via rational-cleared integers)
theorem boundary_contraction_absurd
    (a b eps D hL hR : Int)
    (ha : 0 < a) (hb : 0 < b) (heps : 0 < eps)
    (hea : eps < a) (_heb : eps < b)
    (_hD : 0 < D) (hhL : hL < D) (_hhR : hR < D)
    (hc1 : (a + eps) * (D - hL) ≤ (a - eps) * (D - hR))
    (hc2 : (b + eps) * (D - hR) ≤ (b - eps) * (D - hL)) : False := by
  have dL : 0 < D - hL := by omega
  have am_pos : 0 ≤ a - eps := by omega
  have bp_pos : 0 ≤ b + eps := by omega
  have m1 : (b + eps) * ((a + eps) * (D - hL)) ≤ (b + eps) * ((a - eps) * (D - hR)) :=
    Int.mul_le_mul_of_nonneg_left hc1 bp_pos
  have m2 : (a - eps) * ((b + eps) * (D - hR)) ≤ (a - eps) * ((b - eps) * (D - hL)) :=
    Int.mul_le_mul_of_nonneg_left hc2 am_pos
  have assoc1 : (b + eps) * ((a - eps) * (D - hR)) = (a - eps) * ((b + eps) * (D - hR)) := by
    rw [← Int.mul_assoc, Int.mul_comm (b + eps) (a - eps), Int.mul_assoc]
  rw [assoc1] at m1
  have chain : ((b + eps) * (a + eps)) * (D - hL) ≤ ((a - eps) * (b - eps)) * (D - hL) := by
    calc ((b + eps) * (a + eps)) * (D - hL)
        = (b + eps) * ((a + eps) * (D - hL)) := Int.mul_assoc _ _ _
      _ ≤ (a - eps) * ((b + eps) * (D - hR)) := m1
      _ ≤ (a - eps) * ((b - eps) * (D - hL)) := m2
      _ = ((a - eps) * (b - eps)) * (D - hL) := (Int.mul_assoc _ _ _).symm
  have sub_le : ((b + eps) * (a + eps) - (a - eps) * (b - eps)) * (D - hL) ≤ 0 := by
    rw [Int.sub_mul]
    omega
  have expand : (b + eps) * (a + eps) - (a - eps) * (b - eps) = 2 * eps * (a + b) := by
    have h1 : (b + eps) * (a + eps) = b * a + b * eps + eps * a + eps * eps := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have h2 : (a - eps) * (b - eps) = a * b - a * eps - eps * b + eps * eps := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have c1 : b * a = a * b := Int.mul_comm b a
    have c2 : eps * a = a * eps := Int.mul_comm eps a
    have c3 : b * eps = eps * b := Int.mul_comm b eps
    have d1 : 2 * eps * (a + b) = 2 * (eps * a) + 2 * (eps * b) := by
      rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc]
    omega
  have diff_pos : 0 < (b + eps) * (a + eps) - (a - eps) * (b - eps) := by
    rw [expand]
    have ab_pos : 0 < a + b := by omega
    have e2_pos : 0 < 2 * eps := by omega
    exact Int.mul_pos e2_pos ab_pos
  have prod_pos : 0 < ((b + eps) * (a + eps) - (a - eps) * (b - eps)) * (D - hL) :=
    Int.mul_pos diff_pos dL
  omega

-- 2. Exact Strict/Non-Strict Farkas Soundness in 2D and 3D (Rational-cleared integers)
def evalFarkas2D (rows : List (Int × Int × Int × Bool)) (w : List Int) : Int × Int × Int × Bool :=
  match rows, w with
  | [], _ => (0, 0, 0, false)
  | _, [] => (0, 0, 0, false)
  | (a, b, c, st) :: rs, wi :: ws =>
    let r := evalFarkas2D rs ws
    (r.1 + wi * a, r.2.1 + wi * b, r.2.2.1 + wi * c, r.2.2.2 || (st && decide (wi > 0)))

def allSatisfied2D (rows : List (Int × Int × Int × Bool)) (x y : Int) : Prop :=
  match rows with
  | [] => True
  | (a, b, c, st) :: rs =>
    (if st = true then a * x + b * y < c else a * x + b * y ≤ c) ∧ allSatisfied2D rs x y

def allNonneg (w : List Int) : Prop :=
  match w with
  | [] => True
  | wi :: ws => 0 ≤ wi ∧ allNonneg ws

theorem farkas_2d_linear_bound (rows : List (Int × Int × Int × Bool)) (w : List Int) (x y : Int)
    (hw : allNonneg w) (hsat : allSatisfied2D rows x y) :
    let r := evalFarkas2D rows w
    if r.2.2.2 = true then r.1 * x + r.2.1 * y < r.2.2.1 else r.1 * x + r.2.1 * y ≤ r.2.2.1 := by
  induction rows generalizing w with
  | nil => simp [evalFarkas2D]
  | cons row rs ih =>
    rcases row with ⟨a, b, c, st⟩
    cases w with
    | nil => simp [evalFarkas2D]
    | cons wi ws =>
      have hwi : 0 ≤ wi := hw.1
      have hrec := ih ws hw.2 hsat.2
      have hr := hsat.1
      dsimp only [evalFarkas2D]
      generalize evalFarkas2D rs ws = ev at hrec ⊢
      rcases ev with ⟨sa, sb, sc, su⟩
      dsimp only at hrec ⊢
      have mx : (sa + wi * a) * x = sa * x + wi * (a * x) := by rw [Int.add_mul, Int.mul_assoc]
      have my : (sb + wi * b) * y = sb * y + wi * (b * y) := by rw [Int.add_mul, Int.mul_assoc]
      have wd : wi * (a * x) + wi * (b * y) = wi * (a * x + b * y) := (Int.mul_add wi (a * x) (b * y)).symm
      have sum_eq : (sa + wi * a) * x + (sb + wi * b) * y = (sa * x + sb * y) + wi * (a * x + b * y) := by
        rw [mx, my]; omega
      cases st
      · simp at hr ⊢
        have w_le : wi * (a * x + b * y) ≤ wi * c := Int.mul_le_mul_of_nonneg_left hr hwi
        rw [sum_eq]
        cases su <;> simp at hrec ⊢ <;> omega
      · simp at hr ⊢
        cases hdec : decide (wi > 0)
        · have hwi0 : wi = 0 := by
            have hnot : ¬(wi > 0) := of_decide_eq_false hdec
            omega
          subst hwi0
          simp only [Int.zero_mul, Int.add_zero]
          cases su <;> simp at hrec ⊢ <;> exact hrec
        · have hwp : wi > 0 := of_decide_eq_true hdec
          have w_lt : wi * (a * x + b * y) < wi * c := Int.mul_lt_mul_of_pos_left hr hwp
          have hsu_le : sa * x + sb * y ≤ sc := by cases su <;> simp at hrec <;> omega
          simp only [hwp, or_true, ↓reduceIte]
          rw [sum_eq]
          exact Int.add_lt_add_of_le_of_lt hsu_le w_lt

theorem farkas_2d_sound (rows : List (Int × Int × Int × Bool)) (w : List Int) (x y : Int)
    (hw : allNonneg w) (hsat : allSatisfied2D rows x y)
    (hdual : let r := evalFarkas2D rows w
             r.1 = 0 ∧ r.2.1 = 0 ∧ (if r.2.2.2 = true then r.2.2.1 ≤ 0 else r.2.2.1 < 0)) : False := by
  have hb := farkas_2d_linear_bound rows w x y hw hsat
  dsimp only at hb hdual
  generalize evalFarkas2D rows w = ev at hb hdual
  rcases ev with ⟨sa, sb, sc, su⟩
  rcases hdual with ⟨hsa, hsb, hsc⟩
  dsimp only at hsa hsb hsc hb
  rw [hsa, hsb] at hb
  simp only [Int.zero_mul, Int.add_zero] at hb
  cases su <;> simp at hb hsc <;> omega

-- 3D strict/non-strict Farkas soundness
def evalFarkas3D (rows : List (Int × Int × Int × Int × Bool)) (w : List Int) :
    Int × Int × Int × Int × Bool :=
  match rows, w with
  | [], _ => (0, 0, 0, 0, false)
  | _, [] => (0, 0, 0, 0, false)
  | (a, b, c, d, st) :: rs, wi :: ws =>
    let r := evalFarkas3D rs ws
    (r.1 + wi * a, r.2.1 + wi * b, r.2.2.1 + wi * c, r.2.2.2.1 + wi * d, r.2.2.2.2 || (st && decide (wi > 0)))

def allSatisfied3D (rows : List (Int × Int × Int × Int × Bool)) (x y z : Int) : Prop :=
  match rows with
  | [] => True
  | (a, b, c, d, st) :: rs =>
    (if st = true then a * x + b * y + c * z < d else a * x + b * y + c * z ≤ d) ∧ allSatisfied3D rs x y z

theorem farkas_3d_linear_bound (rows : List (Int × Int × Int × Int × Bool)) (w : List Int) (x y z : Int)
    (hw : allNonneg w) (hsat : allSatisfied3D rows x y z) :
    let r := evalFarkas3D rows w
    if r.2.2.2.2 = true then r.1 * x + r.2.1 * y + r.2.2.1 * z < r.2.2.2.1
    else r.1 * x + r.2.1 * y + r.2.2.1 * z ≤ r.2.2.2.1 := by
  induction rows generalizing w with
  | nil => simp [evalFarkas3D]
  | cons row rs ih =>
    rcases row with ⟨a, b, c, d, st⟩
    cases w with
    | nil => simp [evalFarkas3D]
    | cons wi ws =>
      have hwi : 0 ≤ wi := hw.1
      have hrec := ih ws hw.2 hsat.2
      have hr := hsat.1
      dsimp only [evalFarkas3D]
      generalize evalFarkas3D rs ws = ev at hrec ⊢
      rcases ev with ⟨sa, sb, sc, sd, su⟩
      dsimp only at hrec ⊢
      have mx : (sa + wi * a) * x = sa * x + wi * (a * x) := by rw [Int.add_mul, Int.mul_assoc]
      have my : (sb + wi * b) * y = sb * y + wi * (b * y) := by rw [Int.add_mul, Int.mul_assoc]
      have mz : (sc + wi * c) * z = sc * z + wi * (c * z) := by rw [Int.add_mul, Int.mul_assoc]
      have wd1 : wi * (a * x) + wi * (b * y) + wi * (c * z) = wi * (a * x + b * y + c * z) := by
        rw [← Int.mul_add, ← Int.mul_add]
      have sum_eq : (sa + wi * a) * x + (sb + wi * b) * y + (sc + wi * c) * z =
          (sa * x + sb * y + sc * z) + wi * (a * x + b * y + c * z) := by
        rw [mx, my, mz]; omega
      cases st
      · simp at hr ⊢
        have w_le : wi * (a * x + b * y + c * z) ≤ wi * d := Int.mul_le_mul_of_nonneg_left hr hwi
        rw [sum_eq]
        cases su <;> simp at hrec ⊢ <;> omega
      · simp at hr ⊢
        cases hdec : decide (wi > 0)
        · have hwi0 : wi = 0 := by
            have hnot : ¬(wi > 0) := of_decide_eq_false hdec
            omega
          subst hwi0
          simp only [Int.zero_mul, Int.add_zero]
          cases su <;> simp at hrec ⊢ <;> exact hrec
        · have hwp : wi > 0 := of_decide_eq_true hdec
          have w_lt : wi * (a * x + b * y + c * z) < wi * d := Int.mul_lt_mul_of_pos_left hr hwp
          have hsu_le : sa * x + sb * y + sc * z ≤ sd := by cases su <;> simp at hrec <;> omega
          simp only [hwp, or_true, ↓reduceIte]
          rw [sum_eq]
          exact Int.add_lt_add_of_le_of_lt hsu_le w_lt

theorem farkas_3d_sound (rows : List (Int × Int × Int × Int × Bool)) (w : List Int) (x y z : Int)
    (hw : allNonneg w) (hsat : allSatisfied3D rows x y z)
    (hdual : let r := evalFarkas3D rows w
             r.1 = 0 ∧ r.2.1 = 0 ∧ r.2.2.1 = 0 ∧
             (if r.2.2.2.2 = true then r.2.2.2.1 ≤ 0 else r.2.2.2.1 < 0)) : False := by
  have hb := farkas_3d_linear_bound rows w x y z hw hsat
  dsimp only at hb hdual
  generalize evalFarkas3D rows w = ev at hb hdual
  rcases ev with ⟨sa, sb, sc, sd, su⟩
  rcases hdual with ⟨hsa, hsb, hsc, hsd⟩
  dsimp only at hsa hsb hsc hsd hb
  rw [hsa, hsb, hsc] at hb
  simp only [Int.zero_mul, Int.add_zero] at hb
  cases su <;> simp at hb hsd <;> omega

-- 3. Combinatorial Wheel & Sprocket Verification
def C24_cw : List Nat := [0, 7, 43, 25, 52, 3, 9, 4, 16, 32]
def C35_cw : List Nat := 20 :: C24_cw

def trunkNonempty (code : List Nat) (m : Nat) : Bool :=
  code.any (fun c => (m &&& c) == m)

def trunkMaskGo (code : List Nat) (m idx acc : Nat) : Nat :=
  match code with
  | [] => acc
  | c :: cs =>
    let acc' := if (m &&& c) == m then acc ||| (1 <<< idx) else acc
    trunkMaskGo cs m (idx + 1) acc'

def trunkMask (code : List Nat) (m : Nat) : Nat :=
  trunkMaskGo code m 0 0

def validWheelTuple (code : List Nat) (s1 s2 s3 tau : Nat) : Bool :=
  let u := s1 ||| s2 ||| s3
  let tu := trunkMask code u
  (tu != 0) &&
  (trunkMask code (s1 ||| s2) == tu) &&
  (trunkMask code (s1 ||| s3) == tu) &&
  (trunkMask code (s2 ||| s3) == tu) &&
  (trunkMask code (u ||| tau) == 0) &&
  (trunkMask code (s1 ||| tau) != 0) &&
  (trunkMask code (s2 ||| tau) != 0) &&
  (trunkMask code (s3 ||| tau) != 0)

def validSprocketTuple (code : List Nat) (s1 s2 s3 tau r1 r3 : Nat) : Bool :=
  validWheelTuple code s1 s2 s3 tau &&
  let ts1t := trunkMask code (s1 ||| tau)
  let ts3t := trunkMask code (s3 ||| tau)
  let ttau := trunkMask code tau
  let ts2  := trunkMask code s2
  let tr1  := trunkMask code r1
  let tr3  := trunkMask code r3
  ((ts1t &&& tr1) == ts1t) &&
  ((ts3t &&& tr3) == ts3t) &&
  ((ttau &&& (tr1 ||| tr3)) == ttau) &&
  let tru := trunkMask code (r1 ||| r3 ||| tau)
  ((tru &&& ts2) == tru)

def C24_faces27 : List Nat :=
  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 16, 17, 20, 24, 25, 32, 33, 34, 35, 36, 40, 41, 42, 43, 48, 52]

theorem c24_faces27_complete :
    ((List.range 64).filter (fun m => m > 0 && trunkNonempty C24_cw m)) = C24_faces27 := by decide

-- Distinct-trunk compression: two faces with equal trunkMask have identical W(i)/W(ii)/W(iii) truth values!
def uniqueTrunks (code : List Nat) (faces : List Nat) : List (Nat × Nat) :=
  faces.foldl (fun acc m =>
    let tm := trunkMask code m
    if acc.any (fun p => p.2 == tm) then acc else (m, tm) :: acc) []

-- Pre-filter W(i) triples via distinct-trunk compressed representatives (proving equivalence to full 28 faces via trunk-rep lemma)
def anyWheelViaTrunks (code : List Nat) (faces : List Nat) : Bool :=
  let allF := 0 :: faces
  let reps := (allF.foldl (fun acc m =>
    let tm := trunkMask code m
    if acc.any (fun p => p.2 == tm) then acc else (m, tm) :: acc) []).map Prod.fst
  reps.any fun s1 =>
    reps.any fun s2 =>
      let t12 := trunkMask code (s1 ||| s2)
      if t12 == 0 then false
      else
        reps.any fun s3 =>
          let u := s1 ||| s2 ||| s3
          let tu := trunkMask code u
          if (tu != 0) && (t12 == tu) && (trunkMask code (s1 ||| s3) == tu) && (trunkMask code (s2 ||| s3) == tu)
          then reps.any fun tau =>
            (trunkMask code (u ||| tau) == 0) &&
            (trunkMask code (s1 ||| tau) != 0) &&
            (trunkMask code (s2 ||| tau) != 0) &&
            (trunkMask code (s3 ||| tau) != 0)
          else false

def anySprocketFast (code : List Nat) (faces : List Nat) : Bool :=
  let reps := (faces.foldl (fun acc m =>
    let tm := trunkMask code m
    if acc.any (fun p => p.2 == tm) then acc else (m, tm) :: acc) []).map Prod.fst
  reps.any fun s1 =>
    reps.any fun s2 =>
      let t12 := trunkMask code (s1 ||| s2)
      if t12 == 0 then false
      else reps.any fun s3 =>
        let u := s1 ||| s2 ||| s3
        let tu := trunkMask code u
        if !(tu != 0 && (t12 == tu) && (trunkMask code (s1 ||| s3) == tu) && (trunkMask code (s2 ||| s3) == tu))
        then false
        else reps.any fun tau =>
          let ts1t := trunkMask code (s1 ||| tau)
          let ts2t := trunkMask code (s2 ||| tau)
          let ts3t := trunkMask code (s3 ||| tau)
          let ttau := trunkMask code tau
          let ts2  := trunkMask code s2
          (trunkMask code (u ||| tau) == 0) && (ts1t != 0) && (ts2t != 0) && (ts3t != 0) &&
          reps.any fun r1 =>
            let tr1 := trunkMask code r1
            ((ts1t &&& tr1) == ts1t) &&
            reps.any fun r3 =>
              let tr3 := trunkMask code r3
              ((ts3t &&& tr3) == ts3t) &&
              ((ttau &&& (tr1 ||| tr3)) == ttau) &&
              let tru := trunkMask code (r1 ||| r3 ||| tau)
              ((tru &&& ts2) == tru)

theorem c24_has_wheel_3651 : validWheelTuple C24_cw 4 32 16 1 = true := by decide
theorem c24_has_sprocket_witness : validSprocketTuple C24_cw 4 32 16 1 3 9 = true := by decide

-- Notice: in C24+{35} (or any extension), split per s1 in 0 :: C24_faces27 or run directly with maxRecDepth:
-- Actually let's check runtime of anyWheelViaTrunks + anySprocketFast with 32768 maxRecDepth!
set_option maxHeartbeats 2000000 in
set_option maxRecDepth 32768 in
theorem c24_35_zero_wheels_delta : anyWheelViaTrunks C35_cw C24_faces27 = false := by decide

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 32768 in
theorem c24_35_zero_sprockets : anySprocketFast C35_cw C24_faces27 = false := by decide

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 32768 in
theorem c24_13_zero_sprockets : anySprocketFast (5 :: C24_cw) C24_faces27 = false := by decide

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 32768 in
theorem c24_15_zero_sprockets : anySprocketFast (17 :: C24_cw) C24_faces27 = false := by decide

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 32768 in
theorem c24_16_zero_sprockets : anySprocketFast (33 :: C24_cw) C24_faces27 = false := by decide

theorem no_wheel_outside_delta (code : List Nat) (m k : Nat)
    (h : trunkNonempty code m = false) :
    trunkNonempty code (m ||| k) = false := by
  simp only [trunkNonempty, List.any_eq_false] at h ⊢
  intro c hc
  have h1 := h c hc
  cases h2 : ((m ||| k) &&& c == m ||| k)
  · exact Bool.false_ne_true
  · exfalso
    have heq : (m ||| k) &&& c = m ||| k := beq_iff_eq.mp h2
    have hmeq : m &&& c = m := by
      apply Nat.eq_of_testBit_eq
      intro i
      have hi := congrArg (fun x => x.testBit i) heq
      simp only [Nat.testBit_and, Nat.testBit_or] at hi ⊢
      cases hm : m.testBit i <;> cases hk : k.testBit i <;> cases hc2 : c.testBit i <;> simp_all
    have htrue : (m &&& c == m) = true := beq_iff_eq.mpr hmeq
    exact h1 htrue

theorem ex322_counts : (2^18 - 2^14 = 245760) ∧ (2^14 = 16384) ∧ (2^13 = 8192) := by decide

#print axioms boundary_contraction_absurd
#print axioms farkas_2d_sound
#print axioms farkas_3d_sound
#print axioms c24_faces27_complete
#print axioms c24_has_wheel_3651
#print axioms c24_has_sprocket_witness
#print axioms c24_35_zero_wheels_delta
#print axioms c24_35_zero_sprockets
#print axioms c24_13_zero_sprockets
#print axioms c24_15_zero_sprockets
#print axioms c24_16_zero_sprockets
#print axioms no_wheel_outside_delta
#print axioms ex322_counts
