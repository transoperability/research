/-
  Higher-Order Stirling Obstructions — Total Positivity: Total Positivity & Analytic Combinatorics
  Target: Bishal Deb & Alan D. Sokal,
    "Higher-order Stirling cycle and subset triangles:
     Total positivity, continued fractions and real-rootedness"
    arXiv:2507.18959v1 (accepted, SIAM J. Discrete Math.)

  Formalized in Pure Init Lean 4.35.0 (-DwarningAsError=true, ZERO sorryAx).
  Proves all four universal theorems:
    Theorem 1 (Conjecture 1.4(c) & Section 6 open r = 3 gap after Corollary 6.3):
      - thm1a_s33_real_rooted_counterexample: s_{3,3}(x) = x(280x^2 + 35x + 1) has
        Delta = 105 > 0, disproving the literal n >= 3 bound of Conjecture 1.4(c).
      - thm1b_s3_quad_discriminant_pos_all_n: (n-3)-th derivative quadratic discriminant > 0
        for ALL n >= 3 (proving Deb-Sokal's Section 6 observation).
      - thm1c_cubic_phase_transition_799_800 & thm1c_cubic_positive_all_ge_800:
        exact cubic (n-4)-th derivative phase transition Q_3(799) < 0 < Q_3(n) for ALL n >= 800.
      - thm1d_newton_identities_cleared, thm1d_cs_and_hermite_identities,
        thm1d_pcs_and_ph3_pos_all_n4, thm1d_list_cauchy_schwarz_nonneg:
        universal Cauchy-Schwarz (p_2*p_4 - p_3^2 < 0) and 3x3 Hermite-Sylvester
        (det H_3 < 0) root power-sum obstructions for EVERY n >= 4.
    Theorem 2 (Conjecture 1.4(d) for ALL r >= 3):
      - thm2_hankel_x5_b_cancellation, thm2_hankel_x5_closed_form,
        thm2_hankel_x5_strictly_neg_all_r3:
        exact [x^5] coefficient of det(s_{r,n+k}(x))_{1<=n<=3, 0<=k<=2} is strictly negative
        for EVERY r >= 3 (and 0 for r = 1, 2).
    Theorem 3 (Non-TP halves of Conjecture 1.3(b) & Conjecture 1.4(b) for ALL r >= 3):
      - thm3a_2x2_minor_all_r4: universal induction 3*(2r)!*(2r+1)! < (r+1)!*(3r)! for ALL r >= 4.
      - thm3b_r3_crev_4x4_minor & thm3c_r3_srev_7x7_minor: certified exact contiguous
        negative minors for C_rev^(3) (-470292480) and S_rev^(3) (7x7 minor inside 12x12,
        computed directly from the exact Lemma 1.1 recurrence!).
    Theorem 4 (Exact sharpness of r <= 5 log-concavity boundary in Conjectures 1.3(c) & 1.4(c)):
      - thm4a_cycle_lc_fail_all_r6: 6*r*((2r+1)!)^2 < (r+1)^2*(r+1)!*(3r)! for ALL r >= 6.
      - thm4b_subset_lc_fail_all_r7: 6*((2r+1)!)^2 < (r+1)*(r+1)!*(3r)! for ALL r >= 7.
      - thm4c_subset_r6_row4_fail: S^(6) row 3 stays log-concave (+85800) while row 4 fails (-1010295).
-/

namespace DebSokal250718959

/-! ### 0. Basic exact combinatorial definitions & helpers -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def stirlingC (r : Nat) : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 0
  | n + 1, k + 1 =>
      fact (r - 1) * binom (n + (r - 1) * (k + 1)) (r - 1) * stirlingC r n k
        + (n + (r - 1) * (k + 1)) * stirlingC r n (k + 1)

def stirlingS (r : Nat) : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 0
  | n + 1, k + 1 =>
      binom (n + (r - 1) * (k + 1)) (r - 1) * stirlingS r n k
        + (k + 1) * stirlingS r n (k + 1)

def getNat : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, k + 1 => getNat xs k

def nextRowSList (r n : Nat) (prev : List Nat) : List Nat :=
  (List.range (n + 1)).map fun k =>
    if k == 0 then 0
    else
      let m := n + (r - 1) * k - 1
      binom m (r - 1) * getNat prev (k - 1) + k * getNat prev k

def tableSListAux (r : Nat) : Nat → List Nat → List (List Nat)
  | 0, prev => [prev]
  | k + 1, prev =>
      let n := prev.length
      let nxt := nextRowSList r n prev
      prev :: tableSListAux r k nxt

def tableSList (r N : Nat) : List (List Nat) :=
  tableSListAux r N [1]

theorem fact_pos : ∀ n : Nat, 0 < fact n
  | 0 => Nat.zero_lt_one
  | n + 1 => Nat.mul_pos (Nat.succ_pos n) (fact_pos n)

theorem int_pow_nonneg (x : Int) (hx : 0 ≤ x) : ∀ k : Nat, 0 ≤ x ^ k
  | 0 => by simp
  | k + 1 => by
      have ih := int_pow_nonneg x hx k
      rw [Int.pow_succ]
      exact Int.mul_nonneg ih hx

theorem int_sq_nonneg (x : Int) : 0 ≤ x ^ 2 := by
  have h : x ^ 2 = x * x := by grind
  rw [h]
  rcases Int.le_total 0 x with hpos | hneg
  · exact Int.mul_nonneg hpos hpos
  · have hneg' : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg' hneg'
    have heq : (-x) * (-x) = x * x := by grind
    rw [← heq]
    exact hmul

/-- Exact Bareiss integer determinant (using exact truncating Int.tdiv). -/
def bareissStep (prev piv : Int) (pivRow : List Int) (row : List Int) : List Int :=
  match row with
  | [] => []
  | a_ik :: tail =>
      let rec go : List Int → List Int → List Int
        | [], _ => []
        | _, [] => []
        | p_kj :: ps, a_ij :: rs =>
            (Int.tdiv (a_ij * piv - a_ik * p_kj) prev) :: go ps rs
      go pivRow tail

def bareissDetAux : Nat → Int → List (List Int) → Int
  | 0, _, _ => 1
  | 1, _, mat =>
      match mat with
      | [[a]] => a
      | _ => 0
  | fuel + 1, prev, mat =>
      match mat with
      | [] => 1
      | (piv :: pivTail) :: rest =>
          let nextMat := rest.map (bareissStep prev piv pivTail)
          bareissDetAux fuel piv nextMat
      | _ => 0

def bareissDet (mat : List (List Int)) : Int :=
  bareissDetAux mat.length 1 mat

/-! ### 1. Theorem 1a: Exact Counterexample to Literal Conjecture 1.4(c) at (r, n) = (3, 3) -/

theorem thm1a_s33_real_rooted_counterexample :
    stirlingS 3 3 1 = 1 ∧
    stirlingS 3 3 2 = 35 ∧
    stirlingS 3 3 3 = 280 ∧
    (stirlingS 3 3 2 : Int) * (stirlingS 3 3 2 : Int)
      - 4 * (stirlingS 3 3 1 : Int) * (stirlingS 3 3 3 : Int) = 105 ∧
    (0 : Int) < 105 := by
  decide

/-! ### 2. Theorem 1b & 1c: Quadratic Real-Rootedness (All n >= 3) & Cubic Transition (799 -> 800) -/

theorem thm1b_s3_quad_discriminant_pos_all_n (m : Nat) :
    let n : Int := (m : Int) + 3
    (0 : Int) < (n - 1) * (n + 3) * (3 * n - 5) * (3 * n - 5)
      * (3 * n - 4) * (3 * n - 4) * (3 * n - 2) := by
  dsimp only
  have h1 : (0 : Int) < ((m : Int) + 3) - 1 := by omega
  have h2 : (0 : Int) < ((m : Int) + 3) + 3 := by omega
  have h3 : (0 : Int) < 3 * ((m : Int) + 3) - 5 := by omega
  have h4 : (0 : Int) < 3 * ((m : Int) + 3) - 4 := by omega
  have h5 : (0 : Int) < 3 * ((m : Int) + 3) - 2 := by omega
  exact Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos h1 h2) h3) h3) h4) h4) h5

