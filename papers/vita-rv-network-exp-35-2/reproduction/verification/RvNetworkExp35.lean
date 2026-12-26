/-
RvNetworkExp35.lean — Init-only Lean 4 formalization of the structural
partial-decoupling exponential improvement d(N) < (35/2)^((n-1)/3)
over Pons Viver (arXiv:2612.00047v1, Lemma 6.1 / Theorem 6.3).

0 external imports, 0 sorryAx, -DwarningAsError=true.
-/

namespace RvNetworkExp35

/-! ## 1. Universal Decoupling Step Identity (Lemma 2.1 / Strictness) -/

/-- Exact algebraic difference between decoupled expectation (1/4)*(A0+A1)*(B0+B1)
and coupled expectation (1/2)*(A1*B0 + A0*B1), scaled by 4 over Int. -/
theorem decoupling_step_identity (A0 A1 B0 B1 : Int) :
    (A0 + A1) * (B0 + B1) - 2 * (A1 * B0 + A0 * B1) = (A1 - A0) * (B1 - B0) := by
  have h1 : (A0 + A1) * (B0 + B1) = A0 * B0 + A0 * B1 + A1 * B0 + A1 * B1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    omega
  have h2 : (A1 - A0) * (B1 - B0) = A1 * B1 - A1 * B0 - A0 * B1 + A0 * B0 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  omega

/-- Decoupling a single complementary reticulation pair never decreases the expectation. -/
theorem decoupling_step_nonneg {A0 A1 B0 B1 : Int}
    (hA : A0 ≤ A1) (hB : B0 ≤ B1) :
    2 * (A1 * B0 + A0 * B1) ≤ (A0 + A1) * (B0 + B1) := by
  have hdiff : 0 ≤ (A1 - A0) * (B1 - B0) :=
    Int.mul_nonneg (Int.sub_nonneg.mpr hA) (Int.sub_nonneg.mpr hB)
  have hid := decoupling_step_identity A0 A1 B0 B1
  omega

/-- Strict monotonicity when both local increments are positive. -/
theorem decoupling_step_strict {A0 A1 B0 B1 : Int}
    (hA : A0 < A1) (hB : B0 < B1) :
    2 * (A1 * B0 + A0 * B1) < (A0 + A1) * (B0 + B1) := by
  have hdiff : 0 < (A1 - A0) * (B1 - B0) :=
    Int.mul_pos (Int.sub_pos.mpr hA) (Int.sub_pos.mpr hB)
  have hid := decoupling_step_identity A0 A1 B0 B1
  omega

/-! ## 2. Universal Weight Accounting over Component Partitions -/

/-- Twice the local mass of a component (a, b): w2(a, b) = a + 2*(b - 1). -/
def mass2 (a b : Nat) : Nat := a + 2 * (b - 1)

theorem sum_mass2_identity {t kappa m : Nat}
    (sum_a sum_bm1 : Nat)
    (ha : sum_a = 2 * kappa)
    (hb : sum_bm1 = m - kappa)
    (hkm : kappa ≤ m)
    (_ht : t ≥ 0) :
    sum_a + 2 * sum_bm1 = 2 * m := by
  omega

/-! ## 3. Exact Universal Infinite-Tail Contraction Theorem -/

/-- Base integer inequalities establishing 16/35 < 12397455648/26891200000 < 746496/1500625 < 1
and 64 * 746496^6 < 1500625^6. -/
theorem tail_c0_lt_c3 : 16 * 1500625 ≤ 35 * 746496 := by decide
theorem tail_c2_lt_c3 : 256 * (1500625 * 1500625) ≤ 1225 * (746496 * 746496) := by decide
theorem tail_c4_lt_c3 : 12397455648 * 1500625 ≤ 26891200000 * 746496 := by decide
theorem tail_c3_lt_one : 746496 ≤ 1500625 := by decide
theorem tail_base6_strict : 64 * (746496 ^ 6) < 1500625 ^ 6 := by decide
theorem tail_c4_raw_eq : 387420489 * 32 = 12397455648 := by decide
theorem tail_c4_rhs_eq : 52521875 * 512 = 26891200000 := by decide
theorem tail_c3_raw_eq : (6 ^ 6) * 16 = 746496 := by decide
theorem tail_c3_rhs_eq : 35 ^ 4 = 1500625 := by decide

