/-
  OrbitCoverNonAffine.lean — Pure Init-only Lean 4 formalization of the
  refutation of Corollary 4.1 in arXiv:2604.02373v2 (Drew Flieder, 2026-09-17):
  "A Theory of Scales and Orbit Covers".

  No Mathlib imports; zero `sorry`; compiled under `-DwarningAsError=true`.
-/

namespace OrbitCoverNonAffine

/-! ## Section 1: Piecewise Coset-4 Involution on Z_{8t} -/

def pi (t x : Nat) : Nat :=
  if x % 4 < 2 then x else (x + 4 * t) % (8 * t)

theorem pi_lt (t x : Nat) (ht : 0 < t) (hx : x < 8 * t) : pi t x < 8 * t := by
  unfold pi
  split
  · exact hx
  · exact Nat.mod_lt _ (by omega)

theorem add_4t_mod4 (t x : Nat) : (x + 4 * t) % 4 = x % 4 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.add_zero, Nat.mod_mod]

theorem mod_8t_mod4 (t y : Nat) : y % (8 * t) % 4 = y % 4 :=
  Nat.mod_mod_of_dvd y ⟨2 * t, by omega⟩

theorem pi_mod4 (t x : Nat) : pi t x % 4 = x % 4 := by
  unfold pi
  split
  · rfl
  · rw [mod_8t_mod4, add_4t_mod4]

theorem pi_invol (t x : Nat) (hx : x < 8 * t) : pi t (pi t x) = x := by
  unfold pi
  by_cases h : x % 4 < 2
  · simp [h]
  · have hge : ¬ ((x + 4 * t) % (8 * t) % 4 < 2) := by
      rw [mod_8t_mod4, add_4t_mod4]
      exact h
    simp only [h, ↓reduceIte, hge]
    rw [Nat.mod_add_mod]
    have h8 : x + 4 * t + 4 * t = x + 8 * t := by omega
    rw [h8, Nat.add_mod_right, Nat.mod_eq_of_lt hx]

/-! ## Section 2: Infinite Primitive Family (n = 8t, k = 4t - 1, gcd = 1) -/

theorem gcd_8t_4tm1 (t : Nat) (ht : 1 ≤ t) : Nat.gcd (8 * t) (4 * t - 1) = 1 := by
  have h1 : Nat.gcd (8 * t) (4 * t - 1) = Nat.gcd 2 (4 * t - 1) := by
    rw [Nat.gcd_comm, Nat.gcd_rec]
    have hmod : (8 * t) % (4 * t - 1) = 2 := by
      have : 8 * t = 2 + (4 * t - 1) * 2 := by omega
      rw [this, Nat.add_mul_mod_self_left]
      exact Nat.mod_eq_of_lt (by omega)
    rw [hmod]
  rw [h1, Nat.gcd_rec]
  have hodd : (4 * t - 1) % 2 = 1 := by omega
  rw [hodd]
  rfl

def isOmittedOdd (t r : Nat) : Bool :=
  (r == 2 * t + 1) || (r == 2 * t + 3) || (r == 6 * t + 1) || (r == 6 * t + 3)

def b1Mem (t r : Nat) : Bool :=
  let r0 := r % (8 * t)
  if r0 % 2 == 0 then
    (r0 == 0) || (r0 == 2) || (r0 == 4)
  else
    !(isOmittedOdd t r0)

def b2Mem (t r : Nat) : Bool :=
  let r0 := r % (8 * t)
  if r0 % 2 == 0 then
    (r0 == 0) || (r0 == 4) || (r0 == 4 * t + 2)
  else
    !(isOmittedOdd t r0)

private theorem eq_bool_iff_nat (a b c d : Nat) (h : a = b ↔ c = d) :
    (a == b) = (c == d) := by
  by_cases hab : a = b
  · have hcd := h.mp hab
    subst hab; subst hcd; simp
  · have hcd : c ≠ d := fun hc => hab (h.mpr hc)
    simp [beq_false_of_ne hab, beq_false_of_ne hcd]

