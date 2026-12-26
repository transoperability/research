/-
  GacDissipationCone.lean — Init-only formalization (0 imports, 0 axioms)
  of the Farkas-Hoffman Polyhedral Affine-Dominance Replacement (F_aff) for
  Wiuf's condition (diamond) in complex-balanced mass-action GAC theory
  (arXiv:2609.24553v1), plus certified Net1 and Net2D witnesses and an
  exact sharpness counter-ray witness.
-/

def dot : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => x * y + dot xs ys

def vadd : List Int → List Int → List Int
  | [], _ => []
  | _, [] => []
  | x :: xs, y :: ys => (x + y) :: vadd xs ys

def vsub : List Int → List Int → List Int
  | [], _ => []
  | _, [] => []
  | x :: xs, y :: ys => (x - y) :: vsub xs ys

def smul (k : Int) : List Int → List Int
  | [] => []
  | x :: xs => (k * x) :: smul k xs

def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

def allNonneg : List Int → Bool
  | [] => true
  | x :: xs => decide (x ≥ 0) && allNonneg xs

def allPos : List Int → Bool
  | [] => true
  | x :: xs => decide (x > 0) && allPos xs

def vecEq : List Int → List Int → Bool
  | [], [] => true
  | x :: xs, y :: ys => decide (x == y) && vecEq xs ys
  | _, _ => false

def linComb : List Int → List (List Int) → List Int
  | [], _ => []
  | _, [] => []
  | c :: cs, v :: vs =>
    match cs, vs with
    | [], _ => smul c v
    | _, [] => smul c v
    | _ :: _, _ :: _ => vadd (smul c v) (linComb cs vs)

def linCombZero (d : Nat) : List Int → List (List Int) → List Int
  | [], _ => List.replicate d 0
  | _, [] => List.replicate d 0
  | c :: cs, v :: vs => vadd (smul c v) (linCombZero d cs vs)

-- Algebraic lemmas for dot, vadd, smul, linCombZero

theorem dot_nil_left (y : List Int) : dot [] y = 0 := by
  cases y <;> rfl

theorem dot_nil_right (x : List Int) : dot x [] = 0 := by
  cases x <;> rfl

theorem dot_vadd_left (x y z : List Int) (hxy : x.length = y.length) :
    dot (vadd x y) z = dot x z + dot y z := by
  induction x generalizing y z with
  | nil =>
    cases y with
    | nil =>
      simp [vadd, dot]
    | cons _ _ =>
      simp at hxy
  | cons a as ih =>
    cases y with
    | nil =>
      simp at hxy
    | cons b bs =>
      cases z with
      | nil =>
        simp [vadd, dot]
      | cons c cs =>
        simp only [List.length_cons] at hxy
        have hlen : as.length = bs.length := Nat.succ.inj hxy
        simp only [vadd, dot]
        rw [ih bs cs hlen]
        rw [Int.add_mul]
        omega

theorem dot_smul_left (k : Int) (x z : List Int) :
    dot (smul k x) z = k * dot x z := by
  induction x generalizing z with
  | nil =>
    simp [smul, dot]
  | cons a as ih =>
    cases z with
    | nil =>
      simp [smul, dot]
    | cons c cs =>
      simp only [smul, dot]
      rw [ih cs]
      rw [Int.mul_add, Int.mul_assoc]

theorem smul_length (k : Int) (x : List Int) : (smul k x).length = x.length := by
  induction x with
  | nil => rfl
  | cons _ _ ih => simp [smul, ih]

theorem vadd_length (x y : List Int) (h : x.length = y.length) :
    (vadd x y).length = x.length := by
  induction x generalizing y with
  | nil =>
    cases y with
    | nil => rfl
    | cons _ _ => simp at h
  | cons _ as ih =>
    cases y with
    | nil => simp at h
    | cons _ bs =>
      simp only [List.length_cons] at h ⊢
      exact congrArg Nat.succ (ih bs (Nat.succ.inj h))

