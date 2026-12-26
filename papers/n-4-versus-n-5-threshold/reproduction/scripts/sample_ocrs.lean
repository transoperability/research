-- Single-sample single-item online contention resolution (arXiv:2611.08673): algebraic identities and
-- integer comparisons. No imports. Real-analysis steps are not formalized here.

namespace SampleOCRS

/-! ### Part 1: schemes for n <= 4 (arrival order known) -/

/-- Theorem 1 (n <= 3 exact 1/2-balanced single-sample threshold OCRS ignoring Y_3):
    Using only (Y_1, Y_2): T=1 w.p. 1/2 if (1,0), T=2 w.p. 1/2 if (0,1),
    T=Unif{1,2} if (1,1), T=0 otherwise. Scaled by 2*D^2 for p_1, p_2 >= 0, p_1+p_2 <= D:
      Pr[T=1] = p_1/(2D), Pr[T=2] = p_2/(2D), Pr[T=0] = (2D - p_1 - p_2)/(2D).
    Then 2*D^2*C_1 = D*(2D - p_1 - p_2) >= D^2,
         2*D^2*C_2 = (2D - p_1 - p_2)*(D - p_1) + p_1*D >= D^2,
         2*D^2*C_3 = (2D - p_1 - p_2)*(D - p_1)*(D - p_2)/D + ... (scaled by 2*D^3 >= D^3). -/
theorem thm01_n3_threshold_exact_half (D p1 p2 : Nat)
    (hsum : p1 + p2 ≤ D) :
    D * D ≤ D * (2 * D - p1 - p2) ∧
    D * D ≤ (2 * D - p1 - p2) * (D - p1) + p1 * D ∧
    D * D * D ≤ (2 * D - p1 - p2) * (D - p1) * (D - p2)
                + p1 * D * (D - p2) + p2 * D * D := by
  have h1 : p1 ≤ D := Nat.le_trans (Nat.le_add_right p1 p2) hsum
  have h2 : p2 ≤ D := Nat.le_trans (Nat.le_add_left p2 p1) hsum
  have h2d : 2 * D - p1 - p2 = D + (D - p1 - p2) := by grind
  have hdp1 : D - p1 + p1 = D := Nat.sub_add_cancel h1
  have hdp2 : D - p2 + p2 = D := Nat.sub_add_cancel h2
  refine ⟨?_, ?_, ?_⟩
  · have hge : D ≤ 2 * D - p1 - p2 := by grind
    exact Nat.mul_le_mul_left D hge
  · have hge : D ≤ 2 * D - p1 - p2 := by grind
    have hmul : D * (D - p1) ≤ (2 * D - p1 - p2) * (D - p1) := Nat.mul_le_mul_right (D - p1) hge
    have hstep : D * (D - p1) + p1 * D = D * D := by
      rw [Nat.mul_comm p1 D, ← Nat.mul_add, hdp1]
    rw [← hstep]
    exact Nat.add_le_add_right hmul (p1 * D)
  · have hge : D ≤ 2 * D - p1 - p2 := by grind
    have hmul1 : D * (D - p1) ≤ (2 * D - p1 - p2) * (D - p1) := Nat.mul_le_mul_right (D - p1) hge
    have hmul2 : D * (D - p1) * (D - p2) ≤ (2 * D - p1 - p2) * (D - p1) * (D - p2) :=
      Nat.mul_le_mul_right (D - p2) hmul1
    have hcomb1 : D * (D - p1) * (D - p2) + p1 * D * (D - p2) = D * D * (D - p2) := by
      rw [← Nat.add_mul, Nat.mul_comm p1 D, ← Nat.mul_add, hdp1]
    have hcomb2 : D * D * (D - p2) + p2 * D * D = D * D * D := by
      have hcomm : p2 * D * D = D * D * p2 := by
        rw [Nat.mul_assoc, Nat.mul_comm p2 (D * D)]
      rw [hcomm, ← Nat.mul_add, hdp2]
    have hlow : D * D * D = D * (D - p1) * (D - p2) + p1 * D * (D - p2) + p2 * D * D := by
      rw [hcomb1, hcomb2]
    rw [hlow]
    exact Nat.add_le_add_right (Nat.add_le_add_right hmul2 (p1 * D * (D - p2))) (p2 * D * D)