theorem isOmittedOdd_shift4t (t r : Nat) (ht : 2 ≤ t) (hr : r < 8 * t) :
    isOmittedOdd t ((r + 4 * t) % (8 * t)) = isOmittedOdd t r := by
  unfold isOmittedOdd
  by_cases hlt : r < 4 * t
  · have hm : (r + 4 * t) % (8 * t) = r + 4 * t := Nat.mod_eq_of_lt (by omega)
    rw [hm]
    have c1 : (r + 4 * t == 2 * t + 1) = false := beq_false_of_ne (by omega)
    have c2 : (r + 4 * t == 2 * t + 3) = false := beq_false_of_ne (by omega)
    have c3 : (r == 6 * t + 1) = false := beq_false_of_ne (by omega)
    have c4 : (r == 6 * t + 3) = false := beq_false_of_ne (by omega)
    have e1 : (r + 4 * t == 6 * t + 1) = (r == 2 * t + 1) :=
      eq_bool_iff_nat _ _ _ _ (by omega)
    have e2 : (r + 4 * t == 6 * t + 3) = (r == 2 * t + 3) :=
      eq_bool_iff_nat _ _ _ _ (by omega)
    rw [c1, c2, c3, c4, e1, e2]
    cases (r == 2 * t + 1) <;> cases (r == 2 * t + 3) <;> rfl
  · have hm : (r + 4 * t) % (8 * t) = r - 4 * t := by
      have : r + 4 * t = (r - 4 * t) + 8 * t := by omega
      rw [this, Nat.add_mod_right]
      exact Nat.mod_eq_of_lt (by omega)
    rw [hm]
    have c1 : (r - 4 * t == 6 * t + 1) = false := beq_false_of_ne (by omega)
    have c2 : (r - 4 * t == 6 * t + 3) = false := beq_false_of_ne (by omega)
    have c3 : (r == 2 * t + 1) = false := beq_false_of_ne (by omega)
    have c4 : (r == 2 * t + 3) = false := beq_false_of_ne (by omega)
    have e1 : (r - 4 * t == 2 * t + 1) = (r == 6 * t + 1) :=
      eq_bool_iff_nat _ _ _ _ (by omega)
    have e2 : (r - 4 * t == 2 * t + 3) = (r == 6 * t + 3) :=
      eq_bool_iff_nat _ _ _ _ (by omega)
    rw [c1, c2, c3, c4, e1, e2]
    cases (r == 6 * t + 1) <;> cases (r == 6 * t + 3) <;> rfl

theorem b2Mem_shift4t_odd (t r : Nat) (ht : 2 ≤ t) (hr : r < 8 * t) (hodd : r % 2 = 1) :
    b2Mem t ((r + 4 * t) % (8 * t)) = b1Mem t r := by
  unfold b1Mem b2Mem
  have hmod1 : r % (8 * t) = r := Nat.mod_eq_of_lt hr
  have hmod2 : (r + 4 * t) % (8 * t) % (8 * t) = (r + 4 * t) % (8 * t) :=
    Nat.mod_eq_of_lt (Nat.mod_lt _ (by omega))
  have hdiv2 : 2 ∣ 8 * t := ⟨4 * t, by omega⟩
  have hodd2 : (r + 4 * t) % (8 * t) % 2 = 1 := by
    rw [Nat.mod_mod_of_dvd _ hdiv2]
    omega
  have hp1 : (r % 2 == 0) = false := beq_false_of_ne (by omega)
  have hp2 : ((r + 4 * t) % (8 * t) % 2 == 0) = false := beq_false_of_ne (by omega)
  simp only [hmod1, hmod2, hp1, hp2, Bool.false_eq_true, ↓reduceIte]
  rw [isOmittedOdd_shift4t t r ht hr]

theorem b2Mem_same_even0 (t r : Nat) (hr : r < 8 * t) (hm4 : r % 4 = 0) :
    b2Mem t r = b1Mem t r := by
  unfold b1Mem b2Mem
  have hm : r % (8 * t) = r := Nat.mod_eq_of_lt hr
  have hm2 : r % 2 = 0 := by omega
  have ne2 : (r == 2) = false := beq_false_of_ne (by omega)
  have ne4t2 : (r == 4 * t + 2) = false := beq_false_of_ne (by omega)
  simp [hm, hm2, ne2, ne4t2]

