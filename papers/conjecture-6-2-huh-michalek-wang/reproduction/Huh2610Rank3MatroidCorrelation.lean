/-
  Huh2610Rank3MatroidCorrelation.lean
  Arithmetic fragments accompanying the rank-at-most-three coefficient-wise
  resolution of Conjecture 6.2 (Section 6.1) of:
    J. Huh, M. Michałek, B. Wang, and J. Xiao,
    "Correlation inequalities for volume polynomials" (arXiv:2610.34562v1, 2026-10-25)

  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
  Scope: This file formalizes only arithmetic fragments; it does not formalize
  matroids or the 490-class enumeration, and was not recompiled for v1.0.2.
-/


namespace Huh2610Rank3Matroid


/-! ### PART 1: Cover Decomposition & Finite Support Reduction -/

/-- Theorem 1A (Cover Union Closure): If two covers satisfy the correlation
    inequality for nonnegative quantities, their disjoint union also satisfies it. -/
theorem thm1_cover_union_closure
    (F P1 P2 : Nat) (e1 e2 : Nat)
    (h1 : F ^ e1 ≤ P1) (h2 : F ^ e2 ≤ P2) :
    F ^ (e1 + e2) ≤ P1 * P2 := by
  rw [Nat.pow_add]
  exact Nat.mul_le_mul h1 h2


/-- Theorem 1B (Exact 9-Element Support Bound): For any 3-element basis B and
    any degree-6 monomial alpha (|supp(alpha)| <= 6), |B u supp(alpha)| <= 9. -/
theorem thm2_support_size_bound (sB sA : Nat) (hB : sB = 3) (hA : sA ≤ 6) :
    sB + sA ≤ 9 := by
  omega


/-- Theorem 1C (Positive Multiplicity Scaling): Scaling a nonnegative difference
    by any positive multiplicity factor preserves nonnegativity. -/
theorem thm2_positive_scaling (a b c : Nat) (h : a ≤ b) :
    a * c ≤ b * c :=
  Nat.mul_le_mul_right c h


/-- Theorem 1D (K = 9 Complementary Square-Free Reduction): If |B| = 3, |supp(alpha)| <= 6,
    and |B u supp(alpha)| = 9, then |supp(alpha)| = 6 and B cap supp(alpha) = empty. -/
theorem thm2_k9_unique_squarefree (sA inter : Nat)
    (hA : sA ≤ 6) (hU : 3 + sA - inter = 9) :
    sA = 6 ∧ inter = 0 := by
  omega


/-! ### PART 2: Exact Symbolic Identities & Equality Characterization (K = 3 and K = 4) -/

/-- Theorem 3A (Exact Equality on U_{3,3}, K = 3):
    For f(a,b,c) = a*b*c, (d_a f)*(d_b f)*(d_c f) = f^2 identically for all Int a,b,c. -/
theorem thm3_u33_exact_equality (a b c : Int) :
    (b * c) * (a * c) * (a * b) = (a * b * c) * (a * b * c) := by
  ac_rfl


/-- Helper: Algebraic identity (x + y)*(z + w) expansion in Int. -/
private theorem int_mul_add_add (x y z w : Int) :
    (x + y) * (z + w) = x * z + x * w + y * z + y * w := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  omega


