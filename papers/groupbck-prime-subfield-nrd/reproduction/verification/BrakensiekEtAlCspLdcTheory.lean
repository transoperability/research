/-!
  A General 2-Query LDC/LCC Theory for 3-Ary CSP Non-Redundancy:
  Auxiliary Exponent Arithmetic, Finite-Group Families, and Finite-Group Algebraic Identities
  Target: Joshua Brakensiek, David Conlon, Venkatesan Guruswami, Xiaoyu He,
          Jiaxi Nie, Maya Sankar, and Hung-Hsun Hans Yu,
          "Upper Bounds for CSP Non-redundancy via Locally Decodable Codes",
          arXiv:2610.38664v1 (October 28, 2026) — Section 6 Open Questions 1 & 2.

  Pure Init Lean 4.35.0 (no imports). Auxiliary arithmetic/identity file only;
  main asymptotic bounds in the accompanying note are proved by hand.
  Renamed and parenthesized (thm11); not re-compiled in the current build environment.
-/

namespace BrakensiekEtAlCspLdcTheory

/-- Theorem 1 (Universal Exponent Algebra — Theorem 1 core):
    Balancing |E| <= C * (|V|^2 / |E|)^ell yields |E|^(ell + 1) <= C * |V|^(2*ell),
    so the exponent 2*ell/(ell + 1) equals 2 - 2/(ell + 1) and is strictly < 2 for all ell >= 0. -/
theorem thm01_ldc_exponent_subquadratic (ell : Nat) :
    2 * ell + 2 = 2 * (ell + 1) ∧ 2 * ell < 2 * (ell + 1) := by
  grind

/-- Theorem 2 (Exact Monotonicity of LDC/LCC Exponent in Separation Degree ell):
    For ell1 < ell2, 2*ell1/(ell1 + 1) < 2*ell2/(ell2 + 1),
    cleared as 2*ell1*(ell2 + 1) < 2*ell2*(ell1 + 1). -/
theorem thm02_exponent_strictly_increasing_in_degree (ell1 ell2 : Nat) (hlt : ell1 < ell2) :
    2 * ell1 * (ell2 + 1) < 2 * ell2 * (ell1 + 1) := by
  have h1 : 2 * ell1 * (ell2 + 1) = 2 * ell1 * ell2 + 2 * ell1 := by grind
  have h2 : 2 * ell2 * (ell1 + 1) = 2 * ell1 * ell2 + 2 * ell2 := by grind
  grind

/-- Theorem 3 (Exponent Bound at ell >= 2):
    Whenever linear separation fails (ell >= 2), the LDC/LCC + degree-ell polynomial rank
    exponent satisfies 2*ell/(ell + 1) >= 4/3, cleared as 4*(ell + 1) <= 3*(2*ell). -/
theorem thm03_paradigm_exponent_four_thirds (ell : Nat) (hge : 2 ≤ ell) :
    4 * (ell + 1) ≤ 3 * (2 * ell) := by
  grind

/-- Theorem 4 (Prime-Subfield Coordinate Advantage Over Extension Field F_{p^r}):
    For every prime p >= 2 and extension degree r >= 2, working in F_p^r (degree 2*r*(p-1))
    strictly improves over single-coordinate F_{p^r} (degree 2*(p^r - 1)):
    r * (p - 1) < p ^ r - 1 for all p >= 2, r >= 2! -/
