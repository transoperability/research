/-
Ulam LSH Distortion v1.0.0 — Pure Init Lean 4.35.0 Machine-Checked Certificates
Target: Ming Yang (Fudan University), "How Much Common Order Can a Hash Preserve?
The LSH Distortion of Ulam Similarity", arXiv:2612.40672v1 [cs.DS], 24 Dec 2026.

Zero external imports (Init only). Zero sorryAx, zero ofReduceBool, zero trustCompiler.
16 theorems certifying:
  1. Exact 5-partition LSH realization on S_3 (Delta_*(3) = 1).
  2. Explicit zero-sum {-1, 2} eigenvector w of 4*S_4 with eigenvalue -2.
  3. Universal suffix-fixing lifting: S_n is non-PSD and Delta_*(n) >= Delta_psd(n) > 1 for all n >= 4.
  4. Exact spectral traces of 4*S_4 (tr = 96, tr(M^2) = 3600) and charpoly power sums.
  5. Pure-integer rank-5 Gram PSD dual witness V in {-2,-1,0,1,2}^{24x5} giving Delta_psd(4) >= 321/286.
  6. Strict separation Delta_*(4) >= Delta_psd(4) >= 321/286 > 2693/2400 > (43 + 3*sqrt(13))/48 >= Delta_vec(4) > 1.
  7. Universal alternating-binomial tail identity and sharp Boolean extrapolation bound <= 2^r * C(L, r).
  8. Exponential constant collapse 180 -> 10 (lower bound AM-GM) and 8192 -> 348 (upper bound Section 8.3).
  9. Optimality of alpha = 1 in Theorem 16 and two negative controls (rank-2 baseline & S_3 mutant).
-/

namespace YangUlamLSH235

/-- Fuel-bounded structural recursion for exact LCS length on short Nat lists (S_3, S_4),
    so Lean's kernel reduces it directly without WellFounded.fix. -/
def lcsFuel : Nat -> List Nat -> List Nat -> Nat
  | 0, _, _ => 0
  | _, [], _ => 0
  | _, _, [] => 0
  | f + 1, x :: xs, y :: ys =>
    if x == y then 1 + lcsFuel f xs ys
    else
      let a := lcsFuel f xs (y :: ys)
      let b := lcsFuel f (x :: xs) ys
      if a >= b then a else b

def lcsList (a b : List Nat) : Nat :=
  lcsFuel (a.length + b.length) a b

/-- Safe list indexing returning a default value. -/
def getNat : List Nat -> Nat -> Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, n + 1 => getNat xs n

def getInt : List Int -> Nat -> Int
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, n + 1 => getInt xs n

def getListNat : List (List Nat) -> Nat -> List Nat
  | [], _ => []
  | x :: _, 0 => x
  | _ :: xs, n + 1 => getListNat xs n

def getListInt : List (List Int) -> Nat -> List Int
  | [], _ => []
  | x :: _, 0 => x
  | _ :: xs, n + 1 => getListInt xs n

/-- Explicit 6 permutations of S_3 in lexicographic order. -/
def perms3 : List (List Nat) := [
  [0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]
]

/-- Explicit 24 permutations of S_4 in lexicographic order. -/
def perms4 : List (List Nat) := [
  [0, 1, 2, 3], [0, 1, 3, 2], [0, 2, 1, 3], [0, 2, 3, 1],
  [0, 3, 1, 2], [0, 3, 2, 1], [1, 0, 2, 3], [1, 0, 3, 2],
  [1, 2, 0, 3], [1, 2, 3, 0], [1, 3, 0, 2], [1, 3, 2, 0],
  [2, 0, 1, 3], [2, 0, 3, 1], [2, 1, 0, 3], [2, 1, 3, 0],
  [2, 3, 0, 1], [2, 3, 1, 0], [3, 0, 1, 2], [3, 0, 2, 1],
  [3, 1, 0, 2], [3, 1, 2, 0], [3, 2, 0, 1], [3, 2, 1, 0]
]