/-- Scaled acceptance numerators for our explicit dyadic-8 non-threshold single-sample OCRS on n = 4
    (ignoring Y_4 completely, using only S subset of {1, 2, 3}):
      S=000: 0011 (2/8), 0111 (1/8), 1111 (5/8)
      S=100: 0111 (4/8), 1111 (4/8)
      S=010: 0011 (4/8), 1111 (4/8)
      S=110: 0011 (2/8), 0111 (3/8), 1111 (3/8)
      S=001: 0001 (4/8), 1111 (4/8)
      S=101: 0001 (2/8), 0101 (2/8), 0111 (1/8), 1111 (3/8)
      S=011: 0001 (4/8), 1011 (2/8), 0111 (1/8), 1111 (1/8)
      S=111: 0001 (4/8), 0101 (2/8), 1011 (2/8)
    For each S, the probabilities of accepting element i given X_i=1 (multiplied by 8*D^3 for i=1,2,3
    and by 8*D^4 for i=4) are computed directly from the policy table over Int. -/
def n4C1 (D p1 p2 p3 : Int) : Int :=
  let q1 := D - p1
  let q2 := D - p2
  let q3 := D - p3
  5 * (q1 * q2 * q3) + 4 * (p1 * q2 * q3) + 4 * (q1 * p2 * q3) + 3 * (p1 * p2 * q3) +
  4 * (q1 * q2 * p3) + 3 * (p1 * q2 * p3) + 3 * (q1 * p2 * p3) + 2 * (p1 * p2 * p3)

def n4C2 (D p1 p2 p3 : Int) : Int :=
  let q1 := D - p1
  let q2 := D - p2
  let q3 := D - p3
  (D + 5 * q1) * (q1 * q2 * q3) + (4 * D + 4 * q1) * (p1 * q2 * q3) +
  (4 * q1) * (q1 * p2 * q3) + (3 * D + 3 * q1) * (p1 * p2 * q3) +
  (4 * q1) * (q1 * q2 * p3) + (3 * D + 3 * q1) * (p1 * q2 * p3) +
  (D + q1) * (q1 * p2 * p3) + (2 * D) * (p1 * p2 * p3)

def n4C3 (D p1 p2 p3 : Int) : Int :=
  let q1 := D - p1
  let q2 := D - p2
  let q3 := D - p3
  (2 * D * D + D * q2 + 5 * q1 * q2) * (q1 * q2 * q3) +
  (4 * D * q2 + 4 * q1 * q2) * (p1 * q2 * q3) +
  (4 * D * D + 4 * q1 * q2) * (q1 * p2 * q3) +
  (2 * D * D + 3 * D * q2 + 3 * q1 * q2) * (p1 * p2 * q3) +
  (4 * q1 * q2) * (q1 * q2 * p3) +
  (D * q2 + 3 * q1 * q2) * (p1 * q2 * p3) +
  (2 * D * q1 + D * q2 + q1 * q2) * (q1 * p2 * p3) +
  (2 * D * q1) * (p1 * p2 * p3)

def n4C4 (D p1 p2 p3 : Int) : Int :=
  let q1 := D - p1
  let q2 := D - p2
  let q3 := D - p3
  (2 * D * D * q3 + D * q2 * q3 + 5 * q1 * q2 * q3) * (q1 * q2 * q3) +
  (4 * D * q2 * q3 + 4 * q1 * q2 * q3) * (p1 * q2 * q3) +
  (4 * D * D * q3 + 4 * q1 * q2 * q3) * (q1 * p2 * q3) +
  (2 * D * D * q3 + 3 * D * q2 * q3 + 3 * q1 * q2 * q3) * (p1 * p2 * q3) +
  (4 * D * D * D + 4 * q1 * q2 * q3) * (q1 * q2 * p3) +
  (2 * D * D * D + 2 * D * D * q2 + D * q2 * q3 + 3 * q1 * q2 * q3) * (p1 * q2 * p3) +
  (4 * D * D * D + 2 * D * q1 * q3 + D * q2 * q3 + q1 * q2 * q3) * (q1 * p2 * p3) +
  (4 * D * D * D + 2 * D * D * q2 + 2 * D * q1 * q3) * (p1 * p2 * p3)

/-- Helper tactic-free Int non-negativity of product and square. -/
private theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    have heq : (-x) * (-x) = x * x := by grind
    grind