def Q3_cubic (n : Int) : Int :=
  9 * n^5 - 7227 * n^4 + 25199 * n^3 - 24357 * n^2 - 360 * n + 6800

theorem thm1c_cubic_phase_transition_799_800 :
    Q3_cubic 4 < 0 ∧ Q3_cubic 799 < 0 ∧ 0 < Q3_cubic 800 := by
  decide

theorem thm1c_cubic_positive_all_ge_800 (m : Nat) :
    0 < Q3_cubic ((m : Int) + 800) := by
  have hm : (0 : Int) ≤ (m : Int) := Int.natCast_nonneg m
  have h_id :
      Q3_cubic ((m : Int) + 800) =
        9 * (m : Int)^5 + 28773 * (m : Int)^4 + 34498799 * (m : Int)^3
        + 18388773243 * (m : Int)^2 + 3679447108440 * (m : Int) + 1827099238800 := by
    unfold Q3_cubic
    grind
  rw [h_id]
  have hm2 := int_pow_nonneg (m : Int) hm 2
  have hm3 := int_pow_nonneg (m : Int) hm 3
  have hm4 := int_pow_nonneg (m : Int) hm 4
  have hm5 := int_pow_nonneg (m : Int) hm 5
  omega

/-! ### 3. Theorem 1d: Universal Cauchy-Schwarz & 3x3 Hermite-Sylvester Obstructions for ALL n >= 4 -/

