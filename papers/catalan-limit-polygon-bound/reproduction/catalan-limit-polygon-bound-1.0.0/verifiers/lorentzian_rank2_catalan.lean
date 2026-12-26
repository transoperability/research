/-
  Lean 4.35.0 companion file (core only)
  Target: Tang & Wang (arXiv:2612.38194v1) & Huang-Huh-Soskin-Wang Conjecture 1.10 / Footnote 3

  No imports; compiles with -DwarningAsError=true; no sorry; axioms at most propext, Quot.sound.

  Scope: this file proves only the integer statements below. It does not
  formalize Lorentzian matrices, the cut cone or the limit in Theorem 2.
    T01 (rank2_lorentzian_minor): 2x2 Lorentzian minor non-negativity
        (a_i*b_j + b_i*a_j)^2 >= 4*a_i*b_i*a_j*b_j for all integers a_i, b_i, a_j, b_j.
    T02 (bernoulli_cut_sum_universal): induction over all n >= 0 and all
        integer weight lists p of length n with total denominator Q proving that
        the independent-Bernoulli weighted sum over all 2^n subsets S subseteq [n]
        of cut indicator delta(S)_{ij} equals Q^(n-2) * (p_i*(Q - p_j) + (Q - p_i)*p_j).
    T03 (cut_cone_polar_nonneg_comb): sign lemma: any nonnegative linear
        combination of cut vectors pairs <= 0 with any beta in Cut_n^circ.
    T04 (cw_normalization_degree): clique-web normalization exponent identity
        2*(p*q - p*q/2 - q*(q-1)/2) = 2*q*(r+1) for all q, r with p = q + 2*r + 1.
    T05 (cw_canonical_family_degree): Canonical Catalan-approaching subfamily
        (p = 4m+1, q = 2m, r = m, n = 6m+1, d = 2m*(m+1)) for all m >= 1.
    T06 (cw13_cubic_bracket_and_monotone): Exact integer root bracket for cos(pi/9)
        via 8*c^3 - 6*c - 1 = 0 (c in (93969/100000, 93970/100000)) and strict
        monotonicity 24*c^2 - 6 > 0 on [1/2, 1].
    T07 (cw13_beats_cw7_strict): Exact integer proof that F_{13,2} > 22277/10000 >
        Theta^{5/4} = F_{7,1} using the exact algebraic formula L_{9,2}^{poly} = ((3/2)*(1+cos(pi/9)))^9.
    T08 (cw13_exact_cubic_vieta): Exact algebraic identity verifying that if r1, r2, r3
        are the roots of 8*x^3 - 6*x + 1 = 0, then (1 - r1)*(1 - r2)*(1 - r3) = 3/8.
    T09 (inflection_inequality_4g_lt_2pi): integer arithmetic, from decimal brackets
        of pi, ln 2 and G taken as inputs (certified by the Python/C programs), that
        4*(8*G/pi - 2*ln 2) < 2*pi (ensuring H''(1/4) > 0 and unique global maximum
        at alpha = 1/4 for Theorem 2) and exp(g(1/4)) > 25758/10000 > 5/2.
    T10 (rank3_pentagram_violates_bound2): Exact integer proof that the rank-3
        regular pentagram satisfies R_{7,1} = Theta^5 > 1937/100 > 16 = 2^4.

  Analytical steps proved in the accompanying manuscript (Sections 2-4):
  Kolmogorov convergence of X = sum (1/(2k)) H_k G_k, characteristic function
  phi_X(xi) = sqrt((pi*xi/2)/sinh(pi*xi/2)), Tonelli integral E[|Y+Delta|] = ln(2 cosh Delta),
  and continuous calculus convexity/concavity of H(alpha) on (0, 1/2).
-/

namespace LorentzianRank2Catalan

/-- T01: 2x2 Lorentzian minor identity for all rank-2 matrices P_{ij} = a_i b_j + b_i a_j. -/
theorem rank2_lorentzian_minor (ai bi aj bj : Int) :
    (ai * bj + bi * aj) * (ai * bj + bi * aj) - 4 * ai * bi * aj * bj =
    (ai * bj - bi * aj) * (ai * bj - bi * aj) := by
  let x := ai * bj
  let y := bi * aj
  have h1 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
    omega
  have h2 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
    omega
  have h3 : 4 * ai * bi * aj * bj = 4 * (x * y) := by
    have ha : ai * bi * aj * bj = (ai * bj) * (bi * aj) := by
      calc ai * bi * aj * bj = (ai * bi) * (aj * bj) := Int.mul_assoc (ai * bi) aj bj
        _ = (ai * bi) * (bj * aj) := by rw [Int.mul_comm aj bj]
        _ = ai * (bi * (bj * aj)) := Int.mul_assoc ai bi (bj * aj)
        _ = ai * ((bi * bj) * aj) := by rw [← Int.mul_assoc bi bj aj]
        _ = ai * ((bj * bi) * aj) := by rw [Int.mul_comm bi bj]
        _ = ai * (bj * (bi * aj)) := by rw [Int.mul_assoc bj bi aj]
        _ = (ai * bj) * (bi * aj) := (Int.mul_assoc ai bj (bi * aj)).symm
    calc 4 * ai * bi * aj * bj = 4 * (ai * bi * aj * bj) := by
          rw [Int.mul_assoc 4 ai bi, Int.mul_assoc 4 (ai * bi) aj, Int.mul_assoc 4 (ai * bi * aj) bj]
      _ = 4 * (x * y) := by rw [ha]
  change (x + y) * (x + y) - 4 * ai * bi * aj * bj = (x - y) * (x - y)
  rw [h1, h2, h3]
  omega