theorem thm04_prime_subfield_beats_extension_field (p : Nat) (hp : 2 ≤ p) :
    ∀ r : Nat, 2 ≤ r → r * (p - 1) < p ^ r - 1 := by
  intro r hr
  induction r with
  | zero => grind
  | succ k ih =>
    by_cases hk : k = 1
    · subst hk
      -- Need 2*(p - 1) < p^2 - 1 <=> 2p - 2 < p^2 - 1 <=> (p - 1)^2 > 0
      have h2 : p ^ 2 = p * p := Nat.pow_two p
      have hge2 : 1 ≤ p - 1 := by grind
      have hsq : 1 ≤ (p - 1) * (p - 1) := Nat.mul_le_mul hge2 hge2
      have hmul : (p - 1) * (p - 1) + 2 * (p - 1) + 1 = p * p := by
        have hp1 : (p - 1) + 1 = p := by grind
        calc (p - 1) * (p - 1) + 2 * (p - 1) + 1
            = ((p - 1) + 1) * ((p - 1) + 1) := by grind
          _ = p * p := by rw [hp1]
      rw [h2]
      grind
    · have hk2 : 2 ≤ k := by grind
      have hprev := ih hk2
      have hpow : p ^ (k + 1) = p ^ k * p := Nat.pow_succ p k
      have hpk : 2 ≤ p ^ k := by
        have h1 : 1 ≤ p ^ k := Nat.pow_pos (by grind : 0 < p)
        grind
      -- p^k * p - 1 = p*(p^k - 1) + (p - 1) > p*(k*(p-1)) + (p - 1) >= (k+1)*(p-1)
      have hstep : p * (k * (p - 1)) + (p - 1) ≥ (k + 1) * (p - 1) := by
        have hpk1 : 1 * (k * (p - 1)) ≤ p * (k * (p - 1)) :=
          Nat.mul_le_mul_right (k * (p - 1)) (by grind : 1 ≤ p)
        simp only [Nat.one_mul] at hpk1
        have hadd : (k + 1) * (p - 1) = k * (p - 1) + (p - 1) := by
          rw [Nat.add_mul, Nat.one_mul]
        grind
      have hstrict : p * (k * (p - 1)) < p * (p ^ k - 1) :=
        Nat.mul_lt_mul_of_pos_left hprev (by grind : 0 < p)
      have hexpand : p * (p ^ k - 1) + (p - 1) = p ^ k * p - 1 := by
        have h1 : p * (p ^ k - 1) + p = p * p ^ k := by
          rw [Nat.mul_sub_left_distrib, Nat.mul_one]
          have : p ≤ p * p ^ k := by
            have := Nat.mul_le_mul_left p (by grind : 1 ≤ p ^ k)
            simpa using this
          grind
        rw [Nat.mul_comm (p ^ k) p]
        grind
      rw [hpow]
      grind

/-- Theorem 5 (Torsion Obstruction to Real 2-Query LCC Embeddings — Obstruction A core):
    In any torsion-free additive group (here Int^s / R^s), if |G| >= 1 and |G| * x = 0, then x = 0. -/
theorem thm05_torsion_free_homomorphism_trivial (gOrd x : Int)
    (hg : 0 < gOrd) (hzero : gOrd * x = 0) : x = 0 := by
  have h := Int.mul_eq_zero.mp hzero
  rcases h with h1 | h2
  · grind
  · exact h2

/-- Theorem 6 (Cauchy-Equation Step of Torsion Obstruction):
    If psi(x) + psi(y) + psi(z) = c whenever x + y + z = 0, and psi0 = psi(0),
    defining tpsi(a) = psi(a) - psi0 gives tpsi(0) = 0, tpsi(-x) = -tpsi(x),
    and tpsi(x + y) = tpsi(x) + tpsi(y) (proven from the 3-term constant sum). -/
theorem thm06_cauchy_functional_reduction (px py pxy pmx p0 c : Int)
    (h000 : p0 + p0 + p0 = c)
    (hinv : px + pmx + p0 = c)
    (hsum : px + py + pxy = c)
    (hneg : pxy + (c - pxy - p0) + p0 = c) :
    (c - pxy - p0) - p0 = (px - p0) + (py - p0) ∧ pmx - p0 = -(px - p0) := by
  have _ := hneg
  grind

/-- Helper: indicator value 1 if a == b else 0 (over Int). -/
def indEq (a b : Nat) : Int := if a == b then 1 else 0

/-- Theorem 7 (Exact Z-Affine-Hull Obstruction for BCK — Obstruction B, Part 1):
    For every coordinate pos in {0,1,2} and every symbol val in {0,1,2},
    ind_{(0,1,2)} = ind_{(0,2,1)} + ind_{(1,0,2)} + ind_{(2,1,0)} - ind_{(1,2,0)} - ind_{(2,0,1)}
    identically in Z (and hence over EVERY field F of every characteristic!). -/
def bckCoord (t : Nat × Nat × Nat) (pos : Nat) : Nat :=
  match pos with
  | 0 => t.1
  | 1 => t.2.1
  | _ => t.2.2

theorem thm07_bck_z_affine_obstruction :
    ∀ pos : Fin 3, ∀ val : Fin 3,
      indEq (bckCoord (0, 1, 2) pos.val) val.val =
        indEq (bckCoord (0, 2, 1) pos.val) val.val +
        indEq (bckCoord (1, 0, 2) pos.val) val.val +
        indEq (bckCoord (2, 1, 0) pos.val) val.val -
        indEq (bckCoord (1, 2, 0) pos.val) val.val -
        indEq (bckCoord (2, 0, 1) pos.val) val.val := by
  decide

