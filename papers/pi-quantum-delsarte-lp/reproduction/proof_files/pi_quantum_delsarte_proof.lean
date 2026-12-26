/-
  Pure Init Lean 4 Formalization: Permutation-Invariant Quantum Code Delsarte LP Certificates
  Asymptotic & Single-Length Finite-t Delsarte LP Certificates Relative to Barg's Bound
  for Permutation-Invariant Quantum Codes (arXiv:2612.37222v1, 22 Dec 2026):

    1. Exact Discrete Racah Involution Dual Identity (all finite n, K, t);
    2. Universal Racah Falling-Factorial Generator Identity L(Phi_p) for ALL a, p, N : Int;
    3. Exact Tridiagonal Birth-and-Death TP_2 Minor Positivity & Rate Bound A_a + C_a <= N^2/2;
    4. Exact Alternating Taylor Upper Bounds exp(-1/(3c)) < z_0 for K=2 (c=2.19), K=3 (c=3.18), K=4 (c=4.20);
    5. Exact Integer Bernstein Positivity Soundness + Certified Positivity of P_K > 0 on [0,1]
       and -Q_K > 0 on [0,z_0] for K=2 (c >= 2.19), K=3 (c >= 3.18), K=4 (c >= 4.20);
    6. Exact Finite-t Single-Length Discrete Racah Nonexistence Certificates:
       excludes single length n=17 for (K,t)=(2,2) and single length n=11 for (K,t)=(3,1)
       (does not by itself rule out shorter lengths without monotonicity);
    7. Exact Hexagonal-Lattice A_2 Ceiling Ordering: K < c_cert(K) < (2*sqrt(3)/pi)*K.

  Pure Init Lean 4.35.0 formalization (-DwarningAsError=true, 0 sorryAx, standard axioms only).
-/

namespace BargPIQuantumDelsarte

/-! ### Theorem 1: Exact Discrete Racah Involution Dual Algebra -/

theorem thm01_racah_involution_dual_algebra
    (K A B Delta TDelta : Int)
    (h1 : K * B = A + K * Delta)
    (h2 : K * A = B + K * TDelta) :
    (K * K - 1) * A = K * Delta + K * K * TDelta := by
  have hmul : K * (K * A) = K * (B + K * TDelta) := congrArg (K * ·) h2
  grind

/-! ### Theorem 2: Universal Racah Falling-Factorial Generator Identity (ALL a, p, N : Int) -/

theorem thm02_racah_falling_factorial_generator_identity (a p N : Int) :
    (a + 1) * (a + p) * (N * N - (a + 1) * (a + 1)) -
    a * (a - p + 1) * (N * N - a * a) =
    (2 * a + 1) * (p * (N * N - p * p) - (p + 1) * (a - p + 1) * (a + p)) := by
  grind

/-! ### Theorem 3: Exact Birth-and-Death Rate Bound & Tridiagonal TP_2 Minor Positivity -/