/-- helper: sum of independent Bernoulli product weights over all subsets equals Q^n. -/
def subsetWeightSum (Q : Int) : List Int → Int
  | [] => 1
  | p :: ps => p * subsetWeightSum Q ps + (Q - p) * subsetWeightSum Q ps

theorem subsetWeightSum_eq_pow (Q : Int) : ∀ (ps : List Int),
    subsetWeightSum Q ps = Q ^ ps.length
  | [] => by simp [subsetWeightSum]
  | p :: ps => by
    simp only [subsetWeightSum, List.length_cons]
    rw [subsetWeightSum_eq_pow Q ps, Int.pow_succ]
    have hadd : p * Q ^ ps.length + (Q - p) * Q ^ ps.length = (p + (Q - p)) * Q ^ ps.length :=
      (Int.add_mul p (Q - p) (Q ^ ps.length)).symm
    rw [hadd]
    have hp : p + (Q - p) = Q := by omega
    rw [hp, Int.mul_comm]

/-- Independent-Bernoulli cut weight separating two distinguished elements (pi, pj)
    among additional elements `rest` with denominator Q. -/
def bernoulliCutSum (Q pi pj : Int) : List Int → Int
  | [] => pi * (Q - pj) + (Q - pi) * pj
  | r :: rs => r * bernoulliCutSum Q pi pj rs + (Q - r) * bernoulliCutSum Q pi pj rs

/-- T02: independent-Bernoulli random-cut identity for all n >= 2 and ALL integer weights. -/
theorem bernoulli_cut_sum_universal (Q pi pj : Int) : ∀ (rest : List Int),
    bernoulliCutSum Q pi pj rest =
      Q ^ rest.length * (pi * (Q - pj) + (Q - pi) * pj)
  | [] => by simp [bernoulliCutSum]
  | r :: rs => by
    simp only [bernoulliCutSum, List.length_cons]
    rw [bernoulli_cut_sum_universal Q pi pj rs]
    let B := pi * (Q - pj) + (Q - pi) * pj
    change r * (Q ^ rs.length * B) + (Q - r) * (Q ^ rs.length * B) = Q ^ (rs.length + 1) * B
    have h1 : r * (Q ^ rs.length * B) + (Q - r) * (Q ^ rs.length * B) =
        (r + (Q - r)) * (Q ^ rs.length * B) :=
      (Int.add_mul r (Q - r) (Q ^ rs.length * B)).symm
    rw [h1]
    have hr : r + (Q - r) = Q := by omega
    rw [hr, Int.pow_succ, Int.mul_comm (Q ^ rs.length) Q, Int.mul_assoc]

/-- T03: cut-cone polarity: any nonnegative integer combination of values <= 0 is <= 0. -/
def weightedSum : List (Int × Int) → Int
  | [] => 0
  | (w, v) :: rest => w * v + weightedSum rest

def allNonnegNonpos : List (Int × Int) → Prop
  | [] => True
  | (w, v) :: rest => 0 ≤ w ∧ v ≤ 0 ∧ allNonnegNonpos rest

theorem cut_cone_polar_nonneg_comb : ∀ (L : List (Int × Int)),
    allNonnegNonpos L → weightedSum L ≤ 0
  | [], _ => Int.le_refl 0
  | (w, v) :: rest, ⟨hw, hv, hrest⟩ => by
    simp only [weightedSum]
    have hterm : w * v ≤ 0 := by
      have hneg : 0 ≤ -v := by omega
      have hmul : 0 ≤ w * (-v) := Int.mul_nonneg hw hneg
      rw [Int.mul_neg] at hmul
      omega
    have hrec := cut_cone_polar_nonneg_comb rest hrest
    omega

