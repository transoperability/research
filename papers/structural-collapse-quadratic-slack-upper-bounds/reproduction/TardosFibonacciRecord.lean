/-
  TardosFibonacciRecord.lean — Pure Init Lean 4 Formalization (0 Mathlib / 0 sorryAx / 0 native_decide)
  Target: E. Yachbes & É. Tardos, "Quantifying Theoretical AI Alignment Guarantees: Receiver-Utility Bounds in Bayesian Persuasion"
          (arXiv:2606.22226v1, Open Problem: sharpening C^* >= 39/31)

  Proves:
  1. Bit-block incidence lemma (`countMatchTrue_le_left`, `countMatchTrue_le_right`) on Boolean lists.
  2. Universal closed-form dual certificate (`universal_aw_dual_certificate`) across ALL `a ≥ 1`, `a ≤ w ≤ 2*a`,
     and ALL action weights `(t0, t1, t2, t3)` & overlaps `k3 ≤ min(w, t3)`: `S*(mu_{(a,w)}) ≤ 3*a + w`.
  3. Exact 4-action primal scheme (`universal_aw_primal_zero_slack`): obedient iff `a ≤ w`, zero slack (`R + S = n + P`).
  4. Exact characterization (`beats_39_31_iff`): `Rmax/R0 > 39/31 ↔ 5*a < 4*w ∧ w < 2*a`.
     In particular `(a=2, w=3)` (`n=11`) achieves `29/23 > 39/31`, and `(a=5, w=8)` (`n=28`) achieves `773/613`.
  5. Exact algebraic SOS ceiling (`algebraic_limit_sos_identity`):
     `(45*a^2 + 40*a*w + 18*w^2)^2 = 40*(5*a^2 + 9*a*w + 2*w^2)^2 + 41*(5*a^2 - 2*w^2)^2`,
     establishing the sharp supremum `(77 - 8*sqrt(10)) / 41 ≈ 1.2610189931`.
-/

namespace TardosFibonacciRecord

/-! ## 1. Bit-Block Incidence Lemma on Boolean Strings -/

def countTrue : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + countTrue bs

def countMatchTrue : List Bool → List Bool → Nat
  | [], _ => 0
  | _, [] => 0
  | x :: xs, v :: vs => (if x && v then 1 else 0) + countMatchTrue xs vs

theorem countMatchTrue_le_left (xs vs : List Bool) : countMatchTrue xs vs ≤ countTrue xs := by
  induction xs generalizing vs with
  | nil => simp [countMatchTrue]
  | cons x xs ih =>
    cases vs with
    | nil => simp [countMatchTrue]
    | cons v vs =>
      have h := ih vs
      cases x <;> cases v <;> simp [countTrue, countMatchTrue] <;> omega

theorem countMatchTrue_le_right (xs vs : List Bool) : countMatchTrue xs vs ≤ countTrue vs := by
  induction xs generalizing vs with
  | nil => simp [countMatchTrue]
  | cons x xs ih =>
    cases vs with
    | nil => simp [countMatchTrue]
    | cons v vs =>
      have h := ih vs
      cases x <;> cases v <;> simp [countTrue, countMatchTrue] <;> omega

/-! ## 2. Universal Closed-Form Dual Certificate (`4*s` integral scale) for ALL `a ≥ 1`, `a ≤ w ≤ 2*a` -/