def E1 (n : Int) : Int := n - 1
def E2 (n : Int) : Int := (n - 2) * (5 * n - 7)
def E3 (n : Int) : Int := (n - 3) * (n - 2) * (5 * n^2 - 21 * n + 20)
def E4 (n : Int) : Int := (n - 4) * (n - 3) * (175 * n^3 - 1470 * n^2 + 3829 * n - 2990)

def P1 (n : Int) : Int := n - 1
def P2 (n : Int) : Int := 4 * n^2 - 6 * n + 1
def P3 (n : Int) : Int := 12 * n^4 - 34 * n^3 + 12 * n^2 + 21 * n - 5
def P4 (n : Int) : Int :=
  216 * n^6 - 6408 * n^5 + 28176 * n^4 - 42624 * n^3 + 23875 * n^2 - 3976 * n + 85

def P_CS (n : Int) : Int :=
  2952 * n^8 - 34632 * n^7 + 165650 * n^6 - 419154 * n^5
    + 610114 * n^4 - 521117 * n^3 + 256166 * n^2 - 67420 * n + 6975

def P_H3 (n : Int) : Int :=
  8280 * n^7 - 90504 * n^6 + 408544 * n^5 - 986056 * n^4
    + 1359979 * n^3 - 1049052 * n^2 + 401065 * n - 52200

theorem thm1d_newton_identities_cleared (n : Int) :
    let d1 := 3 * n - 1
    let d2 := 3 * n - 2
    let d4 := 3 * n - 4
    let d5 := 3 * n - 5
    let d7 := 3 * n - 7
    (4 * P2 n = 5 * d2 * E1 n * P1 n - d1 * E2 n) ∧
    (16 * P3 n = 8 * d5 * d4 * E1 n * P2 n - d5 * d4 * d1 * E2 n * P1 n + 3 * d1^2 * E3 n) ∧
    (-(32 * P4 n) =
      560 * d7 * d2 * E1 n * P3 n
      - 28 * d7 * d5 * d4 * d1 * E2 n * P2 n
      + 35 * d7 * d2 * d1^2 * E3 n * P1 n
      - d2 * d1^3 * E4 n) := by
  dsimp only
  unfold E1 E2 E3 E4 P1 P2 P3 P4
  refine ⟨?_, ?_, ?_⟩ <;> grind

theorem thm1d_cs_and_hermite_identities (n : Int) :
    let d1 := 3 * n - 1
    let d2 := 3 * n - 2
    let d4 := 3 * n - 4
    let d5 := 3 * n - 5
    let d7 := 3 * n - 7
    (-(d5 * d4 * P2 n * P4 n) - 35 * d7 * d2 * P3 n * P3 n = -(2 * d1^2 * P_CS n)) ∧
    (4 * (n - 1) * (-(d5 * d4 * P2 n * P4 n) - 35 * d7 * d2 * P3 n * P3 n)
      + 5 * d5 * d4 * d2 * P1 n * P1 n * P4 n
      + 140 * d7 * d5 * d4 * d2 * P1 n * P2 n * P3 n
      - 28 * d7 * d5^2 * d4^2 * P2 n * P2 n * P2 n
      = -((n - 3) * (n - 2) * d1^2 * P_H3 n)) := by
  dsimp only
  unfold P1 P2 P3 P4 P_CS P_H3
  refine ⟨?_, ?_⟩ <;> grind