theorem b2Mem_shift4t_even2 (t r : Nat) (ht : 2 ≤ t) (hr : r < 8 * t) (hm4 : r % 4 = 2) :
    b2Mem t ((r + 4 * t) % (8 * t)) = b1Mem t r := by
  unfold b1Mem b2Mem
  have hrm : r % (8 * t) = r := Nat.mod_eq_of_lt hr
  have hrm2 : (r + 4 * t) % (8 * t) % (8 * t) = (r + 4 * t) % (8 * t) :=
    Nat.mod_eq_of_lt (Nat.mod_lt _ (by omega))
  have hdiv2 : 2 ∣ 8 * t := ⟨4 * t, by omega⟩
  have hev1 : r % 2 = 0 := by omega
  have hev2 : (r + 4 * t) % (8 * t) % 2 = 0 := by
    rw [Nat.mod_mod_of_dvd _ hdiv2]
    omega
  rw [hrm2, hrm]
  simp only [hev1, hev2, beq_self_eq_true, ↓reduceIte]
  by_cases hlt : r < 4 * t
  · have hm : (r + 4 * t) % (8 * t) = r + 4 * t := Nat.mod_eq_of_lt (by omega)
    rw [hm]
    have n1 : (r + 4 * t == 0) = false := beq_false_of_ne (by omega)
    have n2 : (r + 4 * t == 4) = false := beq_false_of_ne (by omega)
    have n3 : (r == 0) = false := beq_false_of_ne (by omega)
    have n4 : (r == 4) = false := beq_false_of_ne (by omega)
    have e2 : (r + 4 * t == 4 * t + 2) = (r == 2) :=
      eq_bool_iff_nat _ _ _ _ (by omega)
    simp [n1, n2, n3, n4, e2]
  · have hm : (r + 4 * t) % (8 * t) = r - 4 * t := by
      have : r + 4 * t = (r - 4 * t) + 8 * t := by omega
      rw [this, Nat.add_mod_right]
      exact Nat.mod_eq_of_lt (by omega)
    rw [hm]
    have n1 : (r - 4 * t == 0) = false := beq_false_of_ne (by omega)
    have n2 : (r - 4 * t == 4) = false := beq_false_of_ne (by omega)
    have n3 : (r - 4 * t == 4 * t + 2) = false := beq_false_of_ne (by omega)
    have n4 : (r == 0) = false := beq_false_of_ne (by omega)
    have n5 : (r == 2) = false := beq_false_of_ne (by omega)
    have n6 : (r == 4) = false := beq_false_of_ne (by omega)
    simp [n1, n2, n3, n4, n5, n6]

/-! ### Exact Nerve Simplex Incidence Preservation -/

def modDiff (n x j : Nat) : Nat := (x + n - j) % n

theorem modDiff_lt (n x j : Nat) (hn : 0 < n) : modDiff n x j < n :=
  Nat.mod_lt _ hn

private theorem shift_mod_8t (t z : Nat) (hz : z < 8 * t) :
    (z + 4 * t) % (8 * t) = if z < 4 * t then z + 4 * t else z - 4 * t := by
  split
  · exact Nat.mod_eq_of_lt (by omega)
  · have : z + 4 * t = (z - 4 * t) + 8 * t := by omega
    rw [this, Nat.add_mod_right]
    exact Nat.mod_eq_of_lt (by omega)

theorem pi_diff_cases (t x j : Nat) (hx : x < 8 * t) (hj : j < 8 * t) :
    modDiff (8 * t) (pi t x) (pi t j) =
      if (x % 4 < 2) == (j % 4 < 2) then
        modDiff (8 * t) x j
      else
        (modDiff (8 * t) x j + 4 * t) % (8 * t) := by
  unfold pi modDiff
  by_cases h1 : x % 4 < 2 <;> by_cases h2 : j % 4 < 2
  · simp [h1, h2]
  · simp only [h1, h2, decide_true, decide_false, ↓reduceIte]
    rw [shift_mod_8t t j hj]
    by_cases hjlt : j < 4 * t
    · simp only [hjlt, ↓reduceIte]
      have hd1 : x + 8 * t - (j + 4 * t) + 8 * t = x + 8 * t - j + 4 * t := by omega
      rw [← Nat.add_mod_right (x + 8 * t - (j + 4 * t)) (8 * t), hd1, Nat.mod_add_mod]
      rfl
    · simp only [hjlt, ↓reduceIte]
      have hd : x + 8 * t - (j - 4 * t) = x + 8 * t - j + 4 * t := by omega
      rw [hd, Nat.mod_add_mod]
      rfl
  · simp only [h1, h2, decide_false, decide_true, ↓reduceIte]
    rw [shift_mod_8t t x hx]
    by_cases hxlt : x < 4 * t
    · simp only [hxlt, ↓reduceIte]
      have hd : x + 4 * t + 8 * t - j = x + 8 * t - j + 4 * t := by omega
      rw [hd, Nat.mod_add_mod]
      rfl
    · simp only [hxlt, ↓reduceIte]
      have hd2 : x - 4 * t + 8 * t - j + 8 * t = x + 8 * t - j + 4 * t := by omega
      rw [← Nat.add_mod_right (x - 4 * t + 8 * t - j) (8 * t), hd2, Nat.mod_add_mod]
      rfl
  · simp only [h1, h2, decide_false, beq_self_eq_true, ↓reduceIte]
    rw [shift_mod_8t t x hx, shift_mod_8t t j hj]
    by_cases hxlt : x < 4 * t <;> by_cases hjlt : j < 4 * t
    · simp only [hxlt, hjlt, ↓reduceIte]
      have hd : x + 4 * t + 8 * t - (j + 4 * t) = x + 8 * t - j := by omega
      rw [hd]
    · simp only [hxlt, hjlt, ↓reduceIte]
      have hd : x + 4 * t + 8 * t - (j - 4 * t) = x + 8 * t - j + 8 * t := by omega
      rw [hd, Nat.add_mod_right]
    · simp only [hxlt, hjlt, ↓reduceIte]
      have hd : x - 4 * t + 8 * t - (j + 4 * t) + 8 * t = x + 8 * t - j := by omega
      rw [← Nat.add_mod_right (x - 4 * t + 8 * t - (j + 4 * t)) (8 * t), hd]
    · simp only [hxlt, hjlt, ↓reduceIte]
      have hd : x - 4 * t + 8 * t - (j - 4 * t) = x + 8 * t - j := by omega
      rw [hd]

