/-
  MixedCoveringBounds.lean — Pure Init-only Lean 4.35.0 formalization for MIXED_COVERING_KOLEV.
  Zero Mathlib, zero native_decide, zero sorryAx.
-/

namespace MixedCoveringBounds

theorem half_cut_c0_ge_20 (c0 c1 : Nat)
    (hcov : 11 * c0 + c1 >= 243) (htot : c0 + c1 <= 45) : c0 >= 20 := by
  omega

theorem half_cut_splits_45 (c0 c1 : Nat)
    (_hcov : 11 * c0 + c1 >= 243) (htot : c0 + c1 = 45) (hle : c0 <= c1) :
    (c0 = 20 ∧ c1 = 25) ∨ (c0 = 21 ∧ c1 = 24) ∨ (c0 = 22 ∧ c1 = 23) := by
  omega

theorem union_cap_d1_20 : 19 + 18 * 11 < 218 := by omega
theorem union_cap_2disj_20 : 20 + 20 + 16 * 11 < 218 := by omega
theorem union_cap_path2_20 : (33 - 2 - 2) + 17 * 11 < 218 := by omega
theorem union_cap_tri2_20 : (33 - 2 - 2 - 2 + 1) + 17 * 11 < 218 := by omega
theorem split_20_25_shortfall : 217 + 25 < 243 := by omega

abbrev T := Fin 3

structure V5 where
  c0 : T
  c1 : T
  c2 : T
  c3 : T
  c4 : T
  deriving DecidableEq, Repr

def diffNat (a b : T) : Nat := if a = b then 0 else 1

def hdist (x y : V5) : Nat :=
  diffNat x.c0 y.c0 + diffNat x.c1 y.c1 + diffNat x.c2 y.c2 + diffNat x.c3 y.c3 + diffNat x.c4 y.c4

theorem diffNat_symm (a b : T) : diffNat a b = diffNat b a := by
  simp [diffNat, eq_comm]

theorem diffNat_self (a : T) : diffNat a a = 0 := by
  simp [diffNat]

theorem diffNat_zero_iff (a b : T) : diffNat a b = 0 ↔ a = b := by
  simp [diffNat]

theorem diffNat_tri (a b c : T) : diffNat a c <= diffNat a b + diffNat b c := by
  simp only [diffNat]
  split <;> split <;> split <;> simp_all

theorem hdist_symm (x y : V5) : hdist x y = hdist y x := by
  simp only [hdist, diffNat_symm]

theorem hdist_self (x : V5) : hdist x x = 0 := by
  simp [hdist, diffNat_self]

theorem hdist_tri (x y z : V5) : hdist x z <= hdist x y + hdist y z := by
  have h0 := diffNat_tri x.c0 y.c0 z.c0
  have h1 := diffNat_tri x.c1 y.c1 z.c1
  have h2 := diffNat_tri x.c2 y.c2 z.c2
  have h3 := diffNat_tri x.c3 y.c3 z.c3
  have h4 := diffNat_tri x.c4 y.c4 z.c4
  simp only [hdist]; omega

theorem hdist_pos_of_ne {x y : V5} (hne : x ≠ y) : hdist x y >= 1 := by
  by_cases hz : hdist x y = 0
  · exfalso; apply hne
    have h0 : diffNat x.c0 y.c0 = 0 := by simp only [hdist] at hz; omega
    have h1 : diffNat x.c1 y.c1 = 0 := by simp only [hdist] at hz; omega
    have h2 : diffNat x.c2 y.c2 = 0 := by simp only [hdist] at hz; omega
    have h3 : diffNat x.c3 y.c3 = 0 := by simp only [hdist] at hz; omega
    have h4 : diffNat x.c4 y.c4 = 0 := by simp only [hdist] at hz; omega
    rw [diffNat_zero_iff] at h0 h1 h2 h3 h4
    rcases x with ⟨a0, a1, a2, a3, a4⟩
    rcases y with ⟨b0, b1, b2, b3, b4⟩
    simp_all
  · omega