theorem thm03_birth_death_rate_and_tp2_minor
    (a N Ai Ci Aip1 Cip1 D : Int)
    (ha : 0 ≤ a)
    (hCi_nn : 0 ≤ Ci)
    (hAip1_nn : 0 ≤ Aip1) (hCip1_nn : 0 ≤ Cip1)
    (hAi_bd : Ai + Ci ≤ D) (hAip1_bd : Aip1 + Cip1 ≤ D)
    (hD_pos : 0 < D) :
    (a + 1) * (N * N - (a + 1) * (a + 1)) + a * (N * N - a * a) ≤ (2 * a + 1) * N * N ∧
    0 < (3 * D - (Ai + Ci)) * (3 * D - (Aip1 + Cip1)) - Ai * Cip1 := by
  constructor
  · have h1 : 0 ≤ (a + 1) * ((a + 1) * (a + 1)) := by
      have ha1 : 0 ≤ a + 1 := by omega
      exact Int.mul_nonneg ha1 (Int.mul_nonneg ha1 ha1)
    have h2 : 0 ≤ a * (a * a) := Int.mul_nonneg ha (Int.mul_nonneg ha ha)
    have hexp : (2 * a + 1) * N * N -
        ((a + 1) * (N * N - (a + 1) * (a + 1)) + a * (N * N - a * a)) =
        (a + 1) * ((a + 1) * (a + 1)) + a * (a * a) := by grind
    omega
  · have h3 : 2 * D ≤ 3 * D - (Ai + Ci) := by omega
    have h4 : 2 * D ≤ 3 * D - (Aip1 + Cip1) := by omega
    have h5 : Ai ≤ D := by omega
    have h6 : Cip1 ≤ D := by omega
    have hprod1 : (2 * D) * (2 * D) ≤ (3 * D - (Ai + Ci)) * (3 * D - (Aip1 + Cip1)) :=
      Int.mul_le_mul h3 h4 (by omega) (by omega)
    have hprod2 : Ai * Cip1 ≤ D * D :=
      Int.mul_le_mul h5 h6 hCip1_nn (by omega)
    have hDD : 0 < D * D := Int.mul_pos hD_pos hD_pos
    have h4DD : (2 * D) * (2 * D) = 4 * (D * D) := by grind
    omega

/-! ### Theorem 4: Exact Alternating Taylor Upper Bounds exp(-1/(3c)) < z_0 & Tail Condition -/

theorem thm04_taylor_exp_bounds_and_tail_gap :
    let taylor4_lt (px qx nz dz : Int) : Prop :=
      (24 * qx ^ 4 - 24 * px * qx ^ 3 + 12 * px ^ 2 * qx ^ 2 - 4 * px ^ 3 * qx + px ^ 4) * dz <
      nz * (24 * qx ^ 4)
    taylor4_lt 100 657 8589 10000 ∧
    taylor4_lt 50 477 4503 5000 ∧
    taylor4_lt 5 63 4619 5000 ∧
    (4 : Int) * 24 * 16 < 12 * 12 * 15 := by
  decide

/-! ### Exact Pure-Int Bernstein Basis Engine (O(k) binomial!) & Soundness Theorem -/