theorem nerve_iso_universal (t x j : Nat) (ht : 2 ≤ t) (hx : x < 8 * t) (hj : j < 8 * t) :
    b2Mem t (modDiff (8 * t) (pi t x) (pi t j)) = b1Mem t (modDiff (8 * t) x j) := by
  rw [pi_diff_cases t x j hx hj]
  have hd_lt : modDiff (8 * t) x j < 8 * t := Nat.mod_lt _ (by omega)
  have hdiv4 : 4 ∣ 8 * t := ⟨2 * t, by omega⟩
  have hd_mod4 : modDiff (8 * t) x j % 4 = (x + 8 * t - j) % 4 := by
    unfold modDiff
    exact Nat.mod_mod_of_dvd _ hdiv4
  by_cases hpar : modDiff (8 * t) x j % 2 = 1
  · split
    · unfold b1Mem b2Mem
      have hdm : modDiff (8 * t) x j % (8 * t) = modDiff (8 * t) x j := Nat.mod_eq_of_lt hd_lt
      have hp : (modDiff (8 * t) x j % 2 == 0) = false := beq_false_of_ne (by omega)
      simp [hdm, hp]
    · exact b2Mem_shift4t_odd t (modDiff (8 * t) x j) ht hd_lt hpar
  · have hm4_cases : modDiff (8 * t) x j % 4 = 0 ∨ modDiff (8 * t) x j % 4 = 2 := by omega
    rcases hm4_cases with hm0 | hm2
    · have hsame : ((decide (x % 4 < 2)) == (decide (j % 4 < 2))) = true := by
        by_cases ha : x % 4 < 2 <;> by_cases hb : j % 4 < 2 <;> simp [ha, hb] <;> omega
      simp only [hsame, ↓reduceIte]
      exact b2Mem_same_even0 t (modDiff (8 * t) x j) hd_lt hm0
    · have hdiff : ((decide (x % 4 < 2)) == (decide (j % 4 < 2))) = false := by
        by_cases ha : x % 4 < 2 <;> by_cases hb : j % 4 < 2 <;> simp [ha, hb] <;> omega
      simp only [hdiff, Bool.false_eq_true, ↓reduceIte]
      exact b2Mem_shift4t_even2 t (modDiff (8 * t) x j) ht hd_lt hm2

/-! ## Section 3: Unconditional Non-Affinity of B1(t) and B2(t) for ALL t >= 2 -/

theorem b1_one_true (t : Nat) (ht : 2 ≤ t) : b1Mem t 1 = true := by
  unfold b1Mem isOmittedOdd
  have hm : 1 % (8 * t) = 1 := Nat.mod_eq_of_lt (by omega)
  rw [hm]
  have h1mod : 1 % 2 = 1 := rfl
  have n1 : (1 == 2 * t + 1) = false := beq_false_of_ne (by omega)
  have n2 : (1 == 2 * t + 3) = false := beq_false_of_ne (by omega)
  have n3 : (1 == 6 * t + 1) = false := beq_false_of_ne (by omega)
  have n4 : (1 == 6 * t + 3) = false := beq_false_of_ne (by omega)
  simp [h1mod, n1, n2, n3, n4]

theorem b1_4tp1_true (t : Nat) (ht : 2 ≤ t) : b1Mem t (4 * t + 1) = true := by
  unfold b1Mem isOmittedOdd
  have hm : (4 * t + 1) % (8 * t) = 4 * t + 1 := Nat.mod_eq_of_lt (by omega)
  have hodd : (4 * t + 1) % 2 = 1 := by omega
  rw [hm]
  have n1 : (4 * t + 1 == 2 * t + 1) = false := beq_false_of_ne (by omega)
  have n2 : (4 * t + 1 == 2 * t + 3) = false := beq_false_of_ne (by omega)
  have n3 : (4 * t + 1 == 6 * t + 1) = false := beq_false_of_ne (by omega)
  have n4 : (4 * t + 1 == 6 * t + 3) = false := beq_false_of_ne (by omega)
  simp [hodd, n1, n2, n3, n4]