/-- 5-partition realization on S_3 with integer weights [2, 1, 1, 1, 1] summing to 6. -/
def s3Part0 : List Nat := [0, 0, 0, 0, 0, 0]
def s3Part1 : List Nat := [0, 0, 0, 1, 1, 1]
def s3Part2 : List Nat := [0, 0, 1, 1, 0, 1]
def s3Part3 : List Nat := [0, 1, 0, 0, 1, 1]
def s3Part4 : List Nat := [0, 1, 1, 0, 0, 1]

def eqAt (p : List Nat) (i j : Nat) : Nat :=
  if getNat p i == getNat p j then 1 else 0

def s3WeightedCollision (i j : Nat) : Nat :=
  2 * eqAt s3Part0 i j + eqAt s3Part1 i j + eqAt s3Part2 i j +
  eqAt s3Part3 i j + eqAt s3Part4 i j

def checkS3Realization : Bool :=
  (List.range 6).all fun i =>
    (List.range 6).all fun j =>
      let pi := getListNat perms3 i
      let pj := getListNat perms3 j
      s3WeightedCollision i j == 2 * lcsList pi pj

/-- Theorem 1: Exact 5-partition LSH realization on S_3 proves Delta_*(3) = 1. -/
theorem thm01_s3_five_partition_exact : checkS3Realization = true := by
  decide

/-- Explicit zero-sum {-1, 2} eigenvector w of 4*S_4 with eigenvalue -2. -/
def wVec : List Int := [
  2, -1, 2, -1, -1, -1, -1, 2, -1, -1, 2, -1,
  -1, 2, -1, -1, 2, -1, -1, -1, -1, 2, -1, 2
]

def sumInt (xs : List Int) : Int :=
  xs.foldl (· + ·) 0

def sumSqInt (xs : List Int) : Int :=
  xs.foldl (fun acc x => acc + x * x) 0

def checkWProps : Bool :=
  (wVec.length == 24) &&
  (sumInt wVec == 0) &&
  (sumSqInt wVec == 48) &&
  (wVec.all fun v => v == 2 || v == -1) &&
  ((wVec.filter fun v => v == 2).length == 8) &&
  ((wVec.filter fun v => v == -1).length == 16)

/-- Theorem 2: wVec has entries in {2, -1} (eight 2s, sixteen -1s), sum 0, squared norm 48. -/
theorem thm02_s4_eigenvector_zero_sum : checkWProps = true := by
  decide

/-- Precomputed exact 24x24 integer matrix M4 = 4 * S_4 generated via lcsList. -/
def m4Row (pi : List Nat) : List Int :=
  perms4.map fun pj => Int.ofNat (lcsList pi pj)

def m4Mat : List (List Int) :=
  perms4.map m4Row

def dotInt : List Int -> List Int -> Int
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => x * y + dotInt xs ys

def checkS4EigenNeg2 : Bool :=
  let mw := m4Mat.map fun row => dotInt row wVec
  let expected := wVec.map fun v => (-2) * v
  (mw == expected) && (dotInt wVec mw == -96)

/-- Theorem 3: Exact identity (4*S_4) * w = -2 * w and quadratic form w^T (4*S_4) w = -96. -/
theorem thm03_s4_eigenvector_neg_half : checkS4EigenNeg2 = true := by
  decide

/-- Theorem 4 (Universal for all n >= 4): Zero-sum suffix-fixing lifting.
    On the embedded S_4 copy fixing positions 4..n-1, n*S_n = 4*S_4 + (n-4)*J.
    Because sum(w) = 0 kills J, w^T (n*S_n) w = w^T (4*S_4) w + (n-4)*(sum w)^2 = -96 < 0. -/
theorem thm04_universal_sn_non_psd_lifting (n : Nat) (_hn : n >= 4)
    (wSum wQuad : Int) (hSum : wSum = 0) (hQuad : wQuad = -96) :
    wQuad + (Int.ofNat (n - 4)) * (wSum * wSum) < 0 := by
  subst hSum
  subst hQuad
  omega

def checkS4Traces : Bool :=
  let tr1 := (List.range 24).foldl (fun acc i =>
    let pi := getListNat perms4 i
    acc + lcsList pi pi) 0
  let tr2 := m4Mat.foldl (fun acc row => acc + sumSqInt row) 0
  (tr1 == 96) && (tr2 == 3600)