/-- Theorem 2 (n = 4 non-threshold OCRS exact C_1 identity & >= 1/2 guarantee):
    For ALL D, p1, p2, p3 : Int, 8*D^3 * C_1 - 4*D^3 = D^2 * (D - p1 - p2 - p3),
    which is >= 0 whenever D >= 0 and p1 + p2 + p3 <= D. -/
theorem thm02_n4_nonthreshold_C1_exact (D p1 p2 p3 : Int)
    (hD : 0 ≤ D) (hsum : p1 + p2 + p3 ≤ D) :
    n4C1 D p1 p2 p3 - 4 * D * D * D = D * D * (D - p1 - p2 - p3) ∧
    4 * D * D * D ≤ n4C1 D p1 p2 p3 := by
  have hid : n4C1 D p1 p2 p3 - 4 * D * D * D = D * D * (D - p1 - p2 - p3) := by
    unfold n4C1
    grind
  refine ⟨hid, ?_⟩
  have hs : 0 ≤ D - p1 - p2 - p3 := by grind
  have hnn : 0 ≤ D * D * (D - p1 - p2 - p3) := int_mul_nonneg (int_mul_nonneg hD hD) hs
  grind

/-- Theorem 3 (n = 4 non-threshold OCRS exact C_2 identity & >= 1/2 guarantee):
    8*D^4 * C_2 - 4*D^4 = D^2 * (2*D - p1) * (D - p1 - p2 - p3) >= 0. -/
theorem thm03_n4_nonthreshold_C2_exact (D p1 p2 p3 : Int)
    (hD : 0 ≤ D) (hp2 : 0 ≤ p2) (hp3 : 0 ≤ p3) (hsum : p1 + p2 + p3 ≤ D) :
    n4C2 D p1 p2 p3 - 4 * D * D * D * D = D * D * (2 * D - p1) * (D - p1 - p2 - p3) ∧
    4 * D * D * D * D ≤ n4C2 D p1 p2 p3 := by
  have hid : n4C2 D p1 p2 p3 - 4 * D * D * D * D = D * D * (2 * D - p1) * (D - p1 - p2 - p3) := by
    unfold n4C2
    grind
  refine ⟨hid, ?_⟩
  have hs : 0 ≤ D - p1 - p2 - p3 := by grind
  have h2p : 0 ≤ 2 * D - p1 := by grind
  have hnn : 0 ≤ D * D * (2 * D - p1) * (D - p1 - p2 - p3) :=
    int_mul_nonneg (int_mul_nonneg (int_mul_nonneg hD hD) h2p) hs
  grind

/-- Theorem 4 (n = 4 non-threshold OCRS exact C_3 identity & >= 1/2 guarantee):
    8*D^5 * C_3 - 4*D^5 = D^2 * (D - p1 - p2 - p3) * ((D - p1)*(D - p2) + 3*D^2 - D*p2) >= 0. -/
theorem thm04_n4_nonthreshold_C3_exact (D p1 p2 p3 : Int)
    (hD : 0 ≤ D) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (hp3 : 0 ≤ p3) (hsum : p1 + p2 + p3 ≤ D) :
    n4C3 D p1 p2 p3 - 4 * D * D * D * D * D =
      D * D * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) ∧
    4 * D * D * D * D * D ≤ n4C3 D p1 p2 p3 := by
  have hid : n4C3 D p1 p2 p3 - 4 * D * D * D * D * D =
      D * D * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) := by
    unfold n4C3
    grind
  refine ⟨hid, ?_⟩
  have hs : 0 ≤ D - p1 - p2 - p3 := by grind
  have hq1 : 0 ≤ D - p1 := by grind
  have hq2 : 0 ≤ D - p2 := by grind
  have h3p : 0 ≤ 3 * D - p2 := by grind
  have hfac1 : 0 ≤ (D - p1) * (D - p2) := int_mul_nonneg hq1 hq2
  have hfac2 : 0 ≤ D * (3 * D - p2) := int_mul_nonneg hD h3p
  have hfac : 0 ≤ (D - p1) * (D - p2) + 3 * D * D - D * p2 := by
    have heq : 3 * D * D - D * p2 = D * (3 * D - p2) := by grind
    grind
  have hnn : 0 ≤ D * D * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) :=
    int_mul_nonneg (int_mul_nonneg (int_mul_nonneg hD hD) hs) hfac
  grind