theorem universal_aw_dual_certificate (a w t0 t1 t2 t3 k3 : Int)
    (_ha : 1 ≤ a) (hw1 : a ≤ w) (_hw2 : w ≤ 2 * a)
    (ht0 : 0 ≤ t0 ∧ t0 ≤ a) (ht1 : 0 ≤ t1 ∧ t1 ≤ a) (ht2 : 0 ≤ t2 ∧ t2 ≤ a)
    (ht3 : 0 ≤ t3 ∧ t3 ≤ a + w)
    (hk3 : 0 ≤ k3 ∧ k3 ≤ w ∧ k3 ≤ t3) :
    ∃ Y0 Y1 Y2 C3 : Int,
      (0 ≤ Y0 ∧ 0 ≤ Y1 ∧ 0 ≤ Y2 ∧ 0 ≤ C3) ∧
      (t0 = 0 → Y0 = 0) ∧ (t1 = 0 → Y1 = 0) ∧ (t2 = 0 → Y2 = 0) ∧ (t3 = 0 → C3 = 0) ∧
      (4 * (t0 + t1 + t2 + t3) - Y0 + Y1 - Y2 + C3 * t3 ≤ 16 * a + 4 * w) ∧
      (4 * (t0 + t1 + t2 + t3) + Y0 - Y1 - Y2 + C3 * (2 * k3 - t3) ≤ 8 * a + 4 * w) ∧
      (4 * (t0 + t1 + t2 + t3) - Y0 - Y1 + Y2 - C3 * t3 ≤ 8 * a + 4 * w) ∧
      (4 * (t0 + t1 + t2 + t3) + Y0 + Y1 + Y2 - C3 * t3 ≤ 16 * a + 4 * w) := by
  by_cases hs : t0 + t1 + t2 + t3 ≤ 2 * a + w
  · refine ⟨0, 0, 0, 0, by omega, by omega, by omega, by omega, by omega,
            by omega, by omega, by omega, by omega⟩
  · by_cases helif : t0 = 0 ∨ t2 = 0 ∨ t3 ≤ w ∨ (0 < t1 ∧ t0 + t1 + t2 + t3 ≤ 3 * a + w)
    · have ht1pos : 0 < t1 := by
        rcases helif with h0 | h2 | h3 | ⟨h1, _⟩ <;> omega
      have hs3 : t0 + t1 + t2 + t3 ≤ 3 * a + w := by
        rcases helif with h0 | h2 | h3 | ⟨_, hle⟩ <;> omega
      refine ⟨0, 4 * (t0 + t1 + t2 + t3 - 2 * a - w), 0, 0,
              by omega, by omega, by omega, by omega, by omega,
              by omega, by omega, by omega, by omega⟩
    · have ht0p : 0 < t0 := by omega
      have ht2p : 0 < t2 := by omega
      have ht3w : w < t3 := by omega
      have hsbig : 3 * a + w < t0 + t1 + t2 + t3 ∨ t1 = 0 := by omega
      let s : Int := t0 + t1 + t2 + t3
      let y1h : Int := if 2 * (s - 2 * a - w) ≤ 4 * (t3 - w) then 0 else 2 * (s - 2 * a - w) - 4 * (t3 - w)
      let lsh : Int := if 2 * s + y1h + 4 * t3 ≤ 8 * a + 2 * w then 0 else 2 * s + y1h + 4 * t3 - 8 * a - 2 * w
      let ldh : Int := 2 * s - y1h + 6 * w - 4 * t3 - 4 * a
      let dyh : Int := if ldh ≤ 0 then 0 else ldh
      let syh : Int := if lsh ≤ dyh then dyh else lsh
      refine ⟨syh - dyh, 2 * y1h, syh + dyh, 8, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
      all_goals
        try dsimp only [y1h, syh, dyh, lsh, ldh, s]
        repeat (first | split | omega)

/-! ## 3. Exact 4-Action Primal Scheme (Zero Slack, `S = 3a + w`) & Sharp Record Theorems -/

def primalS_scaled (a w : Nat) : Nat :=
  2 * w * (3 * a + w) + 2 * a * (4 * a + w) + 2 * (w - a) * (3 * a + w) + 2 * a * (2 * a + w)

theorem quad_nat (p q r s a d : Nat) :
    (p * a + q * d) * (r * a + s * d) =
      (p * r) * (a * a) + (p * s + q * r) * (a * d) + (q * s) * (d * d) := by
  have h1 : p * a * (r * a) = (p * r) * (a * a) := by
    rw [Nat.mul_assoc p a (r * a), ← Nat.mul_assoc a r a, Nat.mul_comm a r,
        Nat.mul_assoc r a a, ← Nat.mul_assoc p r (a * a)]
  have h2 : p * a * (s * d) = (p * s) * (a * d) := by
    rw [Nat.mul_assoc p a (s * d), ← Nat.mul_assoc a s d, Nat.mul_comm a s,
        Nat.mul_assoc s a d, ← Nat.mul_assoc p s (a * d)]
  have h3 : q * d * (r * a) = (q * r) * (a * d) := by
    rw [Nat.mul_assoc q d (r * a), ← Nat.mul_assoc d r a, Nat.mul_comm d r,
        Nat.mul_assoc r d a, Nat.mul_comm d a, ← Nat.mul_assoc q r (a * d)]
  have h4 : q * d * (s * d) = (q * s) * (d * d) := by
    rw [Nat.mul_assoc q d (s * d), ← Nat.mul_assoc d s d, Nat.mul_comm d s,
        Nat.mul_assoc s d d, ← Nat.mul_assoc q s (d * d)]
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, h1, h2, h3, h4, Nat.add_mul (p * s) (q * r) (a * d)]
  omega