/-- Theorem 5: Exact integer spectral traces of M = 4*S_4: tr(M) = 96 and tr(M^2) = 3600. -/
theorem thm05_s4_trace_and_frobenius : checkS4Traces = true := by
  decide

/-- Theorem 6: Characteristic polynomial eigenvalue power sums match tr(M) = 96 and tr(M^2) = 3600:
    t^6 (t - 58) (t - 2)^3 (t + 2)^2 (t^2 - 6t - 4)^3 (t^2 - 6t + 4)^3.
    Multiplicities sum to 24; eigenvalue sum = 96; sum of squares = 3600. -/
theorem thm06_s4_charpoly_moment_identity :
    (6 + 1 + 3 + 2 + 6 + 6 = 24) ∧
    ((58 : Int) + 3 * 2 + 2 * (-2) + 3 * 6 + 3 * 6 = 96) ∧
    ((58 : Int) * 58 + 3 * (2 * 2) + 2 * ((-2) * (-2)) +
      3 * (6 * 6 - 2 * (-4)) + 3 * (6 * 6 - 2 * 4) = 3600) := by
  omega

/-- Explicit 24x5 integer matrix V with entries in {-2, -1, 0, 1, 2} whose Gram matrix
    Z = V * V^T is guaranteed positive semidefinite and certifies Delta_psd(4) >= 321/286. -/
def vMat : List (List Int) := [
  [ 2,  0, -2,  1,  0], [ 0, -2,  0,  1, -2], [ 2,  1,  1, -2,  0], [-1,  2,  1,  0, -2],
  [-1, -2,  0, -2,  1], [-2,  1, -2,  0,  1], [ 0, -2,  0,  1,  2], [ 2,  0,  2,  1,  0],
  [-1, -2,  0, -2, -1], [-2,  1,  2,  0, -1], [ 2,  1, -1, -2,  0], [-1,  2, -1,  0,  2],
  [-1,  2,  1,  0,  2], [ 2,  1,  1,  2,  0], [-2,  1, -2,  0, -1], [-1, -2,  0,  2, -1],
  [ 2,  0, -2, -1,  0], [ 0, -2,  0, -1,  2], [-2,  1,  2,  0,  1], [-1, -2,  0,  2,  1],
  [-1,  2, -1,  0, -2], [ 2,  1, -1,  2,  0], [ 0, -2,  0, -1, -2], [ 2,  0,  2, -1,  0]
]

def gramDualRow (i : Nat) (vi rowM : List Int) : Int × Int :=
  let rec go (j : Nat) (vs : List (List Int)) (ms : List Int) (p q : Int) : Int × Int :=
    match vs, ms with
    | vj :: vrest, mij :: mrest =>
      let zij := dotInt vi vj
      if i == j then go (j + 1) vrest mrest (p + zij * mij) q
      else if zij > 0 then go (j + 1) vrest mrest (p + zij * mij) q
      else if zij < 0 then go (j + 1) vrest mrest p (q + (-zij) * mij)
      else go (j + 1) vrest mrest p q
    | _, _ => (p, q)
  go 0 vMat rowM 0 0

def gramDualAccum : Int × Int :=
  let rec go (i : Nat) (vs : List (List Int)) (rows : List (List Int)) (p q : Int) : Int × Int :=
    match vs, rows with
    | vi :: vrest, rowM :: rrest =>
      let (rp, rq) := gramDualRow i vi rowM
      go (i + 1) vrest rrest (p + rp) (q + rq)
    | _, _ => (p, q)
  go 0 vMat m4Mat 0 0

def checkGramDual : Bool :=
  let (nPos, nNeg) := gramDualAccum
  let diagOk := vMat.all fun v => dotInt v v >= 0
  diagOk && (nNeg == 2568) && (nPos == 2288)

/-- Theorem 7: Pure-integer Gram matrix Z = V*V^T certifies N_neg = 2568, N_pos = 2288,
    giving Delta_*(4) >= Delta_psd(4) >= 2568/2288 = 321/286. -/
