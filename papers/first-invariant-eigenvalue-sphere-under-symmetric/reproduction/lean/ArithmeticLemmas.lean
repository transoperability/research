/-
  Arithmetic lemmas used in the averaging proofs for S_d, A_d, B_d, D_d.
  Lean 4.35.0, no imports beyond the default prelude.

  Scope: integer identities and inequalities only.  Partitions, Specht modules,
  characters, group actions, spherical averages, and the induction for the
  dimension bound dim V >= 2^(d/2) are not formalised here.
-/

namespace InvariantDegree

/-! ### Exact binomial and helper definitions -/

def binom2 (n : Nat) : Nat := n * (n - 1) / 2
def binom4 (n : Nat) : Nat := n * (n - 1) * (n - 2) * (n - 3) / 24

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

def sumSq (a : Nat) : Nat :=
  match a with
  | 0 => 0
  | k + 1 => sumSq k + (k + 1) * (k + 1)

def sumCubesMinus (xs : List Nat) : Nat :=
  match xs with
  | [] => 0
  | x :: rest => (x * x * x - x) + sumCubesMinus rest

def listSum (xs : List Nat) : Nat :=
  match xs with
  | [] => 0
  | x :: rest => x + listSum rest

def colSumBinom2 (cs : List Nat) : Nat :=
  match cs with
  | [] => 0
  | c :: rest => binom2 c + colSumBinom2 rest

def colDefectSum (cs : List Nat) : Nat :=
  match cs with
  | [] => 0
  | c :: rest => binom2 c * (2 * c - 3) + colDefectSum rest

/-! ### Divisibility helpers for binom2 and binom4 -/

theorem two_dvd_consec (k : Nat) : 2 ∣ (k + 1) * k := by
  induction k with
  | zero => exact ⟨0, rfl⟩
  | succ m ih =>
    rcases ih with ⟨q, hq⟩
    refine ⟨q + m + 1, ?_⟩
    have hstep : (m + 2) * (m + 1) = (m + 1) * m + 2 * (m + 1) := by
      simp [Nat.mul_add, Nat.add_mul]; omega
    rw [hstep, hq]; omega

theorem two_mul_binom2 (n : Nat) : 2 * binom2 n = n * (n - 1) := by
  unfold binom2
  cases n with
  | zero => rfl
  | succ k => exact Nat.mul_div_cancel' (two_dvd_consec k)

theorem six_dvd_three_consec (j : Nat) : 6 ∣ (j + 4) * (j + 3) * (j + 2) := by
  induction j with
  | zero => exact ⟨4, rfl⟩
  | succ r ihr =>
    rcases ihr with ⟨p, hp⟩
    rcases two_dvd_consec (r + 3) with ⟨w, hw⟩
    refine ⟨p + w, ?_⟩
    have e1 : (r + 5) * (r + 4) = (r + 4) * (r + 2) + 3 * (r + 4) := by
      simp [Nat.mul_add, Nat.add_mul]; omega
    have hstep : (r + 5) * (r + 4) * (r + 3) =
        (r + 4) * (r + 3) * (r + 2) + 3 * ((r + 4) * (r + 3)) := by
      calc (r + 5) * (r + 4) * (r + 3)
          = ((r + 4) * (r + 2) + 3 * (r + 4)) * (r + 3) := by rw [e1]
        _ = (r + 4) * (r + 2) * (r + 3) + 3 * (r + 4) * (r + 3) := by rw [Nat.add_mul]
        _ = (r + 4) * (r + 3) * (r + 2) + 3 * ((r + 4) * (r + 3)) := by
              rw [Nat.mul_right_comm (r + 4) (r + 2) (r + 3), Nat.mul_assoc 3 (r + 4) (r + 3)]
    rw [hstep, hp, hw]; omega

theorem twentyfour_dvd_four_consec (m : Nat) :
    24 ∣ (m + 4) * (m + 3) * (m + 2) * (m + 1) := by
  induction m with
  | zero => exact ⟨1, rfl⟩
  | succ j ih =>
    rcases ih with ⟨q, hq⟩
    rcases six_dvd_three_consec j with ⟨p, hp⟩
    refine ⟨q + p, ?_⟩
    have hstep4 : (j + 5) * (j + 4) * (j + 3) * (j + 2) =
        (j + 4) * (j + 3) * (j + 2) * (j + 1) + 4 * ((j + 4) * (j + 3) * (j + 2)) := by
      have e1 : (j + 5) * (j + 4) * (j + 3) * (j + 2) =
          (j + 4) * (j + 3) * (j + 2) * (j + 5) := by
        simp [Nat.mul_assoc, Nat.mul_comm]
      rw [e1]
      have e2 : j + 5 = (j + 1) + 4 := by omega
      rw [e2, Nat.mul_add]; simp [Nat.mul_comm]
    rw [hstep4, hq, hp]; omega