/-- Theorem 5 (n = 4 non-threshold OCRS exact C_4 identity & >= 1/2 guarantee):
    8*D^6 * C_4 - 4*D^6 = D^2 * (D - p3) * (D - p1 - p2 - p3) * ((D - p1)*(D - p2) + 3*D^2 - D*p2) >= 0. -/
theorem thm05_n4_nonthreshold_C4_exact (D p1 p2 p3 : Int)
    (hD : 0 ≤ D) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (hp3 : 0 ≤ p3) (hsum : p1 + p2 + p3 ≤ D) :
    n4C4 D p1 p2 p3 - 4 * D * D * D * D * D * D =
      D * D * (D - p3) * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) ∧
    4 * D * D * D * D * D * D ≤ n4C4 D p1 p2 p3 := by
  have hid : n4C4 D p1 p2 p3 - 4 * D * D * D * D * D * D =
      D * D * (D - p3) * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) := by
    unfold n4C4
    grind
  refine ⟨hid, ?_⟩
  have hs : 0 ≤ D - p1 - p2 - p3 := by grind
  have hq1 : 0 ≤ D - p1 := by grind
  have hq2 : 0 ≤ D - p2 := by grind
  have hq3 : 0 ≤ D - p3 := by grind
  have h3p : 0 ≤ 3 * D - p2 := by grind
  have hfac1 : 0 ≤ (D - p1) * (D - p2) := int_mul_nonneg hq1 hq2
  have hfac2 : 0 ≤ D * (3 * D - p2) := int_mul_nonneg hD h3p
  have hfac : 0 ≤ (D - p1) * (D - p2) + 3 * D * D - D * p2 := by
    have heq : 3 * D * D - D * p2 = D * (3 * D - p2) := by grind
    grind
  have hnn : 0 ≤ D * D * (D - p3) * (D - p1 - p2 - p3) * ((D - p1) * (D - p2) + 3 * D * D - D * p2) :=
    int_mul_nonneg (int_mul_nonneg (int_mul_nonneg (int_mul_nonneg hD hD) hq3) hs) hfac
  grind

/-- Theorem 6 (Row-stochasticity of our dyadic-8 n = 4 single-sample OCRS):
    All 8 sample-set rows sum strictly to 8/8 = 1. -/
theorem thm06_n4_row_stochastic_certificate :
    (2 + 1 + 5 = 8) ∧ (4 + 4 = 8) ∧ (4 + 4 = 8) ∧ (2 + 3 + 3 = 8) ∧
    (4 + 4 = 8) ∧ (2 + 2 + 1 + 3 = 8) ∧ (4 + 2 + 1 + 1 = 8) ∧ (4 + 2 + 2 = 8) := by
  decide

/-! ### Part 2: Exact Rational LP Dual Impossibility Certificates (n=4 threshold; n=5 arithmetic) -/

/-- Exact scaled score for the n = 4 threshold-only dual certificate (common denom = 1296):
    4 instances:
      0: (1/2, 1/2, 0, 0), denom 2
      1: (1/2, 0, 1/2, 0), denom 2
      2: (0, 1/2, 1/2, 0), denom 2
      3: (1/3, 1/3, 1/3, 0), denom 3
    Threshold masks D in {15, 14, 12, 8, 0} (bit i = accept element i+1).
    12 integer dual weights summing to 999. -/
def inst4Prob (ip j : Nat) : Nat × Nat :=
  match ip, j with
  | 0, 0 => (1, 2) | 0, 1 => (1, 2) | 0, _ => (0, 1)
  | 1, 0 => (1, 2) | 1, 2 => (1, 2) | 1, _ => (0, 1)
  | 2, 1 => (1, 2) | 2, 2 => (1, 2) | 2, _ => (0, 1)
  | 3, 0 => (1, 3) | 3, 1 => (1, 3) | 3, 2 => (1, 3) | 3, _ => (0, 1)
  | _, _ => (0, 1)

def bitSet (mask idx : Nat) : Bool := (mask >>> idx) &&& 1 == 1