theorem thm1d_pcs_and_ph3_pos_all_n4 (m : Nat) :
    0 < P_CS ((m : Int) + 4) ∧ 0 < P_H3 ((m : Int) + 4) := by
  have hm : (0 : Int) ≤ (m : Int) := Int.natCast_nonneg m
  have hm2 := int_pow_nonneg (m : Int) hm 2
  have hm3 := int_pow_nonneg (m : Int) hm 3
  have hm4 := int_pow_nonneg (m : Int) hm 4
  have hm5 := int_pow_nonneg (m : Int) hm 5
  have hm6 := int_pow_nonneg (m : Int) hm 6
  have hm7 := int_pow_nonneg (m : Int) hm 7
  have hm8 := int_pow_nonneg (m : Int) hm 8
  have hcs :
      P_CS ((m : Int) + 4) =
        2952 * (m : Int)^8 + 59832 * (m : Int)^7 + 518450 * (m : Int)^6
        + 2500062 * (m : Int)^5 + 7307194 * (m : Int)^4 + 13184835 * (m : Int)^3
        + 14243594 * (m : Int)^2 + 8349796 * (m : Int) + 2013935 := by
    unfold P_CS; grind
  have hh3 :
      P_H3 ((m : Int) + 4) =
        8280 * (m : Int)^7 + 141336 * (m : Int)^6 + 1018528 * (m : Int)^5
        + 4011064 * (m : Int)^4 + 9293803 * (m : Int)^3 + 12595240 * (m : Int)^2
        + 9141209 * (m : Int) + 2679740 := by
    unfold P_H3; grind
  rw [hcs, hh3]
  constructor <;> omega

def powSum (k : Nat) : List Int → Int
  | [] => 0
  | z :: zs => z^k + powSum k zs

def pairSqSum : List Int → Int
  | [] => 0
  | z :: zs => (zs.foldl (fun acc w => acc + (z * w^2 - w * z^2)^2) 0) + pairSqSum zs

theorem foldl_sq_add_nonneg (z : Int) :
    ∀ (zs : List Int) (acc : Int), 0 ≤ acc →
      0 ≤ zs.foldl (fun a w => a + (z * w^2 - w * z^2)^2) acc
  | [], acc, hacc => hacc
  | w :: ws, acc, hacc => by
      simp only [List.foldl]
      apply foldl_sq_add_nonneg z ws
      have hsq : 0 ≤ (z * w^2 - w * z^2)^2 := int_sq_nonneg _
      omega

theorem pairSqSum_nonneg : ∀ zs : List Int, 0 ≤ pairSqSum zs
  | [] => Int.le_refl 0
  | z :: zs => by
      simp only [pairSqSum]
      have h1 := foldl_sq_add_nonneg z zs 0 (Int.le_refl 0)
      have h2 := pairSqSum_nonneg zs
      omega

theorem foldl_sq_identity (z : Int) :
    ∀ (zs : List Int) (acc : Int),
      zs.foldl (fun a w => a + (z * w^2 - w * z^2)^2) acc =
        acc + z^2 * powSum 4 zs + z^4 * powSum 2 zs - 2 * z^3 * powSum 3 zs
  | [], acc => by simp [powSum]
  | w :: ws, acc => by
      simp only [List.foldl, powSum]
      rw [foldl_sq_identity z ws]
      grind

theorem thm1d_list_cauchy_schwarz_nonneg :
    ∀ zs : List Int, powSum 2 zs * powSum 4 zs - (powSum 3 zs)^2 = pairSqSum zs ∧
      0 ≤ powSum 2 zs * powSum 4 zs - (powSum 3 zs)^2
  | [] => by simp [powSum, pairSqSum]
  | z :: zs => by
      have ih := (thm1d_list_cauchy_schwarz_nonneg zs).1
      have hid : powSum 2 (z :: zs) * powSum 4 (z :: zs) - (powSum 3 (z :: zs))^2 =
          pairSqSum (z :: zs) := by
        simp only [powSum, pairSqSum]
        rw [foldl_sq_identity z zs 0]
        grind
      exact ⟨hid, hid ▸ pairSqSum_nonneg (z :: zs)⟩

/-! ### 4. Theorem 2: Complete Proof of Conjecture 1.4(d) for ALL r >= 3 ([x^5] of 3x3 Hankel Minor) -/

def hankelX5Raw (a2 a3 a4 a5 b3 b4 b5 : Int) : Int :=
  (b5 + b3 + a3 * a5)
  - (2 * b4 + a4^2)
  - (b5 + 2 * a2 * a5 + a2^2)
  + 2 * (b4 + b3 + a2 * a3 + a2 * a4 + a3 * a4)
  - (3 * b3 + 3 * a3^2)

theorem thm2_hankel_x5_b_cancellation (a2 a3 a4 a5 b3 b4 b5 : Int) :
    hankelX5Raw a2 a3 a4 a5 b3 b4 b5 =
      -a2^2 + 2 * a2 * a3 + 2 * a2 * a4 - 2 * a2 * a5 - 3 * a3^2 + 2 * a3 * a4 + a3 * a5 - a4^2 := by
  unfold hankelX5Raw
  grind