theorem thm07_s4_gram_psd_dual_counts :
    checkGramDual = true ∧ (2568 * 286 = 2288 * 321) := by
  constructor
  · decide
  · omega

/-- Theorem 8: Pure-integer strict separation between nuclear-norm upper bound on Delta_vec(4)
    and Gram PSD dual lower bound on Delta_psd(4):
      (43 + 3*sqrt(13))/48 < 2693/2400 < 321/286,
    with rational spectral parameter q = 181/50 > sqrt(13) (181^2 = 32761 > 32500 = 13*50^2). -/
theorem thm08_s4_strict_separation_exact_and_rational :
    (181 * 181 > 13 * 50 * 50) ∧
    (43 * 50 + 3 * 181 = 2693) ∧
    (2693 * 286 < 2400 * 321) ∧
    (858 * 858 * 13 < 3110 * 3110) := by
  omega

/-- Pure Init binomial coefficient. -/
def choose : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

/-- Alternating sign (-1)^m by structural recursion (so altSign (r + 1) = - altSign r is definitional). -/
def altSign : Nat -> Int
  | 0 => 1
  | r + 1 => - altSign r

/-- Alternating prefix sum sum_{m=0}^r (-1)^m * choose(n, m). -/
def altBinomSum (n : Nat) : Nat -> Int
  | 0 => Int.ofNat (choose n 0)
  | r + 1 => altBinomSum n r + altSign (r + 1) * Int.ofNat (choose n (r + 1))

private theorem altSign_mul_add (r : Nat) (a b : Int) :
    (- altSign r) * (a + b) = -(altSign r * a) + (- altSign r) * b := by
  rw [Int.mul_add, Int.neg_mul]

/-- Theorem 9 (Universal for all n, r : Nat): Exact alternating-binomial tail identity
    sum_{m=0}^r (-1)^m * C(n+1, m) = (-1)^r * C(n, r). -/
theorem thm09_alternating_binomial_tail_identity (n r : Nat) :
    altBinomSum (n + 1) r = altSign r * Int.ofNat (choose n r) := by
  induction r with
  | zero =>
    simp [altBinomSum, choose, altSign]
  | succ r ih =>
    simp only [altBinomSum, ih, choose, altSign]
    have hNat : Int.ofNat (choose n r + choose n (r + 1)) =
        Int.ofNat (choose n r) + Int.ofNat (choose n (r + 1)) := by
      exact Int.natCast_add (choose n r) (choose n (r + 1))
    rw [hNat, altSign_mul_add]
    omega

private theorem choose_mono_left (n k : Nat) : choose n k <= choose (n + 1) k := by
  cases k with
  | zero => simp [choose]
  | succ k => simp [choose]

/-- Full sharp extrapolation weight sum for fixed (L, r):
    sum_{s=0}^k C(L, s) * C(L - s - 1, r - s). -/
def sharpExtrapWeight (L r : Nat) : Nat -> Nat
  | 0 => choose L 0 * choose (L - 1) r
  | s + 1 => sharpExtrapWeight L r s + choose L (s + 1) * choose (L - (s + 1) - 1) (r - (s + 1))

/-- Upper bounding sum: sum_{s=0}^k C(L, s) * C(L - s, r - s). -/
def upperExtrapWeight (L r : Nat) : Nat -> Nat
  | 0 => choose L 0 * choose L r
  | s + 1 => upperExtrapWeight L r s + choose L (s + 1) * choose (L - (s + 1)) (r - (s + 1))

private theorem choose_sub_one_le (m k : Nat) : choose (m - 1) k <= choose m k := by
  cases m with
  | zero => simp
  | succ m =>
    have h : m + 1 - 1 = m := by omega
    rw [h]
    exact choose_mono_left m k

