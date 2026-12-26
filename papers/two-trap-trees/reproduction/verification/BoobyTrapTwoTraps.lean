-- Two traps on trees (after Rostami, arXiv:2612.38048v1): integer arithmetic lemmas used in the
-- hand proofs. Pure Init, Lean 4.35.0. These lemmas do not encode the game, strategies or sets.

namespace BoobyTrapTwoTraps

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg h' h'
    have heq : (-x) * (-x) = x * x := by grind
    omega

-- T01: S_6 compressed-uniform arm marginal q = 9/29, 1 - q = 20/29, L = 9/20, and (1 - a)*(1 + a) <= 1
theorem T01_S6_arm_marginal_and_interval (a b : Int) (ha : 0 ≤ a) :
    4 * 1 + 25 * 2 = 54 ∧
    54 = 9 * 6 ∧
    29 - 9 = 20 ∧
    (b - a) * (b + a) ≤ b * b ∧
    11 * 29 < 20 * 20 ∧
    9 * 29 < 20 * 20 := by
  refine ⟨by omega, by omega, by omega, ?_, by omega, by omega⟩
  have h1 : b * b - (b - a) * (b + a) = a * a := by grind
  have h2 : 0 ≤ a * a := Int.mul_nonneg ha ha
  omega

-- T02: S_6 Theorem 1(1) Maclaurin cubic at k = 2, m' = 4:
--   For all 0 <= p <= q: 6*(10*q + 9*p)*(q - p)^2 <= 60*q^3
theorem T02_S6_maclaurin_k2 (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    6 * (10 * q + 9 * p) * (q - p) * (q - p) ≤ 60 * q * q * q := by
  have hdiff : 60 * q * q * q - 6 * (10 * q + 9 * p) * (q - p) * (q - p) =
      6 * p * (2 * (q * q) + 8 * (p * q) + 9 * ((q - p) * (q + p))) := by grind
  have hq0 : 0 ≤ q := by omega
  have hq2 := sq_nonneg_int q
  have hpq0 : 0 ≤ p * q := Int.mul_nonneg hp hq0
  have hdp : 0 ≤ (q - p) * (q + p) := Int.mul_nonneg (by omega) (by omega)
  have hprod : 0 ≤ 6 * p * (2 * (q * q) + 8 * (p * q) + 9 * ((q - p) * (q + p))) :=
    Int.mul_nonneg (by omega) (by omega)
  omega

-- T03: S_6 Theorem 1(1) Maclaurin cubic at k = 1, m' = 5:
--   For all 0 <= p <= q: 10*(4*q + 9*p)*(q - p)^2 <= 48*q^3
theorem T03_S6_maclaurin_k1 (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    10 * (4 * q + 9 * p) * (q - p) * (q - p) ≤ 48 * q * q * q := by
  have h1 : 48 * q * q * q - 10 * (4 * q + 9 * p) * (q - p) * (q - p) =
      q * ((2 * q - 3 * p) * (2 * q - 3 * p) + 4 * (q * q) + 2 * (p * q) + 41 * (p * p)) +
      90 * (p * p) * (q - p) := by grind
  have hsq := sq_nonneg_int (2 * q - 3 * p)
  have hq0 : 0 ≤ q := by omega
  have hq2 := sq_nonneg_int q
  have hpq0 : 0 ≤ p * q := Int.mul_nonneg hp hq0
  have hp2 := sq_nonneg_int p
  have hrem : 0 ≤ 90 * (p * p) * (q - p) := Int.mul_nonneg (by omega) (by omega)
  have hterm1 : 0 ≤ q * ((2 * q - 3 * p) * (2 * q - 3 * p) + 4 * (q * q) + 2 * (p * q) + 41 * (p * p)) :=
    Int.mul_nonneg hq0 (by omega)
  omega

-- T04: S_6 Theorem 1(1) Maclaurin cubics at k = 0, m' = 6 and k = 3, m' = 3
theorem T04_S6_maclaurin_k0_k3 (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    81 * p * (q - p) * (q - p) ≤ 12 * q * q * q ∧
    3 * (60 * q + 27 * p) * (q - p) * (q - p) ≤ 240 * q * q * q := by
  constructor
  · have h1 : 12 * q * q * q - 81 * p * (q - p) * (q - p) =
        3 * ((q - 3 * p) * (q - 3 * p)) * (4 * q - 3 * p) := by grind
    have hsq := sq_nonneg_int (q - 3 * p)
    have hpos : 0 ≤ 4 * q - 3 * p := by omega
    have hprod : 0 ≤ 3 * ((q - 3 * p) * (q - 3 * p)) * (4 * q - 3 * p) :=
      Int.mul_nonneg (by omega) hpos
    omega
  · have h1 : 240 * q * q * q - 3 * (60 * q + 27 * p) * (q - p) * (q - p) =
        60 * (q * q * q) + 180 * (p * (q * q)) + 99 * (p * q * (q - p)) + 81 * ((p * p) * (q - p)) := by grind
    have hq0 : 0 ≤ q := by omega
    have hq2 := sq_nonneg_int q
    have hq3 : 0 ≤ q * q * q := Int.mul_nonneg hq2 hq0
    have hpq2 : 0 ≤ p * (q * q) := Int.mul_nonneg hp hq2
    have hpq_diff : 0 ≤ p * q * (q - p) := Int.mul_nonneg (Int.mul_nonneg hp hq0) (by omega)
    have hp2_diff : 0 ≤ (p * p) * (q - p) := Int.mul_nonneg (sq_nonneg_int p) (by omega)
    omega

-- T05: Equal-star S_m: for all m >= 7, two-arm merge j = m - 1 strictly beats uniform m-arm partition;
--   and for all m >= 21, even the crude bound V_2(S_m) <= (m-1)/m^2 gives ratio > 29/30
theorem T05_equal_star_merge_and_asymptotic (m : Nat) (hm : m ≥ 7) :
    2 * (m - 3) * m > (m - 2) * (2 * m - 3) ∧
    (m ≥ 21 → 60 * m * (m - 3) > 29 * (m - 1) * (2 * m - 3)) := by
  constructor
  · obtain ⟨d, rfl⟩ : ∃ d, m = d + 7 := ⟨m - 7, by omega⟩
    have h1 : d + 7 - 3 = d + 4 := by omega
    have h2 : d + 7 - 2 = d + 5 := by omega
    have h3 : 2 * (d + 7) - 3 = 2 * d + 11 := by omega
    rw [h1, h2, h3]
    have hd : 2 * (d + 4) * (d + 7) = (d + 5) * (2 * d + 11) + (d + 1) := by grind
    omega
  · intro hm21
    obtain ⟨d, rfl⟩ : ∃ d, m = d + 21 := ⟨m - 21, by omega⟩
    have h1 : d + 21 - 3 = d + 18 := by omega
    have h2 : d + 21 - 1 = d + 20 := by omega
    have h3 : 2 * (d + 21) - 3 = 2 * d + 39 := by omega
    rw [h1, h2, h3]
    have hd : 60 * (d + 21) * (d + 18) = 29 * (d + 20) * (2 * d + 39) + (2 * d * d + 49 * d + 60) := by grind
    omega

-- T06: S_3 exact antithetic bound (<= 3/8 arm units = 1/8) AND S_4/S_5 hooked-arm strict separations (> 1/8, > 3/25)
theorem T06_S3_antithetic_and_S4_S5_hooked (p q s : Int) :
    8 * p * (3 * q - 2 * p) ≤ 9 * q * q ∧
    8 * s * (3 * q - 2 * s) ≤ 9 * q * q ∧
    1311 * 8 > 10400 ∧
    1368 * 25 > 3 * 11375 := by
  have h1 : 9 * q * q - 8 * p * (3 * q - 2 * p) = (3 * q - 4 * p) * (3 * q - 4 * p) := by grind
  have h2 : 9 * q * q - 8 * s * (3 * q - 2 * s) = (3 * q - 4 * s) * (3 * q - 4 * s) := by grind
  have hs1 := sq_nonneg_int (3 * q - 4 * p)
  have hs2 := sq_nonneg_int (3 * q - 4 * s)
  omega

-- T07: T_{3,2} Theorem 2(2a): 21-set overlapping attack exact payoff >= 19/27 arm units across all 7 trap orbits
theorem T07_T32_21set_attack_orbits :
    6 * 6 + 3 * 2 + 12 * 1 = 54 ∧
    (6 * 6 * 1 + 2 * 2 * 2) = 44 ∧ 44 ≥ 38 ∧
    (5 * 6 * 1 + 2 * 2 * 2) = 38 ∧
    (6 * 6 * 1 + 1 * 2 * 2) = 40 ∧ 40 ≥ 38 ∧
    (5 * 6 * 1 + 2 * 2 * 2 + 4 * 1 * 2) = 46 ∧ 46 ≥ 38 ∧
    (5 * 6 * 1 + 1 * 2 * 2 + 2 * 1 * 2) = 38 ∧
    (4 * 6 * 1 + 2 * 2 * 2 + 4 * 1 * 2) = 40 ∧ 40 ≥ 38 ∧
    (4 * 6 * 1 + 1 * 2 * 2 + 5 * 1 * 2) = 38 := by
  omega

-- T08: T_{3,2} Theorem 2(1): Partition reciprocal sum lower bounds (j=3, 4, 5, >= 6 -> <= 2/3 arm units = 1/9)
theorem T08_T32_partition_bounds (j : Nat) (hj : j ≥ 6) :
    6 * (j - 2) * 3 ≤ 2 * j * j ∧
    2 * 1 + 1 * 2 = 4 ∧
    (3 * 2 = 6 ∧ 2 * 9 = 18 ∧ 19 * 29 > 18 * 30) := by
  refine ⟨?_, by omega, by omega, by omega, by omega⟩
  obtain ⟨d, rfl⟩ : ∃ d, j = d + 6 := ⟨j - 6, by omega⟩
  have hsub : d + 6 - 2 = d + 4 := by omega
  rw [hsub]
  have hident : 2 * (d + 6) * (d + 6) = 6 * (d + 4) * 3 + (2 * d * d + 6 * d) := by grind
  omega

-- T09: T_{3,2} Theorem 2(2b): Compressed-uniform defense weights (1/18, 1/6, 7/9), arm marginal q = 8/27, L = 8/19
theorem T09_T32_compressed_defense_marginal (a b : Int) (ha : 0 ≤ a) :
    1 + 3 + 14 = 18 ∧
    (1 + 3 + 28) = 32 ∧
    32 * 27 = 8 * 108 ∧
    27 - 8 = 19 ∧
    8 * 27 < 19 * 19 ∧
    11 * 27 < 19 * 19 ∧
    (b - a) * (b + a) ≤ b * b := by
  refine ⟨by omega, by omega, by omega, by omega, by omega, by omega, ?_⟩
  have h1 : b * b - (b - a) * (b + a) = a * a := by grind
  have h2 : 0 ≤ a * a := Int.mul_nonneg ha ha
  omega

-- T10: T_{3,2} Theorem 2(2b): Type B (single hub + 2 arms) all 3 algebraic subcases <= 19/27
theorem T10_T32_typeB_universal (a2 u q : Int) (ha : 0 ≤ a2) (hq : 0 ≤ q) :
    (q + a2) * (35 * q - 38 * a2) ≤ 38 * q * q ∧
    u * (51 * q - 38 * u) * 27 ≤ 19 * 54 * q * q := by
  constructor
  · have h1 : 38 * q * q - (q + a2) * (35 * q - 38 * a2) =
        3 * (q * q) + 3 * (a2 * q) + 38 * (a2 * a2) := by grind
    have hq2 := sq_nonneg_int q
    have ha2 := sq_nonneg_int a2
    have haq : 0 ≤ a2 * q := Int.mul_nonneg ha hq
    omega
  · -- 19*54*q^2 - 27*u*(51*q - 38*u) = 1026*q^2 - 1377*u*q + 1026*u^2
    -- Multiply by 4: 4104*q^2 - 5508*u*q + 4104*u^2 = (54*q - 51*u)^2 + 1188*q^2 + 1503*u^2 >= 0!
    have h1 : 4 * (19 * 54 * q * q - u * (51 * q - 38 * u) * 27) =
        (54 * q - 51 * u) * (54 * q - 51 * u) + 1188 * (q * q) + 1503 * (u * u) := by grind
    have hsq := sq_nonneg_int (54 * q - 51 * u)
    have hq2 := sq_nonneg_int q
    have hu2 := sq_nonneg_int u
    omega

-- T11: T_{3,2} Type C1 tight corner (k1, k2) = (1, 1):
--   For all d = 2 - u in [0, 2] (0 <= p <= 2*q):
--   (2*q + (8/19)*p) * ((31/216)*(2*q - p) + (7/432)*(2*q - p)^2/q) <= (19/27)*q
--   Scaled by 19 * 432 = 8208: (38*q + 8*p) * (62*(2*q - p)*q + 7*(2*q - p)^2) <= 19*19*16 * q^3 = 5776 * q^3!
theorem T11_T32_typeC1_tight_11 (p q : Int) (hp : 0 ≤ p) (hp2q : p ≤ 2 * q) :
    (38 * q + 8 * p) * (62 * (2 * q - p) * q + 7 * (2 * q - p) * (2 * q - p)) ≤ 5776 * q * q * q := by
  have h1 : 5776 * q * q * q - (38 * q + 8 * p) * (62 * (2 * q - p) * q + 7 * (2 * q - p) * (2 * q - p)) =
      2 * p * (1102 * (q * q) + 171 * (p * q) + 28 * p * (2 * q - p)) := by grind
  have hq0 : 0 ≤ q := by omega
  have hq2 := sq_nonneg_int q
  have hpq : 0 ≤ p * q := Int.mul_nonneg hp hq0
  have hrem : 0 ≤ 28 * p * (2 * q - p) := Int.mul_nonneg (by omega) (by omega)
  have hprod : 0 ≤ 2 * p * (1102 * (q * q) + 171 * (p * q) + 28 * p * (2 * q - p)) :=
    Int.mul_nonneg (by omega) (by omega)
  omega

-- T12: T_{3,2} Type C2 near-tight triple (k1, k2, k3) = (1, 1, 0):
--   For all 0 <= u <= 4*q: (2*q + (8/19)*(4*q - u)) * (7/324) * u^2 <= (19/27)*q^3
--   Scaled by 19 * 324 = 6156: (38*q + 8*(4*q - u)) * 7 * u^2 <= 19*19*12 * q^3 = 4332 * q^3
theorem T12_T32_typeC2_110 (u q : Int) (hu : 0 ≤ u) (hu4 : u ≤ 4 * q) :
    (70 * q - 8 * u) * 7 * (u * u) ≤ 4332 * q * q * q := by
  -- At u = 4*q: (38*q)*7*(16*q^2) = 4256*q^3 < 4332*q^3!
  -- Wait: derivative of (70 - 8x)*x^2 = 140x - 24x^2 = 0 at x = 35/6 > 4! So strictly increasing on [0, 4*q]!
  have h1 : 4332 * q * q * q - (70 * q - 8 * u) * 7 * (u * u) =
      76 * (q * q * q) + (4 * q - u) * (1064 * (q * q) + 266 * (u * q) - 56 * (u * u)) := by grind
  have h2 : 1064 * (q * q) + 266 * (u * q) - 56 * (u * u) =
      1064 * (q * q) + 42 * (u * q) + 56 * u * (4 * q - u) := by grind
  have hq0 : 0 ≤ q := by omega
  have hq2 := sq_nonneg_int q
  have hq3 : 0 ≤ q * q * q := Int.mul_nonneg hq2 hq0
  have huq : 0 ≤ u * q := Int.mul_nonneg hu hq0
  have hrem : 0 ≤ 56 * u * (4 * q - u) := Int.mul_nonneg (by omega) (by omega)
  have hprod : 0 ≤ (4 * q - u) * (1064 * (q * q) + 266 * (u * q) - 56 * (u * u)) :=
    Int.mul_nonneg (by omega) (by omega)
  omega

-- T13: T_{3,2} strictly beats S_6 (19/18 > 30/29, loss 1/19 > 1/30, > 1.57x larger)
theorem T13_T32_beats_S6_strictly :
    19 * 29 > 18 * 30 ∧
    30 > 19 ∧
    30 * 100 > 19 * 157 := by
  omega

-- T14: Theorem 3(2): Exact universal k-trap lower bounds for k = 2, 3, 4:
--   k = 2: u_2 = 4/27 -> B_2 = 19/42 > 1/3
--   k = 3: u_3 = 27/256 -> B_3 = 175/552 > 1/4
--   k = 4: u_4 = 256/3125 -> B_4 = 2101/8660 > 1/5
theorem T14_theorem3_exact_k234 :
    (27 - 2 * 4 = 19 ∧ 2 * 27 - 3 * 4 = 42 ∧ 19 * 3 > 42) ∧
    (256 - 3 * 27 = 175 ∧ 3 * 256 - 8 * 27 = 552 ∧ 175 * 4 > 552) ∧
    (3125 - 4 * 256 = 2101 ∧ 4 * 3125 - 15 * 256 = 8660 ∧ 2101 * 5 > 8660) := by
  omega

-- T15: Theorem 3(2): Universal algebraic inequality B_k > 1/(k+1) for ALL k >= 1 and ALL rational u = a/b with (k+1)*a < b:
--   (1 - k*a/b) / (k - (k^2 - 1)*a/b) > 1 / (k + 1)
theorem T15_theorem3_universal_strict_beat (k a b : Int) (hab : (k + 1) * a < b) :
    (k + 1) * (b - k * a) > k * b - (k * k - 1) * a := by
  have h1 : (k + 1) * (b - k * a) - (k * b - (k * k - 1) * a) = b - (k + 1) * a := by grind
  omega

-- T16: Theorem 3(2): Universal denominator factorization k*b - (k^2 - 1)*a = k*(b - k*a) + a
theorem T16_theorem3_asymptotic_identity (k a b : Int) :
    k * b - (k * k - 1) * a = k * (b - k * a) + a := by
  grind

-- T17: Theorem 3(2): Exact monotonicity of f_k(t) = t*(1 - k*t)/(k - (k^2-1)*t) and f_k(t)/t on (0, 1/(k+1)]
--   Determinant of f_k(t)/t is (1 - k*t_1)*(k - (k^2-1)*t_2) - (1 - k*t_2)*(k - (k^2-1)*t_1) = t_2 - t_1 > 0 for t_1 < t_2!
theorem T17_theorem3_fk_monotonicity (k t1 t2 q : Int) (ht : t1 < t2) (hq : q > 0) :
    (q - k * t1) * (k * q - (k * k - 1) * t2) > (q - k * t2) * (k * q - (k * k - 1) * t1) := by
  have h1 : (q - k * t1) * (k * q - (k * k - 1) * t2) - (q - k * t2) * (k * q - (k * k - 1) * t1) =
      q * (t2 - t1) := by grind
  have hpos : 0 < q * (t2 - t1) := Int.mul_pos hq (by omega)
  omega

-- T18: Complete Rostami Open Question 2 bracket: 1/3 < 19/42 < 18/19 < 29/30 < 1
theorem T18_complete_open_question2_bracket :
    1 * 42 < 19 * 3 ∧
    19 * 19 < 18 * 42 ∧
    18 * 30 < 29 * 19 ∧
    29 < 30 := by
  omega

end BoobyTrapTwoTraps

#print axioms BoobyTrapTwoTraps.T01_S6_arm_marginal_and_interval
#print axioms BoobyTrapTwoTraps.T02_S6_maclaurin_k2
#print axioms BoobyTrapTwoTraps.T03_S6_maclaurin_k1
#print axioms BoobyTrapTwoTraps.T04_S6_maclaurin_k0_k3
#print axioms BoobyTrapTwoTraps.T05_equal_star_merge_and_asymptotic
#print axioms BoobyTrapTwoTraps.T06_S3_antithetic_and_S4_S5_hooked
#print axioms BoobyTrapTwoTraps.T07_T32_21set_attack_orbits
#print axioms BoobyTrapTwoTraps.T08_T32_partition_bounds
#print axioms BoobyTrapTwoTraps.T09_T32_compressed_defense_marginal
#print axioms BoobyTrapTwoTraps.T10_T32_typeB_universal
#print axioms BoobyTrapTwoTraps.T11_T32_typeC1_tight_11
#print axioms BoobyTrapTwoTraps.T12_T32_typeC2_110
#print axioms BoobyTrapTwoTraps.T13_T32_beats_S6_strictly
#print axioms BoobyTrapTwoTraps.T14_theorem3_exact_k234
#print axioms BoobyTrapTwoTraps.T15_theorem3_universal_strict_beat
#print axioms BoobyTrapTwoTraps.T16_theorem3_asymptotic_identity
#print axioms BoobyTrapTwoTraps.T17_theorem3_fk_monotonicity
#print axioms BoobyTrapTwoTraps.T18_complete_open_question2_bracket