theorem replicate_zero_length (d : Nat) : (List.replicate d (0 : Int)).length = d :=
  List.length_replicate

theorem dot_replicate_zero (d : Nat) (z : List Int) :
    dot (List.replicate d 0) z = 0 := by
  induction d generalizing z with
  | zero => simp [dot]
  | succ n ih =>
    cases z with
    | nil => simp [dot]
    | cons c cs =>
      simp only [List.replicate_succ, dot, Int.zero_mul, Int.zero_add]
      exact ih cs

theorem allNonneg_nonneg_dot (w th : List Int)
    (hw : allNonneg w = true) (hth : allNonneg th = true) :
    dot w th ≥ 0 := by
  induction w generalizing th with
  | nil => simp [dot]
  | cons a as ih =>
    cases th with
    | nil => simp [dot]
    | cons b bs =>
      simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at hw hth
      simp only [dot]
      have h1 : a * b ≥ 0 := Int.mul_nonneg hw.1 hth.1
      have h2 : dot as bs ≥ 0 := ih bs hw.2 hth.2
      omega

theorem allPos_to_allNonneg (v : List Int) (hv : allPos v = true) : allNonneg v = true := by
  induction v with
  | nil => rfl
  | cons a as ih =>
    simp only [allPos, Bool.and_eq_true, decide_eq_true_eq] at hv
    simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq]
    exact ⟨Int.le_of_lt hv.1, ih hv.2⟩

theorem allPos_nonneg_dot_pos (v th : List Int)
    (hv_len : v.length = th.length)
    (hv : allPos v = true) (hth : allNonneg th = true)
    (hnonzero : ∃ x ∈ th, x > 0) :
    dot v th > 0 := by
  induction v generalizing th with
  | nil =>
    simp at hv_len
    rcases hnonzero with ⟨x, hx, _⟩
    have : th = [] := List.eq_nil_of_length_eq_zero hv_len.symm
    subst this
    contradiction
  | cons a as ih =>
    cases th with
    | nil => simp at hv_len
    | cons b bs =>
      simp only [List.length_cons] at hv_len
      simp only [allPos, Bool.and_eq_true, decide_eq_true_eq] at hv
      simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at hth
      simp only [dot]
      have hlen : as.length = bs.length := Nat.succ.inj hv_len
      rcases hnonzero with ⟨x, hx, hxpos⟩
      simp only [List.mem_cons] at hx
      rcases hx with rfl | hx_bs
      · have h1 : a * x > 0 := Int.mul_pos hv.1 hxpos
        have h2 : dot as bs ≥ 0 :=
          allNonneg_nonneg_dot as bs (allPos_to_allNonneg as hv.2) hth.2
        omega
      · have h1 : a * b ≥ 0 := Int.mul_nonneg (Int.le_of_lt hv.1) hth.1
        have h2 : dot as bs > 0 := ih bs hlen hv.2 hth.2 ⟨x, hx_bs, hxpos⟩
        omega

-- Helper: any orthogonal vector combination gives dot = 0
def orthoToAll (th : List Int) : List (List Int) → Prop
  | [] => True
  | s :: ss => dot s th = 0 ∧ orthoToAll th ss

def allLen (d : Nat) : List (List Int) → Prop
  | [] => True
  | v :: vs => v.length = d ∧ allLen d vs

theorem linCombZero_length (d : Nat) (cs : List Int) (vs : List (List Int))
    (hvs : allLen d vs) : (linCombZero d cs vs).length = d := by
  induction cs generalizing vs with
  | nil => simp [linCombZero, List.length_replicate]
  | cons c cs ih =>
    cases vs with
    | nil => simp [linCombZero, List.length_replicate]
    | cons v vs =>
      simp only [allLen] at hvs
      simp only [linCombZero]
      have h1 : (smul c v).length = d := by rw [smul_length]; exact hvs.1
      have h2 : (linCombZero d cs vs).length = d := ih vs hvs.2
      rw [vadd_length (smul c v) (linCombZero d cs vs) (by rw [h1, h2])]
      exact h1