theorem twentyfour_mul_binom4 (n : Nat) :
    24 * binom4 n = n * (n - 1) * (n - 2) * (n - 3) := by
  unfold binom4
  match n with
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | 3 => rfl
  | m + 4 =>
    have h := twentyfour_dvd_four_consec m
    simpa using Nat.mul_div_cancel' h

/-! ### T01: Exact column defect identity for double transpositions in C_t -/
theorem T01_column_defect_identity (c : Nat) :
    binom2 c * binom2 c = 6 * binom4 c + binom2 c * (2 * c - 3) := by
  match c with
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | k + 3 =>
    have hb2 : 2 * binom2 (k + 3) = (k + 3) * (k + 2) := two_mul_binom2 (k + 3)
    have hb4 : 24 * binom4 (k + 3) = (k + 3) * (k + 2) * (k + 1) * k := by
      simpa using twentyfour_mul_binom4 (k + 3)
    have h4 : 4 * (binom2 (k + 3) * binom2 (k + 3)) =
        24 * binom4 (k + 3) + 4 * (binom2 (k + 3) * (2 * k + 3)) := by
      have lhs_eq : 4 * (binom2 (k + 3) * binom2 (k + 3)) =
          (2 * binom2 (k + 3)) * (2 * binom2 (k + 3)) := by
        rw [Nat.mul_assoc 2, Nat.mul_left_comm (binom2 (k + 3)) 2, ← Nat.mul_assoc 2 2]
      have rhs2_eq : 4 * (binom2 (k + 3) * (2 * k + 3)) =
          2 * ((2 * binom2 (k + 3)) * (2 * k + 3)) := by
        rw [Nat.mul_assoc 2 (binom2 (k + 3)), ← Nat.mul_assoc 2 2]
      rw [lhs_eq, rhs2_eq, hb2, hb4]
      have hdiff : (k + 3) * (k + 2) = (k + 1) * k + 2 * (2 * k + 3) := by
        simp [Nat.mul_add, Nat.add_mul]; omega
      calc ((k + 3) * (k + 2)) * ((k + 3) * (k + 2))
          = ((k + 3) * (k + 2)) * ((k + 1) * k + 2 * (2 * k + 3)) := by rw [← hdiff]
        _ = ((k + 3) * (k + 2)) * ((k + 1) * k) + ((k + 3) * (k + 2)) * (2 * (2 * k + 3)) := by
              rw [Nat.mul_add]
        _ = (k + 3) * (k + 2) * (k + 1) * k + 2 * (((k + 3) * (k + 2)) * (2 * k + 3)) := by
              simp [Nat.mul_assoc, Nat.mul_left_comm]
    have hsub : 2 * (k + 3) - 3 = 2 * k + 3 := by omega
    rw [hsub]
    omega

/-! ### T02: Universal upper bound on column defect sum -> lower bound on 2*M_2(lambda) -/
theorem T02_col_defect_upper_bound (cs : List Nat) (c1 : Nat)
    (hbound : ∀ c ∈ cs, c ≤ c1) :
    colDefectSum cs ≤ colSumBinom2 cs * (2 * c1 - 3) := by
  induction cs with
  | nil => simp [colDefectSum, colSumBinom2]
  | cons c rest ih =>
    simp only [colDefectSum, colSumBinom2]
    have hc : c ≤ c1 := hbound c (List.Mem.head rest)
    have hrest : ∀ x ∈ rest, x ≤ c1 := fun x hx => hbound x (List.Mem.tail c hx)
    have h1 : binom2 c * (2 * c - 3) ≤ binom2 c * (2 * c1 - 3) :=
      Nat.mul_le_mul_left (binom2 c) (by omega)
    have h2 : colDefectSum rest ≤ colSumBinom2 rest * (2 * c1 - 3) := ih hrest
    rw [Nat.add_mul]
    exact Nat.add_le_add h1 h2