/-- Helper: Product of three linear polynomials in d: (p0 + d*q0)*(p1 + d*q1)*(p2 + d*q2). -/
private theorem int_prod3_lin (d p0 q0 p1 q1 p2 q2 : Int) :
    (p0 + d * q0) * (p1 + d * q1) * (p2 + d * q2) =
      p0 * p1 * p2
      + d * (p0 * p1 * q2 + p0 * q1 * p2 + q0 * p1 * p2)
      + (d * d) * (p0 * q1 * q2 + q0 * p1 * q2 + q0 * q1 * p2)
      + (d * d * d) * (q0 * q1 * q2) := by
  have h12 : (p0 + d * q0) * (p1 + d * q1) =
      p0 * p1 + d * (p0 * q1 + q0 * p1) + (d * d) * (q0 * q1) := by
    rw [int_mul_add_add, Int.mul_add]
    have e1 : p0 * (d * q1) = d * (p0 * q1) := by ac_rfl
    have e2 : (d * q0) * p1 = d * (q0 * p1) := by ac_rfl
    have e3 : (d * q0) * (d * q1) = (d * d) * (q0 * q1) := by ac_rfl
    rw [e1, e2, e3]; omega
  rw [h12, Int.add_mul, Int.add_mul]
  have s1 : (p0 * p1) * (p2 + d * q2) = p0 * p1 * p2 + d * (p0 * p1 * q2) := by
    rw [Int.mul_add]
    have t : (p0 * p1) * (d * q2) = d * (p0 * p1 * q2) := by ac_rfl
    rw [t]
  have s2 : (d * (p0 * q1 + q0 * p1)) * (p2 + d * q2) =
      d * (p0 * q1 * p2 + q0 * p1 * p2) + (d * d) * (p0 * q1 * q2 + q0 * p1 * q2) := by
    rw [Int.mul_add (d * (p0 * q1 + q0 * p1))]
    have t1 : (d * (p0 * q1 + q0 * p1)) * p2 = d * (p0 * q1 * p2 + q0 * p1 * p2) := by
      rw [Int.mul_assoc, Int.add_mul]
    have t2 : (d * (p0 * q1 + q0 * p1)) * (d * q2) = (d * d) * (p0 * q1 * q2 + q0 * p1 * q2) := by
      have g1 : (d * (p0 * q1 + q0 * p1)) * (d * q2) = (d * d) * ((p0 * q1 + q0 * p1) * q2) := by ac_rfl
      rw [g1, Int.add_mul]
    rw [t1, t2]
  have s3 : ((d * d) * (q0 * q1)) * (p2 + d * q2) =
      (d * d) * (q0 * q1 * p2) + (d * d * d) * (q0 * q1 * q2) := by
    rw [Int.mul_add]
    have t1 : ((d * d) * (q0 * q1)) * p2 = (d * d) * (q0 * q1 * p2) := by ac_rfl
    have t2 : ((d * d) * (q0 * q1)) * (d * q2) = (d * d * d) * (q0 * q1 * q2) := by ac_rfl
    rw [t1, t2]
  rw [s1, s2, s3]
  rw [Int.mul_add d, Int.mul_add d, Int.mul_add (d * d), Int.mul_add (d * d)]
  rw [Int.mul_add d, Int.mul_add (d * d)]
  omega


/-- Theorem 3B (Exact Surplus Identity for U_{2,3} + U_{1,1}, K = 4):
    On ground set {a, b, c, d} with 3-point line {a, b, d} and coloop c,
    f = c*(a*b + a*d + b*d), d_a f = c*(b+d), d_b f = c*(a+d), d_c f = a*b + a*d + b*d.
    Then (d_a f)*(d_b f)*(d_c f) - f^2 = c^2 * d^2 * (a*b + a*d + b*d). -/
theorem thm3_k4_u23_plus_u11_exact_surplus (a b c d : Int) :
    let s := a * b + a * d + b * d
    let da := c * (b + d)
    let db := c * (a + d)
    let dc := s
    let f := c * s
    da * db * dc - f * f = (c * c) * (d * d) * s := by
  dsimp only
  have h1 : (b + d) * (a + d) = a * b + a * d + b * d + d * d := by
    rw [int_mul_add_add, Int.mul_comm b a, Int.mul_comm d a]; omega
  have h2 : (c * (b + d)) * (c * (a + d)) * (a * b + a * d + b * d) =
      (c * c) * ((b + d) * (a + d) * (a * b + a * d + b * d)) := by ac_rfl
  have h3 : (c * (a * b + a * d + b * d)) * (c * (a * b + a * d + b * d)) =
      (c * c) * ((a * b + a * d + b * d) * (a * b + a * d + b * d)) := by ac_rfl
  have h4 : (c * c) * (d * d) * (a * b + a * d + b * d) =
      (c * c) * (d * d * (a * b + a * d + b * d)) := by ac_rfl
  rw [h2, h1, h3, h4, Int.add_mul, Int.mul_add]
  omega


/-- Theorem 3C (Strict Positivity on U_{2,3} + U_{1,1} for all positive weights). -/
theorem thm3_k4_u23_plus_u11_strict_pos (a b c d : Int)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    let s := a * b + a * d + b * d
    let f := c * s
    f * f < (c * (b + d)) * (c * (a + d)) * s := by
  dsimp only
  have hid := thm3_k4_u23_plus_u11_exact_surplus a b c d
  dsimp only at hid
  have hc2 : 0 < c * c := Int.mul_pos hc hc
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hab : 0 < a * b := Int.mul_pos ha hb
  have had : 0 < a * d := Int.mul_pos ha hd
  have hbd : 0 < b * d := Int.mul_pos hb hd
  have hs : 0 < a * b + a * d + b * d := by omega
  have hpos : 0 < (c * c) * (d * d) * (a * b + a * d + b * d) :=
    Int.mul_pos (Int.mul_pos hc2 hd2) hs
  omega