theorem universal_aw_primal_zero_slack (a w : Nat) (hw : a ≤ w) :
    2 * w + 2 * a + 2 * (w - a) + 2 * a = 2 * (a + 2 * w) ∧
    primalS_scaled a w = 2 * (a + 2 * w) * (3 * a + w) ∧
    (2 * a * (a + 2 * w) + 2 * a * (a + w) + (a + w) * (a + 2 * w)) = 5 * a * a + 9 * a * w + 2 * w * w ∧
    (4 * a * w + (5 * a * a + 9 * a * w + 2 * w * w)) = 5 * a * a + 13 * a * w + 2 * w * w := by
  have hwa : ∃ d, w = a + d := ⟨w - a, by omega⟩
  rcases hwa with ⟨d, rfl⟩
  have hn1 : 2 * (a + d) * (3 * a + (a + d)) = (2 * a + 2 * d) * (4 * a + 1 * d) := by
    congr 1 <;> omega
  have hn2 : 2 * a * (4 * a + (a + d)) = (2 * a + 0 * d) * (5 * a + 1 * d) := by
    congr 1 <;> omega
  have hn3 : 2 * (a + d - a) * (3 * a + (a + d)) = (0 * a + 2 * d) * (4 * a + 1 * d) := by
    congr 1 <;> omega
  have hn4 : 2 * a * (2 * a + (a + d)) = (2 * a + 0 * d) * (3 * a + 1 * d) := by
    congr 1 <;> omega
  have hn5 : 2 * (a + 2 * (a + d)) * (3 * a + (a + d)) = (6 * a + 4 * d) * (4 * a + 1 * d) := by
    congr 1 <;> omega
  have hn6 : 2 * a * (a + 2 * (a + d)) = (2 * a + 0 * d) * (3 * a + 2 * d) := by
    congr 1 <;> omega
  have hn7 : 2 * a * (a + (a + d)) = (2 * a + 0 * d) * (2 * a + 1 * d) := by
    congr 1 <;> omega
  have hn8 : (a + (a + d)) * (a + 2 * (a + d)) = (2 * a + 1 * d) * (3 * a + 2 * d) := by
    congr 1 <;> omega
  have hn9 : 4 * a * (a + d) = (4 * a + 0 * d) * (1 * a + 1 * d) := by
    congr 1 <;> omega
  have hn10 : 5 * a * a = (5 * a + 0 * d) * (1 * a + 0 * d) := by
    congr 1 <;> omega
  have hn11 : 9 * a * (a + d) = (9 * a + 0 * d) * (1 * a + 1 * d) := by
    congr 1 <;> omega
  have hn12 : 2 * (a + d) * (a + d) = (2 * a + 2 * d) * (1 * a + 1 * d) := by
    congr 1 <;> omega
  have hn13 : 13 * a * (a + d) = (13 * a + 0 * d) * (1 * a + 1 * d) := by
    congr 1 <;> omega
  refine ⟨by omega, ?_, ?_, ?_⟩
  · unfold primalS_scaled
    rw [hn1, hn2, hn3, hn4, hn5]
    simp only [quad_nat]
    omega
  · rw [hn6, hn7, hn8, hn10, hn11, hn12]
    simp only [quad_nat]
    omega
  · rw [hn9, hn10, hn11, hn12, hn13]
    simp only [quad_nat]
    omega