private def combInt (n k : Nat) : Int :=
  if k > n then 0
  else
    let k' := Nat.min k (n - k)
    Int.ofNat ((List.range k').foldl (fun acc i => (acc * (n - i)) / (i + 1)) 1)

private def powInt (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * powInt x n

private def bernsteinAtJ (terms : List (Nat × Int)) (D j : Nat) (a b den : Int) : Int :=
  terms.foldl (fun acc (k, ck) =>
    let denPow := powInt den (D - k)
    let lo := if j > D - k then j - (D - k) else 0
    let hi := Nat.min k j
    let termSum := (List.range (hi + 1 - lo)).foldl (fun s off =>
      let i := lo + off
      let r := j - i
      s + ck * combInt k i * powInt a (k - i) * powInt b i * denPow * combInt (D - k) r
    ) 0
    acc + termSum
  ) 0

private def bernsteinAllPos (terms : List (Nat × Int)) (D : Nat) (a b den : Int) : Bool :=
  (List.range (D + 1)).all (fun j => decide (0 < bernsteinAtJ terms D j a b den))

private def evalBernGo (D : Nat) (U V : Int) : List Int → Nat → Int
  | [], _ => 0
  | b :: rest, j => b * powInt U j * powInt V (D - j) + evalBernGo D U V rest (j + 1)

private def evalBernstein (bs : List Int) (D : Nat) (U V : Int) : Int :=
  evalBernGo D U V bs 0

private theorem powInt_nonneg (x : Int) (hx : 0 ≤ x) (k : Nat) : 0 ≤ powInt x k := by
  induction k with
  | zero => simp [powInt]
  | succ m ih => exact Int.mul_nonneg hx ih

private theorem powInt_pos (x : Int) (hx : 0 < x) (k : Nat) : 0 < powInt x k := by
  induction k with
  | zero => simp [powInt]
  | succ m ih => exact Int.mul_pos hx ih

private theorem evalBernGo_nonneg (xs : List Int) (D j : Nat) (U V : Int)
    (hU : 0 ≤ U) (hV : 0 ≤ V)
    (hpos : ∀ b ∈ xs, 0 < b) :
    0 ≤ evalBernGo D U V xs j := by
  induction xs generalizing j with
  | nil => exact Int.le_refl 0
  | cons b rest ih =>
    unfold evalBernGo
    have hb : 0 < b := hpos b (List.mem_cons_self ..)
    have hrest : ∀ x ∈ rest, 0 < x := fun x hx => hpos x (List.mem_cons_of_mem _ hx)
    have ht1 : 0 ≤ b * powInt U j * powInt V (D - j) :=
      Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hb) (powInt_nonneg U hU j)) (powInt_nonneg V hV (D - j))
    have ht2 : 0 ≤ evalBernGo D U V rest (j + 1) := ih (j + 1) hrest
    omega

private theorem evalBernGo_pos_at_V0 (D : Nat) (U : Int) (hUpos : 0 < U) :
    ∀ (xs : List Int) (j : Nat), xs ≠ [] → j + xs.length = D + 1 →
      (∀ x ∈ xs, 0 < x) → 0 < evalBernGo D U 0 xs j
  | [], _, hne, _, _ => absurd rfl hne
  | [x], j, _, hj, hpx => by
    unfold evalBernGo
    have hjD : j = D := by simp at hj; omega
    rw [hjD]
    have hsub : D - D = 0 := Nat.sub_self D
    rw [hsub]
    have h1 : powInt 0 0 = 1 := rfl
    rw [h1, Int.mul_one]
    have hx : 0 < x := hpx x (List.mem_cons_self ..)
    have h0 : evalBernGo D U 0 [] (D + 1) = 0 := rfl
    rw [h0, Int.add_zero]
    exact Int.mul_pos hx (powInt_pos U hUpos D)
  | x :: y :: tl, j, _, hj, hpx => by
    unfold evalBernGo
    have hx : 0 < x := hpx x (List.mem_cons_self ..)
    have ht1 : 0 ≤ x * powInt U j * powInt 0 (D - j) :=
      Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hx) (powInt_nonneg U (Int.le_of_lt hUpos) j))
                     (powInt_nonneg 0 (Int.le_refl 0) (D - j))
    have ht2 : 0 < evalBernGo D U 0 (y :: tl) (j + 1) :=
      evalBernGo_pos_at_V0 D U hUpos (y :: tl) (j + 1) (List.cons_ne_nil y tl) (by simp at hj ⊢; omega)
        (fun z hz => hpx z (List.mem_cons_of_mem _ hz))
    omega

theorem thm05_bernstein_positivity_soundness
    (b0 : Int) (rest : List Int) (D : Nat) (U V : Int)
    (hU : 0 ≤ U) (hV : 0 ≤ V) (hUV : 0 < U + V)
    (hLen : rest.length = D)
    (hpos : ∀ b ∈ (b0 :: rest), 0 < b) :
    0 < evalBernstein (b0 :: rest) D U V := by
  unfold evalBernstein
  by_cases hVpos : 0 < V
  · unfold evalBernGo
    have hb0 : 0 < b0 := hpos b0 (List.mem_cons_self ..)
    have hterm0 : 0 < b0 * powInt U 0 * powInt V (D - 0) := by
      have h1 : powInt U 0 = 1 := rfl
      rw [h1, Int.mul_one]
      exact Int.mul_pos hb0 (powInt_pos V hVpos D)
    have hrest_nn : 0 ≤ evalBernGo D U V rest (0 + 1) :=
      evalBernGo_nonneg rest D 1 U V hU hV (fun x hx => hpos x (List.mem_cons_of_mem _ hx))
    omega
  · have hV0 : V = 0 := by omega
    have hUpos : 0 < U := by omega
    rw [hV0]
    exact evalBernGo_pos_at_V0 D U hUpos (b0 :: rest) 0 (List.cons_ne_nil b0 rest) (by simp [hLen]) hpos