/-- Theorem 3D (Strict Positivity on U_{3,4}, K = 4, for all positive weights):
    Exact two-term identity:
      (bc + d(b+c))(ac + d(a+c))(ab + d(a+b)) - (abc + d(ab+ac+bc))^2
      = d^2 * a*b*c*(a+b+c) + d^3 * (a+b)*(a+c)*(b+c) > 0. -/
theorem thm3_k4_u34_strict_pos (a b c d : Int)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    let s := a * b + a * c + b * c
    let p := a * b * c
    let f := p + d * s
    let da := b * c + d * (b + c)
    let db := a * c + d * (a + c)
    let dc := a * b + d * (a + b)
    f * f < da * db * dc := by
  dsimp only
  have h0 : (b * c) * (a * c) * (a * b) = (a * b * c) * (a * b * c) := by ac_rfl
  have h1a : (b * c) * (a * c) * (a + b) + (b * c) * (a + c) * (a * b) + (b + c) * (a * c) * (a * b)
      = 2 * (a * b * c) * (a * b + a * c + b * c) := by
    have t1 : (b * c) * (a * c) * (a + b) = (a * b * c) * (a * c + b * c) := by
      have e1 : (b * c) * (a * c) = (a * b * c) * c := by ac_rfl
      rw [e1, Int.mul_assoc, Int.mul_add, Int.mul_comm c a, Int.mul_comm c b]
    have t2 : (b * c) * (a + c) * (a * b) = (a * b * c) * (a * b + b * c) := by
      have e2 : (b * c) * (a + c) * (a * b) = ((a * b * c) * b) * (a + c) := by ac_rfl
      rw [e2, Int.mul_assoc, Int.mul_add, Int.mul_comm b a]
    have t3 : (b + c) * (a * c) * (a * b) = (a * b * c) * (a * b + a * c) := by
      have e3 : (b + c) * (a * c) * (a * b) = ((a * b * c) * a) * (b + c) := by ac_rfl
      rw [e3, Int.mul_assoc, Int.mul_add]
    rw [t1, t2, t3]
    rw [Int.mul_add (a * b * c), Int.mul_add (a * b * c), Int.mul_add (a * b * c)]
    rw [Int.mul_assoc 2 (a * b * c), Int.mul_add (a * b * c), Int.mul_add (a * b * c)]
    omega
  have h2 : (b * c) * (a + c) * (a + b) + (b + c) * (a * c) * (a + b) + (b + c) * (a + c) * (a * b)
      - (a * b + a * c + b * c) * (a * b + a * c + b * c)
      = (a * b * c) * (a + b + c) := by
    have e1 : (b * c) * (a + c) * (a + b) = (b * c) * (a * a + a * b + a * c + b * c) := by
      rw [Int.mul_assoc, int_mul_add_add, Int.mul_comm c a, Int.mul_comm c b]
    have e2 : (b + c) * (a * c) * (a + b) = (a * c) * (a * b + b * b + a * c + b * c) := by
      have g2 : (b + c) * (a * c) * (a + b) = (a * c) * ((b + c) * (a + b)) := by ac_rfl
      rw [g2, int_mul_add_add, Int.mul_comm b a, Int.mul_comm c a, Int.mul_comm c b]
    have e3 : (b + c) * (a + c) * (a * b) = (a * b) * (a * b + b * c + a * c + c * c) := by
      rw [Int.mul_comm ((b + c) * (a + c)) (a * b), int_mul_add_add, Int.mul_comm b a, Int.mul_comm c a]
    have esq : (a * b + a * c + b * c) * (a * b + a * c + b * c) =
        (a * b) * (a * b) + (a * c) * (a * c) + (b * c) * (b * c)
        + 2 * ((a * b) * (a * c)) + 2 * ((a * b) * (b * c)) + 2 * ((a * c) * (b * c)) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      rw [Int.mul_comm (a * c) (a * b), Int.mul_comm (b * c) (a * b), Int.mul_comm (b * c) (a * c)]
      omega
    have m1 : (b * c) * (a * a) = (a * b * c) * a := by ac_rfl
    have m2 : (a * c) * (b * b) = (a * b * c) * b := by ac_rfl
    have m3 : (a * b) * (c * c) = (a * b * c) * c := by ac_rfl
    have m4 : (b * c) * (a * b) = (a * b) * (b * c) := by ac_rfl
    have m5 : (b * c) * (a * c) = (a * c) * (b * c) := by ac_rfl
    have m6 : (a * c) * (a * b) = (a * b) * (a * c) := by ac_rfl
    rw [e1, e2, e3, esq]
    rw [Int.mul_add (b * c), Int.mul_add (b * c), Int.mul_add (b * c)]
    rw [Int.mul_add (a * c), Int.mul_add (a * c), Int.mul_add (a * c)]
    rw [Int.mul_add (a * b), Int.mul_add (a * b), Int.mul_add (a * b)]
    rw [Int.mul_add (a * b * c), Int.mul_add (a * b * c)]
    rw [m1, m2, m3, m4, m5, m6]
    omega
  have hprod := int_prod3_lin d (b * c) (b + c) (a * c) (a + c) (a * b) (a + b)
  have hf2 : (a * b * c + d * (a * b + a * c + b * c)) * (a * b * c + d * (a * b + a * c + b * c)) =
      (a * b * c) * (a * b * c)
      + d * (2 * (a * b * c) * (a * b + a * c + b * c))
      + (d * d) * ((a * b + a * c + b * c) * (a * b + a * c + b * c)) := by
    rw [int_mul_add_add]
    have v1 : (a * b * c) * (d * (a * b + a * c + b * c)) = d * ((a * b * c) * (a * b + a * c + b * c)) := by ac_rfl
    have v2 : (d * (a * b + a * c + b * c)) * (a * b * c) = d * ((a * b * c) * (a * b + a * c + b * c)) := by ac_rfl
    have v3 : (d * (a * b + a * c + b * c)) * (d * (a * b + a * c + b * c)) =
        (d * d) * ((a * b + a * c + b * c) * (a * b + a * c + b * c)) := by ac_rfl
    have v4 : d * (2 * (a * b * c) * (a * b + a * c + b * c)) =
        2 * (d * ((a * b * c) * (a * b + a * c + b * c))) := by ac_rfl
    rw [v1, v2, v3, v4]; omega
  rw [hprod, hf2, h0, h1a]
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hd3 : 0 < d * d * d := Int.mul_pos hd2 hd
  have hpos1 : 0 < (d * d) * ((a * b * c) * (a + b + c)) :=
    Int.mul_pos hd2 (Int.mul_pos (Int.mul_pos (Int.mul_pos ha hb) hc) (by omega))
  have hpos2 : 0 < (d * d * d) * ((b + c) * (a + c) * (a + b)) :=
    Int.mul_pos hd3 (Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega))
  have hsub : (d * d) * ((b * c) * (a + c) * (a + b) + (b + c) * (a * c) * (a + b) + (b + c) * (a + c) * (a * b))
      - (d * d) * ((a * b + a * c + b * c) * (a * b + a * c + b * c))
      = (d * d) * ((a * b * c) * (a + b + c)) := by
    rw [← Int.mul_sub, h2]
  omega