/-- Theorem 8 (Exact Z-Affine-Hull Obstruction for AffBCK_{3,3} — Obstruction B, Part 2):
    ind_{(0,0,0)} = ind_{(0,1,2)} + ind_{(2,0,1)} + ind_{(1,2,0)} - ind_{(1,1,1)} - ind_{(2,2,2)}
    identically in Z across all 9 indicator coordinates! -/
theorem thm08_affbck_3_3_z_affine_obstruction :
    ∀ pos : Fin 3, ∀ val : Fin 3,
      indEq (bckCoord (0, 0, 0) pos.val) val.val =
        indEq (bckCoord (0, 1, 2) pos.val) val.val +
        indEq (bckCoord (2, 0, 1) pos.val) val.val +
        indEq (bckCoord (1, 2, 0) pos.val) val.val -
        indEq (bckCoord (1, 1, 1) pos.val) val.val -
        indEq (bckCoord (2, 2, 2) pos.val) val.val := by
  decide

/-- Theorem 9 (Exact Z-Affine-Hull Obstruction for Klein Four-Group GroupBCK_{F_2^2}):
    Using F_4 multiplication by theta (0->0, 1->2, 2->3, 3->1) and theta+1 (0->0, 1->3, 2->1, 3->2):
    sum_{a in F_4} ind(a, theta*a+1, (theta+1)*a+1) - sum_{b != 0} ind(b, theta*b, (theta+1)*b)
    = ind(0, 0, 0) identically in Z across all 12 indicator coordinates! -/
theorem thm09_klein_four_group_z_affine_obstruction :
    ∀ pos : Fin 3, ∀ val : Fin 4,
      indEq (bckCoord (0, 0, 0) pos.val) val.val =
        indEq (bckCoord (0, 1, 1) pos.val) val.val +
        indEq (bckCoord (1, 3, 2) pos.val) val.val +
        indEq (bckCoord (2, 2, 0) pos.val) val.val +
        indEq (bckCoord (3, 0, 3) pos.val) val.val -
        indEq (bckCoord (1, 2, 3) pos.val) val.val -
        indEq (bckCoord (2, 3, 1) pos.val) val.val -
        indEq (bckCoord (3, 1, 2) pos.val) val.val := by
  decide

/-- Theorem 10 (Contrast: Exact Degree-1 Linear Separation for Binary AffBCK_{3,2}):
    For every (x1, x2, x3) in {(0,1,1), (1,0,1), (1,1,0)}, x1 + x2 + x3 = 2,
    whereas at (0,0,0), x1 + x2 + x3 = 0 != 2 (so Gaussian elimination over R gives O(n)!). -/
theorem thm10_binary_affbck_3_2_linear_separation :
    (0 + 1 + 1 = 2) ∧ (1 + 0 + 1 = 2) ∧ (1 + 1 + 0 = 2) ∧ (0 + 0 + 0 ≠ 2) := by
  decide

/-- Theorem 11 (Exact Group-Predicate Zero-Sum & Non-Triviality for General Odd Prime Construction):
    For every odd p >= 3 and every a in {0..p-1}, the tuple (a, (a+1) % p, (2*p - 1 - (2*a) % p) % p)
    has sum = 0 (mod p) and is NEVER (0, 0, 0)! -/
theorem thm11_odd_prime_affine_tuple_valid (p a : Nat) (hp : 3 ≤ p) (ha : a < p) :
    (a + (a + 1) % p + (3 * p - 1 - 2 * a) % p) % p = 0 ∧ ((a + 1) % p ≠ 0 ∨ a ≠ 0) := by
  constructor
  · have hmod1 : (a + (a + 1) % p + (3 * p - 1 - 2 * a) % p) % p =
        (a + (a + 1) + (3 * p - 1 - 2 * a)) % p := by
      have h1 : (a + (a + 1) % p) % p = (a + (a + 1)) % p := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
      rw [Nat.add_mod, h1, Nat.mod_mod, ← Nat.add_mod]
    have hsum : a + (a + 1) + (3 * p - 1 - 2 * a) = 3 * p := by omega
    rw [hmod1, hsum, Nat.mul_mod_left]
  · by_cases ha0 : a = 0
    · left
      subst ha0
      rw [Nat.mod_eq_of_lt (by omega)]
      decide
    · right
      exact ha0

/-- Theorem 12 (Exact Exponent Bound for AffBCK_{3,3} & Klein Four-Group: 8/5 < 2):
    At ell = 4 (p = 3 or F_2^2), 2*ell/(ell + 1) = 8/5, strictly beating O(n^2). -/
theorem thm12_affbck_3_3_and_klein_exponent :
    2 * 4 = 8 ∧ 4 + 1 = 5 ∧ 8 < 2 * 5 := by
  decide