theorem ball_disjoint_of_dist_ge_3 {u v z : V5} (huv : hdist u v >= 3)
    (hu : hdist u z <= 1) (hv : hdist v z <= 1) : False := by
  have ht := hdist_tri u z v
  rw [hdist_symm z v] at ht
  omega

def count3 (f : T → Nat) : Nat := f 0 + f 1 + f 2

def countV5 (p : V5 → Bool) : Nat :=
  count3 fun a => count3 fun b => count3 fun c => count3 fun d => count3 fun e =>
    if p ⟨a, b, c, d, e⟩ then 1 else 0

def zeroV5 : V5 := ⟨0, 0, 0, 0, 0⟩
def ballSize (c : V5) : Nat := countV5 fun z => decide (hdist c z <= 1)
def interSize (u v : V5) : Nat := countV5 fun z => decide (hdist u z <= 1 ∧ hdist v z <= 1)

theorem allV5_length : countV5 (fun _ => true) = 243 := by decide
theorem ballSize_zero : ballSize zeroV5 = 11 := by decide
theorem inter_zero_e1 : interSize zeroV5 ⟨1, 0, 0, 0, 0⟩ = 3 := by decide
theorem inter_zero_e12 : interSize zeroV5 ⟨1, 1, 0, 0, 0⟩ = 2 := by decide

/-- Universal bound: if `d(u, v) = 1`, any `z ∈ B1(u) ∩ B1(v)` agrees with `u` and `v`
    on every coordinate where `u.ci = v.ci` (leaving only 3 points on that line). -/