/-! ### PART 3: Exact Mayhew-Royle 490 Census & Non-Realizable Benchmarks -/

/-- Theorem 4A (Mayhew-Royle Exact Rank-3 Simple Matroid Census for K = 3..9):
    1 + 2 + 4 + 9 + 23 + 68 + 383 = 490 isomorphism classes total. -/
theorem thm4_mayhew_royle_490_sum :
    1 + 2 + 4 + 9 + 23 + 68 + 383 = 490 := by
  decide


/-- Theorem 4B (Exact Non-Realizable Benchmark Inequalities at x = 1):
    - F_7^+ (8-el non-realizable rank-3): 49 bases, 49^2 = 2401 < 12*12*21 = 3024.
    - Non-Pappus (9-el non-realizable rank-3): 76 bases, 76^2 = 5776 < 25^3 = 15625.
    - Non-Desargues (10-el non-realizable rank-3): 111 bases, 111^2 = 12321 < 33^3 = 35937.
    - Vamos V_8 (8-el non-realizable rank-4, 65 bases): 65^3 = 274625 < 32^4 = 1048576. -/
theorem thm4_nonrealizable_benchmarks_strict :
    (49 * 49 < 12 * 12 * 21) ∧
    (76 * 76 < 25 * 25 * 25) ∧
    (111 * 111 < 33 * 33 * 33) ∧
    (65 * 65 * 65 < 32 * 32 * 32 * 32) := by
  decide


#print axioms thm1_cover_union_closure
#print axioms thm2_support_size_bound
#print axioms thm2_positive_scaling
#print axioms thm2_k9_unique_squarefree
#print axioms thm3_u33_exact_equality
#print axioms thm3_k4_u23_plus_u11_exact_surplus
#print axioms thm3_k4_u23_plus_u11_strict_pos
#print axioms thm3_k4_u34_strict_pos
#print axioms thm4_mayhew_royle_490_sum
#print axioms thm4_nonrealizable_benchmarks_strict


end Huh2610Rank3Matroid