theorem b1_even024_true (t : Nat) (ht : 2 ≤ t) :
    b1Mem t 0 = true ∧ b1Mem t 2 = true ∧ b1Mem t 4 = true := by
  unfold b1Mem
  have h0 : 0 % (8 * t) = 0 := Nat.zero_mod _
  have h2 : 2 % (8 * t) = 2 := Nat.mod_eq_of_lt (by omega)
  have h4 : 4 % (8 * t) = 4 := Nat.mod_eq_of_lt (by omega)
  simp [h0, h2, h4]

theorem b2_even_values (t y : Nat) (hy : y < 8 * t) (hev : y % 2 = 0)
    (hb2 : b2Mem t y = true) : y = 0 ∨ y = 4 ∨ y = 4 * t + 2 := by
  unfold b2Mem at hb2
  have hm : y % (8 * t) = y := Nat.mod_eq_of_lt hy
  rw [hm] at hb2
  simp [hev] at hb2
  rcases hb2 with h | h
  · rcases h with h0 | h4
    · left; exact h0
    · right; left; exact h4
  · right; right; exact h

theorem non_affine_universal (t u v : Nat) (ht : 2 ≤ t) (hu : u % 2 = 1) :
    ¬ (∀ x, x < 8 * t → b1Mem t x = b2Mem t ((u * x + v) % (8 * t))) := by
  intro hall
  have hdiv2 : 2 ∣ 8 * t := ⟨4 * t, by omega⟩
  have hdiv4 : 4 ∣ 8 * t := ⟨2 * t, by omega⟩
  have hdiv8 : 8 ∣ 8 * t := ⟨t, by omega⟩
  by_cases hv : v % 2 = 1
  · -- Case 1: v is odd. Look at x = 1 and x = 4*t + 1.
    have h1 := hall 1 (by omega)
    have h2 := hall (4 * t + 1) (by omega)
    rw [b1_one_true t ht] at h1
    rw [b1_4tp1_true t ht] at h2
    let y1 := (u * 1 + v) % (8 * t)
    let y2 := (u * (4 * t + 1) + v) % (8 * t)
    have hy1_lt : y1 < 8 * t := Nat.mod_lt _ (by omega)
    have hy2_lt : y2 < 8 * t := Nat.mod_lt _ (by omega)
    have hy1_ev : y1 % 2 = 0 := by
      dsimp [y1]
      rw [Nat.mod_mod_of_dvd _ hdiv2]
      omega
    have hy2_ev : y2 % 2 = 0 := by
      dsimp [y2]
      rw [Nat.mod_mod_of_dvd _ hdiv2, Nat.add_mod, Nat.mul_mod]
      have hm4t : (4 * t + 1) % 2 = 1 := by omega
      rw [hm4t, hu]
      omega
    have hc1 := b2_even_values t y1 hy1_lt hy1_ev h1.symm
    have hc2 := b2_even_values t y2 hy2_lt hy2_ev h2.symm
    have hy2_rel : y2 = (y1 + 4 * t) % (8 * t) := by
      dsimp [y1, y2]
      rw [Nat.mod_add_mod]
      let q := u / 2
      have hmul : u * (4 * t + 1) + v = (u * 1 + v) + 4 * t + q * (8 * t) := by
        have hq : u = 2 * q + 1 := by omega
        have hstep1 : u * (4 * t + 1) = u * (4 * t) + u * 1 := Nat.mul_add u (4 * t) 1
        have hstep2 : (2 * q + 1) * (4 * t) = q * (8 * t) + 4 * t := by
          rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
          have h24 : 2 * (q * (4 * t)) = q * (8 * t) := by
            rw [Nat.mul_left_comm, ← Nat.mul_assoc]
            have : 2 * 4 = 8 := rfl
            rw [Nat.mul_assoc, ← Nat.mul_assoc 2 4 t, this]
          rw [h24]
        have hstep3 : u * (4 * t) = q * (8 * t) + 4 * t := by
          rw [hq]; exact hstep2
        rw [hstep1, hstep3]
        omega
      rw [hmul, Nat.add_mul_mod_self_right]
    rcases hc1 with h | h | h <;> rw [h] at hy2_rel
    · have hy2v : (0 + 4 * t) % (8 * t) = 4 * t := by
        rw [Nat.zero_add]; exact Nat.mod_eq_of_lt (by omega)
      rw [hy2v] at hy2_rel
      rcases hc2 with g | g | g <;> omega
    · have hy2v : (4 + 4 * t) % (8 * t) = 4 + 4 * t := Nat.mod_eq_of_lt (by omega)
      rw [hy2v] at hy2_rel
      rcases hc2 with g | g | g <;> omega
    · have hy2v : (4 * t + 2 + 4 * t) % (8 * t) = 2 := by
        have : 4 * t + 2 + 4 * t = 2 + 8 * t := by omega
        rw [this, Nat.add_mod_right]
        exact Nat.mod_eq_of_lt (by omega)
      rw [hy2v] at hy2_rel
      rcases hc2 with g | g | g <;> omega
  · -- Case 2: v is even. Look at x = 0, 2, 4 -> {0, 4, 4*t + 2}, then x = 1 contradicts omitted odd.
    have hb1e := b1_even024_true t ht
    have h0 := hall 0 (by omega)
    have h2 := hall 2 (by omega)
    have h4 := hall 4 (by omega)
    rw [hb1e.1] at h0
    rw [hb1e.2.1] at h2
    rw [hb1e.2.2] at h4
    let f0 := (u * 0 + v) % (8 * t)
    let f2 := (u * 2 + v) % (8 * t)
    let f4 := (u * 4 + v) % (8 * t)
    have hf0_lt : f0 < 8 * t := Nat.mod_lt _ (by omega)
    have hf2_lt : f2 < 8 * t := Nat.mod_lt _ (by omega)
    have hf4_lt : f4 < 8 * t := Nat.mod_lt _ (by omega)
    have hf0_ev : f0 % 2 = 0 := by dsimp [f0]; rw [Nat.mod_mod_of_dvd _ hdiv2]; omega
    have hf2_ev : f2 % 2 = 0 := by
      dsimp [f2]; rw [Nat.mod_mod_of_dvd _ hdiv2, Nat.add_mod, Nat.mul_mod]; omega
    have hf4_ev : f4 % 2 = 0 := by
      dsimp [f4]; rw [Nat.mod_mod_of_dvd _ hdiv2, Nat.add_mod, Nat.mul_mod]; omega
    have c0 := b2_even_values t f0 hf0_lt hf0_ev h0.symm
    have c2 := b2_even_values t f2 hf2_lt hf2_ev h2.symm
    have c4 := b2_even_values t f4 hf4_lt hf4_ev h4.symm
    have hsum : (f0 + f4) % (8 * t) = (2 * f2) % (8 * t) := by
      dsimp [f0, f2, f4]
      rw [Nat.add_mod_mod, Nat.mod_add_mod]
      have hmul_eq : 0 + v + (u * 4 + v) = 2 * (u * 2 + v) := by omega
      rw [hmul_eq, Nat.mul_mod 2 ((u * 2 + v) % (8 * t)), Nat.mod_mod, ← Nat.mul_mod]
    have hu2m4 : (u * 2) % 4 = 2 := by
      have : u % 4 = 1 ∨ u % 4 = 3 := by omega
      rcases this with h | h <;> rw [Nat.mul_mod, h] <;> decide
    have ne02 : f0 ≠ f2 := by
      intro heq
      have hm40 : f0 % 4 = v % 4 := by
        dsimp [f0]; rw [mod_8t_mod4]; simp
      have hm42 : f2 % 4 = (2 + v % 4) % 4 := by
        dsimp [f2]; rw [mod_8t_mod4, Nat.add_mod, hu2m4]
      rw [heq] at hm40
      omega
    have ne24 : f2 ≠ f4 := by
      intro heq
      have hm42 : f2 % 4 = (2 + v % 4) % 4 := by
        dsimp [f2]; rw [mod_8t_mod4, Nat.add_mod, hu2m4]
      have hm44 : f4 % 4 = v % 4 := by
        dsimp [f4]; rw [mod_8t_mod4, Nat.add_mod, Nat.mul_mod]; omega
      rw [heq] at hm42
      omega
    have ne04 : f0 ≠ f4 := by
      intro heq
      have hm80 : f0 % 8 = v % 8 := by
        dsimp [f0]; rw [Nat.mod_mod_of_dvd _ hdiv8]; simp
      have hm84 : f4 % 8 = (4 + v) % 8 := by
        dsimp [f4]
        rw [Nat.mod_mod_of_dvd _ hdiv8, Nat.add_mod, Nat.mul_mod]
        have hu_split : u = 2 * (u / 2) + 1 := by omega
        have hu4 : (u * 4) % 8 = 4 := by
          have : u % 8 = 1 ∨ u % 8 = 3 ∨ u % 8 = 5 ∨ u % 8 = 7 := by omega
          rcases this with h | h | h | h <;> rw [Nat.mul_mod, h] <;> decide
        have : u % 8 * (4 % 8) % 8 = (u * 4) % 8 := (Nat.mul_mod u 4 8).symm
        omega
      rw [heq] at hm80
      omega
    have hf2_eq : f2 = 4 * t + 2 := by
      rcases c2 with h2z | h24 | h2ok
      · rw [h2z] at hsum
        have hz : (2 * 0) % (8 * t) = 0 := Nat.zero_mod _
        rw [hz] at hsum
        rcases c0 with a | a | a <;> rcases c4 with b | b | b
        · exact False.elim (ne04 (a.trans b.symm))
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · exact False.elim (ne04 (a.trans b.symm))
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · exact False.elim (ne04 (a.trans b.symm))
      · rw [h24] at hsum
        have hz : (2 * 4) % (8 * t) = 8 := Nat.mod_eq_of_lt (by omega)
        rw [hz] at hsum
        rcases c0 with a | a | a <;> rcases c4 with b | b | b
        · exact False.elim (ne04 (a.trans b.symm))
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · exact False.elim (ne04 (a.trans b.symm))
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · rw [a, b] at hsum; rw [Nat.mod_eq_of_lt (by omega)] at hsum; omega
        · exact False.elim (ne04 (a.trans b.symm))
      · exact h2ok
    have h1 := hall 1 (by omega)
    rw [b1_one_true t ht] at h1
    let f1 := (u * 1 + v) % (8 * t)
    have hf1_lt : f1 < 8 * t := Nat.mod_lt _ (by omega)
    have hf1_odd : f1 % 2 = 1 := by
      dsimp [f1]; rw [Nat.mod_mod_of_dvd _ hdiv2]; omega
    have hf1_b2 : b2Mem t f1 = true := h1.symm
    have hrel_u : (2 * f1) % (8 * t) = (f2 + f0) % (8 * t) := by
      have hm1 : (2 * f1) % (8 * t) = (2 * (u * 1 + v)) % (8 * t) := by
        dsimp [f1]; rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
      have hm2 : (f2 + f0) % (8 * t) = (2 * (u * 1 + v)) % (8 * t) := by
        dsimp [f2, f0]
        rw [Nat.add_mod_mod, Nat.mod_add_mod]
        have hlin : (u * 2 + v) + (0 + v) = 2 * (u * 1 + v) := by omega
        rw [hlin]
      exact hm1.trans hm2.symm
    rw [hf2_eq] at hrel_u
    unfold b2Mem isOmittedOdd at hf1_b2
    rw [Nat.mod_eq_of_lt hf1_lt] at hf1_b2
    have hpar_f1 : (f1 % 2 == 0) = false := beq_false_of_ne (by omega)
    have hf1_simp : !(f1 == 2 * t + 1 || f1 == 2 * t + 3 || f1 == 6 * t + 1 || f1 == 6 * t + 3) = true := by
      simpa [hpar_f1] using hf1_b2
    rcases c0 with hf0_0 | hf0_4 | hf0_bad
    · have hrhs0 : (4 * t + 2 + 0) % (8 * t) = 4 * t + 2 := Nat.mod_eq_of_lt (by omega)
      rw [hf0_0, hrhs0] at hrel_u
      have hcases : f1 = 2 * t + 1 ∨ f1 = 6 * t + 1 := by
        by_cases h2lt : 2 * f1 < 8 * t
        · rw [Nat.mod_eq_of_lt h2lt] at hrel_u; omega
        · have hsub : (2 * f1) % (8 * t) = 2 * f1 - 8 * t := by
            have h2f : (2 * f1) % (8 * t) = ((2 * f1 - 8 * t) + 8 * t) % (8 * t) := by
              congr 1; omega
            rw [h2f, Nat.add_mod_right]
            exact Nat.mod_eq_of_lt (by omega)
          rw [hsub] at hrel_u; omega
      rcases hcases with h | h <;> rw [h] at hf1_simp <;> simp at hf1_simp
    · have hrhs4 : (4 * t + 2 + 4) % (8 * t) = 4 * t + 6 := Nat.mod_eq_of_lt (by omega)
      rw [hf0_4, hrhs4] at hrel_u
      have hcases : f1 = 2 * t + 3 ∨ f1 = 6 * t + 3 := by
        by_cases h2lt : 2 * f1 < 8 * t
        · rw [Nat.mod_eq_of_lt h2lt] at hrel_u; omega
        · have hsub : (2 * f1) % (8 * t) = 2 * f1 - 8 * t := by
            have h2f : (2 * f1) % (8 * t) = ((2 * f1 - 8 * t) + 8 * t) % (8 * t) := by
              congr 1; omega
            rw [h2f, Nat.add_mod_right]
            exact Nat.mod_eq_of_lt (by omega)
          rw [hsub] at hrel_u; omega
      rcases hcases with h | h <;> rw [h] at hf1_simp <;> simp at hf1_simp
    · exact False.elim (ne02 (hf0_bad.trans hf2_eq.symm))