theorem inter_d1_agrees_elsewhere (u v z : V5)
    (huv : hdist u v = 1) (hu : hdist u z <= 1) (hv : hdist v z <= 1) :
    (u.c0 = v.c0 → z.c0 = u.c0) ∧ (u.c1 = v.c1 → z.c1 = u.c1) ∧
    (u.c2 = v.c2 → z.c2 = u.c2) ∧ (u.c3 = v.c3 → z.c3 = u.c3) ∧
    (u.c4 = v.c4 → z.c4 = u.c4) := by
  have t0 := diffNat_tri u.c0 z.c0 v.c0; rw [diffNat_symm z.c0 v.c0] at t0
  have t1 := diffNat_tri u.c1 z.c1 v.c1; rw [diffNat_symm z.c1 v.c1] at t1
  have t2 := diffNat_tri u.c2 z.c2 v.c2; rw [diffNat_symm z.c2 v.c2] at t2
  have t3 := diffNat_tri u.c3 z.c3 v.c3; rw [diffNat_symm z.c3 v.c3] at t3
  have t4 := diffNat_tri u.c4 z.c4 v.c4; rw [diffNat_symm z.c4 v.c4] at t4
  simp only [hdist] at huv hu hv
  have hle : diffNat u.c0 z.c0 + diffNat v.c0 z.c0 +
             (diffNat u.c1 z.c1 + diffNat v.c1 z.c1) +
             (diffNat u.c2 z.c2 + diffNat v.c2 z.c2) +
             (diffNat u.c3 z.c3 + diffNat v.c3 z.c3) +
             (diffNat u.c4 z.c4 + diffNat v.c4 z.c4) <= 2 := by omega
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro he; have hd : diffNat u.c0 v.c0 = 0 := by rw [diffNat_zero_iff]; exact he
    have hrem : diffNat u.c1 z.c1 + diffNat v.c1 z.c1 + (diffNat u.c2 z.c2 + diffNat v.c2 z.c2) +
                (diffNat u.c3 z.c3 + diffNat v.c3 z.c3) + (diffNat u.c4 z.c4 + diffNat v.c4 z.c4) >= 1 := by omega
    have hor : diffNat u.c0 z.c0 = 0 ∨ diffNat v.c0 z.c0 = 0 := by omega
    rcases hor with hz | hz <;> rw [diffNat_zero_iff] at hz <;> simp_all
  · intro he; have hd : diffNat u.c1 v.c1 = 0 := by rw [diffNat_zero_iff]; exact he
    have hrem : diffNat u.c0 z.c0 + diffNat v.c0 z.c0 + (diffNat u.c2 z.c2 + diffNat v.c2 z.c2) +
                (diffNat u.c3 z.c3 + diffNat v.c3 z.c3) + (diffNat u.c4 z.c4 + diffNat v.c4 z.c4) >= 1 := by omega
    have hor : diffNat u.c1 z.c1 = 0 ∨ diffNat v.c1 z.c1 = 0 := by omega
    rcases hor with hz | hz <;> rw [diffNat_zero_iff] at hz <;> simp_all
  · intro he; have hd : diffNat u.c2 v.c2 = 0 := by rw [diffNat_zero_iff]; exact he
    have hrem : diffNat u.c0 z.c0 + diffNat v.c0 z.c0 + (diffNat u.c1 z.c1 + diffNat v.c1 z.c1) +
                (diffNat u.c3 z.c3 + diffNat v.c3 z.c3) + (diffNat u.c4 z.c4 + diffNat v.c4 z.c4) >= 1 := by omega
    have hor : diffNat u.c2 z.c2 = 0 ∨ diffNat v.c2 z.c2 = 0 := by omega
    rcases hor with hz | hz <;> rw [diffNat_zero_iff] at hz <;> simp_all
  · intro he; have hd : diffNat u.c3 v.c3 = 0 := by rw [diffNat_zero_iff]; exact he
    have hrem : diffNat u.c0 z.c0 + diffNat v.c0 z.c0 + (diffNat u.c1 z.c1 + diffNat v.c1 z.c1) +
                (diffNat u.c2 z.c2 + diffNat v.c2 z.c2) + (diffNat u.c4 z.c4 + diffNat v.c4 z.c4) >= 1 := by omega
    have hor : diffNat u.c3 z.c3 = 0 ∨ diffNat v.c3 z.c3 = 0 := by omega
    rcases hor with hz | hz <;> rw [diffNat_zero_iff] at hz <;> simp_all
  · intro he; have hd : diffNat u.c4 v.c4 = 0 := by rw [diffNat_zero_iff]; exact he
    have hrem : diffNat u.c0 z.c0 + diffNat v.c0 z.c0 + (diffNat u.c1 z.c1 + diffNat v.c1 z.c1) +
                (diffNat u.c2 z.c2 + diffNat v.c2 z.c2) + (diffNat u.c3 z.c3 + diffNat v.c3 z.c3) >= 1 := by omega
    have hor : diffNat u.c4 z.c4 = 0 ∨ diffNat v.c4 z.c4 = 0 := by omega
    rcases hor with hz | hz <;> rw [diffNat_zero_iff] at hz <;> simp_all

/-- Universal characterization: if `d(u, v) = 2`, any `z ∈ B1(u) ∩ B1(v)` agrees with `u` and `v`
    where `u.ci = v.ci` and satisfies `z.ci = u.ci ∨ z.ci = v.ci` everywhere (leaving at most 2 points). -/
theorem inter_d2_confined (u v z : V5)
    (huv : hdist u v = 2) (hu : hdist u z <= 1) (hv : hdist v z <= 1) :
    (z.c0 = u.c0 ∨ z.c0 = v.c0) ∧ (z.c1 = u.c1 ∨ z.c1 = v.c1) ∧
    (z.c2 = u.c2 ∨ z.c2 = v.c2) ∧ (z.c3 = u.c3 ∨ z.c3 = v.c3) ∧
    (z.c4 = u.c4 ∨ z.c4 = v.c4) := by
  have t0 := diffNat_tri u.c0 z.c0 v.c0; rw [diffNat_symm z.c0 v.c0] at t0
  have t1 := diffNat_tri u.c1 z.c1 v.c1; rw [diffNat_symm z.c1 v.c1] at t1
  have t2 := diffNat_tri u.c2 z.c2 v.c2; rw [diffNat_symm z.c2 v.c2] at t2
  have t3 := diffNat_tri u.c3 z.c3 v.c3; rw [diffNat_symm z.c3 v.c3] at t3
  have t4 := diffNat_tri u.c4 z.c4 v.c4; rw [diffNat_symm z.c4 v.c4] at t4
  simp only [hdist] at huv hu hv
  have h1 : ∀ a b d : T, diffNat a b = diffNat a d + diffNat b d → d = a ∨ d = b := by decide
  refine ⟨h1 _ _ _ (by omega), h1 _ _ _ (by omega), h1 _ _ _ (by omega), h1 _ _ _ (by omega), h1 _ _ _ (by omega)⟩