theorem dot_linCombZero_ortho (d : Nat) (cs : List Int) (vs : List (List Int)) (th : List Int)
    (hvs : allLen d vs) (ho : orthoToAll th vs) :
    dot (linCombZero d cs vs) th = 0 := by
  induction cs generalizing vs with
  | nil => exact dot_replicate_zero d th
  | cons c cs ih =>
    cases vs with
    | nil => exact dot_replicate_zero d th
    | cons v vs =>
      simp only [allLen] at hvs
      simp only [orthoToAll] at ho
      simp only [linCombZero]
      have h1 : (smul c v).length = d := by rw [smul_length]; exact hvs.1
      have h2 : (linCombZero d cs vs).length = d := linCombZero_length d cs vs hvs.2
      rw [dot_vadd_left (smul c v) (linCombZero d cs vs) th (by rw [h1, h2])]
      rw [dot_smul_left, ho.1, ih vs hvs.2 ho.2]
      omega

-- Weighted sum of strictly positive dot differences cannot vanish or be <= 0
def allStrictGt (a0 th : List Int) : List (List Int) → Prop
  | [] => True
  | b :: bs => dot b th > dot a0 th ∧ allStrictGt a0 th bs

theorem listSum_nonneg_of_allNonneg (ms : List Int) (h : allNonneg ms = true) :
    listSum ms ≥ 0 := by
  induction ms with
  | nil => simp [listSum]
  | cons x xs ih =>
    simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at h
    simp only [listSum]
    have hrest : listSum xs ≥ 0 := ih h.2
    omega

theorem allNonneg_sum_zero_all_zero (ms : List Int)
    (h : allNonneg ms = true) (hsum : listSum ms = 0) :
    ∀ x ∈ ms, x = 0 := by
  induction ms with
  | nil => simp
  | cons y ys ih =>
    simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at h
    simp only [listSum] at hsum
    have hys : listSum ys ≥ 0 := listSum_nonneg_of_allNonneg ys h.2
    have hy0 : y = 0 := by omega
    have hys0 : listSum ys = 0 := by omega
    intro z hz
    simp only [List.mem_cons] at hz
    rcases hz with rfl | hz
    · exact hy0
    · exact ih h.2 hys0 z hz