/-! ### T03: Exact principal-hook content-square sum identity -/
theorem T03_principal_hook_content_sum (a : Nat) :
    12 * (2 * sumSq a) = (2 * a + 1) * (2 * a + 1) * (2 * a + 1) - (2 * a + 1) := by
  induction a with
  | zero => rfl
  | succ k ih =>
    unfold sumSq
    have hstep :
        (2 * (k + 1) + 1) * (2 * (k + 1) + 1) * (2 * (k + 1) + 1) - (2 * (k + 1) + 1) =
        ((2 * k + 1) * (2 * k + 1) * (2 * k + 1) - (2 * k + 1)) +
        24 * ((k + 1) * (k + 1)) := by
      have hge1 : 2 * k + 1 ≤ (2 * k + 1) * (2 * k + 1) * (2 * k + 1) := by
        have h1 : 1 ≤ (2 * k + 1) * (2 * k + 1) := Nat.mul_pos (by omega) (by omega)
        calc 2 * k + 1 = (2 * k + 1) * 1 := (Nat.mul_one _).symm
          _ ≤ (2 * k + 1) * ((2 * k + 1) * (2 * k + 1)) := Nat.mul_le_mul_left _ h1
          _ = (2 * k + 1) * (2 * k + 1) * (2 * k + 1) := (Nat.mul_assoc _ _ _).symm
      have hexp :
          (2 * k + 3) * (2 * k + 3) * (2 * k + 3) =
          (2 * k + 1) * (2 * k + 1) * (2 * k + 1) + 24 * ((k + 1) * (k + 1)) + 2 := by
        have h2k2k : 2 * k * (2 * k) = 4 * (k * k) := by
          rw [Nat.mul_assoc 2 k, Nat.mul_left_comm k 2, ← Nat.mul_assoc 2 2]
        have hsq1 : (2 * k + 3) * (2 * k + 3) = 4 * (k * k) + 12 * k + 9 := by
          simp only [Nat.mul_add, Nat.add_mul]
          rw [h2k2k]; omega
        have hsq2 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k) + 4 * k + 1 := by
          simp only [Nat.mul_add, Nat.add_mul]
          rw [h2k2k]; omega
        have hsq3 : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
          simp only [Nat.mul_add, Nat.add_mul]; omega
        rw [hsq1, hsq2, hsq3]
        simp only [Nat.mul_add, Nat.add_mul]
        have h8 : 4 * (k * k) * (2 * k) = 8 * (k * k * k) := by
          rw [Nat.mul_assoc 4 (k * k), Nat.mul_left_comm (k * k) 2, ← Nat.mul_assoc 4 2]
        have h24 : 12 * k * (2 * k) = 24 * (k * k) := by
          rw [Nat.mul_assoc 12 k, Nat.mul_left_comm k 2, ← Nat.mul_assoc 12 2]
        have h8b : 4 * k * (2 * k) = 8 * (k * k) := by
          rw [Nat.mul_assoc 4 k, Nat.mul_left_comm k 2, ← Nat.mul_assoc 4 2]
        have h12 : 4 * (k * k) * 3 = 12 * (k * k) := by
          rw [Nat.mul_comm (4 * (k * k)) 3, ← Nat.mul_assoc 3 4]
        rw [h8, h24, h8b, h12]; omega
      have h2k3 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [h2k3, hexp]
      omega
    rw [hstep, ← ih]
    omega

/-! ### T04: Superadditivity of x^3 - x -> Universal p_2(lambda) <= d(d^2 - 1)/12 -/
theorem cube_minus_superadd (x y : Nat) :
    (x * x * x - x) + (y * y * y - y) ≤ (x + y) * (x + y) * (x + y) - (x + y) := by
  have hx : x ≤ x * x * x := by
    cases x with
    | zero => omega
    | succ m =>
      have h1 : 1 ≤ (m + 1) * (m + 1) := Nat.mul_pos (by omega) (by omega)
      calc m + 1 = (m + 1) * 1 := (Nat.mul_one _).symm
        _ ≤ (m + 1) * ((m + 1) * (m + 1)) := Nat.mul_le_mul_left _ h1
        _ = (m + 1) * (m + 1) * (m + 1) := (Nat.mul_assoc _ _ _).symm
  have hy : y ≤ y * y * y := by
    cases y with
    | zero => omega
    | succ m =>
      have h1 : 1 ≤ (m + 1) * (m + 1) := Nat.mul_pos (by omega) (by omega)
      calc m + 1 = (m + 1) * 1 := (Nat.mul_one _).symm
        _ ≤ (m + 1) * ((m + 1) * (m + 1)) := Nat.mul_le_mul_left _ h1
        _ = (m + 1) * (m + 1) * (m + 1) := (Nat.mul_assoc _ _ _).symm
  have hcub : x * x * x + y * y * y ≤ (x + y) * (x + y) * (x + y) := by
    have hsq : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
      simp only [Nat.mul_add, Nat.mul_comm]; omega
    rw [hsq]
    simp [Nat.mul_add, Nat.add_mul]
    omega
  omega

theorem T04_p2_universal_upper_bound (ds : List Nat) :
    sumCubesMinus ds ≤ listSum ds * listSum ds * listSum ds - listSum ds := by
  induction ds with
  | nil => exact Nat.le_refl 0
  | cons x rest ih =>
    simp only [sumCubesMinus, listSum]
    calc (x * x * x - x) + sumCubesMinus rest
        ≤ (x * x * x - x) + (listSum rest * listSum rest * listSum rest - listSum rest) :=
          Nat.add_le_add_left ih _
      _ ≤ (x + listSum rest) * (x + listSum rest) * (x + listSum rest) - (x + listSum rest) :=
          cube_minus_superadd x (listSum rest)