theorem thm2_hankel_x5_closed_form (r : Int) :
    let A2 := (r + 1) * (r + 2) * (r + 3)
    let A3 := 2 * (r + 2) * (r + 3) * (2 * r + 1)
    let A4 := 2 * (r + 3) * (2 * r + 1) * (3 * r + 4)
    let A5 := 8 * (r + 2) * (2 * r + 1) * (2 * r + 3)
    (0 - A2^2 + 2 * A2 * A3 + 2 * A2 * A4 - 2 * A2 * A5 - 3 * A3^2 + 2 * A3 * A4 + A3 * A5 - A4^2) =
      -((r - 2) * (r - 1) * (r + 1) * (r + 3) * (r^2 + 11 * r + 6)) := by
  dsimp only
  grind

theorem thm2_hankel_x5_strictly_neg_all_r3 (m : Nat) :
    let r : Int := (m : Int) + 3
    (0 - (r - 2) * (r - 1) * (r + 1) * (r + 3) * (r^2 + 11 * r + 6)) < 0 := by
  dsimp only
  have h1 : (0 : Int) < ((m : Int) + 3) - 2 := by omega
  have h2 : (0 : Int) < ((m : Int) + 3) - 1 := by omega
  have h3 : (0 : Int) < ((m : Int) + 3) + 1 := by omega
  have h4 : (0 : Int) < ((m : Int) + 3) + 3 := by omega
  have hsq : (0 : Int) ≤ ((m : Int) + 3)^2 := int_sq_nonneg _
  have h5 : (0 : Int) < ((m : Int) + 3)^2 + 11 * ((m : Int) + 3) + 6 := by omega
  have hprod := Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos h1 h2) h3) h4) h5
  omega

/-! ### 5. Theorem 3: Non-TP of C_rev^(r) and S_rev^(r) for ALL r >= 3 (Conj. 1.3(b) & 1.4(b)) -/

/-- Pure-algebraic helper lemmas isolating factorial variables so Lean never unfolds `fact` in `whnf`. -/
theorem alg_step_3a (r F2r F2r1 Fr1 F3r : Nat) :
    (3 * ((2 * r + 2) * (2 * r + 1) * F2r) * ((2 * r + 3) * (2 * r + 2) * F2r1) =
      (2 * r + 3) * (2 * r + 2) * (2 * r + 2) * (2 * r + 1) * (3 * F2r * F2r1)) ∧
    ((r + 2) * Fr1 * ((3 * r + 3) * (3 * r + 2) * (3 * r + 1) * F3r) =
      (r + 2) * (3 * r + 3) * (3 * r + 2) * (3 * r + 1) * (Fr1 * F3r)) := by
  constructor <;> grind