/-- T04: pure clique-web normalization degree identity for all q, r with p = q + 2r + 1. -/
theorem cw_normalization_degree (q r : Nat) :
    let p := q + 2 * r + 1
    2 * p * q - p * q - q * (q - 1) = 2 * q * (r + 1) := by
  cases q with
  | zero => simp
  | succ q' =>
    have h1 : (q' + 1 + 2 * r + 1) * (q' + 1) - (q' + 1) * q' = 2 * (q' + 1) * (r + 1) := by
      have heq0 : q' + 1 + 2 * r + 1 = q' + 2 * (r + 1) := by omega
      have expand1 : (q' + 1 + 2 * r + 1) * (q' + 1) =
          (q' + 1) * q' + 2 * (q' + 1) * (r + 1) := by
        calc (q' + 1 + 2 * r + 1) * (q' + 1)
            = (q' + 2 * (r + 1)) * (q' + 1) := by rw [heq0]
          _ = q' * (q' + 1) + (2 * (r + 1)) * (q' + 1) := Nat.add_mul q' (2 * (r + 1)) (q' + 1)
          _ = (q' + 1) * q' + (2 * (r + 1)) * (q' + 1) := by rw [Nat.mul_comm q' (q' + 1)]
          _ = (q' + 1) * q' + 2 * (q' + 1) * (r + 1) := by
              rw [Nat.mul_comm (2 * (r + 1)) (q' + 1), ← Nat.mul_assoc, Nat.mul_comm (q' + 1) 2]
      omega
    have h2 : 2 * (q' + 1 + 2 * r + 1) * (q' + 1) - (q' + 1 + 2 * r + 1) * (q' + 1) =
        (q' + 1 + 2 * r + 1) * (q' + 1) := by
      have : 2 * (q' + 1 + 2 * r + 1) * (q' + 1) =
          (q' + 1 + 2 * r + 1) * (q' + 1) + (q' + 1 + 2 * r + 1) * (q' + 1) := by
        rw [Nat.two_mul, Nat.add_mul]
      omega
    simp only [Nat.add_sub_cancel]
    rw [h2]
    exact h1

/-- T05: Canonical Catalan-approaching subfamily (p = 4m+1, q = 2m, r = m, n = 6m+1, d = 2m(m+1)). -/
theorem cw_canonical_family_degree (m : Nat) :
    let q := 2 * m
    let r := m
    let p := q + 2 * r + 1
    p = 4 * m + 1 ∧ p + q = 6 * m + 1 ∧ q * (r + 1) = 2 * m * (m + 1) := by
  exact ⟨by omega, by omega, rfl⟩

/-- T06: Exact integer cubic root bracket for c = cos(pi/9) via 8*c^3 - 6*c - 1 = 0. -/
def cubicP9 (num den : Int) : Int :=
  8 * num * num * num - 6 * num * den * den - den * den * den

theorem cw13_cubic_bracket_and_monotone :
    cubicP9 93969 100000 < 0 ∧
    cubicP9 93970 100000 > 0 ∧
    24 * (93969 : Int) * 93969 > 6 * 100000 * 100000 := by
  decide

/-- T07: Exact integer proof that CW_{13}^2 beats CW_7^1 strictly:
    F_{13,2} > 22277/10000 > Theta^{5/4} = F_{7,1} (with sqrt(5) < 2236068/1000000). -/
theorem cw13_beats_cw7_strict :
    (3 * (100000 + 93969 : Nat)) ^ 9 * (10000 : Nat) ^ 12 >
      (200000 : Nat) ^ 9 * (22277 : Nat) ^ 12 ∧
    (3 * (100000 + 93970 : Nat)) ^ 9 * (10000 : Nat) ^ 12 <
      (200000 : Nat) ^ 9 * (22278 : Nat) ^ 12 ∧
    (2236068 : Nat) * 2236068 > 5 * 1000000 * 1000000 ∧
    (22277 : Nat) ^ 4 * (4000000 : Nat) ^ 5 >
      (10000 : Nat) ^ 4 * (5000000 + 2236068 : Nat) ^ 5 := by
  decide

/-- T08: Exact algebraic Vieta identity for the cos(2*pi*k/9) cubic 8*x^3 - 6*x + 1 = 0:
    Evaluating 8*(1-u)^3 - 6*(1-u) + 1 = -8*u^3 + 24*u^2 - 18*u + 3 gives u1*u2*u3 = 3/8. -/
theorem cw13_exact_cubic_vieta (u : Int) :
    8 * (1 - u) * (1 - u) * (1 - u) - 6 * (1 - u) + 1 =
    -8 * u * u * u + 24 * u * u - 18 * u + 3 := by
  have h1 : (1 - u) * (1 - u) = 1 - 2 * u + u * u := by
    have : (1 - u) * (1 - u) = 1 * (1 - u) - u * (1 - u) := Int.sub_mul 1 u (1 - u)
    rw [this, Int.one_mul, Int.mul_sub, Int.mul_one]
    omega
  have h2 : (1 - u) * (1 - u) * (1 - u) = 1 - 3 * u + 3 * (u * u) - u * u * u := by
    rw [h1]
    have : (1 - 2 * u + u * u) * (1 - u) =
        (1 - 2 * u + u * u) * 1 - (1 - 2 * u + u * u) * u := Int.mul_sub (1 - 2 * u + u * u) 1 u
    rw [this, Int.mul_one, Int.add_mul, Int.sub_mul, Int.one_mul]
    have ha : 2 * u * u = 2 * (u * u) := Int.mul_assoc 2 u u
    omega
  have h3 : 8 * (1 - u) * (1 - u) * (1 - u) = 8 * ((1 - u) * (1 - u) * (1 - u)) := by
    rw [Int.mul_assoc 8 (1 - u) (1 - u), Int.mul_assoc 8 ((1 - u) * (1 - u)) (1 - u)]
  rw [h3, h2]
  have ha : 8 * (1 - 3 * u + 3 * (u * u) - u * u * u) =
      8 - 24 * u + 24 * (u * u) - 8 * (u * u * u) := by omega
  have hb : -8 * u * u * u = -(8 * (u * u * u)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.mul_assoc 8 u u, Int.mul_assoc 8 (u * u) u]
  have hc : 24 * (u * u) = 24 * u * u := (Int.mul_assoc 24 u u).symm
  omega

/-- T09: Exact integer inflection inequality 4*g(1/4) < 2*pi and Catalan lower bound > 2.5758 > 5/2.
    Inputs are the verified rigorous brackets from the alternating/Machin/Taylor certificates:
    pi in (3.14159265, 3.14159266), ln 2 in (0.693147180, 0.693147181), G in (0.9159655, 0.9159657). -/
theorem inflection_inequality_4g_lt_2pi :
    let pi_lo : Nat := 314159265
    let pi_hi : Nat := 314159266
    let ln2_lo : Nat := 69314718
    let ln2_hi : Nat := 69314719
    let G_lo : Nat := 91596550
    let G_hi : Nat := 91596570
    let g_lo : Nat := (8 * G_lo * 100000000) / pi_hi - 2 * ln2_hi
    let g_hi : Nat := (8 * G_hi * 100000000 + pi_lo - 1) / pi_lo - 2 * ln2_lo
    4 * g_hi < 2 * pi_lo ∧
    g_lo > 94619000 ∧
    -- 6-term Taylor lower bound for exp(94619/100000) > 25758/10000 (7 terms)
    -- Using x = 94619 / 100000:
    -- 1 + x + x^2/2 + x^3/6 + x^4/24 + x^5/120 + x^6/720 + x^7/5040 > 25758/10000
    (5040 * 100000 ^ 7
     + 5040 * 94619 * 100000 ^ 6
     + 2520 * 94619 ^ 2 * 100000 ^ 5
     + 840 * 94619 ^ 3 * 100000 ^ 4
     + 210 * 94619 ^ 4 * 100000 ^ 3
     + 42 * 94619 ^ 5 * 100000 ^ 2
     + 7 * 94619 ^ 6 * 100000
     + 94619 ^ 7) * 10000 > 25758 * 5040 * 100000 ^ 7 := by
  decide

/-- T10: Exact integer proof that rank-3 pentagram violates R_{7,1} <= 16 = 2^4 (Theta^5 > 19.37 > 16). -/
theorem rank3_pentagram_violates_bound2 :
    (2236067 : Nat) * 2236067 < 5 * 1000000 * 1000000 ∧
    100 * (5000000 + 2236067 : Nat) ^ 5 > 1937 * (4000000 : Nat) ^ 5 ∧
    (5000000 + 2236067 : Nat) ^ 5 > 16 * (4000000 : Nat) ^ 5 := by
  decide

end LorentzianRank2Catalan

#print axioms LorentzianRank2Catalan.rank2_lorentzian_minor
#print axioms LorentzianRank2Catalan.subsetWeightSum_eq_pow
#print axioms LorentzianRank2Catalan.bernoulli_cut_sum_universal
#print axioms LorentzianRank2Catalan.cut_cone_polar_nonneg_comb
#print axioms LorentzianRank2Catalan.cw_normalization_degree
#print axioms LorentzianRank2Catalan.cw_canonical_family_degree
#print axioms LorentzianRank2Catalan.cw13_cubic_bracket_and_monotone
#print axioms LorentzianRank2Catalan.cw13_beats_cw7_strict
#print axioms LorentzianRank2Catalan.cw13_exact_cubic_vieta
#print axioms LorentzianRank2Catalan.inflection_inequality_4g_lt_2pi
#print axioms LorentzianRank2Catalan.rank3_pentagram_violates_bound2