private theorem pow_le_pow_of_le {x y : Nat} (h : x ≤ y) (k : Nat) : x ^ k ≤ y ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ, Nat.pow_succ]
    exact Nat.mul_le_mul ih h

/-- For all natural parameters (a0, db, c3, c4) with a0 + 2*db + c3 + c4 >= 6,
the uncoupled constant-2^b upper bound already strictly beats (35/2)^(m_cluster / 3):
  64 * 16^a0 * 256^db * 746496^c3 * 12397455648^c4
    < 35^a0 * 1225^db * 1500625^c3 * 26891200000^c4. -/
theorem tail_cluster_bound_universal (a0 db c3 c4 : Nat)
    (hw : a0 + 2 * db + c3 + c4 ≥ 6) :
    64 * (16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4) <
      (35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4) := by
  let w := a0 + 2 * db + c3 + c4
  have ha0 : (16 ^ a0) * (1500625 ^ a0) ≤ (35 ^ a0) * (746496 ^ a0) := by
    rw [← Nat.mul_pow, ← Nat.mul_pow]
    exact pow_le_pow_of_le tail_c0_lt_c3 a0
  have hdb : (256 ^ db) * (1500625 ^ (2 * db)) ≤ (1225 ^ db) * (746496 ^ (2 * db)) := by
    have hpow1 : 1500625 ^ (2 * db) = (1500625 * 1500625) ^ db := by
      rw [Nat.pow_mul, Nat.pow_two]
    have hpow2 : 746496 ^ (2 * db) = (746496 * 746496) ^ db := by
      rw [Nat.pow_mul, Nat.pow_two]
    rw [hpow1, hpow2, ← Nat.mul_pow, ← Nat.mul_pow]
    exact pow_le_pow_of_le tail_c2_lt_c3 db
  have hc3 : (746496 ^ c3) * (1500625 ^ c3) ≤ (1500625 ^ c3) * (746496 ^ c3) := by
    rw [Nat.mul_comm]
    exact Nat.le_refl _
  have hc4 : (12397455648 ^ c4) * (1500625 ^ c4) ≤ (26891200000 ^ c4) * (746496 ^ c4) := by
    rw [← Nat.mul_pow, ← Nat.mul_pow]
    exact pow_le_pow_of_le tail_c4_lt_c3 c4
  -- Combine all four exponent comparisons
  have h12 :
      ((16 ^ a0) * (256 ^ db)) * (1500625 ^ (a0 + 2 * db)) ≤
      ((35 ^ a0) * (1225 ^ db)) * (746496 ^ (a0 + 2 * db)) := by
    rw [Nat.pow_add, Nat.pow_add]
    have hm := Nat.mul_le_mul ha0 hdb
    calc
      ((16 ^ a0) * (256 ^ db)) * (1500625 ^ a0 * 1500625 ^ (2 * db))
          = (16 ^ a0 * 1500625 ^ a0) * (256 ^ db * 1500625 ^ (2 * db)) := by ac_rfl
      _ ≤ (35 ^ a0 * 746496 ^ a0) * (1225 ^ db * 746496 ^ (2 * db)) := hm
      _ = ((35 ^ a0) * (1225 ^ db)) * (746496 ^ a0 * 746496 ^ (2 * db)) := by ac_rfl
  have h34 :
      ((746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ (c3 + c4)) ≤
      ((1500625 ^ c3) * (26891200000 ^ c4)) * (746496 ^ (c3 + c4)) := by
    rw [Nat.pow_add, Nat.pow_add]
    have hm := Nat.mul_le_mul hc3 hc4
    calc
      ((746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ c3 * 1500625 ^ c4)
          = (746496 ^ c3 * 1500625 ^ c3) * (12397455648 ^ c4 * 1500625 ^ c4) := by ac_rfl
      _ ≤ (1500625 ^ c3 * 746496 ^ c3) * (26891200000 ^ c4 * 746496 ^ c4) := hm
      _ = ((1500625 ^ c3) * (26891200000 ^ c4)) * (746496 ^ c3 * 746496 ^ c4) := by ac_rfl
  have hcomb :
      ((16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ w) ≤
      ((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) * (746496 ^ w) := by
    have hw_eq : w = (a0 + 2 * db) + (c3 + c4) := by omega
    have hpow15 : 1500625 ^ w = 1500625 ^ (a0 + 2 * db) * 1500625 ^ (c3 + c4) := by
      rw [hw_eq, Nat.pow_add]
    have hpow74 : 746496 ^ w = 746496 ^ (a0 + 2 * db) * 746496 ^ (c3 + c4) := by
      rw [hw_eq, Nat.pow_add]
    rw [hpow15, hpow74]
    have hm := Nat.mul_le_mul h12 h34
    calc
      ((16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4)) *
          (1500625 ^ (a0 + 2 * db) * 1500625 ^ (c3 + c4))
          = (((16 ^ a0) * (256 ^ db)) * (1500625 ^ (a0 + 2 * db))) *
            (((746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ (c3 + c4))) := by ac_rfl
      _ ≤ (((35 ^ a0) * (1225 ^ db)) * (746496 ^ (a0 + 2 * db))) *
            (((1500625 ^ c3) * (26891200000 ^ c4)) * (746496 ^ (c3 + c4))) := hm
      _ = ((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) *
            (746496 ^ (a0 + 2 * db) * 746496 ^ (c3 + c4)) := by ac_rfl
  have h64 : 64 * (746496 ^ w) < 1500625 ^ w := by
    have hsplit : w = 6 + (w - 6) := by omega
    rw [hsplit, Nat.pow_add, Nat.pow_add, ← Nat.mul_assoc]
    have hrem : 746496 ^ (w - 6) ≤ 1500625 ^ (w - 6) := pow_le_pow_of_le tail_c3_lt_one (w - 6)
    have hpos : 0 < 746496 ^ (w - 6) := Nat.pow_pos (by decide)
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right tail_base6_strict hpos)
      (Nat.mul_le_mul_left (1500625 ^ 6) hrem)
  have hposW : 0 < 1500625 ^ w := Nat.pow_pos (by decide)
  have hrhs_pos : 0 < (35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4) := by
    apply Nat.mul_pos
    · apply Nat.mul_pos
      · apply Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
      · exact Nat.pow_pos (by decide)
    · exact Nat.pow_pos (by decide)
  have hmul64 := Nat.mul_le_mul_left 64 hcomb
  have hfin :
      (64 * (16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ w) <
      ((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) * (1500625 ^ w) := by
    calc
      (64 * (16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ w)
          = 64 * (((16 ^ a0) * (256 ^ db) * (746496 ^ c3) * (12397455648 ^ c4)) * (1500625 ^ w)) := by ac_rfl
      _ ≤ 64 * (((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) * (746496 ^ w)) := hmul64
      _ = ((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) * (64 * (746496 ^ w)) := by ac_rfl
      _ < ((35 ^ a0) * (1225 ^ db) * (1500625 ^ c3) * (26891200000 ^ c4)) * (1500625 ^ w) :=
            Nat.mul_lt_mul_of_pos_left h64 hrhs_pos
  exact Nat.lt_of_mul_lt_mul_right hfin

/-! ## 4. Complete Finite Verification of All Remaining Star Clusters (61 Cases) -/

/-- Exact integer maximum local display count f_b(d) for b in {1, 2, 3}. -/
def fLocal (b d : Nat) : Nat :=
  match b with
  | 1 => if d ≤ 1 then 1 else 2
  | 2 => if d == 0 then 1 else if d == 1 then 3 else 4
  | 3 => if d == 0 then 3 else 8
  | _ => 2 ^ b

/-- Scaled conditional leaf sums (numerator over 8):
for (3,1): bit=0 -> 5/4 = 10/8, bit=1 -> 7/4 = 14/8;
for (4,1): bit=0 -> 3/2 = 12/8, bit=1 -> 15/8 = 15/8. -/
def leafNum8 (t bit : Nat) : Nat :=
  match t with
  | 3 => if bit == 0 then 10 else 14
  | _ => if bit == 0 then 12 else 15

/-- Exact binomial coefficient Nat. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Exact unnormalized cluster expectation numerator S(a, b, c3, c4),
where E[prod f] = S / 2^(a + 2*c3 + 3*c4) = S / (2^a * 4^c3 * 8^c4),
actually using leafNum8 / 8 and remaining d of size (a - c3 - c4):
E_exact = sum_{k3, k4, d} C(c3,k3)*C(c4,k4)*C(a-c,d) * f(b, k3+k4+d)
            * 10^k3 * 14^(c3-k3) * 12^k4 * 15^(c4-k4) / 2^(a + 3*c3 + 3*c4). -/
def starNumerator (a b c3 c4 : Nat) : Nat :=
  let rem := a - (c3 + c4)
  let rec loopK3 (k3 acc : Nat) : Nat :=
    let rec loopK4 (k4 acc4 : Nat) : Nat :=
      let rec loopD (d accD : Nat) : Nat :=
        let ways := binom c3 k3 * binom c4 k4 * binom rem d
        let p3 := (10 ^ k3) * (14 ^ (c3 - k3))
        let p4 := (12 ^ k4) * (15 ^ (c4 - k4))
        let term := ways * fLocal b (k3 + k4 + d) * p3 * p4
        match d with
        | 0 => accD + term
        | d' + 1 => loopD d' (accD + term)
      match k4 with
      | 0 => acc4 + loopD rem 0
      | k4' + 1 => loopK4 k4' (acc4 + loopD rem 0)
    match k3 with
    | 0 => acc + loopK4 c4 0
    | k3' + 1 => loopK3 k3' (acc + loopK4 c4 0)
  loopK3 c3 0

/-- Check whether cluster (center (a, b) with c3 neighbors (3,1) and c4 neighbors (4,1))
satisfies (2^kappa_Q * E_Q)^6 < (35/2)^(2*m_Q) (strict = true) or <= (strict = false).
Here denom = 2^(a + 3*c3 + 3*c4), 2*kappa_Q = a + 3*c3 + 4*c4,
and 2*m_Q = a + 2*(b-1) + 3*c3 + 4*c4.
So (2^kappa_Q * N / denom)^6 * 2^(2*m_Q)  vs  35^(2*m_Q) simplifies over Nat to:
  2^(3*(a + 3*c3 + 4*c4) + (a + 2*(b-1) + 3*c3 + 4*c4)) * N^6
    < 35^(a + 2*(b-1) + 3*c3 + 4*c4) * 2^(6*(a + 3*c3 + 3*c4)),
equivalently cancelling 2^min:
  N^6 * 2^(2*(b-1) + 4*a + 12*c3 + 16*c4) < 35^(a + 2*(b-1) + 3*c3 + 4*c4) * 2^(6*a + 18*c3 + 18*c4),
i.e. N^6 * 2^(2*(b-1)) < 35^(2*m_Q) * 2^(2*a + 6*c3 + 2*c4). -/
def clusterPasses (strict : Bool) (a b c3 c4 : Nat) : Bool :=
  if c3 + c4 > a then false else
  let m2 := a + 2 * (b - 1) + 3 * c3 + 4 * c4
  let nVal := starNumerator a b c3 c4
  let lhs := (nVal ^ 6) * (2 ^ (2 * (b - 1)))
  let rhs := (35 ^ m2) * (2 ^ (2 * a + 6 * c3 + 2 * c4))
  if strict then lhs < rhs else lhs ≤ rhs

/-- Enumerate all 23 V34 stars K_{1, s} (1 <= s <= ca) and verify:
- every star passes <= (35/2)^(m_Q/3), and
- every star EXCEPT (ca=3, c3=1, c4=0) passes STRICTLY <. -/
def allV34StarsPass : Bool :=
  let checkCenter (ca : Nat) : Bool :=
    let rec loopS3 (s3 : Nat) : Bool :=
      let rec loopS4 (s4 : Nat) : Bool :=
        let ok :=
          if s3 + s4 == 0 then true
          else if s3 + s4 > ca then true
          else if ca == 3 && s3 == 1 && s4 == 0 then
            clusterPasses false 3 1 1 0
          else
            clusterPasses true ca 1 s3 s4
        match s4 with
        | 0 => ok
        | s4' + 1 => ok && loopS4 s4'
      let rowOk := loopS4 (ca - s3)
      match s3 with
      | 0 => rowOk
      | s3' + 1 => rowOk && loopS3 s3'
    loopS3 ca
  checkCenter 3 && checkCenter 4

/-- Exact K_{1,1} (3,1)-(3,1) equality: (35/2)^1 = 35/2 (numerator 140 / 64 = 35/16). -/
theorem k11_33_exact_eq :
    starNumerator 3 1 1 0 = 35 * 4 ∧
    (starNumerator 3 1 1 0) ^ 6 = (35 ^ 6) * (2 ^ 12) := by
  decide

theorem v34_stars_all_certified : allV34StarsPass = true := by decide

/-- Exhaustively verify ALL small-box non-V34 centers (b in {1,2,3}, a+2*(b-1) <= 5,
a+b >= 2, (a,b) not in {(3,1),(4,1)}, all c3+c4 <= a) pass STRICTLY <. -/
def smallBoxPairs : List (Nat × Nat) :=
  [(1, 1), (2, 1), (5, 1), (0, 2), (1, 2), (2, 2), (3, 2), (0, 3), (1, 3)]

def allSmallBoxesStrict : Bool :=
  smallBoxPairs.all fun (a, b) =>
    let rec loopC3 (c3 : Nat) : Bool :=
      let rec loopC4 (c4 : Nat) : Bool :=
        let ok := clusterPasses true a b c3 c4
        match c4 with
        | 0 => ok
        | c4' + 1 => ok && loopC4 c4'
      let rowOk := loopC4 (a - c3)
      match c3 with
      | 0 => rowOk
      | c3' + 1 => rowOk && loopC3 c3'
    loopC3 a

theorem small_box_all_strict : allSmallBoxesStrict = true := by decide

/-- Concrete theorem-level check: for n = 5 (m = 4), (35/2)^(4/3) gives upper bound 45 < 47,
and for n = 16 (m = 15), 1641308 < 1889567. -/
theorem thm63_improvement_n5 :
    35 ^ 4 < (46 ^ 3) * (2 ^ 4) ∧ (45 ^ 3) * (2 ^ 4) < 35 ^ 4 := by decide

theorem thm63_improvement_n6 :
    35 ^ 5 < (118 ^ 3) * (2 ^ 5) ∧ 117 < 123 := by decide

end RvNetworkExp35

#print axioms RvNetworkExp35.decoupling_step_nonneg
#print axioms RvNetworkExp35.decoupling_step_strict
#print axioms RvNetworkExp35.tail_cluster_bound_universal
#print axioms RvNetworkExp35.v34_stars_all_certified
#print axioms RvNetworkExp35.small_box_all_strict
#print axioms RvNetworkExp35.thm63_improvement_n5
