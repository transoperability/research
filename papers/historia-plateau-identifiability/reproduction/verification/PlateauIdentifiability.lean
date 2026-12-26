-- Lean 4.35.0, Init only. Integer statements for the unweighted residual.
-- Placements stay on the plateau in the invariance statement.
-- The discrepancy bound here is the earlier 4*n*eta*(M+eta).
-- The shift is nonnegative and preserves containment under the stated bounds.
-- The order lemma moves one date between two anchors flanking the plateau.

def absInt (x : Int) : Int :=
  if 0 ≤ x then x else -x

theorem absInt_nonneg (x : Int) : 0 ≤ absInt x := by
  dsimp [absInt]; split <;> omega

theorem absInt_le_iff (x b : Int) : absInt x ≤ b ↔ -b ≤ x ∧ x ≤ b := by
  dsimp [absInt]; split <;> omega

def sqSum (n : Nat) (y f : Nat → Int) : Int :=
  match n with
  | 0 => 0
  | m + 1 => sqSum m y f + (y m - f m) * (y m - f m)

/-- Helper: single-term difference bound on an eta-flat plateau [a, b]. -/
theorem term_diff_bound (y c1 c2 c0 eta mBound : Int)
    (h1 : absInt (c1 - c0) ≤ eta)
    (h2 : absInt (c2 - c0) ≤ eta)
    (hy : absInt (y - c0) ≤ mBound)
    (_heta : 0 ≤ eta) (_hm : 0 ≤ mBound) :
    absInt ((y - c2) * (y - c2) - (y - c1) * (y - c1)) ≤ 4 * eta * (mBound + eta) := by
  have h1' : -eta ≤ c1 - c0 ∧ c1 - c0 ≤ eta := (absInt_le_iff _ _).mp h1
  have h2' : -eta ≤ c2 - c0 ∧ c2 - c0 ≤ eta := (absInt_le_iff _ _).mp h2
  have hy' : -mBound ≤ y - c0 ∧ y - c0 ≤ mBound := (absInt_le_iff _ _).mp hy
  have hid : (y - c2) * (y - c2) - (y - c1) * (y - c1) =
             ((c1 - c0) - (c2 - c0)) * (2 * (y - c0) - (c1 - c0) - (c2 - c0)) := by grind
  have h_top  : (2 * eta - ((c1 - c0) - (c2 - c0))) * (2 * (mBound + eta) - (2 * (y - c0) - (c1 - c0) - (c2 - c0))) ≥ 0 :=
    Int.mul_nonneg (by omega) (by omega)
  have h_bot  : (2 * eta + ((c1 - c0) - (c2 - c0))) * (2 * (mBound + eta) + (2 * (y - c0) - (c1 - c0) - (c2 - c0))) ≥ 0 :=
    Int.mul_nonneg (by omega) (by omega)
  have h_mid1 : (2 * eta - ((c1 - c0) - (c2 - c0))) * (2 * (mBound + eta) + (2 * (y - c0) - (c1 - c0) - (c2 - c0))) ≥ 0 :=
    Int.mul_nonneg (by omega) (by omega)
  have h_mid2 : (2 * eta + ((c1 - c0) - (c2 - c0))) * (2 * (mBound + eta) - (2 * (y - c0) - (c1 - c0) - (c2 - c0))) ≥ 0 :=
    Int.mul_nonneg (by omega) (by omega)
  have h_le1 : ((c1 - c0) - (c2 - c0)) * (2 * (y - c0) - (c1 - c0) - (c2 - c0)) ≤ 4 * eta * (mBound + eta) := by grind
  have h_le2 : -(4 * eta * (mBound + eta)) ≤ ((c1 - c0) - (c2 - c0)) * (2 * (y - c0) - (c1 - c0) - (c2 - c0)) := by grind
  rw [hid]
  exact (absInt_le_iff _ _).mpr ⟨h_le2, h_le1⟩

/-- Theorem 1a: On an ideal zero-tilt plateau C(t) = C0 on [a, b], any two placements inside [a, b]
    have IDENTICAL residual sum of squares for ALL sample counts n. -/
theorem ideal_plateau_zero_sep (n : Nat) (a b c0 : Int) (C : Int → Int) (y th1 th2 : Nat → Int)
    (hflat : ∀ t : Int, a ≤ t → t ≤ b → C t = c0)
    (hin1 : ∀ i : Nat, i < n → a ≤ th1 i ∧ th1 i ≤ b)
    (hin2 : ∀ i : Nat, i < n → a ≤ th2 i ∧ th2 i ≤ b) :
    sqSum n y (fun i => C (th2 i)) = sqSum n y (fun i => C (th1 i)) := by
  induction n with
  | zero => rfl
  | succ m ih =>
      simp only [sqSum]
      have ihm := ih
        (fun i hi => hin1 i (Nat.lt_succ_of_lt hi))
        (fun i hi => hin2 i (Nat.lt_succ_of_lt hi))
      have h1m := hflat (th1 m) (hin1 m (Nat.lt_succ_self m)).1 (hin1 m (Nat.lt_succ_self m)).2
      have h2m := hflat (th2 m) (hin2 m (Nat.lt_succ_self m)).1 (hin2 m (Nat.lt_succ_self m)).2
      rw [ihm, h1m, h2m]