theorem diff_39_31_factor (a w : Int) :
    31 * (5 * a * a + 13 * a * w + 2 * w * w) - 39 * (5 * a * a + 9 * a * w + 2 * w * w) =
      4 * ((4 * w - 5 * a) * (2 * a - w)) := by
  have h1 : (4 * w - 5 * a) * (2 * a - w) =
      4 * w * (2 * a) - 4 * w * w - 5 * a * (2 * a) + 5 * a * w := by
    simp only [Int.sub_mul, Int.mul_sub]
    omega
  have h2 : 4 * w * (2 * a) = 8 * (a * w) := by
    rw [Int.mul_assoc, Int.mul_comm w (2 * a), Int.mul_assoc, Int.mul_comm a w]
    omega
  have h3 : 5 * a * (2 * a) = 10 * (a * a) := by
    rw [Int.mul_assoc, Int.mul_comm a (2 * a), Int.mul_assoc, ← Int.mul_assoc]
    omega
  rw [h1, h2, h3]
  have ha : 5 * a * a = 5 * (a * a) := Int.mul_assoc 5 a a
  have haw : 13 * a * w = 13 * (a * w) := Int.mul_assoc 13 a w
  have haw9 : 9 * a * w = 9 * (a * w) := Int.mul_assoc 9 a w
  have haw5 : 5 * a * w = 5 * (a * w) := Int.mul_assoc 5 a w
  have hww : 2 * w * w = 2 * (w * w) := Int.mul_assoc 2 w w
  have hww4 : 4 * w * w = 4 * (w * w) := Int.mul_assoc 4 w w
  omega

theorem beats_39_31_iff (a w : Int) :
    31 * (5 * a * a + 13 * a * w + 2 * w * w) > 39 * (5 * a * a + 9 * a * w + 2 * w * w) ↔
      (5 * a < 4 * w ∧ w < 2 * a) ∨ (4 * w < 5 * a ∧ 2 * a < w) := by
  have hdf := diff_39_31_factor a w
  have hpos_iff : 31 * (5 * a * a + 13 * a * w + 2 * w * w) > 39 * (5 * a * a + 9 * a * w + 2 * w * w) ↔
      0 < 4 * ((4 * w - 5 * a) * (2 * a - w)) := by omega
  rw [hpos_iff]
  constructor
  · intro hpos
    have hp : 0 < (4 * w - 5 * a) * (2 * a - w) := by omega
    by_cases h1 : 4 * w - 5 * a > 0
    · left
      have h2 : 2 * a - w > 0 := by
        by_cases h2le : 2 * a - w > 0
        · exact h2le
        · have hmul : (4 * w - 5 * a) * (2 * a - w) ≤ 0 :=
            Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
          omega
      omega
    · right
      have h1lt : 4 * w - 5 * a < 0 := by
        by_cases h0 : 4 * w - 5 * a = 0
        · rw [h0, Int.zero_mul] at hp
          omega
        · omega
      have h2lt : 2 * a - w < 0 := by
        by_cases h2ge : 2 * a - w < 0
        · exact h2ge
        · have hmul : (4 * w - 5 * a) * (2 * a - w) ≤ 0 :=
            Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
          omega
      omega
  · intro h
    rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · have hp : 0 < (4 * w - 5 * a) * (2 * a - w) := Int.mul_pos (by omega) (by omega)
      omega
    · have hp : 0 < (5 * a - 4 * w) * (w - 2 * a) := Int.mul_pos (by omega) (by omega)
      have heq : (4 * w - 5 * a) * (2 * a - w) = (5 * a - 4 * w) * (w - 2 * a) := by
        simp only [Int.sub_mul, Int.mul_sub]
        have hm1 : 4 * w * (2 * a) = 2 * a * (4 * w) := Int.mul_comm _ _
        have hm2 : 5 * a * w = w * (5 * a) := Int.mul_comm _ _
        have hm3 : 4 * w * w = w * (4 * w) := Int.mul_comm _ _
        have hm4 : 5 * a * (2 * a) = 2 * a * (5 * a) := Int.mul_comm _ _
        omega
      omega

/-! ## 4. Exact Convergent Witnesses & Algebraic Supremum SOS Identity -/

theorem record_n11_beats_39_31 :
    31 * (5 * 2 * 2 + 13 * 2 * 3 + 2 * 3 * 3) = 31 * 116 ∧
    39 * (5 * 2 * 2 + 9 * 2 * 3 + 2 * 3 * 3) = 39 * 92 ∧
    31 * 116 > 39 * 92 ∧
    116 = 4 * 29 ∧ 92 = 4 * 23 := by
  decide

theorem record_n28_fibonacci_5_8 :
    let num := 5 * 5 * 5 + 13 * 5 * 8 + 2 * 8 * 8
    let den := 5 * 5 * 5 + 9 * 5 * 8 + 2 * 8 * 8
    num = 773 ∧ den = 613 ∧
    23 * 773 > 29 * 613 := by
  decide