/-! ### T05: Universal Term A upper bound: (2N - 3 p_2)^2 / (4 N_2) <= d^2 / 8 for all d >= 7 -/
theorem T05_termA_universal_bound (d p2 : Nat) (hd : d ≥ 7)
    (hp2 : 12 * p2 ≤ d * (d * d - 1)) :
    8 * ((2 * (d * (d - 1) / 2) : Int) - 3 * (p2 : Int)) ^ 2 ≤
      (d : Int) * (d : Int) * (4 * (3 * (binom4 d : Int))) := by
  have h2N : (2 * (d * (d - 1) / 2) : Int) = (d : Int) * ((d : Int) - 1) := by
    have hnat : 2 * binom2 d = d * (d - 1) := two_mul_binom2 d
    unfold binom2 at hnat
    have h1 : ((2 * (d * (d - 1) / 2) : Nat) : Int) = ((d * (d - 1) : Nat) : Int) :=
      congrArg Int.ofNat hnat
    have hsub : ((d - 1 : Nat) : Int) = (d : Int) - 1 := Int.ofNat_sub (by omega)
    simpa [Int.natCast_mul, hsub] using h1
  have h12 : (12 : Int) * (p2 : Int) ≤ (d : Int) * ((d : Int) * (d : Int) - 1) := by
    have hi : ((12 * p2 : Nat) : Int) ≤ ((d * (d * d - 1) : Nat) : Int) := Int.ofNat_le.mpr hp2
    have hge : 1 ≤ d * d := Nat.mul_pos (by omega) (by omega)
    have s0 : ((d * d - 1 : Nat) : Int) = (d : Int) * (d : Int) - 1 := by
      rw [Int.ofNat_sub hge]; simp [Int.natCast_mul]
    simpa [Int.natCast_mul, s0] using hi
  have hX_upper :
      4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int)) ≤
      (d : Int) * ((d : Int) - 1) * ((d : Int) - 3) := by
    have hD4 : (4 : Int) ≤ (d : Int) - 3 := by omega
    have hDD1 : (0 : Int) ≤ (d : Int) * ((d : Int) - 1) := Int.mul_nonneg (by omega) (by omega)
    have h1 : 4 * ((d : Int) * ((d : Int) - 1)) ≤
        ((d : Int) - 3) * ((d : Int) * ((d : Int) - 1)) :=
      Int.mul_le_mul_of_nonneg_right hD4 hDD1
    have h2 : ((d : Int) - 3) * ((d : Int) * ((d : Int) - 1)) =
        (d : Int) * ((d : Int) - 1) * ((d : Int) - 3) := Int.mul_comm _ _
    have hp0 : (0 : Int) ≤ (p2 : Int) := Int.natCast_nonneg p2
    omega
  have hX_lower :
      -((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) ≤
      4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int)) := by
    have hident :
        4 * ((d : Int) * ((d : Int) - 1)) - (d : Int) * ((d : Int) * (d : Int) - 1) =
        -((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) := by
      have hfactor : (d : Int) * ((d : Int) * (d : Int) - 1) =
          (d : Int) * ((d : Int) - 1) * ((d : Int) + 1) := by
        have : (d : Int) * (d : Int) - 1 = ((d : Int) - 1) * ((d : Int) + 1) := by
          rw [Int.mul_add, Int.sub_mul, Int.sub_mul]; omega
        rw [this, Int.mul_assoc]
      rw [hfactor]
      have hcomb :
          (d : Int) * ((d : Int) - 1) * ((d : Int) + 1) - 4 * ((d : Int) * ((d : Int) - 1)) =
          (d : Int) * ((d : Int) - 1) * ((d : Int) - 3) := by
        have : 4 * ((d : Int) * ((d : Int) - 1)) = (d : Int) * ((d : Int) - 1) * 4 :=
          Int.mul_comm _ _
        rw [this, ← Int.mul_sub]
        congr 1; omega
      omega
    omega
  have hsq :
      (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) *
      (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) ≤
      ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) *
      ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) := by
    have hlem : ∀ (B X : Int), X ≤ B → -B ≤ X → X * X ≤ B * B := by
      intro B X h1 h2
      have hprod : (0 : Int) ≤ (B - X) * (B + X) := Int.mul_nonneg (by omega) (by omega)
      have hexp : (B - X) * (B + X) = B * B - X * X := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm X B]; omega
      omega
    exact hlem _ _ hX_upper hX_lower
  have hBB :
      ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) *
      ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) ≤
      (d : Int) * (d : Int) * ((d : Int) * ((d : Int) - 1) * ((d : Int) - 2) * ((d : Int) - 3)) := by
    have hcmp : ((d : Int) - 1) * ((d : Int) - 3) ≤ (d : Int) * ((d : Int) - 2) := by
      have : (d : Int) * ((d : Int) - 2) - ((d : Int) - 1) * ((d : Int) - 3) = 2 * (d : Int) - 3 := by
        rw [Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
      omega
    have hnonneg : (0 : Int) ≤ (d : Int) * (d : Int) * (((d : Int) - 1) * ((d : Int) - 3)) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (Int.mul_nonneg (by omega) (by omega))
    have hmul := Int.mul_le_mul_of_nonneg_left hcmp hnonneg
    have hlhs :
        (d : Int) * (d : Int) * (((d : Int) - 1) * ((d : Int) - 3)) *
        (((d : Int) - 1) * ((d : Int) - 3)) =
        ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) *
        ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) := by
      simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    have hrhs :
        (d : Int) * (d : Int) * (((d : Int) - 1) * ((d : Int) - 3)) *
        ((d : Int) * ((d : Int) - 2)) =
        (d : Int) * (d : Int) * ((d : Int) * ((d : Int) - 1) * ((d : Int) - 2) * ((d : Int) - 3)) := by
      simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    rw [hlhs, hrhs] at hmul
    exact hmul
  have hXsq :
      (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) *
      (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) =
      16 * ((2 * (d * (d - 1) / 2) : Int) - 3 * (p2 : Int)) ^ 2 := by
    rw [h2N, Int.pow_succ, Int.pow_one]
    have h4x4 : ∀ u : Int, (4 * u) * (4 * u) = 16 * (u * u) := by
      intro u
      rw [Int.mul_assoc 4 u, Int.mul_left_comm u 4, ← Int.mul_assoc 4 4]; rfl
    exact h4x4 _
  have h2N2 : (2 : Int) * (4 * (3 * (binom4 d : Int))) =
      (d : Int) * ((d : Int) - 1) * ((d : Int) - 2) * ((d : Int) - 3) := by
    have hnat := twentyfour_mul_binom4 d
    have hi : ((2 * (4 * (3 * binom4 d)) : Nat) : Int) =
        ((d * (d - 1) * (d - 2) * (d - 3) : Nat) : Int) := by
      have : 2 * (4 * (3 * binom4 d)) = d * (d - 1) * (d - 2) * (d - 3) := by omega
      exact congrArg Int.ofNat this
    have s1 : ((d - 1 : Nat) : Int) = (d : Int) - 1 := Int.ofNat_sub (by omega)
    have s2 : ((d - 2 : Nat) : Int) = (d : Int) - 2 := Int.ofNat_sub (by omega)
    have s3 : ((d - 3 : Nat) : Int) = (d : Int) - 3 := Int.ofNat_sub (by omega)
    simpa [Int.natCast_mul, s1, s2, s3] using hi
  have hfinal :
      16 * ((2 * (d * (d - 1) / 2) : Int) - 3 * (p2 : Int)) ^ 2 ≤
      2 * ((d : Int) * (d : Int) * (4 * (3 * (binom4 d : Int)))) := by
    calc 16 * ((2 * (d * (d - 1) / 2) : Int) - 3 * (p2 : Int)) ^ 2
        = (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) *
          (4 * ((d : Int) * ((d : Int) - 1) - 3 * (p2 : Int))) := hXsq.symm
      _ ≤ ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) *
          ((d : Int) * ((d : Int) - 1) * ((d : Int) - 3)) := hsq
      _ ≤ (d : Int) * (d : Int) * ((d : Int) * ((d : Int) - 1) * ((d : Int) - 2) * ((d : Int) - 3)) := hBB
      _ = (d : Int) * (d : Int) * (2 * (4 * (3 * (binom4 d : Int)))) := by rw [← h2N2]
      _ = 2 * ((d : Int) * (d : Int) * (4 * (3 * (binom4 d : Int)))) := by
            simp [Int.mul_assoc, Int.mul_left_comm]
  omega