/-- Theorem 1b: On an eta-flat plateau |C(t) - C0| <= eta over [a, b], any two placements inside [a, b]
    differ in squared residual sum by at most 4 * n * eta * (mBound + eta),
    independent of whether the sequence is shifted by up to W - L. -/
theorem eta_plateau_residual_bound (n : Nat) (a b c0 eta mBound : Int)
    (heta : 0 ≤ eta) (hm : 0 ≤ mBound)
    (C : Int → Int) (y th1 th2 : Nat → Int)
    (hflat : ∀ t : Int, a ≤ t → t ≤ b → absInt (C t - c0) ≤ eta)
    (hy : ∀ i : Nat, i < n → absInt (y i - c0) ≤ mBound)
    (hin1 : ∀ i : Nat, i < n → a ≤ th1 i ∧ th1 i ≤ b)
    (hin2 : ∀ i : Nat, i < n → a ≤ th2 i ∧ th2 i ≤ b) :
    absInt (sqSum n y (fun i => C (th2 i)) - sqSum n y (fun i => C (th1 i)))
      ≤ (n : Int) * (4 * eta * (mBound + eta)) := by
  induction n with
  | zero =>
      simp [sqSum, absInt]
  | succ m ih =>
      simp only [sqSum]
      have ihm := ih
        (fun i hi => hy i (Nat.lt_succ_of_lt hi))
        (fun i hi => hin1 i (Nat.lt_succ_of_lt hi))
        (fun i hi => hin2 i (Nat.lt_succ_of_lt hi))
      have hc1 := hflat (th1 m) (hin1 m (Nat.lt_succ_self m)).1 (hin1 m (Nat.lt_succ_self m)).2
      have hc2 := hflat (th2 m) (hin2 m (Nat.lt_succ_self m)).1 (hin2 m (Nat.lt_succ_self m)).2
      have hym := hy m (Nat.lt_succ_self m)
      have hterm := term_diff_bound (y m) (C (th1 m)) (C (th2 m)) c0 eta mBound hc1 hc2 hym heta hm
      have hih' := (absInt_le_iff _ _).mp ihm
      have ht' := (absInt_le_iff _ _).mp hterm
      apply (absInt_le_iff _ _).mpr
      have hnat : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
      rw [hnat]
      grind

/-- Theorem 2a: Shift admissibility inside a plateau of width W = b - a:
    if a sequence th[0..n-1] lies in [a, a + L] with L <= W - delta, then th + delta lies inside [a, b]. -/
theorem shift_stays_inside_plateau (n : Nat) (a b L delta : Int) (th : Nat → Int)
    (hdelta : 0 ≤ delta) (hspan : L + delta ≤ b - a)
    (hlo : ∀ i : Nat, i < n → a ≤ th i)
    (hhi : ∀ i : Nat, i < n → th i ≤ a + L) :
    ∀ i : Nat, i < n → a ≤ th i + delta ∧ th i + delta ≤ b := by
  intro i hi
  have h1 := hlo i hi
  have h2 := hhi i hi
  omega

/-- Theorem 2b: Span-exit pigeonhole (L > W forces at least one endpoint outside [a, b], even for n = 2). -/
theorem span_gt_width_exits_plateau (a b t0 t1 : Int) (hspan : b - a < t1 - t0) :
    ¬ (a ≤ t0 ∧ t1 ≤ b) := by
  omega

/-- Theorem 3: Topological-order interior non-collapsing under pure ordering (no spacing upper bound).
    Even when flanking endpoints t_left < a and t_right > b anchor a sequence of total span > b - a,
    any point t_mid inside the plateau [a, b] satisfies strict chronological ordering t_left < t_mid < t_right,
    so placing an interior observation anywhere in [a, b] preserves order feasibility. -/
theorem order_only_allows_full_plateau_slide (a b t_left t_mid t_right : Int)
    (hl : t_left < a) (hr : b < t_right) (hmid : a ≤ t_mid ∧ t_mid ≤ b) :
    t_left < t_mid ∧ t_mid < t_right := by
  omega

#print axioms ideal_plateau_zero_sep
#print axioms eta_plateau_residual_bound
#print axioms shift_stays_inside_plateau
#print axioms span_gt_width_exits_plateau
#print axioms order_only_allows_full_plateau_slide