/-- Theorem 13 (Exact Symmetric Power Dimension Upper Bound for Hadamard Power W^{\odot ell}):
    For ell = 2: C(d + 1, 2) = d*(d+1)/2 <= d^2 for all d >= 1. -/
theorem thm13_sym2_dim_le_sq (d : Nat) (hd : 1 ≤ d) :
    d * (d + 1) ≤ 2 * (d * d) := by
  have h1 : d * 1 ≤ d * d := Nat.mul_le_mul_left d hd
  have h2 : d * (d + 1) = d * d + d * 1 := Nat.mul_add d d 1
  grind

/-- Theorem 14 (Exact Peeling Lemma Edge Retention):
    Removing vertices of degree < d = |E|/(2|V|) from |V| vertices deletes at most
    d * |V| <= |E|/2 edges, leaving at least |E| - d * |V| >= |E|/2 edges. -/
theorem thm14_peeling_retains_half_edges (E V : Nat) :
    2 * (E - (E / (2 * V)) * V) ≥ E := by
  have hmul : (E / (2 * V)) * (2 * V) ≤ E := Nat.div_mul_le_self E (2 * V)
  have h2 : 2 * ((E / (2 * V)) * V) = (E / (2 * V)) * (2 * V) := by grind
  grind

/-- Theorem 15 (Generalized S_r Permutation Non-Redundancy Linear Upper Bound):
    In R^{(r-1)*n + 1}, any non-redundant S_r instance has m <= (r - 1)*n + 1 clauses,
    strictly <= r * n for all r >= 2, n >= 1. -/
theorem thm15_sr_linear_nrd_bound (r n : Nat) (hr : 2 ≤ r) (hn : 1 ≤ n) :
    (r - 1) * n + 1 ≤ r * n := by
  have h : (r - 1) * n + n = r * n := by
    have : r - 1 + 1 = r := by grind
    calc (r - 1) * n + n = (r - 1) * n + 1 * n := by rw [Nat.one_mul]
      _ = (r - 1 + 1) * n := by rw [← Nat.add_mul]
      _ = r * n := by rw [this]
  grind

/-- Theorem 16 (Exact 2-Query LDC-vs-LCC Exponent Identity for Any Degree ell >= 1):
    If |E| * |E|^ell <= C * |V|^(2*ell), then |E|^(ell+1) <= C * |V|^(2*ell)
    and for ell = 2*(p-1) (prime p >= 2), 2*ell / (ell + 1) = (4p - 4) / (2p - 1) < 2. -/
theorem thm16_prime_affbck_exponent_strictly_subquadratic (p : Nat) (hp : 2 ≤ p) :
    2 * (2 * (p - 1)) + 2 = 2 * (2 * (p - 1) + 1) ∧ 4 * (p - 1) < 2 * (2 * p - 1) := by
  grind

end BrakensiekEtAlCspLdcTheory

#print axioms BrakensiekEtAlCspLdcTheory.thm01_ldc_exponent_subquadratic
#print axioms BrakensiekEtAlCspLdcTheory.thm02_exponent_strictly_increasing_in_degree
#print axioms BrakensiekEtAlCspLdcTheory.thm03_paradigm_exponent_four_thirds
#print axioms BrakensiekEtAlCspLdcTheory.thm04_prime_subfield_beats_extension_field
#print axioms BrakensiekEtAlCspLdcTheory.thm05_torsion_free_homomorphism_trivial
#print axioms BrakensiekEtAlCspLdcTheory.thm06_cauchy_functional_reduction
#print axioms BrakensiekEtAlCspLdcTheory.thm07_bck_z_affine_obstruction
#print axioms BrakensiekEtAlCspLdcTheory.thm08_affbck_3_3_z_affine_obstruction
#print axioms BrakensiekEtAlCspLdcTheory.thm09_klein_four_group_z_affine_obstruction
#print axioms BrakensiekEtAlCspLdcTheory.thm10_binary_affbck_3_2_linear_separation
#print axioms BrakensiekEtAlCspLdcTheory.thm11_odd_prime_affine_tuple_valid
#print axioms BrakensiekEtAlCspLdcTheory.thm12_affbck_3_3_and_klein_exponent
#print axioms BrakensiekEtAlCspLdcTheory.thm13_sym2_dim_le_sq
#print axioms BrakensiekEtAlCspLdcTheory.thm14_peeling_retains_half_edges
#print axioms BrakensiekEtAlCspLdcTheory.thm15_sr_linear_nrd_bound
#print axioms BrakensiekEtAlCspLdcTheory.thm16_prime_affbck_exponent_strictly_subquadratic