private theorem single_diff_le_one : ∀ (a b d1 d2 : T),
    diffNat a b = diffNat a d1 + diffNat b d1 →
    diffNat a b = diffNat a d2 + diffNat b d2 →
    d1 ≠ d2 → diffNat a d1 + diffNat a d2 = 1 := by
  decide

private theorem w_in_uv_coord : ∀ (a b c d1 d2 : T),
    diffNat a b = diffNat a d1 + diffNat b d1 →
    diffNat a b = diffNat a d2 + diffNat b d2 →
    diffNat d1 d2 = diffNat d1 c + diffNat c d2 →
    diffNat a c + diffNat b c = diffNat a b := by
  decide

/-- Direct symbolic proof on `V5`: in `F_3^5`, if `d(u, v) = 2`, `d(u, w) = 2`, `d(v, w) = 2`,
    then any `z1, z2 ∈ B1(u) ∩ B1(v) ∩ B1(w)` must satisfy `z1 = z2` (so triple overlap ≤ 1). -/
private theorem eq5_of_le_sum (a0 a1 a2 a3 a4 b0 b1 b2 b3 b4 : Nat)
    (hle : b0 + b1 + b2 + b3 + b4 <= a0 + a1 + a2 + a3 + a4)
    (h0 : a0 <= b0) (h1 : a1 <= b1) (h2 : a2 <= b2) (h3 : a3 <= b3) (h4 : a4 <= b4) :
    a0 = b0 ∧ a1 = b1 ∧ a2 = b2 ∧ a3 = b3 ∧ a4 = b4 := by
  omega

private theorem sum5_ge2_of_parity (a0 a1 a2 a3 a4 b0 b1 b2 b3 b4 c0 c1 c2 c3 c4 : Nat)
    (ha : a0 + a1 + a2 + a3 + a4 = 1) (hb : b0 + b1 + b2 + b3 + b4 = 1)
    (hc : c0 + c1 + c2 + c3 + c4 >= 1)
    (p0 : (c0 = 0 ∧ a0 = b0) ∨ (c0 = 1 ∧ a0 + b0 = 1))
    (p1 : (c1 = 0 ∧ a1 = b1) ∨ (c1 = 1 ∧ a1 + b1 = 1))
    (p2 : (c2 = 0 ∧ a2 = b2) ∨ (c2 = 1 ∧ a2 + b2 = 1))
    (p3 : (c3 = 0 ∧ a3 = b3) ∨ (c3 = 1 ∧ a3 + b3 = 1))
    (p4 : (c4 = 0 ∧ a4 = b4) ∨ (c4 = 1 ∧ a4 + b4 = 1)) :
    c0 + c1 + c2 + c3 + c4 >= 2 := by
  have m0 : (a0 + b0) % 2 = c0 := by rcases p0 with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  have m1 : (a1 + b1) % 2 = c1 := by rcases p1 with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  have m2 : (a2 + b2) % 2 = c2 := by rcases p2 with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  have m3 : (a3 + b3) % 2 = c3 := by rcases p3 with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  have m4 : (a4 + b4) % 2 = c4 := by rcases p4 with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
  omega