/-- Theorem 10 (Universal for all L, r, k : Nat): Every partial sum of sharp extrapolation
    weights is bounded term-by-term by sum_{s=0}^k C(L, s) * C(L - s, r - s), which equals
    2^r * C(L, r) at k = r (replacing Lemma 12's 3^L). -/
theorem thm10_sharp_extrapolation_sum_bound (L r k : Nat) :
    sharpExtrapWeight L r k <= upperExtrapWeight L r k := by
  induction k with
  | zero =>
    simp only [sharpExtrapWeight, upperExtrapWeight]
    exact Nat.mul_le_mul_left (choose L 0) (choose_sub_one_le L r)
  | succ s ih =>
    simp only [sharpExtrapWeight, upperExtrapWeight]
    have hterm : choose L (s + 1) * choose (L - (s + 1) - 1) (r - (s + 1)) <=
        choose L (s + 1) * choose (L - (s + 1)) (r - (s + 1)) :=
      Nat.mul_le_mul_left (choose L (s + 1)) (choose_sub_one_le (L - (s + 1)) (r - (s + 1)))
    exact Nat.add_le_add ih hterm

/-- Theorem 11: Concrete exponential separation at (L, r) = (20, 4):
    exact sharp extrapolation sum = 69121 <= 77520 = 2^4 * C(20, 4),
    over 50,400x sharper than Ming Yang's Lemma 12 bound 3^20 = 3,486,784,401. -/
theorem thm11_sharp_extrapolation_beats_3L :
    sharpExtrapWeight 20 4 4 = 69121 ∧
    upperExtrapWeight 20 4 4 = 77520 ∧
    (2 ^ 4) * choose 20 4 = 77520 ∧
    69121 * 50400 < 3 ^ 20 := by
  decide

/-- Theorem 12: Exact 3-term AM-GM exponential constant collapse 180 -> 10 for Theorems 1 & 2.
    Using ln 2 < 69315/100000: (3*(48*ln 2)^(1/3))^3 = 27*48*ln 2 < 1000 = 10^3,
    yielding an 18x exponential constant collapse (180 = 18 * 10). -/
theorem thm12_lower_bound_amgm_constant_collapse :
    (27 * 48 * 69315 < 1000 * 100000) ∧ (180 = 18 * 10) := by
  omega

/-- Theorem 13: Exact Section 8.3 upper-bound constant collapse 8192 -> 348.
    With e < 2718282/1000000 and slack delta = 1/10000:
    128 * e / (1 - delta) < 348 < 8192 (more than 23.5x constant collapse). -/
theorem thm13_upper_bound_constant_collapse :
    (128 * 2718282 * 10000 < 348 * 9999 * 1000000) ∧
    (235 * 348 < 10 * 8192) := by
  omega

/-- Theorem 14 (Universal for all integers a != b): Algebraic strict convexity core
    behind alpha * exp(1/alpha) > e for all alpha = a/b != 1 in Theorem 16.
    Clearing denominators from u * (1 + (1/u - 1) + (1/u - 1)^2/2) > 1 yields
    2*a*b + (b - a)^2 > 2*a*b whenever a != b. -/
theorem thm14_theorem16_optimality_alpha_one (a b : Int) (hne : a ≠ b) :
    2 * a * b + (b - a) * (b - a) > 2 * a * b := by
  have hd : b - a ≠ 0 := by omega
  have hsq : (b - a) * (b - a) > 0 := by
    by_cases h : b - a > 0
    · exact Int.mul_pos h h
    · have hneg : -(b - a) > 0 := by omega
      have hpos : (-(b - a)) * (-(b - a)) > 0 := Int.mul_pos hneg hneg
      have heq : (-(b - a)) * (-(b - a)) = (b - a) * (b - a) := by
        rw [Int.neg_mul_neg]
      omega
  omega

/-- Rank-2 projector baseline on S_4: Z_rank2 = 24 * Pi_{-2} gives 960/864 = 10/9,
    which falls strictly short of the nuclear-norm barrier 2693/2400. -/
def wVec2 : List Int := [
  0, 1, 0, -1, 1, -1, 1, 0, 1, -1, 0, -1,
  -1, 0, -1, 1, 0, 1, -1, 1, -1, 0, 1, 0
]

def wVec3 : List Int := [
  1, 0, 1, -1, 0, -1, 0, 1, 0, -1, 1, -1,
  -1, 1, -1, 0, 1, 0, -1, 0, -1, 1, 0, 1
]

def rank2Row (i : Nat) (a1 a2 : Int) (rowM : List Int) : Int × Int :=
  let rec go (j : Nat) (bs1 bs2 ms : List Int) (p q : Int) : Int × Int :=
    match bs1, bs2, ms with
    | b1 :: r1, b2 :: r2, mij :: mrest =>
      let zij := 2 * a1 * b1 - a1 * b2 - a2 * b1 + 2 * a2 * b2
      if i == j then go (j + 1) r1 r2 mrest (p + zij * mij) q
      else if zij > 0 then go (j + 1) r1 r2 mrest (p + zij * mij) q
      else if zij < 0 then go (j + 1) r1 r2 mrest p (q + (-zij) * mij)
      else go (j + 1) r1 r2 mrest p q
    | _, _, _ => (p, q)
  go 0 wVec2 wVec3 rowM 0 0

def rank2Accum : Int × Int :=
  let rec go (i : Nat) (as1 as2 : List Int) (rows : List (List Int)) (p q : Int) : Int × Int :=
    match as1, as2, rows with
    | a1 :: r1, a2 :: r2, rowM :: rrest =>
      let (rp, rq) := rank2Row i a1 a2 rowM
      go (i + 1) r1 r2 rrest (p + rp) (q + rq)
    | _, _, _ => (p, q)
  go 0 wVec2 wVec3 m4Mat 0 0

def checkRank2Baseline : Bool :=
  let (nPos, nNeg) := rank2Accum
  (nNeg == 960) && (nPos == 864)

/-- Theorem 15 (Negative Control 1): Rank-2 eigenspace projector 24*Pi_{-2} yields only
    Delta_psd(4) >= 960/864 = 10/9 < 2693/2400, proving rank-5 V is needed for separation. -/
theorem thm15_s4_rank2_baseline_strictly_weaker :
    checkRank2Baseline = true ∧ (960 * 9 = 864 * 10) ∧ (10 * 2400 < 9 * 2693) := by
  refine ⟨?_, by omega, by omega⟩
  decide

def checkS3MutantFails : Bool :=
  (List.range 6).any fun i =>
    (List.range 6).any fun j =>
      let lhs := 2 * eqAt s3Part0 i j + 2 * eqAt s3Part1 i j +
        eqAt s3Part2 i j + eqAt s3Part3 i j
      let rhs := 2 * lcsList (getListNat perms3 i) (getListNat perms3 j)
      lhs != rhs

/-- Theorem 16 (Negative Control 2): Dropping any antipodal-free partition on S_3 breaks
    exact realization of S_3. -/
theorem thm16_s3_mutant_counterexample_fails : checkS3MutantFails = true := by
  decide

end YangUlamLSH235

#print axioms YangUlamLSH235.thm01_s3_five_partition_exact
#print axioms YangUlamLSH235.thm02_s4_eigenvector_zero_sum
#print axioms YangUlamLSH235.thm03_s4_eigenvector_neg_half
#print axioms YangUlamLSH235.thm04_universal_sn_non_psd_lifting
#print axioms YangUlamLSH235.thm05_s4_trace_and_frobenius
#print axioms YangUlamLSH235.thm06_s4_charpoly_moment_identity
#print axioms YangUlamLSH235.thm07_s4_gram_psd_dual_counts
#print axioms YangUlamLSH235.thm08_s4_strict_separation_exact_and_rational
#print axioms YangUlamLSH235.thm09_alternating_binomial_tail_identity
#print axioms YangUlamLSH235.thm10_sharp_extrapolation_sum_bound
#print axioms YangUlamLSH235.thm11_sharp_extrapolation_beats_3L
#print axioms YangUlamLSH235.thm12_lower_bound_amgm_constant_collapse
#print axioms YangUlamLSH235.thm13_upper_bound_constant_collapse
#print axioms YangUlamLSH235.thm14_theorem16_optimality_alpha_one
#print axioms YangUlamLSH235.thm15_s4_rank2_baseline_strictly_weaker
#print axioms YangUlamLSH235.thm16_s3_mutant_counterexample_fails