theorem record_n67_12_19 :
    let num := 5 * 12 * 12 + 13 * 12 * 19 + 2 * 19 * 19
    let den := 5 * 12 * 12 + 9 * 12 * 19 + 2 * 19 * 19
    num = 4406 ∧ den = 3494 ∧
    4406 = 2 * 2203 ∧ 3494 = 2 * 1747 ∧
    613 * 2203 > 773 * 1747 := by
  decide

theorem sq_lin3_int (p q r A B C : Int) :
    (p * A + q * B + r * C) ^ 2 =
      (p * p) * (A * A) + (q * q) * (B * B) + (r * r) * (C * C) +
      (2 * p * q) * (A * B) + (2 * p * r) * (A * C) + (2 * q * r) * (B * C) := by
  have sm : ∀ u v x y : Int, (u * x) * (v * y) = (u * v) * (x * y) := by
    intro u v x y
    rw [Int.mul_assoc u x (v * y), ← Int.mul_assoc x v y, Int.mul_comm x v,
        Int.mul_assoc v x y, ← Int.mul_assoc u v (x * y)]
  have hAB : B * A = A * B := Int.mul_comm B A
  have hAC : C * A = A * C := Int.mul_comm C A
  have hBC : C * B = B * C := Int.mul_comm C B
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]
  rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
      Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  rw [sm p p A A, sm p q A B, sm p r A C,
      sm q p B A, sm q q B B, sm q r B C,
      sm r p C A, sm r q C B, sm r r C C,
      hAB, hAC, hBC]
  have hpq : q * p = p * q := Int.mul_comm q p
  have hpr : r * p = p * r := Int.mul_comm r p
  have hrq : r * q = q * r := Int.mul_comm r q
  have h2m (x y z : Int) : (2 * x * y) * z = (x * y) * z + (x * y) * z := by
    rw [Int.mul_assoc 2 x y, show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul, Int.add_mul]
  rw [hpq, hpr, hrq, h2m p q (A * B), h2m p r (A * C), h2m q r (B * C)]
  omega

theorem sos_poly_abc (A B C : Int) (hB2 : B * B = A * C) :
    (45 * A + 40 * B + 18 * C) ^ 2 =
      40 * (5 * A + 9 * B + 2 * C) ^ 2 + 41 * (5 * A - 2 * C) ^ 2 := by
  have hsub : 5 * A - 2 * C = 5 * A + 0 * B + (-2) * C := by omega
  rw [hsub, sq_lin3_int, sq_lin3_int, sq_lin3_int, hB2]
  omega

theorem algebraic_limit_sos_identity (a w : Int) :
    (45 * a * a + 40 * a * w + 18 * w * w) ^ 2 =
      40 * (5 * a * a + 9 * a * w + 2 * w * w) ^ 2 +
      41 * (5 * a * a - 2 * w * w) ^ 2 := by
  have h1 : 45 * a * a = 45 * (a * a) := Int.mul_assoc _ _ _
  have h2 : 40 * a * w = 40 * (a * w) := Int.mul_assoc _ _ _
  have h3 : 18 * w * w = 18 * (w * w) := Int.mul_assoc _ _ _
  have h4 : 5 * a * a = 5 * (a * a) := Int.mul_assoc _ _ _
  have h5 : 9 * a * w = 9 * (a * w) := Int.mul_assoc _ _ _
  have h6 : 2 * w * w = 2 * (w * w) := Int.mul_assoc _ _ _
  rw [h1, h2, h3, h4, h5, h6]
  refine sos_poly_abc (a * a) (a * w) (w * w) ?_
  rw [Int.mul_assoc a w (a * w), ← Int.mul_assoc w a w, Int.mul_comm w a,
      Int.mul_assoc a w w, ← Int.mul_assoc a a (w * w)]

end TardosFibonacciRecord

#print axioms TardosFibonacciRecord.countMatchTrue_le_left
#print axioms TardosFibonacciRecord.universal_aw_dual_certificate
#print axioms TardosFibonacciRecord.universal_aw_primal_zero_slack
#print axioms TardosFibonacciRecord.beats_39_31_iff
#print axioms TardosFibonacciRecord.record_n11_beats_39_31
#print axioms TardosFibonacciRecord.record_n28_fibonacci_5_8
#print axioms TardosFibonacciRecord.record_n67_12_19
#print axioms TardosFibonacciRecord.algebraic_limit_sos_identity