theorem triple_d2_unique_point (u v w z1 z2 : V5)
    (huv : hdist u v = 2) (huw : hdist u w = 2) (hvw : hdist v w = 2)
    (hu1 : hdist u z1 <= 1) (hv1 : hdist v z1 <= 1) (hw1 : hdist w z1 <= 1)
    (hu2 : hdist u z2 <= 1) (hv2 : hdist v z2 <= 1) (hw2 : hdist w z2 <= 1) :
    z1 = z2 := by
  have t0 := diffNat_tri u.c0 z1.c0 v.c0; rw [diffNat_symm z1.c0 v.c0] at t0
  have t1 := diffNat_tri u.c1 z1.c1 v.c1; rw [diffNat_symm z1.c1 v.c1] at t1
  have t2 := diffNat_tri u.c2 z1.c2 v.c2; rw [diffNat_symm z1.c2 v.c2] at t2
  have t3 := diffNat_tri u.c3 z1.c3 v.c3; rw [diffNat_symm z1.c3 v.c3] at t3
  have t4 := diffNat_tri u.c4 z1.c4 v.c4; rw [diffNat_symm z1.c4 v.c4] at t4
  have s0 := diffNat_tri u.c0 z2.c0 v.c0; rw [diffNat_symm z2.c0 v.c0] at s0
  have s1 := diffNat_tri u.c1 z2.c1 v.c1; rw [diffNat_symm z2.c1 v.c1] at s1
  have s2 := diffNat_tri u.c2 z2.c2 v.c2; rw [diffNat_symm z2.c2 v.c2] at s2
  have s3 := diffNat_tri u.c3 z2.c3 v.c3; rw [diffNat_symm z2.c3 v.c3] at s3
  have s4 := diffNat_tri u.c4 z2.c4 v.c4; rw [diffNat_symm z2.c4 v.c4] at s4
  simp only [hdist] at huv huw hvw hu1 hv1 hw1 hu2 hv2 hw2
  have ⟨e01, e11, e21, e31, e41⟩ := eq5_of_le_sum _ _ _ _ _ _ _ _ _ _ (by omega) t0 t1 t2 t3 t4
  have ⟨e02, e12, e22, e32, e42⟩ := eq5_of_le_sum _ _ _ _ _ _ _ _ _ _ (by omega) s0 s1 s2 s3 s4
  have d_u1_eq1 : diffNat u.c0 z1.c0 + diffNat u.c1 z1.c1 + diffNat u.c2 z1.c2 + diffNat u.c3 z1.c3 + diffNat u.c4 z1.c4 = 1 := by omega
  have d_u2_eq1 : diffNat u.c0 z2.c0 + diffNat u.c1 z2.c1 + diffNat u.c2 z2.c2 + diffNat u.c3 z2.c3 + diffNat u.c4 z2.c4 = 1 := by omega
  have p0 : (diffNat z1.c0 z2.c0 = 0 ∧ diffNat u.c0 z1.c0 = diffNat u.c0 z2.c0) ∨ (diffNat z1.c0 z2.c0 = 1 ∧ diffNat u.c0 z1.c0 + diffNat u.c0 z2.c0 = 1) := by
    by_cases hc : z1.c0 = z2.c0
    · left; exact ⟨by simp [diffNat, hc], by rw [hc]⟩
    · right; exact ⟨by simp [diffNat, hc], single_diff_le_one u.c0 v.c0 z1.c0 z2.c0 e01 e02 hc⟩
  have p1 : (diffNat z1.c1 z2.c1 = 0 ∧ diffNat u.c1 z1.c1 = diffNat u.c1 z2.c1) ∨ (diffNat z1.c1 z2.c1 = 1 ∧ diffNat u.c1 z1.c1 + diffNat u.c1 z2.c1 = 1) := by
    by_cases hc : z1.c1 = z2.c1
    · left; exact ⟨by simp [diffNat, hc], by rw [hc]⟩
    · right; exact ⟨by simp [diffNat, hc], single_diff_le_one u.c1 v.c1 z1.c1 z2.c1 e11 e12 hc⟩
  have p2 : (diffNat z1.c2 z2.c2 = 0 ∧ diffNat u.c2 z1.c2 = diffNat u.c2 z2.c2) ∨ (diffNat z1.c2 z2.c2 = 1 ∧ diffNat u.c2 z1.c2 + diffNat u.c2 z2.c2 = 1) := by
    by_cases hc : z1.c2 = z2.c2
    · left; exact ⟨by simp [diffNat, hc], by rw [hc]⟩
    · right; exact ⟨by simp [diffNat, hc], single_diff_le_one u.c2 v.c2 z1.c2 z2.c2 e21 e22 hc⟩
  have p3 : (diffNat z1.c3 z2.c3 = 0 ∧ diffNat u.c3 z1.c3 = diffNat u.c3 z2.c3) ∨ (diffNat z1.c3 z2.c3 = 1 ∧ diffNat u.c3 z1.c3 + diffNat u.c3 z2.c3 = 1) := by
    by_cases hc : z1.c3 = z2.c3
    · left; exact ⟨by simp [diffNat, hc], by rw [hc]⟩
    · right; exact ⟨by simp [diffNat, hc], single_diff_le_one u.c3 v.c3 z1.c3 z2.c3 e31 e32 hc⟩
  have p4 : (diffNat z1.c4 z2.c4 = 0 ∧ diffNat u.c4 z1.c4 = diffNat u.c4 z2.c4) ∨ (diffNat z1.c4 z2.c4 = 1 ∧ diffNat u.c4 z1.c4 + diffNat u.c4 z2.c4 = 1) := by
    by_cases hc : z1.c4 = z2.c4
    · left; exact ⟨by simp [diffNat, hc], by rw [hc]⟩
    · right; exact ⟨by simp [diffNat, hc], single_diff_le_one u.c4 v.c4 z1.c4 z2.c4 e41 e42 hc⟩
  exact Classical.byContradiction fun hne => by
    have hpos12 := hdist_pos_of_ne hne
    simp only [hdist] at hpos12
    have d12_ge2 := sum5_ge2_of_parity _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ d_u1_eq1 d_u2_eq1 hpos12 p0 p1 p2 p3 p4
    have wt0 := diffNat_tri z1.c0 w.c0 z2.c0
    have wt1 := diffNat_tri z1.c1 w.c1 z2.c1
    have wt2 := diffNat_tri z1.c2 w.c2 z2.c2
    have wt3 := diffNat_tri z1.c3 w.c3 z2.c3
    have wt4 := diffNat_tri z1.c4 w.c4 z2.c4
    rw [diffNat_symm w.c0 z1.c0, diffNat_symm w.c1 z1.c1, diffNat_symm w.c2 z1.c2, diffNat_symm w.c3 z1.c3, diffNat_symm w.c4 z1.c4] at hw1
    have ⟨ew0, ew1, ew2, ew3, ew4⟩ := eq5_of_le_sum _ _ _ _ _ _ _ _ _ _ (by omega) wt0 wt1 wt2 wt3 wt4
    have s0w := w_in_uv_coord u.c0 v.c0 w.c0 z1.c0 z2.c0 e01 e02 ew0
    have s1w := w_in_uv_coord u.c1 v.c1 w.c1 z1.c1 z2.c1 e11 e12 ew1
    have s2w := w_in_uv_coord u.c2 v.c2 w.c2 z1.c2 z2.c2 e21 e22 ew2
    have s3w := w_in_uv_coord u.c3 v.c3 w.c3 z1.c3 z2.c3 e31 e32 ew3
    have s4w := w_in_uv_coord u.c4 v.c4 w.c4 z1.c4 z2.c4 e41 e42 ew4
    omega