/-! ## Section 4: Concrete Witness Checks (Minimal Free n=8 & Minimal Primitive n=16) -/

def memList (xs : List Nat) (n r : Nat) : Bool :=
  xs.contains (r % n)

def sameFacetImages (n : Nat) (a1 a2 piList sigmaList : List Nat) : Bool :=
  (List.range n).all fun x =>
    (List.range n).all fun j =>
      let d1 := (x + n - j) % n
      let sx := sigmaList.getD x 0
      let pj := piList.getD j 0
      let d2 := (sx + n - pj) % n
      memList a1 n d1 == memList a2 n d2

def hasAffineEquiv (n : Nat) (a1 a2 : List Nat) : Bool :=
  (List.range n).any fun u =>
    if Nat.gcd u n == 1 then
      (List.range n).any fun v =>
        (List.range n).all fun x =>
          memList a1 n x == memList a2 n ((u * x + v) % n)
    else
      false

theorem minimal_free_n8_k4_counterexample :
    Nat.gcd 8 4 = 4 ∧
    sameFacetImages 8 [0, 1, 2, 5] [0, 1, 3, 4]
      [0, 1, 6, 7, 4, 5, 2, 3]
      [3, 4, 1, 2, 7, 0, 5, 6] = true ∧
    hasAffineEquiv 8 [0, 1, 2, 5] [0, 1, 3, 4] = false := by
  decide