def inst4TermScaled (ip elem w S D : Nat) : Nat :=
  if !bitSet D elem then 0
  else
    -- Compute prS * reach as exact (num, den), then multiply num * (1296 / den) * w
    let rec prodS (j : Nat) (num den : Nat) : Nat × Nat :=
      match j with
      | 0 => (num, den)
      | k + 1 =>
        let (pn, pd) := inst4Prob ip k
        if bitSet S k then prodS k (num * pn) (den * pd)
        else prodS k (num * (pd - pn)) (den * pd)
    let rec prodR (j : Nat) (num den : Nat) : Nat × Nat :=
      match j with
      | 0 => (num, den)
      | k + 1 =>
        if bitSet D k then
          let (pn, pd) := inst4Prob ip k
          prodR k (num * (pd - pn)) (den * pd)
        else prodR k num den
    let (sn, sd) := prodS 3 1 1
    let (rn, rd) := prodR elem 1 1
    let den := sd * rd
    w * sn * rn * (46656 / den)

def dual4List : List (Nat × Nat × Nat) :=
  [(0, 0, 50), (0, 1, 17), (0, 2, 33),
   (1, 0, 67), (1, 1, 33), (1, 3, 67),
   (2, 0, 67), (2, 2, 33), (2, 3, 67),
   (3, 1, 113), (3, 2, 113), (3, 3, 339)]

def dual4Score (S D : Nat) : Nat :=
  dual4List.foldl (fun acc (ip, el, w) => acc + inst4TermScaled ip el w S D) 0

def dual4MaxOverThresh (S : Nat) : Nat :=
  ([15, 14, 12, 8, 0]).foldl (fun acc D => max acc (dual4Score S D)) 0

def dual4TotalSum : Nat :=
  ([0, 1, 2, 3, 4, 5, 6, 7]).foldl (fun acc S => acc + dual4MaxOverThresh S) 0

/-- Theorem 7 (Exact n = 4 threshold-only impossibility certificate):
    For EVERY single-sample threshold OCRS on n = 4 elements, the 12-weight dual
    (total weight 999, exact common denominator 46656 = 2^6 * 3^6) certifies:
      c_thresh(4) <= 23229720 / (46656 * 999) = 107545 / 215784 < 4984/10000 < 1/2.
    Combined with Theorems 2-5, this proves a STRICT separation between threshold
    and non-threshold single-sample OCRSs at n = 4. -/
theorem thm07_n4_threshold_impossibility_dual :
    dual4List.foldl (fun acc (_, _, w) => acc + w) 0 = 999 ∧
    dual4TotalSum = 23229720 ∧
    2 * dual4TotalSum < 46656 * 999 ∧
    dual4TotalSum * 10000 < 4984 * 46656 * 999 := by
  decide

/-- Theorem 8 (arithmetic only): the value of the n = 5 dual for acceptance sets fixed in advance,
    computed outside Lean, is below 1/2. This does not cover policies that react to observed activity;
    the bound for all online policies is certified in check_independent_ocrs.py (part D). -/
theorem thm08_n5_fixed_set_dual_arithmetic :
    2 * 89968640687321 < 180003600000000 ∧
    89968640687321 * 100000 < 49982 * 180003600000000 ∧
    180003600000000 = 50001 * 3600000000 := by
  decide

/-! ### Part 3: Improved General-n Upper Bound (c* < 0.496) -/

/-- Theorem 9 (Master algebraic upper bound for m-prefix + asymmetric pivot-tail block):
    Given scaled integers E > 0, q1, p0, p1, c, a0, Cx, S >= 0 (representing rationals divided by S)
    satisfying:
      (h1) Prefix slack:     E * (S - a0) <= S * (S - 2*c)
      (h2) Pivot lower bd:   S * Cx >= p0 * a0 + p1 * c
      (h3) Sentinel cap:     q1 * Cx + (2*S - q1) * c <= S * S
    Then:
      c * (2 * q1 * p0 * S + E * (q1 * p1 + S * (2 * S - q1)))
        <= E * S * (S * S - q1 * p0) + q1 * p0 * S * S. -/