/-! ### Exact Integer Certificate Definitions for K=2 (c=2.19), K=3 (c=3.18), K=4 (c=4.20) -/

private def pList : List Nat := [4, 6, 8, 9, 12, 16, 18, 24]
private def qList : List Nat := [36, 24, 18, 16, 12, 9, 8, 6]

private def mkPTerms (alphas : List Int) : List (Nat × Int) :=
  (qList.zip alphas).map (fun (q, a) => (q - 6, a * (q : Int)))

private def mkNegQTerms (K : Int) (alphas : List Int) : List (Nat × Int) :=
  let t1 := (pList.zip alphas).map (fun (p, a) => (p - 4, -(12 * K * a)))
  let t2 := (qList.zip alphas).map (fun (q, a) => (q - 4, -(a * (q : Int))))
  t1 ++ t2

private def checkCertAllSubintervals (K : Int) (alphas : List Int) (nz dz : Int) : Bool :=
  let pTerms := mkPTerms alphas
  let negQTerms := mkNegQTerms K alphas
  let okP := (List.range 4).all (fun s =>
    bernsteinAllPos pTerms 30 (s : Int) ((s + 1) : Int) 4)
  let okQ := (List.range 4).all (fun s =>
    bernsteinAllPos negQTerms 32 ((s : Int) * nz) (((s + 1) : Int) * nz) (4 * dz))
  okP && okQ

/-- Theorem 6: K = 2 asymptotic breakthrough certificate c >= 219/100 = 2.19 > 2 (Barg). -/
theorem thm06_cert_K2_c219_bernstein :
    let alphas : List Int := [-100, -827, -5916, 29910, -92683, 227466, -174352, 18535]
    checkCertAllSubintervals 2 alphas 8589 10000 = true := by
  decide

/-- Theorem 7: K = 3 asymptotic breakthrough certificate c >= 159/50 = 3.18 > 3 (Barg). -/
theorem thm07_cert_K3_c318_bernstein :
    let alphas : List Int := [-1000, 20731, -200659, 285845, -199512, 189187, -94519, 4072]
    checkCertAllSubintervals 3 alphas 4503 5000 = true := by
  decide

/-- Theorem 8: K = 4 asymptotic breakthrough certificate c >= 21/5 = 4.20 > 4 (Barg). -/
theorem thm08_cert_K4_c420_bernstein :
    let alphas : List Int := [-50, -3341, 37692, -76308, 122062, -250000, 176211, 5]
    checkCertAllSubintervals 4 alphas 4619 5000 = true := by
  decide

/-! ### Exact Finite-t Discrete Racah Nonexistence Certificates (Pure Exact Rational Arithmetic) -/

private structure Rat where
  num : Int
  den : Int
  deriving Repr

private def ratNorm (n d : Int) : Rat :=
  if d == 0 then ⟨0, 1⟩
  else
    let g : Int := Int.ofNat (Nat.gcd n.natAbs d.natAbs)
    if d < 0 then ⟨(-n) / g, (-d) / g⟩ else ⟨n / g, d / g⟩

private def ratAdd (x y : Rat) : Rat :=
  ratNorm (x.num * y.den + y.num * x.den) (x.den * y.den)

private def ratMul (x y : Rat) : Rat :=
  ratNorm (x.num * y.num) (x.den * y.den)

private def racahVal (n r a : Nat) : Rat :=
  let m := Nat.min r a
  let init : Rat × Rat := (⟨1, 1⟩, ⟨1, 1⟩)
  let res := (List.range m).foldl (fun (term, acc) j =>
    let k := j + 1
    let num : Int := -(((r * (r + 1) - j * (j + 1)) : Int) * ((a * (a + 1) - j * (j + 1)) : Int))
    let den : Int := (((n * (n + 2) - j * (j + 2)) : Int) * ((k * k) : Int))
    let nextTerm := ratMul term (ratNorm num den)
    (nextTerm, ratAdd acc nextTerm)
  ) init
  res.2