/-! ### T06: Quadrant-packing lower bound S >= 5*d - 35 for all d >= 0 -/
def diagVal (k : Nat) : Nat :=
  if k < 1 then 0
  else if k < 3 then 1
  else if k < 6 then 2
  else if k < 10 then 3
  else if k < 15 then 4
  else 5

def diagPrefixSum : Nat → Nat
  | 0 => 0
  | n + 1 => diagPrefixSum n + diagVal n

theorem T06_quadrant_packing_m5 (d : Nat) : diagPrefixSum d + 35 ≥ 5 * d := by
  induction d with
  | zero => simp [diagPrefixSum]
  | succ k ih =>
    by_cases h15 : k < 15
    · have hcases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 ∨ k = 6 ∨
          k = 7 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 ∨ k = 12 ∨ k = 13 ∨ k = 14 := by omega
      rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
    · unfold diagPrefixSum
      have hv : diagVal k = 5 := by
        unfold diagVal
        have h1 : ¬(k < 1) := by omega
        have h3 : ¬(k < 3) := by omega
        have h6 : ¬(k < 6) := by omega
        have h10 : ¬(k < 10) := by omega
        simp [h1, h3, h6, h10, h15]
      rw [hv]
      omega

/-! ### T07: Central binomial exponential bound choose(2k-2, k-1) >= 2^k for all k >= 4 -/
theorem central_choose_doubles (m : Nat) :
    choose (2 * (m + 1)) (m + 1) ≥ 2 * choose (2 * m) m := by
  have h2m2 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
  rw [h2m2]
  simp only [choose]
  cases m with
  | zero => decide
  | succ r =>
    have h1 : choose (2 * (r + 1) + 1) (r + 1) =
        choose (2 * (r + 1)) r + choose (2 * (r + 1)) (r + 1) := rfl
    have h2 : choose (2 * (r + 1) + 1) (r + 2) =
        choose (2 * (r + 1)) (r + 1) + choose (2 * (r + 1)) (r + 2) := rfl
    omega