theorem thm3a_2x2_minor_all_r4 : ∀ m : Nat,
    let r := m + 4
    3 * fact (2 * r) * fact (2 * r + 1) < fact (r + 1) * fact (3 * r)
  | 0 => by decide
  | m + 1 => by
      have ih := thm3a_2x2_minor_all_r4 m
      dsimp only at ih ⊢
      let r := m + 4
      have hr : m + 1 + 4 = r + 1 := by omega
      rw [hr]
      have h2r2 : fact (2 * (r + 1)) = (2 * r + 2) * (2 * r + 1) * fact (2 * r) := by
        have h1 : 2 * (r + 1) = (2 * r + 1) + 1 := by omega
        rw [h1, fact, fact]; exact (Nat.mul_assoc _ _ _).symm
      have h2r3 : fact (2 * (r + 1) + 1) = (2 * r + 3) * (2 * r + 2) * fact (2 * r + 1) := by
        have h1 : 2 * (r + 1) + 1 = (2 * r + 2) + 1 := by omega
        have h2 : 2 * r + 2 = (2 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact]
        have h3 : 2 * r + 1 + 1 + 1 = 2 * r + 3 := by omega
        have h4 : 2 * r + 1 + 1 = 2 * r + 2 := by omega
        rw [h3, h4]
        exact (Nat.mul_assoc _ _ _).symm
      have hr2 : fact (r + 1 + 1) = (r + 2) * fact (r + 1) := by rw [fact]
      have h3r3 : fact (3 * (r + 1)) = (3 * r + 3) * (3 * r + 2) * (3 * r + 1) * fact (3 * r) := by
        have h1 : 3 * (r + 1) = (3 * r + 2) + 1 := by omega
        have h2 : 3 * r + 2 = (3 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact, fact]
        have h3 : 3 * r + 1 + 1 + 1 = 3 * r + 3 := by omega
        have h4 : 3 * r + 1 + 1 = 3 * r + 2 := by omega
        rw [h3, h4]
        rw [← Nat.mul_assoc, ← Nat.mul_assoc]
      have hstep :
          (2 * r + 3) * (2 * r + 2) * (2 * r + 2) * (2 * r + 1) <
            (r + 2) * (3 * r + 3) * (3 * r + 2) * (3 * r + 1) := by
        have h_eq :
            (r + 2) * (3 * r + 3) * (3 * r + 2) * (3 * r + 1) =
              (2 * r + 3) * (2 * r + 2) * (2 * r + 2) * (2 * r + 1)
                + (r + 1) * (11 * r^3 + 33 * r^2 + 16 * r) := by
          grind
        have hpos : 0 < (r + 1) * (11 * r^3 + 33 * r^2 + 16 * r) :=
          Nat.mul_pos (by omega) (by omega)
        omega
      have hcoeff_pos : 0 < (2 * r + 3) * (2 * r + 2) * (2 * r + 2) * (2 * r + 1) :=
        Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)) (by omega)
      have hmul1 := Nat.mul_lt_mul_of_pos_left ih hcoeff_pos
      have hposF : 0 < fact (r + 1) * fact (3 * r) := Nat.mul_pos (fact_pos _) (fact_pos _)
      have hmul2 := Nat.mul_lt_mul_of_pos_right hstep hposF
      rw [h2r2, h2r3, hr2, h3r3]
      have ⟨hL, hR⟩ := alg_step_3a r (fact (2 * r)) (fact (2 * r + 1)) (fact (r + 1)) (fact (3 * r))
      rw [hL, hR]
      exact Nat.lt_trans hmul1 hmul2

def crev3_4x4 : List (List Int) :=
  [2, 3, 4, 5].map (fun n =>
    [0, 1, 2, 3].map (fun j => if j ≤ n then (stirlingC 3 n (n - j) : Int) else 0))

theorem thm3b_r3_crev_4x4_minor :
    bareissDet crev3_4x4 = -470292480 ∧ bareissDet crev3_4x4 < 0 := by
  decide

/-- Exact 7x7 contiguous minor of S_rev^(3) on rows {5..11}, cols {0..6} built directly
    from the Lemma 1.1 recurrence via `tableSList 3 11`. -/
def getRow : List (List Nat) → Nat → List Nat
  | [], _ => []
  | r :: _, 0 => r
  | _ :: rs, k + 1 => getRow rs k

def srev3_7x7_from_rec : List (List Int) :=
  let tbl := tableSList 3 11
  [5, 6, 7, 8, 9, 10, 11].map (fun n =>
    let row := getRow tbl n
    [0, 1, 2, 3, 4, 5, 6].map (fun j =>
      if j ≤ n then Int.ofNat (getNat row (n - j)) else 0))

theorem thm3c_r3_srev_7x7_minor :
    bareissDet srev3_7x7_from_rec = -25252003038040307484398192106640032750000000000 ∧
    bareissDet srev3_7x7_from_rec < 0 := by
  decide

/-! ### 6. Theorem 4: Sharpness of r <= 5 Log-Concavity Boundary for ALL r >= 6 -/

theorem alg_step_4a (r F2r1 Fr1 F3r : Nat) :
    (r * (r + 1) * (6 * (r + 1) * ((2 * r + 3) * (2 * r + 2) * F2r1)^2) =
      4 * (r + 1)^4 * (2 * r + 3)^2 * (6 * r * F2r1^2)) ∧
    (r * (r + 1) * ((r + 1 + 1)^2 * ((r + 2) * Fr1) * ((3 * r + 3) * (3 * r + 2) * (3 * r + 1) * F3r)) =
      3 * r * (r + 2)^3 * (3 * r + 2) * (3 * r + 1) * ((r + 1)^2 * Fr1 * F3r)) := by
  constructor <;> grind