theorem dot_linCombZero_all_zero (d : Nat) (ms : List Int) (bs : List (List Int)) (th : List Int)
    (hbs : allLen d bs) (hz : ∀ x ∈ ms, x = 0) :
    dot (linCombZero d ms bs) th = 0 := by
  induction ms generalizing bs with
  | nil => exact dot_replicate_zero d th
  | cons x xs ih =>
    cases bs with
    | nil => exact dot_replicate_zero d th
    | cons b bs' =>
      simp only [allLen] at hbs
      have hx0 : x = 0 := hz x (List.mem_cons_self)
      have hxs : ∀ z ∈ xs, z = 0 := fun z hz' => hz z (List.mem_cons_of_mem x hz')
      simp only [linCombZero]
      have ha : (smul x b).length = d := by rw [smul_length]; exact hbs.1
      have hb : (linCombZero d xs bs').length = d := linCombZero_length d xs bs' hbs.2
      rw [dot_vadd_left _ _ _ (by rw [ha, hb]), dot_smul_left, hx0, ih bs' hbs.2 hxs]
      simp

theorem weighted_sum_strict_gt (d : Nat) (a0 th : List Int)
    (mu : List Int) (B : List (List Int))
    (hB : allLen d B)
    (hmu_len : mu.length = B.length)
    (hmu_nonneg : allNonneg mu = true)
    (hmu_pos : listSum mu > 0)
    (hgt : allStrictGt a0 th B) :
    dot (linCombZero d mu B) th > listSum mu * dot a0 th := by
  induction mu generalizing B with
  | nil =>
    simp [listSum] at hmu_pos
  | cons m ms ih =>
    cases B with
    | nil => simp at hmu_len
    | cons b bs =>
      simp only [List.length_cons] at hmu_len
      simp only [allLen] at hB
      simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at hmu_nonneg
      simp only [allStrictGt] at hgt
      simp only [listSum] at hmu_pos ⊢
      simp only [linCombZero]
      have h1 : (smul m b).length = d := by rw [smul_length]; exact hB.1
      have h2 : (linCombZero d ms bs).length = d := linCombZero_length d ms bs hB.2
      rw [dot_vadd_left (smul m b) (linCombZero d ms bs) th (by rw [h1, h2])]
      rw [dot_smul_left]
      have hms_nn : listSum ms ≥ 0 := listSum_nonneg_of_allNonneg ms hmu_nonneg.2
      have hms_cases : listSum ms = 0 ∨ listSum ms > 0 := by omega
      rcases hms_cases with hms0 | hmspos
      · have hm_pos : m > 0 := by omega
        have hzero : ∀ x ∈ ms, x = 0 := allNonneg_sum_zero_all_zero ms hmu_nonneg.2 hms0
        have hdot_rest : dot (linCombZero d ms bs) th = 0 :=
          dot_linCombZero_all_zero d ms bs th hB.2 hzero
        rw [hdot_rest, hms0]
        have hmul : m * dot b th > m * dot a0 th := Int.mul_lt_mul_of_pos_left hgt.1 hm_pos
        rw [Int.add_zero]
        simpa [Int.add_zero, Int.zero_mul] using hmul
      · have hrest : dot (linCombZero d ms bs) th > listSum ms * dot a0 th :=
          ih bs hB.2 (Nat.succ.inj hmu_len) hmu_nonneg.2 hmspos hgt.2
        have hfirst : m * dot b th ≥ m * dot a0 th := by
          by_cases hm0 : m = 0
          · subst hm0; simp
          · have hm_pos : m > 0 := by omega
            exact Int.le_of_lt (Int.mul_lt_mul_of_pos_left hgt.1 hm_pos)
        rw [Int.add_mul]
        omega

/-- **Theorem 1 (Farkas-Hoffman Dual Obstruction Theorem).**
    If an integer-scaled affine combination of `S_I` shifts `denom * a0` to
    `sum_b mu_b b + w` with `mu >= 0`, `sum mu_b = denom > 0`, and `w >= 0`,
    then NO `th >= 0` orthogonal to `S_I` can make `b . th > a0 . th` for all `b in B`. -/
theorem farkas_aff_obstruction_duality
    (d : Nat) (denom : Int) (a0 : List Int)
    (S_I B : List (List Int)) (c_S mu w th : List Int)
    (ha0_len : a0.length = d)
    (hS_len : allLen d S_I)
    (hB_len : allLen d B)
    (hmu_len : mu.length = B.length)
    (hmu_nn : allNonneg mu = true)
    (hsum : listSum mu = denom)
    (hdenom_pos : denom > 0)
    (hw_nn : allNonneg w = true)
    (hw_len : w.length = d)
    (hcert : vadd (smul denom a0) (linCombZero d c_S S_I) =
             vadd (linCombZero d mu B) w)
    (hth_nn : allNonneg th = true)
    (hth_ortho : orthoToAll th S_I) :
    ¬ allStrictGt a0 th B := by
  intro hgt
  have hdot_eq : dot (vadd (smul denom a0) (linCombZero d c_S S_I)) th =
                 dot (vadd (linCombZero d mu B) w) th := by
    rw [hcert]
  have hL1 : (smul denom a0).length = d := by rw [smul_length]; exact ha0_len
  have hL2 : (linCombZero d c_S S_I).length = d := linCombZero_length d c_S S_I hS_len
  have hR1 : (linCombZero d mu B).length = d := linCombZero_length d mu B hB_len
  rw [dot_vadd_left _ _ _ (by rw [hL1, hL2])] at hdot_eq
  rw [dot_vadd_left _ _ _ (by rw [hR1, hw_len])] at hdot_eq
  rw [dot_smul_left, dot_linCombZero_ortho d c_S S_I th hS_len hth_ortho] at hdot_eq
  have hw_dot : dot w th ≥ 0 := allNonneg_nonneg_dot w th hw_nn hth_nn
  have hB_dot : dot (linCombZero d mu B) th > listSum mu * dot a0 th :=
    weighted_sum_strict_gt d a0 th mu B hB_len hmu_len hmu_nn (by omega) hgt
  rw [hsum] at hB_dot
  omega

/-- **Theorem 2 (Stiemke Global Affine-Linear Positivity Theorem).**
    If `v` is a linear combination of `aff_lin` vectors and has strictly positive
    coordinates (`allPos v`), then NO nonzero `th >= 0` is orthogonal to `aff_lin`. -/
theorem stiemke_all_lin_obstruction
    (d : Nat) (aff_lin : List (List Int)) (c_v v th : List Int)
    (haff_len : allLen d aff_lin)
    (hv_len : v.length = d)
    (hth_len : th.length = d)
    (hcert : v = linCombZero d c_v aff_lin)
    (hv_pos : allPos v = true)
    (hth_nn : allNonneg th = true)
    (hth_ortho : orthoToAll th aff_lin) :
    ¬ (∃ x ∈ th, x > 0) := by
  intro hnz
  have hdot_pos : dot v th > 0 := allPos_nonneg_dot_pos v th (by rw [hv_len, hth_len]) hv_pos hth_nn hnz
  have hdot_zero : dot v th = 0 := by
    rw [hcert]
    exact dot_linCombZero_ortho d c_v aff_lin th haff_len hth_ortho
  omega

-- ============================================================================
-- Certified Decision Procedures & Concrete Witnesses: Net2D, Net1, Counter-Ray
-- ============================================================================

-- Net2D: 6B <-> 6A, A + 4B + 2C <-> 4A + 2B + C
-- Complexes: C0=(0,6,0), C1=(6,0,0), C2=(1,4,2), C3=(4,2,1)
def net2d_rxns : List (List Int × List Int) :=
  [ ([0,6,0], [6,0,0]), ([6,0,0], [0,6,0]),
    ([1,4,2], [4,2,1]), ([4,2,1], [1,4,2]) ]

def net2d_S_vecs : List (List Int) :=
  [ [6,-6,0], [3,-2,-1] ]

def net2d_cons : List Int := [1, 1, 1]

-- Strong endotacticity witness w = (-1, -1, -10)
def net2d_w : List Int := [-1, -1, -10]

-- Verify Net2D structural facts computationally by kernel reduction (decide)
theorem net2d_conservation_and_non_endotactic :
    -- (1,1,1) perp S_tilde
    (dot net2d_cons [6,-6,0] = 0 ∧ dot net2d_cons [3,-2,-1] = 0) ∧
    -- w = (-1,-1,-10) not perp S_tilde
    (dot net2d_w [3,-2,-1] ≠ 0) ∧
    -- w maximal value is -6 attained at (0,6,0) and (6,0,0), and both reactions stay at -6
    (dot net2d_w [0,6,0] = -6 ∧ dot net2d_w [6,0,0] = -6 ∧
     dot net2d_w [1,4,2] < -6 ∧ dot net2d_w [4,2,1] < -6) := by
  decide

-- Verify Net2D fails Wiuf's (diamond) on BOTH linkage classes (L_0 = empty!):
-- Sigma = {A, B}: L_0_emb = {(0,6),(6,0)} with S_0 = {(6,-6)}, L_1_emb = {(1,4),(4,2)} with S_1 = {(3,-2)}
-- Both have strictly positive orthogonal vectors (1,1) and (2,3)!
theorem net2d_fails_wiuf_diamond_both_classes :
    (allPos [1, 1] = true ∧ dot [6, -6] [1, 1] = 0) ∧
    (allPos [2, 3] = true ∧ dot [3, -2] [2, 3] = 0) := by
  decide

-- Verify Net2D satisfies (F_aff) for ALL 3 nonempty subsets I in {{0}, {1}, {0,1}}:
-- I = {0}: 1*(0,6) + (2/3)*(6,-6)? In integers (denom=3): 3*(0,6) + 2*(6,-6) = (12,6) = 3*(4,2) + (0,0)
-- I = {1}: denom=3: 3*(4,2) + 0*(3,-2) = 1*(0,6) + 2*(6,0) + (0,0)
-- I = {0,1}: (6,-6) + (3,-2) + (-8)*(1,0) = ... wait: (6,-6) + (0,?) ->
--   aff_lin = {[6,-6], [3,-2], [1,4] - [0,6] = [1,-2]}. Notice (-1)*[6,-6] + 3*[3,-2] + (-2)*[1,-2] = [1, 4] > 0!
theorem net2d_F_aff_all_subsets :
    vecEq (vadd (smul 3 [0,6]) (linCombZero 2 [2] [[6,-6]]))
          (vadd (linCombZero 2 [0, 3] [[1,4], [4,2]]) [0,0]) = true ∧
    vecEq (vadd (smul 3 [4,2]) (linCombZero 2 [0] [[3,-2]]))
          (vadd (linCombZero 2 [1, 2] [[0,6], [6,0]]) [0,0]) = true ∧
    vecEq (linCombZero 2 [-1, 3, -2] [[6,-6], [3,-2], [1,-2]]) [1, 4] = true ∧
    allPos [1, 4] = true := by
  decide

-- Net1: A+2B <-> 2A+B, 3A+C <-> 4A, 3B+C <-> 4B (delta = 1, L_1 in L_1 \ L_0)
theorem net1_certified :
    -- Conservation (1,1,1) perp S_tilde
    (dot [1,1,1] [1,-1,0] = 0 ∧ dot [1,1,1] [1,0,-1] = 0 ∧ dot [1,1,1] [0,1,-1] = 0) ∧
    -- Not strongly endotactic via w = (-1,-1,-2)
    (dot [-1,-1,-2] [1,0,-1] ≠ 0 ∧
     dot [-1,-1,-2] [1,2,0] = -3 ∧ dot [-1,-1,-2] [2,1,0] = -3 ∧
     dot [-1,-1,-2] [3,0,1] < -3 ∧ dot [-1,-1,-2] [4,0,0] < -3 ∧
     dot [-1,-1,-2] [0,3,1] < -3 ∧ dot [-1,-1,-2] [0,4,0] < -3) ∧
    -- L_1 = {(1,2),(2,1)} fails Wiuf's (diamond) since (1,1) > 0 perp (1,-1)
    (allPos [1,1] = true ∧ dot [1,-1] [1,1] = 0) ∧
    -- Yet L_1 is in L_1 via exact convex combination 3*(1,2) = 1*(3,0) + 2*(0,3)
    vecEq (smul 3 [1,2]) (linCombZero 2 [1, 2] [[3,0], [0,3]]) = true := by
  decide

-- Sharpness counter-ray witness for Proposition 4.3 Eq. (11):
-- L_1 = {(1,3),(3,1)} with S_1 = {(2,-2)}, L_2 = {(3,3),(4,3)} with S_2 = {(1,0)} in L_0.
-- Interior ray th = (1,1) > 0 lies in S_1^perp and strictly separates L_2 from L_1!
theorem prop43_sharpness_counter_ray :
    allPos [1,1] = true ∧
    dot [2,-2] [1,1] = 0 ∧
    dot [3,3] [1,1] > dot [1,3] [1,1] ∧
    dot [4,3] [1,1] > dot [1,3] [1,1] := by
  decide

#print axioms farkas_aff_obstruction_duality
#print axioms stiemke_all_lin_obstruction
#print axioms net2d_F_aff_all_subsets
#print axioms net1_certified
#print axioms prop43_sharpness_counter_ray