theorem T07_central_binom_exp_bound (k : Nat) (hk : k ≥ 4) :
    choose (2 * k - 2) (k - 1) ≥ 2 ^ k := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 4 := ⟨k - 4, by omega⟩
  induction m with
  | zero => decide
  | succ j ih =>
    have hsub1 : 2 * (j + 1 + 4) - 2 = 2 * ((j + 3) + 1) := by omega
    have hsub2 : (j + 1 + 4) - 1 = (j + 3) + 1 := by omega
    have hsub3 : 2 * (j + 4) - 2 = 2 * (j + 3) := by omega
    have hsub4 : (j + 4) - 1 = j + 3 := by omega
    rw [hsub1, hsub2]
    rw [hsub3, hsub4] at ih
    have hdbl := central_choose_doubles (j + 3)
    have hpow : 2 ^ (j + 1 + 4) = 2 * 2 ^ (j + 4) := by
      have : j + 1 + 4 = (j + 4) + 1 := by omega
      rw [this, Nat.pow_succ, Nat.mul_comm]
    omega

/-! ### T08: Universal polynomial-vs-exponential closure for ALL A_d self-conjugate irreps d >= 18 -/
theorem exp_beats_quartic_aux (r : Nat) :
    2 ^ (r + 8) * 941 >
      2 * (2 * r + 19) * (2 * r + 18) * (2 * r + 17) * (2 * r + 16) := by
  induction r with
  | zero => decide
  | succ j ih =>
    have hpow : 2 ^ (j + 1 + 8) = 2 * 2 ^ (j + 8) := by
      have : j + 1 + 8 = (j + 8) + 1 := by omega
      rw [this, Nat.pow_succ, Nat.mul_comm]
    rw [hpow]
    have hlhs : 2 * 2 ^ (j + 8) * 941 = 2 * (2 ^ (j + 8) * 941) := by
      simp [Nat.mul_assoc]
    rw [hlhs]
    have hquad : (2 * j + 21) * (2 * j + 20) ≤ 2 * ((2 * j + 17) * (2 * j + 16)) := by
      have h2j2j : 2 * j * (2 * j) = 4 * (j * j) := by
        rw [Nat.mul_assoc 2 j, Nat.mul_left_comm j 2, ← Nat.mul_assoc 2 2]
      have h1 : (2 * j + 21) * (2 * j + 20) = 4 * (j * j) + 82 * j + 420 := by
        simp only [Nat.mul_add, Nat.add_mul]
        rw [h2j2j]; omega
      have h2 : (2 * j + 17) * (2 * j + 16) = 4 * (j * j) + 66 * j + 272 := by
        simp only [Nat.mul_add, Nat.add_mul]
        rw [h2j2j]; omega
      omega
    have hmid := Nat.mul_le_mul_right ((2 * j + 19) * (2 * j + 18)) hquad
    have hl : (2 * j + 21) * (2 * j + 20) * ((2 * j + 19) * (2 * j + 18)) =
        (2 * j + 21) * (2 * j + 20) * (2 * j + 19) * (2 * j + 18) := by
      simp only [Nat.mul_assoc]
    have hr : 2 * ((2 * j + 17) * (2 * j + 16)) * ((2 * j + 19) * (2 * j + 18)) =
        2 * ((2 * j + 19) * (2 * j + 18) * (2 * j + 17) * (2 * j + 16)) := by
      rw [Nat.mul_assoc 2, Nat.mul_comm ((2 * j + 17) * (2 * j + 16))]
      simp only [Nat.mul_assoc]
    rw [hl, hr] at hmid
    have hstep1 : 2 * (2 * (j + 1) + 19) * (2 * (j + 1) + 18) * (2 * (j + 1) + 17) * (2 * (j + 1) + 16) =
        2 * ((2 * j + 21) * (2 * j + 20) * (2 * j + 19) * (2 * j + 18)) := by
      have a1 : 2 * (j + 1) + 19 = 2 * j + 21 := by omega
      have a2 : 2 * (j + 1) + 18 = 2 * j + 20 := by omega
      have a3 : 2 * (j + 1) + 17 = 2 * j + 19 := by omega
      have a4 : 2 * (j + 1) + 16 = 2 * j + 18 := by omega
      rw [a1, a2, a3, a4]; simp only [Nat.mul_assoc]
    have h2ih := Nat.mul_lt_mul_of_pos_left ih (by omega : 0 < 2)
    have h2m := Nat.mul_le_mul_left 2 hmid
    have hrew : 2 * (2 * (2 * j + 19) * (2 * j + 18) * (2 * j + 17) * (2 * j + 16)) =
        2 * (2 * ((2 * j + 19) * (2 * j + 18) * (2 * j + 17) * (2 * j + 16))) := by
      simp only [Nat.mul_assoc]
    rw [hstep1]
    exact Nat.lt_of_le_of_lt h2m (hrew ▸ h2ih)