theorem minimal_primitive_n16_k5_counterexample :
    Nat.gcd 16 5 = 1 ∧
    sameFacetImages 16 [0, 1, 2, 4, 9] [0, 1, 3, 5, 8]
      [0, 3, 14, 1, 12, 15, 10, 13, 8, 11, 6, 9, 4, 7, 2, 5]
      [5, 8, 3, 6, 1, 4, 15, 2, 13, 0, 11, 14, 9, 12, 7, 10] = true ∧
    hasAffineEquiv 16 [0, 1, 2, 4, 9] [0, 1, 3, 5, 8] = false := by
  decide

theorem concrete_t2_n16_k7_counterexample :
    Nat.gcd 16 7 = 1 ∧
    sameFacetImages 16 [0, 1, 2, 3, 4, 9, 11] [0, 1, 3, 4, 9, 10, 11]
      [0, 1, 10, 11, 4, 5, 14, 15, 8, 9, 2, 3, 12, 13, 6, 7]
      [0, 1, 10, 11, 4, 5, 14, 15, 8, 9, 2, 3, 12, 13, 6, 7] = true ∧
    hasAffineEquiv 16 [0, 1, 2, 3, 4, 9, 11] [0, 1, 3, 4, 9, 10, 11] = false := by
  decide

theorem theorem_4_1_n7_k3_intact :
    Nat.gcd 7 3 = 1 ∧
    hasAffineEquiv 7 [0, 1, 2] [0, 1, 3] = false ∧
    hasAffineEquiv 7 [0, 1, 2] [0, 1, 5] = false ∧
    hasAffineEquiv 7 [0, 2, 4] [0, 3, 6] = true ∧
    hasAffineEquiv 7 [0, 1, 3] [0, 1, 5] = true := by
  decide

/-- The same permutation on points and translate indices at order 27. -/
def oddPi27 : List Nat := (List.range 27).map fun x => (x + 9 * (x / 3)) % 27

theorem odd_primitive_n27_k5 :
    Nat.gcd 27 5 = 1 ∧
    oddPi27.Nodup ∧
    sameFacetImages 27 [0, 1, 3, 10, 19] [0, 1, 10, 12, 19] oddPi27 oddPi27 = true ∧
    hasAffineEquiv 27 [0, 1, 3, 10, 19] [0, 1, 10, 12, 19] = false := by
  decide +kernel

end OrbitCoverNonAffine

#print axioms OrbitCoverNonAffine.pi_invol
#print axioms OrbitCoverNonAffine.gcd_8t_4tm1
#print axioms OrbitCoverNonAffine.nerve_iso_universal
#print axioms OrbitCoverNonAffine.non_affine_universal
#print axioms OrbitCoverNonAffine.minimal_primitive_n16_k5_counterexample

#print axioms OrbitCoverNonAffine.odd_primitive_n27_k5
