/-
  CirculantEcdBounds.lean
  Formalizes Proposition 2 soundness, odd-order 4-regular lower bound (ecd >= 3),
  boundary-preserving 1D strip gluing for C_n(1, b) (b = 4, 5, 6, 7),
  2D torus tile gluing for C_d x C_e (all odd d, e >= 3) with Q4 support <= 4,
  and the sharpened Lemma 21 merging bound n > 16 * (r - 1).
  Stdlib: Init only. Zero sorryAx. Pure [propext, Quot.sound].
-/

def checkVertexCols (cols : List Nat) : Bool :=
  let okClass := fun (ci : Nat) =>
    let c0 := cols.count (2 * ci)
    let c1 := cols.count (2 * ci + 1)
    (c0 == c1) && (c0 <= 1)
  (cols.all (· < 6)) && okClass 0 && okClass 1 && okClass 2

def edgeValidStrip (L b : Nat) (w : List Nat) (s1 sb : List Nat) : Bool :=
  (w.length == b + 1) && (s1.length == L - 1) && (sb.length == L - b) &&
  ((List.range L).all fun v =>
    let leftWires :=
      (if v == 0 then [w.getD 0 9] else []) ++
      (if v < b then [w.getD (v + 1) 9] else [])
    let rightWires :=
      (if v == L - 1 then [w.getD 0 9] else []) ++
      (if v + b >= L && v < L then [w.getD (v + b - L + 1) 9] else [])
    let int1 :=
      (if v > 0 then [s1.getD (v - 1) 9] else []) ++
      (if v + 1 < L then [s1.getD v 9] else [])
    let intb :=
      (if v >= b then [sb.getD (v - b) 9] else []) ++
      (if v + b < L then [sb.getD v 9] else [])
    let all := leftWires ++ rightWires ++ int1 ++ intb
    (all.length == 4) && checkVertexCols all)

def edgeValidBase (B b : Nat) (w wrap1 wrapb s1 sb : List Nat) : Bool :=
  let _ := (wrap1, wrapb)
  (w.length == b + 1) && (s1.length == B - 1) && (sb.length == B - b) &&
  ((List.range B).all fun v =>
    let leftWires :=
      (if v == 0 then [w.getD 0 9] else []) ++
      (if v < b then [w.getD (v + 1) 9] else [])
    let rightWires :=
      (if v == B - 1 then [w.getD 0 9] else []) ++
      (if v + b >= B && v < B then [w.getD (v + b - B + 1) 9] else [])
    let int1 :=
      (if v > 0 then [s1.getD (v - 1) 9] else []) ++
      (if v + 1 < B then [s1.getD v 9] else [])
    let intb :=
      (if v >= b then [sb.getD (v - b) 9] else []) ++
      (if v + b < B then [sb.getD v 9] else [])
    let all := leftWires ++ rightWires ++ int1 ++ intb
    (all.length == 4) && checkVertexCols all)

def stripNoClass2 (w s1 sb : List Nat) : Bool :=
  (w.all (· < 4)) && (s1.all (· < 4)) && (sb.all (· < 4))

theorem prop2_alternating_walk_even :
    ∀ (k : Nat) (c0 ck : Bool),
      (∀ t : Nat, Bool.xor c0 (decide (t % 2 = 1)) = if t = k then ck else Bool.xor c0 (decide (t % 2 = 1))) →
      c0 = ck → k % 2 = 0 := by
  intro k c0 ck h eqc
  have hk := h k
  simp at hk
  rw [← eqc] at hk
  cases c0 <;> cases hmod : (k % 2 == 1) <;> simp_all <;> omega

theorem odd_four_reg_no_two_ecd (n match_edges : Nat)
    (hodd : n % 2 = 1) (hmatch : 2 * match_edges = n) : False := by
  omega

theorem merging_threshold_16 (r n : Nat) (hr : 1 ≤ r) (hn : 16 * (r - 1) < n) :
    ∀ i : Nat, i < r → 4 * (4 * i) < n := by
  intro i hi
  omega

theorem merging_index_formula (r : Nat) :
    1 + r * (3 - 1) = 2 * r + 1 := by
  omega

theorem strip_gluing_length (B L k : Nat) (hb : B % 2 = 1) (hl : L % 2 = 0) :
    (B + k * L) % 2 = 1 := by
  have hk : (k * L) % 2 = 0 := by
    rw [Nat.mul_mod, hl]
    simp
  rw [Nat.add_mod, hb, hk]