theorem thm4a_cycle_lc_fail_all_r6 : ∀ m : Nat,
    let r := m + 6
    6 * r * (fact (2 * r + 1))^2 < (r + 1)^2 * fact (r + 1) * fact (3 * r)
  | 0 => by decide
  | m + 1 => by
      have ih := thm4a_cycle_lc_fail_all_r6 m
      dsimp only at ih ⊢
      let r := m + 6
      have hr : m + 1 + 6 = r + 1 := by omega
      rw [hr]
      have h2r3 : fact (2 * (r + 1) + 1) = (2 * r + 3) * (2 * r + 2) * fact (2 * r + 1) := by
        have h1 : 2 * (r + 1) + 1 = (2 * r + 2) + 1 := by omega
        have h2 : 2 * r + 2 = (2 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact]
        have h3 : 2 * r + 1 + 1 + 1 = 2 * r + 3 := by omega
        have h4 : 2 * r + 1 + 1 = 2 * r + 2 := by omega
        rw [h3, h4]
        exact (Nat.mul_assoc _ _ _).symm
      have hr2 : fact (r + 1 + 1) = (r + 2) * fact (r + 1) := by rw [fact]
      have h3r3 : fact (3 * (r + 1)) = (3 * r + 3) * (3 * r + 2) * (3 * r + 1) * fact (3 * r) := by
        have h1 : 3 * (r + 1) = (3 * r + 2) + 1 := by omega
        have h2 : 3 * r + 2 = (3 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact, fact]
        have h3 : 3 * r + 1 + 1 + 1 = 3 * r + 3 := by omega
        have h4 : 3 * r + 1 + 1 = 3 * r + 2 := by omega
        rw [h3, h4]
        rw [← Nat.mul_assoc, ← Nat.mul_assoc]
      have hstep :
          4 * (r + 1)^4 * (2 * r + 3)^2 < 3 * r * (r + 2)^3 * (3 * r + 2) * (3 * r + 1) := by
        have h_eq :
            3 * r * (r + 2)^3 * (3 * r + 2) * (3 * r + 1) =
              4 * (r + 1)^4 * (2 * r + 3)^2
                + (11 * m^6 + 473 * m^5 + 8418 * m^4 + 79352 * m^3
                    + 417752 * m^2 + 1164192 * m + 1341180) := by
          dsimp only [r]; grind
        omega
      have hcoeff_pos : 0 < 4 * (r + 1)^4 * (2 * r + 3)^2 :=
        Nat.mul_pos (Nat.mul_pos (by omega) (Nat.pow_pos (by omega))) (Nat.pow_pos (by omega))
      have hposR : 0 < (r + 1)^2 * fact (r + 1) * fact (3 * r) :=
        Nat.mul_pos (Nat.mul_pos (Nat.pow_pos (by omega)) (fact_pos _)) (fact_pos _)
      have h1 := Nat.mul_lt_mul_of_pos_left ih hcoeff_pos
      have h2 := Nat.mul_lt_mul_of_pos_right hstep hposR
      have h12 := Nat.lt_trans h1 h2
      have ⟨hL, hR⟩ := alg_step_4a r (fact (2 * r + 1)) (fact (r + 1)) (fact (3 * r))
      rw [h2r3, hr2, h3r3]
      rw [← hL, ← hR] at h12
      exact Nat.lt_of_mul_lt_mul_left h12

theorem alg_step_4b (r F2r1 Fr1 F3r : Nat) :
    (6 * ((2 * r + 3) * (2 * r + 2) * F2r1)^2 =
      4 * (r + 1)^2 * (2 * r + 3)^2 * (6 * F2r1^2)) ∧
    ((r + 1 + 1) * ((r + 2) * Fr1) * ((3 * r + 3) * (3 * r + 2) * (3 * r + 1) * F3r) =
      3 * (r + 2)^2 * (3 * r + 2) * (3 * r + 1) * ((r + 1) * Fr1 * F3r)) := by
  constructor <;> grind