def skipIdx (s : Fin 20) (i : Fin 19) : Fin 20 :=
  if _ : i.val < s.val then ⟨i.val, by omega⟩ else ⟨i.val + 1, by omega⟩

theorem skipIdx_ne (s : Fin 20) (i : Fin 19) : skipIdx s i ≠ s := by
  simp only [skipIdx]
  split
  · intro h; have hv := congrArg Fin.val h; simp at hv; omega
  · intro h; have hv := congrArg Fin.val h; simp at hv; omega

theorem skipIdx_inj (s : Fin 20) {i j : Fin 19} (h : skipIdx s i = skipIdx s j) : i = j := by
  simp only [skipIdx] at h
  split at h <;> split at h <;> simp only [Fin.mk.injEq] at h <;> exact Fin.ext (by omega)

theorem two_conflict_edges_of_alpha_le_18
    (R : Fin 20 → Fin 20 → Bool)
    (hSym : ∀ a b, R a b = R b a)
    (_hIrr : ∀ a, R a a = false)
    (hNo19 : ∀ (f : Fin 19 → Fin 20), (∀ i j, f i = f j → i = j) →
      ∃ i j : Fin 19, i ≠ j ∧ R (f i) (f j) = true) :
    ∃ (u1 v1 u2 v2 : Fin 20),
      u1.val < v1.val ∧ u2.val < v2.val ∧ (u1 ≠ u2 ∨ v1 ≠ v2) ∧
      R u1 v1 = true ∧ R u2 v2 = true := by
  have hex1 : ∃ u1 v1 : Fin 20, u1.val < v1.val ∧ R u1 v1 = true :=
    Classical.byContradiction fun hno => by
      obtain ⟨i, j, hij, hrij⟩ := hNo19 (skipIdx 0) (fun _ _ h => skipIdx_inj 0 h)
      have hne : skipIdx 0 i ≠ skipIdx 0 j := fun h => hij (skipIdx_inj 0 h)
      by_cases hlt : (skipIdx 0 i).val < (skipIdx 0 j).val
      · exact hno ⟨skipIdx 0 i, skipIdx 0 j, hlt, hrij⟩
      · have hgt : (skipIdx 0 j).val < (skipIdx 0 i).val := by
          have := Fin.val_ne_of_ne hne; omega
        rw [hSym] at hrij
        exact hno ⟨skipIdx 0 j, skipIdx 0 i, hgt, hrij⟩
  obtain ⟨u1, v1, huv1, hr1⟩ := hex1
  by_cases h2 : ∃ u2 v2 : Fin 20, u2.val < v2.val ∧ (u1 ≠ u2 ∨ v1 ≠ v2) ∧ R u2 v2 = true
  · obtain ⟨u2, v2, huv2, hdiff, hr2⟩ := h2
    exact ⟨u1, v1, u2, v2, huv1, huv2, hdiff, hr1, hr2⟩
  · exfalso
    obtain ⟨i, j, hij_ne, hrij⟩ := hNo19 (skipIdx u1) (fun _ _ h => skipIdx_inj u1 h)
    let a := skipIdx u1 i
    let b := skipIdx u1 j
    have ha : a ≠ u1 := skipIdx_ne u1 i
    have hb : b ≠ u1 := skipIdx_ne u1 j
    have hab_ne : a ≠ b := fun h => hij_ne (skipIdx_inj u1 h)
    by_cases hab : a.val < b.val
    · exact h2 ⟨a, b, hab, Or.inl ha.symm, hrij⟩
    · have hba : b.val < a.val := by have := Fin.val_ne_of_ne hab_ne; omega
      have hrij' : R b a = true := by rw [hSym b a]; exact hrij
      exact h2 ⟨b, a, hba, Or.inl hb.symm, hrij'⟩