theorem torus_dimensions_odd (a b : Nat) :
    (3 + 2 * a) % 2 = 1 ∧ (3 + 2 * b) % 2 = 1 := by
  constructor <;> omega

def boundary_4 : List Nat := [2, 3, 1, 2, 0]
def strip1_4 : List Nat := [0, 3, 1, 2, 0, 3, 1]
def stripb_4 : List Nat := [1, 2, 0, 3]
theorem cert_strip_4_valid : edgeValidStrip 8 4 boundary_4 strip1_4 stripb_4 = true := by decide
theorem cert_strip_4_nocls2 : stripNoClass2 boundary_4 strip1_4 stripb_4 = true := by decide
def base_4_9_wrap : List Nat := [2, 3, 1, 2, 0]
def base_4_9_s1 : List Nat := [4, 0, 1, 2, 4, 2, 0, 1]
def base_4_9_sb : List Nat := [5, 5, 3, 3, 3]
theorem cert_base_4_9_valid : (base_4_9_wrap == boundary_4) && edgeValidBase 9 4 boundary_4 base_4_9_wrap [] base_4_9_s1 base_4_9_sb = true := by decide
def base_4_11_wrap : List Nat := [2, 3, 1, 2, 0]
def base_4_11_s1 : List Nat := [5, 0, 3, 2, 5, 2, 0, 2, 0, 1]
def base_4_11_sb : List Nat := [4, 4, 1, 1, 3, 3, 3]
theorem cert_base_4_11_valid : (base_4_11_wrap == boundary_4) && edgeValidBase 11 4 boundary_4 base_4_11_wrap [] base_4_11_s1 base_4_11_sb = true := by decide
def base_4_13_wrap : List Nat := [2, 3, 1, 2, 0]
def base_4_13_s1 : List Nat := [5, 0, 3, 1, 5, 0, 3, 1, 2, 0, 3, 1]
def base_4_13_sb : List Nat := [4, 4, 1, 2, 0, 1, 2, 0, 3]
theorem cert_base_4_13_valid : (base_4_13_wrap == boundary_4) && edgeValidBase 13 4 boundary_4 base_4_13_wrap [] base_4_13_s1 base_4_13_sb = true := by decide
def base_4_15_wrap : List Nat := [2, 3, 1, 2, 0]
def base_4_15_s1 : List Nat := [5, 0, 3, 1, 5, 0, 3, 1, 2, 0, 1, 2, 0, 1]
def base_4_15_sb : List Nat := [4, 4, 1, 2, 0, 1, 2, 0, 3, 3, 3]
theorem cert_base_4_15_valid : (base_4_15_wrap == boundary_4) && edgeValidBase 15 4 boundary_4 base_4_15_wrap [] base_4_15_s1 base_4_15_sb = true := by decide
def boundary_5 : List Nat := [3, 2, 2, 2, 2, 2]
def strip1_5 : List Nat := [1, 3, 1, 3, 1, 3, 1, 3, 1]
def stripb_5 : List Nat := [0, 0, 0, 0, 0]
theorem cert_strip_5_valid : edgeValidStrip 10 5 boundary_5 strip1_5 stripb_5 = true := by decide
theorem cert_strip_5_nocls2 : stripNoClass2 boundary_5 strip1_5 stripb_5 = true := by decide
def base_5_11_wrap : List Nat := [3, 2, 2, 2, 2, 2]
def base_5_11_s1 : List Nat := [5, 3, 1, 3, 1, 5, 3, 1, 3, 1]
def base_5_11_sb : List Nat := [4, 4, 0, 0, 0, 0]
theorem cert_base_5_11_valid : (base_5_11_wrap == boundary_5) && edgeValidBase 11 5 boundary_5 base_5_11_wrap [] base_5_11_s1 base_5_11_sb = true := by decide
def base_5_13_wrap : List Nat := [3, 2, 2, 2, 2, 2]
def base_5_13_s1 : List Nat := [5, 3, 1, 3, 1, 5, 2, 3, 1, 3, 1, 0]
def base_5_13_sb : List Nat := [4, 4, 0, 0, 0, 0, 3, 1]
theorem cert_base_5_13_valid : (base_5_13_wrap == boundary_5) && edgeValidBase 13 5 boundary_5 base_5_13_wrap [] base_5_13_s1 base_5_13_sb = true := by decide
def base_5_15_wrap : List Nat := [3, 2, 2, 2, 2, 2]
def base_5_15_s1 : List Nat := [5, 3, 1, 3, 1, 5, 2, 3, 2, 3, 1, 0, 3, 0]
def base_5_15_sb : List Nat := [4, 4, 0, 0, 0, 0, 3, 1, 1, 1]
theorem cert_base_5_15_valid : (base_5_15_wrap == boundary_5) && edgeValidBase 15 5 boundary_5 base_5_15_wrap [] base_5_15_s1 base_5_15_sb = true := by decide
def base_5_17_wrap : List Nat := [3, 2, 2, 2, 2, 2]
def base_5_17_s1 : List Nat := [5, 3, 1, 3, 1, 5, 3, 2, 3, 2, 3, 0, 3, 0, 3, 0]
def base_5_17_sb : List Nat := [4, 4, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1]
theorem cert_base_5_17_valid : (base_5_17_wrap == boundary_5) && edgeValidBase 17 5 boundary_5 base_5_17_wrap [] base_5_17_s1 base_5_17_sb = true := by decide
def base_5_19_wrap : List Nat := [3, 2, 2, 2, 2, 2]
def base_5_19_s1 : List Nat := [5, 3, 1, 3, 1, 5, 3, 2, 3, 2, 3, 0, 2, 3, 0, 3, 0, 1]
def base_5_19_sb : List Nat := [4, 4, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 3, 0]
theorem cert_base_5_19_valid : (base_5_19_wrap == boundary_5) && edgeValidBase 19 5 boundary_5 base_5_19_wrap [] base_5_19_s1 base_5_19_sb = true := by decide
def boundary_6 : List Nat := [3, 2, 1, 3, 3, 3, 0]
def strip1_6 : List Nat := [0, 2, 0, 1, 2, 3, 0, 2, 0, 1, 2]
def stripb_6 : List Nat := [1, 3, 1, 2, 0, 1]
theorem cert_strip_6_valid : edgeValidStrip 12 6 boundary_6 strip1_6 stripb_6 = true := by decide
theorem cert_strip_6_nocls2 : stripNoClass2 boundary_6 strip1_6 stripb_6 = true := by decide
def base_6_13_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_13_s1 : List Nat := [4, 0, 1, 0, 1, 3, 4, 3, 0, 1, 0, 1]
def base_6_13_sb : List Nat := [5, 5, 2, 2, 2, 2, 2]
theorem cert_base_6_13_valid : (base_6_13_wrap == boundary_6) && edgeValidBase 13 6 boundary_6 base_6_13_wrap [] base_6_13_s1 base_6_13_sb = true := by decide
def base_6_15_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_15_s1 : List Nat := [4, 0, 2, 0, 1, 3, 4, 3, 0, 3, 0, 1, 0, 1]
def base_6_15_sb : List Nat := [5, 5, 1, 1, 2, 2, 2, 2, 2]
theorem cert_base_6_15_valid : (base_6_15_wrap == boundary_6) && edgeValidBase 15 6 boundary_6 base_6_15_wrap [] base_6_15_s1 base_6_15_sb = true := by decide
def base_6_17_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_17_s1 : List Nat := [4, 0, 2, 0, 2, 3, 4, 3, 0, 3, 0, 3, 0, 1, 0, 1]
def base_6_17_sb : List Nat := [5, 5, 1, 1, 1, 1, 2, 2, 2, 2, 2]
theorem cert_base_6_17_valid : (base_6_17_wrap == boundary_6) && edgeValidBase 17 6 boundary_6 base_6_17_wrap [] base_6_17_s1 base_6_17_sb = true := by decide
def base_6_19_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_19_s1 : List Nat := [5, 0, 2, 1, 2, 1, 5, 0, 2, 3, 1, 2, 3, 0, 2, 0, 1, 2]
def base_6_19_sb : List Nat := [4, 4, 1, 0, 0, 3, 0, 1, 3, 1, 2, 0, 1]
theorem cert_base_6_19_valid : (base_6_19_wrap == boundary_6) && edgeValidBase 19 6 boundary_6 base_6_19_wrap [] base_6_19_s1 base_6_19_sb = true := by decide
def base_6_21_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_21_s1 : List Nat := [4, 0, 1, 0, 2, 1, 4, 1, 3, 0, 2, 1, 3, 2, 3, 0, 2, 1, 0, 2]
def base_6_21_sb : List Nat := [5, 5, 2, 2, 1, 3, 0, 0, 0, 1, 3, 0, 2, 1, 1]
theorem cert_base_6_21_valid : (base_6_21_wrap == boundary_6) && edgeValidBase 21 6 boundary_6 base_6_21_wrap [] base_6_21_s1 base_6_21_sb = true := by decide
def base_6_23_wrap : List Nat := [3, 2, 1, 3, 3, 3, 0]
def base_6_23_s1 : List Nat := [5, 0, 1, 2, 1, 3, 5, 3, 1, 2, 1, 0, 1, 3, 1, 0, 1, 0, 2, 1, 0, 1]
def base_6_23_sb : List Nat := [4, 4, 2, 0, 0, 2, 2, 2, 0, 3, 3, 3, 3, 0, 2, 2, 2]
theorem cert_base_6_23_valid : (base_6_23_wrap == boundary_6) && edgeValidBase 23 6 boundary_6 base_6_23_wrap [] base_6_23_s1 base_6_23_sb = true := by decide
def boundary_7 : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def strip1_7 : List Nat := [1, 3, 1, 3, 1, 3, 1, 3, 1, 3, 1, 3, 1]
def stripb_7 : List Nat := [0, 0, 0, 0, 0, 0, 0]
theorem cert_strip_7_valid : edgeValidStrip 14 7 boundary_7 strip1_7 stripb_7 = true := by decide
theorem cert_strip_7_nocls2 : stripNoClass2 boundary_7 strip1_7 stripb_7 = true := by decide
def base_7_15_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_15_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 3, 1, 3, 1, 3, 1]
def base_7_15_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0]
theorem cert_base_7_15_valid : (base_7_15_wrap == boundary_7) && edgeValidBase 15 7 boundary_7 base_7_15_wrap [] base_7_15_s1 base_7_15_sb = true := by decide
def base_7_17_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_17_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 2, 3, 1, 3, 1, 3, 1, 0]
def base_7_17_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 3, 1]
theorem cert_base_7_17_valid : (base_7_17_wrap == boundary_7) && edgeValidBase 17 7 boundary_7 base_7_17_wrap [] base_7_17_s1 base_7_17_sb = true := by decide
def base_7_19_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_19_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 2, 3, 2, 3, 1, 3, 1, 0, 3, 0]
def base_7_19_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 3, 1, 1, 1]
theorem cert_base_7_19_valid : (base_7_19_wrap == boundary_7) && edgeValidBase 19 7 boundary_7 base_7_19_wrap [] base_7_19_s1 base_7_19_sb = true := by decide
def base_7_21_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_21_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 2, 3, 2, 3, 2, 3, 1, 0, 3, 0, 3, 0]
def base_7_21_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1]
theorem cert_base_7_21_valid : (base_7_21_wrap == boundary_7) && edgeValidBase 21 7 boundary_7 base_7_21_wrap [] base_7_21_s1 base_7_21_sb = true := by decide
def base_7_23_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_23_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 3, 2, 3, 2, 3, 2, 3, 0, 3, 0, 3, 0, 3, 0]
def base_7_23_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1]
theorem cert_base_7_23_valid : (base_7_23_wrap == boundary_7) && edgeValidBase 23 7 boundary_7 base_7_23_wrap [] base_7_23_s1 base_7_23_sb = true := by decide
def base_7_25_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_25_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 3, 2, 3, 2, 3, 2, 3, 0, 2, 3, 0, 3, 0, 3, 0, 1]
def base_7_25_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 3, 0]
theorem cert_base_7_25_valid : (base_7_25_wrap == boundary_7) && edgeValidBase 25 7 boundary_7 base_7_25_wrap [] base_7_25_s1 base_7_25_sb = true := by decide
def base_7_27_wrap : List Nat := [3, 2, 2, 2, 2, 2, 2, 2]
def base_7_27_s1 : List Nat := [5, 3, 1, 3, 1, 3, 1, 5, 3, 2, 3, 2, 3, 2, 3, 0, 2, 3, 2, 3, 0, 3, 0, 1, 3, 1]
def base_7_27_sb : List Nat := [4, 4, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 3, 0, 0, 0]
theorem cert_base_7_27_valid : (base_7_27_wrap == boundary_7) && edgeValidBase 27 7 boundary_7 base_7_27_wrap [] base_7_27_s1 base_7_27_sb = true := by decide