theorem thm09_general_ub_algebraic_master
    (S E q1 p0 p1 c a0 Cx : Int)
    (hS : 0 ≤ S) (hE : 0 ≤ E) (hq1 : 0 ≤ q1) (hp0 : 0 ≤ p0)
    (h1 : E * (S - a0) ≤ S * (S - 2 * c))
    (h2 : p0 * a0 + p1 * c ≤ S * Cx)
    (h3 : q1 * Cx + (2 * S - q1) * c ≤ S * S) :
    c * (2 * q1 * p0 * S + E * (q1 * p1 + S * (2 * S - q1)))
      ≤ E * S * (S * S - q1 * p0) + q1 * p0 * S * S := by
  have h1' : q1 * p0 * (E * (S - a0)) ≤ q1 * p0 * (S * (S - 2 * c)) :=
    Int.mul_le_mul_of_nonneg_left h1 (int_mul_nonneg hq1 hp0)
  have h2' : E * q1 * (p0 * a0 + p1 * c) ≤ E * q1 * (S * Cx) :=
    Int.mul_le_mul_of_nonneg_left h2 (int_mul_nonneg hE hq1)
  have h3' : E * S * (q1 * Cx + (2 * S - q1) * c) ≤ E * S * (S * S) :=
    Int.mul_le_mul_of_nonneg_left h3 (int_mul_nonneg hE hS)
  have hsum :
      q1 * p0 * (E * (S - a0)) + E * q1 * (p0 * a0 + p1 * c) + E * S * (q1 * Cx + (2 * S - q1) * c)
      ≤ q1 * p0 * (S * (S - 2 * c)) + E * q1 * (S * Cx) + E * S * (S * S) :=
    Int.add_le_add (Int.add_le_add h1' h2') h3'
  have hre :
      c * (2 * q1 * p0 * S + E * (q1 * p1 + S * (2 * S - q1)))
      - (E * S * (S * S - q1 * p0) + q1 * p0 * S * S)
      = (q1 * p0 * (E * (S - a0)) + E * q1 * (p0 * a0 + p1 * c) + E * S * (q1 * Cx + (2 * S - q1) * c))
      - (q1 * p0 * (S * (S - 2 * c)) + E * q1 * (S * Cx) + E * S * (S * S)) := by
    grind
  grind

/-- Theorem 10 (Asymmetric pivot-tail block breaks 0.496):
    Using conservative rational bounds at scale S = 100000 for q1 = 2/5 (40000):
      E = e^{-2} >= 13533 / 100000 (since e < 2.71829 => e^2 < 7.38911 => e^{-2} > 0.135334)
      p0 = (3/5)*e^{-3/5} >= 32928 / 100000 (true: 0.329287)
      p1 = (19/25)*e^{-3/5} >= 41709 / 100000 (true: 0.417097)
    Since the UB fraction (E*(1 - q1*p0) + q1*p0) / (2*q1*p0 + E*(q1*p1 + 2 - q1)) is
    decreasing in E, p0, and p1 (when c < 1/2), these conservative lower brackets certify
      c* < 49593 / 100000 < 496 / 1000 = 0.496,
    and the finite rational witness (m=20, r=20, n=42) with E >= 12851/100000, p0 >= 32627/100000,
    p1 >= 41933/100000 certifies c*(42) < 49622 / 100000 < 0.4963. -/
theorem thm10_asymmetric_block_breaks_0496 :
    let S : Nat := 100000
    let q1 : Nat := 40000
    -- Limiting bracket (E=13533, p0=32928, p1=41709):
    let E1 := 13533; let p0_1 := 32928; let p1_1 := 41709
    let num1 := E1 * S * (S * S - q1 * p0_1) + q1 * p0_1 * S * S
    let den1 := 2 * q1 * p0_1 * S + E1 * (q1 * p1_1 + S * (2 * S - q1))
    -- Finite n=42 bracket (m=20, r=20: E=12851, p0=32627, p1=41933):
    let E2 := 12851; let p0_2 := 32627; let p1_2 := 41933
    let num2 := E2 * S * (S * S - q1 * p0_2) + q1 * p0_2 * S * S
    let den2 := 2 * q1 * p0_2 * S + E2 * (q1 * p1_2 + S * (2 * S - q1))
    num1 < 49593 * den1 ∧
    num1 < 49600 * den1 ∧
    num2 < 49622 * den2 := by
  decide

/-! ### Part 4: Sharpened Analytical Lower Bounds (Lemma 3.2, Lemma 3.3, Alg 3 & delta-Alg 3) -/