theorem two_edges_classify
    (d : Fin 20 → Fin 20 → Nat)
    (hd_sym : ∀ a b, d a b = d b a)
    (hd_pos : ∀ a b, a ≠ b → d a b >= 1)
    (u1 v1 u2 v2 : Fin 20)
    (h1 : d u1 v1 = 1 ∨ d u1 v1 = 2)
    (h2 : d u2 v2 = 1 ∨ d u2 v2 = 2)
    (huv1 : u1.val < v1.val) (huv2 : u2.val < v2.val)
    (hdiff : u1 ≠ u2 ∨ v1 ≠ v2) :
    (∃ x y : Fin 20, d x y = 1) ∨
    (d u1 v1 = 2 ∧ d u2 v2 = 2 ∧ u1 ≠ u2 ∧ u1 ≠ v2 ∧ v1 ≠ u2 ∧ v1 ≠ v2) ∨
    (∃ a b c : Fin 20, a ≠ b ∧ b ≠ c ∧ a ≠ c ∧ d a b = 2 ∧ d b c = 2 ∧ d a c >= 3) ∨
    (∃ a b c : Fin 20, a ≠ b ∧ b ≠ c ∧ a ≠ c ∧ d a b = 2 ∧ d b c = 2 ∧ d a c = 2) := by
  rcases h1 with h1_1 | h1_2
  · exact Or.inl ⟨u1, v1, h1_1⟩
  · rcases h2 with h2_1 | h2_2
    · exact Or.inl ⟨u2, v2, h2_1⟩
    · by_cases hdisj : u1 ≠ u2 ∧ u1 ≠ v2 ∧ v1 ≠ u2 ∧ v1 ≠ v2
      · exact Or.inr (Or.inl ⟨h1_2, h2_2, hdisj⟩)
      · have extract3 : ∃ a b c : Fin 20, a ≠ b ∧ b ≠ c ∧ a ≠ c ∧ d a b = 2 ∧ d b c = 2 := by
          by_cases hu1u2 : u1 = u2
          · subst hu1u2
            have hv : v1 ≠ v2 := by rcases hdiff with h | h; exact absurd rfl h; exact h
            exact ⟨v1, u1, v2, Fin.ne_of_gt huv1, Fin.ne_of_lt huv2, hv, by rw [hd_sym]; exact h1_2, h2_2⟩
          · by_cases hu1v2 : u1 = v2
            · subst hu1v2
              exact ⟨v1, u1, u2, Fin.ne_of_gt huv1, Fin.ne_of_gt huv2, by intro h; have hv := congrArg Fin.val h; omega, by rw [hd_sym]; exact h1_2, by rw [hd_sym]; exact h2_2⟩
            · by_cases hv1u2 : v1 = u2
              · subst hv1u2
                exact ⟨u1, v1, v2, Fin.ne_of_lt huv1, Fin.ne_of_lt huv2, by intro h; have hv := congrArg Fin.val h; omega, h1_2, h2_2⟩
              · have hv1v2 : v1 = v2 := Classical.byContradiction fun hnv =>
                  hdisj ⟨hu1u2, hu1v2, hv1u2, hnv⟩
                subst hv1v2
                exact ⟨u1, v1, u2, Fin.ne_of_lt huv1, Fin.ne_of_gt huv2, hu1u2, h1_2, by rw [hd_sym]; exact h2_2⟩
        obtain ⟨a, b, c, hab, hbc, hac, hdab, hdbc⟩ := extract3
        have hpos := hd_pos a c hac
        by_cases hd1 : d a c = 1
        · exact Or.inl ⟨a, c, hd1⟩
        · by_cases hd2 : d a c = 2
          · exact Or.inr (Or.inr (Or.inr ⟨a, b, c, hab, hbc, hac, hdab, hdbc, hd2⟩))
          · exact Or.inr (Or.inr (Or.inl ⟨a, b, c, hab, hbc, hac, hdab, hdbc, by omega⟩))

end MixedCoveringBounds

#print axioms MixedCoveringBounds.half_cut_c0_ge_20
#print axioms MixedCoveringBounds.half_cut_splits_45
#print axioms MixedCoveringBounds.allV5_length
#print axioms MixedCoveringBounds.ballSize_zero
#print axioms MixedCoveringBounds.inter_zero_e1
#print axioms MixedCoveringBounds.inter_zero_e12
#print axioms MixedCoveringBounds.inter_d1_agrees_elsewhere
#print axioms MixedCoveringBounds.inter_d2_confined
#print axioms MixedCoveringBounds.ball_disjoint_of_dist_ge_3
#print axioms MixedCoveringBounds.triple_d2_unique_point
#print axioms MixedCoveringBounds.two_conflict_edges_of_alpha_le_18
#print axioms MixedCoveringBounds.two_edges_classify
#print axioms MixedCoveringBounds.split_20_25_shortfall