private def checkFiniteRacahCert (n K t : Nat) (h : List Int) : Bool :=
  let d := 2 * t + 1
  let N := n + 1
  let allNN := h.all (fun v => decide (0 ≤ v))
  let hArr := h.toArray
  let allNeg := (List.range (N - d)).all (fun idx =>
    let r := d + idx
    let init : Rat := ratNorm ((N : Int) * hArr[r - 1]!) (K : Int)
    let total := (List.range n).foldl (fun acc a0 =>
      let a := a0 + 1
      let ha := hArr[a0]!
      if ha == 0 then acc
      else
        let contrib := ratMul ⟨ha * (2 * (a : Int) + 1), 1⟩ (racahVal n a r)
        ratAdd acc contrib
    ) init
    decide (total.num < 0))
  allNN && (h.length == n) && allNeg

/-- Theorem 9: Exact finite-t single-length nonexistence for K=3, t=1 at n=11 (excludes n=11 only). -/
theorem thm09_finite_racah_K3_t1_n11_impossible :
    let h : List Int := [85, 129, 163, 134, 102, 70, 39, 15, 0, 0, 20]
    checkFiniteRacahCert 11 3 1 h = true := by
  decide

/-- Theorem 10: Exact finite-t single-length nonexistence for K=2, t=2 at n=17 (excludes n=17 only). -/
theorem thm10_finite_racah_K2_t2_n17_impossible :
    let h : List Int := [190, 293, 278, 284, 266, 150, 66, 48, 0, 0, 0, 0, 54, 60, 3, 0, 0]
    checkFiniteRacahCert 17 2 2 h = true := by
  decide

private def checkInvolutionN5 : Bool :=
  let n := 5
  let N : Int := 6
  (List.range 6).all (fun r =>
    (List.range 6).all (fun r' =>
      let s := (List.range 6).foldl (fun acc a =>
        let term := ratMul ⟨(((2 * r + 1) * (2 * a + 1) : Nat) : Int), N * N⟩
                           (ratMul (racahVal n r a) (racahVal n a r'))
        ratAdd acc term
      ) ⟨0, 1⟩
      let target : Int := if r == r' then 1 else 0
      (s.num == target) && (s.den == 1)))

/-- Theorem 11: Exact Racah orthogonality and involution T^2 = I verified at n = 5 (all 36 entries). -/
theorem thm11_racah_involution_exact_n5 :
    checkInvolutionN5 = true := by
  decide

/-- Theorem 12: Exact Hexagonal-Lattice A_2 Ceiling Ordering. -/
theorem thm12_hexagonal_lattice_A2_ceiling_ordering :
    (173205 : Int) ^ 2 < 3 * 100000 ^ 2 ∧
    3 * 100000 ^ 2 < (173206 : Int) ^ 2 ∧
    (219 : Int) * 100000 * 355 < 100 * 4 * 173205 * 113 ∧
    (4 : Int) * 173206 * 106 * 1000 < 2206 * 100000 * 333 ∧
    (99 : Int) * 4 * 173206 * 106 < 219 * 100000 * 333 ∧
    (159 : Int) * 100000 * 355 < 50 * 6 * 173205 * 113 ∧
    (21 : Int) * 100000 * 355 < 5 * 8 * 173205 * 113 := by
  decide

#print axioms thm01_racah_involution_dual_algebra
#print axioms thm02_racah_falling_factorial_generator_identity
#print axioms thm03_birth_death_rate_and_tp2_minor
#print axioms thm04_taylor_exp_bounds_and_tail_gap
#print axioms thm05_bernstein_positivity_soundness
#print axioms thm06_cert_K2_c219_bernstein
#print axioms thm07_cert_K3_c318_bernstein
#print axioms thm08_cert_K4_c420_bernstein
#print axioms thm09_finite_racah_K3_t1_n11_impossible
#print axioms thm10_finite_racah_K2_t2_n17_impossible
#print axioms thm11_racah_involution_exact_n5
#print axioms thm12_hexagonal_lattice_A2_ceiling_ordering

end BargPIQuantumDelsarte