theorem T08_poly_vs_exp_all_d_ge_18 (d : Nat) (hd : d ≥ 18) :
    (14 * d * d + 1085 - 260 * d) * (2 ^ (d / 2 - 1) + 2) >
      2 * d * (d - 1) * (d - 2) * (d - 3) := by
  have hpoly : 14 * d * d + 1085 - 260 * d ≥ 941 := by
    obtain ⟨k, rfl⟩ : ∃ k, d = k + 18 := ⟨d - 18, by omega⟩
    have hexp : 14 * (k + 18) * (k + 18) + 1085 = 14 * (k * k) + 504 * k + 5621 := by
      simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
      have h14 : 14 * k * k = 14 * (k * k) := Nat.mul_assoc 14 k k
      omega
    rw [hexp]; omega
  obtain ⟨r, hr⟩ : ∃ r, d / 2 = r + 9 := ⟨d / 2 - 9, by omega⟩
  have hrhs_le : 2 * d * (d - 1) * (d - 2) * (d - 3) ≤
      2 * (2 * r + 19) * (2 * r + 18) * (2 * r + 17) * (2 * r + 16) := by
    have h0 : 2 * d ≤ 2 * (2 * r + 19) := by omega
    have h1 : d - 1 ≤ 2 * r + 18 := by omega
    have h2 : d - 2 ≤ 2 * r + 17 := by omega
    have h3 : d - 3 ≤ 2 * r + 16 := by omega
    exact Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul h0 h1) h2) h3
  have hexp := exp_beats_quartic_aux r
  have hpow_eq : d / 2 - 1 = r + 8 := by omega
  rw [hpow_eq]
  have hlhs_ge : (14 * d * d + 1085 - 260 * d) * (2 ^ (r + 8) + 2) ≥
      2 ^ (r + 8) * 941 := by
    have h1 : 941 * 2 ^ (r + 8) ≤ (14 * d * d + 1085 - 260 * d) * (2 ^ (r + 8) + 2) :=
      Nat.mul_le_mul hpoly (by omega)
    have hcomm : 2 ^ (r + 8) * 941 = 941 * 2 ^ (r + 8) := Nat.mul_comm _ _
    omega
  omega

/-! ### T09: Universal B_d quartic margin: d - Av(Q_B) = 4*a*b*f / (d*(f+2)) > 0 -/
theorem T09_weyl_Bd_quartic_margin (d a b f : Nat)
    (ha : a ≥ 1) (hb : b ≥ 1) (hab : a + b = d) (hf : f ≥ 1) :
    (d : Int) * ((d : Int) * ((f : Int) + 2)) -
      (((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) * (f : Int) + 2 * (d : Int) * (d : Int)) =
      4 * (a : Int) * (b : Int) * (f : Int) ∧
    4 * (a : Int) * (b : Int) * (f : Int) > 0 := by
  have hd : (d : Int) = (a : Int) + (b : Int) := by omega
  constructor
  · rw [hd]
    have h1 : ((a : Int) + (b : Int)) * (((a : Int) + (b : Int)) * ((f : Int) + 2)) =
        ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) * (f : Int) +
        2 * ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) := by
      rw [Int.mul_add, Int.mul_add]; simp [Int.mul_assoc, Int.mul_comm]
    rw [h1]
    have hdiff : ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) -
        ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) = 4 * (a : Int) * (b : Int) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
          Int.mul_comm (b : Int) (a : Int)]
      have h4ab : 4 * (a : Int) * (b : Int) = 4 * ((a : Int) * (b : Int)) := Int.mul_assoc _ _ _
      omega
    have h2 : ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) * (f : Int) -
        ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) * (f : Int) =
        4 * (a : Int) * (b : Int) * (f : Int) := by
      rw [← Int.sub_mul, hdiff]
    omega
  · have h4a : (4 : Int) * (a : Int) > 0 := by omega
    have h4ab : 4 * (a : Int) * (b : Int) > 0 := Int.mul_pos h4a (by omega)
    exact Int.mul_pos h4ab (by omega)