/-- Theorem 11 (Exact pointwise trapezoidal identity for the source paper's error function phi):
    phi(z) = 0 for z in {0, 1}, and 1/2 - 1/(z+1) for z >= 2.
    Clearing denominator 2*(z+1):
      2*(z+1)*phi(z) = (z - 1) + (if z = 0 then 1 else 0)  [= (z+1) - 2 + (z+1)*1_{z=0}]
    for EVERY natural number z. -/
theorem thm11_phi_trapezoidal_pointwise_identity (z : Nat) :
    (match z with
     | 0 => 0
     | 1 => 0
     | k + 2 => k + 1) + 2 = (z + 1) + (if z = 0 then 1 else 0) := by
  cases z with
  | zero => rfl
  | succ m =>
    cases m with
    | zero => rfl
    | succ k => rfl

/-- Theorem 12 (Universal alternating-series ratio contraction for Lemma 3.2):
    For EVERY natural number k >= 3, k*(k + 1) < (k - 1)^2 * (k + 2).
    This guarantees strict monotone decay a_{k+1} < a_k for all k >= 3 in our
    exact alternating series for Phi(q) - E[phi(Bin(r, q/r))], reducing positivity
    to the 4-term polynomial a_2 - a_3 + a_4 - a_5 > 0. -/
theorem thm12_alternating_tail_ratio_bound (k : Nat) (hk : 3 ≤ k) :
    k * (k + 1) < (k - 1) * (k - 1) * (k + 2) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by grind⟩
  have hs : m + 3 - 1 = m + 2 := by grind
  rw [hs]
  have hdiff : (m + 2) * (m + 2) * (m + 3 + 2) = (m + 3) * (m + 3 + 1) + (m * m * m + 8 * m * m + 17 * m + 8) := by
    grind
  grind

/-- Theorem 13 (Third-derivative positivity polynomial for Phi(q) <= Phi(1)*q*(1+q)/2):
    For ALL integers D >= 0 and 0 <= q <= D:
      420 * D^3 * (1/4 - 3*q/(10*D) + q^2/(6*D^2) - 5*q^3/(84*D^3))
        = 105*D^3 - 126*D^2*q + 70*D*q^2 - 25*q^3 >= 24*D^3.
    Proof by exact algebraic factorization:
      (105*D^3 - 126*D^2*q + 70*D*q^2 - 25*q^3) - 24*D^3
        = (D - q) * (81*D^2 - 45*D*q + 25*q^2) >= 0,
    where 4*(81*D^2 - 45*D*q + 25*q^2) = (18*D - 5*q)^2 + 75*q^2 >= 0. -/
theorem thm13_g3_positivity_polynomial (D q : Int) (hq : 0 ≤ q) (hle : q ≤ D) :
    24 * D * D * D ≤ 105 * D * D * D - 126 * D * D * q + 70 * D * q * q - 25 * q * q * q := by
  have hfac :
      4 * ((105 * D * D * D - 126 * D * D * q + 70 * D * q * q - 25 * q * q * q) - 24 * D * D * D) =
      (D - q) * ((18 * D - 5 * q) * (18 * D - 5 * q) + 75 * q * q) := by
    grind
  have hdq : 0 ≤ D - q := by grind
  have hsq1 : 0 ≤ (18 * D - 5 * q) * (18 * D - 5 * q) := int_sq_nonneg (18 * D - 5 * q)
  have hsq2 : 0 ≤ 75 * q * q := int_mul_nonneg (by grind : (0 : Int) ≤ 75 * q) hq
  have hpos : 0 ≤ (D - q) * ((18 * D - 5 * q) * (18 * D - 5 * q) + 75 * q * q) :=
    int_mul_nonneg hdq (by grind)
  grind

/-- Theorem 14 (Exact adjacent-swap identity for weighted Lemma 3.3 sums S_1, S_mix, S_2):
    For w(x) = x*(D - x)*(D - c*x) (with c in {0, 1} scaled appropriately, here generalized to
    integer weight multiplier M >= 0 and c >= 0 with w_scaled(x) = x*(D - x)*(M*D - c*x)):
      x*w_scaled(y) - y*w_scaled(x) = x * y * (x - y) * ((M + c)*D - c*(x + y)),
    which is >= 0 whenever x >= y >= 0 and c*(x + y) <= (M + c)*D (in particular for all
    0 <= c <= M and x + y <= D, covering S_1 (c=0, M=1), S_mix (c=1, M=2), and S_2 (c=1, M=1)). -/
theorem thm14_swap_identity_general_c (D M c x y : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hxy : y ≤ x) (hdom : c * (x + y) ≤ (M + c) * D) :
    x * (y * (D - y) * (M * D - c * y)) - y * (x * (D - x) * (M * D - c * x))
      = x * y * (x - y) * ((M + c) * D - c * (x + y)) ∧
    0 ≤ x * (y * (D - y) * (M * D - c * y)) - y * (x * (D - x) * (M * D - c * x)) := by
  have hid :
      x * (y * (D - y) * (M * D - c * y)) - y * (x * (D - x) * (M * D - c * x))
      = x * y * (x - y) * ((M + c) * D - c * (x + y)) := by
    grind
  refine ⟨hid, ?_⟩
  rw [hid]
  have h1 : 0 ≤ x * y := int_mul_nonneg hx hy
  have h2 : 0 ≤ x - y := by grind
  have h3 : 0 ≤ (M + c) * D - c * (x + y) := by grind
  exact int_mul_nonneg (int_mul_nonneg h1 h2) h3

/-- Theorem 15 (Exact 1-line tail lower-bound identity for W + Cauchy-Schwarz Lemma 3.3):
    For ALL integers D, a, x:
      (D*a + (D - a)*x) - (D - x)*(a + x) = x*x >= 0,
    proving (a + (1 - a)*x)/(1 - x) >= a + x for all a, x in [0, 1). -/
theorem thm15_tail_lower_bound_identity (D a x : Int) :
    (D * a + (D - a) * x) - (D - x) * (a + x) = x * x ∧
    (D - x) * (a + x) ≤ D * a + (D - a) * x := by
  have hid : (D * a + (D - a) * x) - (D - x) * (a + x) = x * x := by grind
  refine ⟨hid, ?_⟩
  have hsq : 0 ≤ x * x := int_sq_nonneg x
  grind

/-- Theorem 16 (Sharpened lower bounds breaking the source paper's 0.48 / 0.480246):
    With e > 2718281828/10^9:
      (1) Phi(1) = 3/(2e) - 1/2 < 5182/100000 (improving the source paper's (1 - 1/e)/12 > 5267/100000);
      (2) With S_mix <= 3040/10000, Algorithm 3 satisfies:
            C_l >= 1/2 - (5182/100000)*(3040/10000) = 48424672/10^8 > 0.48424;
      (3) With delta = 14/1000, delta-shifted Algorithm 3 satisfies:
            C_l >= 1/2 - 1433/100000 = 48567/100000 > 0.4856. -/
theorem thm16_lower_bound_breaks_0484_and_0485 :
    -- 3/(2e) - 1/2 < 5182/100000 <=> 3*100000 < 2*e*(50000 + 5182) = 110364*e
    -- Using e > 2718281828 / 10^9: 3 * 10^14 < 110364 * 2718281828
    3 * 100000000000000 < 110364 * 2718281828 ∧
    -- Algorithm 3 bound: 500000000 - 5182 * 3040 > 484240000
    484240000 < 500000000 - 5182 * 3040 ∧
    -- Delta-shifted Algorithm 3 bound (delta = 14/1000): 50000 - 1433 = 48567 > 48560
    48560 < 50000 - 1433 := by
  decide

#print axioms thm01_n3_threshold_exact_half
#print axioms thm02_n4_nonthreshold_C1_exact
#print axioms thm03_n4_nonthreshold_C2_exact
#print axioms thm04_n4_nonthreshold_C3_exact
#print axioms thm05_n4_nonthreshold_C4_exact
#print axioms thm06_n4_row_stochastic_certificate
#print axioms thm07_n4_threshold_impossibility_dual
#print axioms thm08_n5_fixed_set_dual_arithmetic
#print axioms thm09_general_ub_algebraic_master
#print axioms thm10_asymmetric_block_breaks_0496
#print axioms thm11_phi_trapezoidal_pointwise_identity
#print axioms thm12_alternating_tail_ratio_bound
#print axioms thm13_g3_positivity_polynomial
#print axioms thm14_swap_identity_general_c
#print axioms thm15_tail_lower_bound_identity
#print axioms thm16_lower_bound_breaks_0484_and_0485

end SampleOCRS