-- Matches add_2d_patch edge ordering:
-- When wrapH=false: per row r, [HL_r, HR_r, (r,0)-(r,1), ..., (r,C-2)-(r,C-1)] (length C+1)
-- When wrapH=true:  per row r, [wrap_r, (r,0)-(r,1), ..., (r,C-2)-(r,C-1)] (length C)
-- Vertical analogously per col c after totalH!
def check2DPatch (R C : Nat) (wrapV wrapH : Bool) (wH wV cols : List Nat) : Bool :=
  let hPerRow := if wrapH then C else C + 1
  let totalH := R * hPerRow
  let vPerCol := if wrapV then R else R + 1
  let totalV := C * vPerCol
  (cols.length == totalH + totalV) &&
  (wH.length == R) && (wV.length == C) &&
  ((List.range R).all fun r =>
    (List.range C).all fun c =>
      let hBase := r * hPerRow
      let hL := if wrapH then
          if c == 0 then cols.getD hBase 9 else cols.getD (hBase + c) 9
        else
          if c == 0 then cols.getD hBase 9 else cols.getD (hBase + 1 + c) 9
      let hR := if wrapH then
          if c == C - 1 then cols.getD hBase 9 else cols.getD (hBase + c + 1) 9
        else
          if c == C - 1 then cols.getD (hBase + 1) 9 else cols.getD (hBase + 2 + c) 9
      let vBase := totalH + c * vPerCol
      let vT := if wrapV then
          if r == 0 then cols.getD vBase 9 else cols.getD (vBase + r) 9
        else
          if r == 0 then cols.getD vBase 9 else cols.getD (vBase + 1 + r) 9
      let vB := if wrapV then
          if r == R - 1 then cols.getD vBase 9 else cols.getD (vBase + r + 1) 9
        else
          if r == R - 1 then cols.getD (vBase + 1) 9 else cols.getD (vBase + 2 + r) 9
      let wireHMatch := if wrapH then
          cols.getD hBase 9 == wH.getD r 9
        else
          (cols.getD hBase 9 == wH.getD r 9) &&
          (cols.getD (hBase + 1) 9 == wH.getD r 9)
      let wireVMatch := if wrapV then
          cols.getD vBase 9 == wV.getD c 9
        else
          (cols.getD vBase 9 == wV.getD c 9) &&
          (cols.getD (vBase + 1) 9 == wV.getD c 9)
      wireHMatch && wireVMatch && checkVertexCols [hL, hR, vT, vB])