/-! ### T10: Universal D_d quartic margin: |((a-b)^2 - d) / (d*(d-1))| < 1 for all d >= 3, a,b >= 1 -/
theorem T10_weyl_Dd_quartic_margin (d a b : Nat)
    (hd : d ≥ 3) (ha : a ≥ 1) (hb : b ≥ 1) (hab : a + b = d) :
    ((d : Int) * ((d : Int) - 1)) ^ 2 >
      (((a : Int) - (b : Int)) ^ 2 - (d : Int)) ^ 2 := by
  have hU_hi : (a : Int) - (b : Int) ≤ (d : Int) - 2 := by omega
  have hU_lo : -((d : Int) - 2) ≤ (a : Int) - (b : Int) := by omega
  have hUsq : ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) ≤
      ((d : Int) - 2) * ((d : Int) - 2) := by
    have hprod : (0 : Int) ≤ (((d : Int) - 2) - ((a : Int) - (b : Int))) *
        (((d : Int) - 2) + ((a : Int) - (b : Int))) := Int.mul_nonneg (by omega) (by omega)
    have hexp : (((d : Int) - 2) - ((a : Int) - (b : Int))) *
        (((d : Int) - 2) + ((a : Int) - (b : Int))) =
        ((d : Int) - 2) * ((d : Int) - 2) - ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm ((a : Int) - (b : Int)) ((d : Int) - 2)]
      omega
    omega
  have hQ_lt_P : ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) - (d : Int) <
      (d : Int) * ((d : Int) - 1) := by
    have hgap : (d : Int) * ((d : Int) - 1) - (((d : Int) - 2) * ((d : Int) - 2) - (d : Int)) =
        4 * (d : Int) - 4 := by
      rw [Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    omega
  have hnegP_lt_Q : -((d : Int) * ((d : Int) - 1)) <
      ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) - (d : Int) := by
    have hUsq0 : (0 : Int) ≤ ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) := by
      by_cases h : (0 : Int) ≤ (a : Int) - (b : Int)
      · exact Int.mul_nonneg h h
      · have hneg : (0 : Int) ≤ -((a : Int) - (b : Int)) := by omega
        have := Int.mul_nonneg hneg hneg
        simpa [Int.neg_mul, Int.mul_neg, Int.neg_neg] using this
    have hPgtD : (d : Int) < (d : Int) * ((d : Int) - 1) := by
      have : (d : Int) * ((d : Int) - 1) - (d : Int) = (d : Int) * ((d : Int) - 2) := by
        rw [Int.mul_sub, Int.mul_sub]; omega
      have hpos : (0 : Int) < (d : Int) * ((d : Int) - 2) := Int.mul_pos (by omega) (by omega)
      omega
    omega
  have hlem : ∀ (P Q : Int), Q < P → -P < Q → P * P > Q * Q := by
    intro P Q h1 h2
    have hprod : (0 : Int) < (P - Q) * (P + Q) := Int.mul_pos (by omega) (by omega)
    have hexp : (P - Q) * (P + Q) = P * P - Q * Q := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm Q P]; omega
    omega
  rw [Int.pow_succ, Int.pow_one, Int.pow_succ, Int.pow_one, Int.pow_succ, Int.pow_one]
  exact hlem _ _ hQ_lt_P hnegP_lt_Q

/-! ### T11: Universal D_d split-irrep exact margin: (d-1)^2*(f+2) > f + 2*(d-1)^2 for d >= 4, f >= 1 -/
theorem T11_weyl_Dd_split_margin (d f : Nat) (hd : d ≥ 4) (hf : f ≥ 1) :
    (d - 1) * (d - 1) * (f + 2) > f + 2 * ((d - 1) * (d - 1)) := by
  have h3 : 3 ≤ d - 1 := by omega
  have hsq : (d - 1) * (d - 1) ≥ 9 := Nat.mul_le_mul h3 h3
  have hmul : (d - 1) * (d - 1) * (f + 2) =
      (d - 1) * (d - 1) * f + 2 * ((d - 1) * (d - 1)) := by
    rw [Nat.mul_add, Nat.mul_comm ((d - 1) * (d - 1)) 2]
  have hge : (d - 1) * (d - 1) * f ≥ 9 * f := Nat.mul_le_mul_right f hsq
  omega

/-! ### T12: Numerical comparison of the eigenvalue formulas -/
theorem T12_numerical_comparisons (n : Nat) (hn : n ≥ 3) :
    2 * n < 4 * (n + 2) ∧ 4 * (n + 2) < 6 * (n + 4) ∧
    6 * (3 + 4) = 42 ∧ 4 * (3 + 2) = 20 ∧
    3 * (8 + 1) = 27 ∧ 27 < 4 * (8 + 2) ∧
    3 * (35 + 1) = 108 ∧ 108 < 4 * (35 + 2) := by
  omega

end InvariantDegree

#print axioms InvariantDegree.T01_column_defect_identity
#print axioms InvariantDegree.T02_col_defect_upper_bound
#print axioms InvariantDegree.T03_principal_hook_content_sum
#print axioms InvariantDegree.T04_p2_universal_upper_bound
#print axioms InvariantDegree.T05_termA_universal_bound
#print axioms InvariantDegree.T06_quadrant_packing_m5
#print axioms InvariantDegree.T07_central_binom_exp_bound
#print axioms InvariantDegree.T08_poly_vs_exp_all_d_ge_18
#print axioms InvariantDegree.T09_weyl_Bd_quartic_margin
#print axioms InvariantDegree.T10_weyl_Dd_quartic_margin
#print axioms InvariantDegree.T11_weyl_Dd_split_margin
#print axioms InvariantDegree.T12_numerical_comparisons