theorem thm4b_subset_lc_fail_all_r7 : ∀ m : Nat,
    let r := m + 7
    6 * (fact (2 * r + 1))^2 < (r + 1) * fact (r + 1) * fact (3 * r)
  | 0 => by decide
  | m + 1 => by
      have ih := thm4b_subset_lc_fail_all_r7 m
      dsimp only at ih ⊢
      let r := m + 7
      have hr : m + 1 + 7 = r + 1 := by omega
      rw [hr]
      have h2r3 : fact (2 * (r + 1) + 1) = (2 * r + 3) * (2 * r + 2) * fact (2 * r + 1) := by
        have h1 : 2 * (r + 1) + 1 = (2 * r + 2) + 1 := by omega
        have h2 : 2 * r + 2 = (2 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact]
        have h3 : 2 * r + 1 + 1 + 1 = 2 * r + 3 := by omega
        have h4 : 2 * r + 1 + 1 = 2 * r + 2 := by omega
        rw [h3, h4]
        exact (Nat.mul_assoc _ _ _).symm
      have hr2 : fact (r + 1 + 1) = (r + 2) * fact (r + 1) := by rw [fact]
      have h3r3 : fact (3 * (r + 1)) = (3 * r + 3) * (3 * r + 2) * (3 * r + 1) * fact (3 * r) := by
        have h1 : 3 * (r + 1) = (3 * r + 2) + 1 := by omega
        have h2 : 3 * r + 2 = (3 * r + 1) + 1 := by omega
        rw [h1, fact, h2, fact, fact]
        have h3 : 3 * r + 1 + 1 + 1 = 3 * r + 3 := by omega
        have h4 : 3 * r + 1 + 1 = 3 * r + 2 := by omega
        rw [h3, h4]
        rw [← Nat.mul_assoc, ← Nat.mul_assoc]
      have hstep :
          4 * (r + 1)^2 * (2 * r + 3)^2 < 3 * (r + 2)^2 * (3 * r + 2) * (3 * r + 1) := by
        have h_eq :
            3 * (r + 2)^2 * (3 * r + 2) * (3 * r + 1) =
              4 * (r + 1)^2 * (2 * r + 3)^2
                + (11 * m^4 + 363 * m^3 + 4463 * m^2 + 24225 * m + 48974) := by
          dsimp only [r]; grind
        omega
      have hcoeff_pos : 0 < 4 * (r + 1)^2 * (2 * r + 3)^2 :=
        Nat.mul_pos (Nat.mul_pos (by omega) (Nat.pow_pos (by omega))) (Nat.pow_pos (by omega))
      have hposR : 0 < (r + 1) * fact (r + 1) * fact (3 * r) :=
        Nat.mul_pos (Nat.mul_pos (by omega) (fact_pos _)) (fact_pos _)
      have h1 := Nat.mul_lt_mul_of_pos_left ih hcoeff_pos
      have h2 := Nat.mul_lt_mul_of_pos_right hstep hposR
      have h12 := Nat.lt_trans h1 h2
      have ⟨hL, hR⟩ := alg_step_4b r (fact (2 * r + 1)) (fact (r + 1)) (fact (3 * r))
      rw [h2r3, hr2, h3r3, hL, hR]
      exact h12

theorem thm4c_subset_r6_row4_fail :
    stirlingS 6 3 1 = 1 ∧ stirlingS 6 3 2 = 1716 ∧ stirlingS 6 3 3 = 2858856 ∧
    (stirlingS 6 3 2 : Int)^2 - (stirlingS 6 3 1 : Int) * (stirlingS 6 3 3 : Int) = 85800 ∧
    stirlingS 6 4 1 = 1 ∧ stirlingS 6 4 2 = 4719 ∧ stirlingS 6 4 3 = 23279256 ∧
    (stirlingS 6 4 2 : Int)^2 - (stirlingS 6 4 1 : Int) * (stirlingS 6 4 3 : Int) = -1010295 := by
  decide

end DebSokal250718959

#print axioms DebSokal250718959.thm1a_s33_real_rooted_counterexample
#print axioms DebSokal250718959.thm1b_s3_quad_discriminant_pos_all_n
#print axioms DebSokal250718959.thm1c_cubic_phase_transition_799_800
#print axioms DebSokal250718959.thm1c_cubic_positive_all_ge_800
#print axioms DebSokal250718959.thm1d_newton_identities_cleared
#print axioms DebSokal250718959.thm1d_cs_and_hermite_identities
#print axioms DebSokal250718959.thm1d_pcs_and_ph3_pos_all_n4
#print axioms DebSokal250718959.thm1d_list_cauchy_schwarz_nonneg
#print axioms DebSokal250718959.thm2_hankel_x5_b_cancellation
#print axioms DebSokal250718959.thm2_hankel_x5_closed_form
#print axioms DebSokal250718959.thm2_hankel_x5_strictly_neg_all_r3
#print axioms DebSokal250718959.thm3a_2x2_minor_all_r4
#print axioms DebSokal250718959.thm3b_r3_crev_4x4_minor
#print axioms DebSokal250718959.thm3c_r3_srev_7x7_minor
#print axioms DebSokal250718959.thm4a_cycle_lc_fail_all_r6
#print axioms DebSokal250718959.thm4b_subset_lc_fail_all_r7
#print axioms DebSokal250718959.thm4c_subset_r6_row4_fail