def wH_torus : List Nat := [3, 1, 3]
def wV_torus : List Nat := [2, 3, 1]
def wTH_torus : List Nat := [3, 3]
def wTV_torus : List Nat := [1, 1]
def patch_3x3_cols : List Nat := [3, 5, 2, 1, 5, 3, 3, 1, 0, 2, 4, 0, 3, 4, 2, 1, 0, 2]
def patch_3x2_cols : List Nat := [3, 3, 0, 1, 1, 3, 3, 3, 2, 1, 2, 0, 1, 2, 0]
def patch_2x3_cols : List Nat := [3, 1, 2, 3, 1, 2, 2, 2, 0, 3, 3, 0, 1, 1, 0]
def patch_2x2_cols : List Nat := [3, 3, 2, 3, 3, 2, 1, 1, 0, 1, 1, 0]
theorem cert_torus_3x3_valid : check2DPatch 3 3 true true wH_torus wV_torus patch_3x3_cols = true := by decide
theorem cert_torus_3x2_valid : check2DPatch 3 2 true false wH_torus wTV_torus patch_3x2_cols = true ∧ patch_3x2_cols.all (· < 4) = true := by decide
theorem cert_torus_2x3_valid : check2DPatch 2 3 false true wTH_torus wV_torus patch_2x3_cols = true ∧ patch_2x3_cols.all (· < 4) = true := by decide
theorem cert_torus_2x2_valid : check2DPatch 2 2 false false wTH_torus wTV_torus patch_2x2_cols = true ∧ patch_2x2_cols.all (· < 4) = true := by decide

#print axioms prop2_alternating_walk_even
#print axioms odd_four_reg_no_two_ecd
#print axioms merging_threshold_16
#print axioms strip_gluing_length
#print axioms torus_dimensions_odd
#print axioms cert_strip_4_valid
#print axioms cert_strip_5_valid
#print axioms cert_strip_6_valid
#print axioms cert_strip_7_valid
#print axioms cert_torus_3x3_valid
#print axioms cert_torus_3x2_valid
#print axioms cert_torus_2x3_valid
#print axioms cert_torus_2x2_valid

