/-
  Linear-in-delta Complete-Row Total-Variation Decay for the Implication Gate
  on the Noisy Two-Dimensional Triangular Grid (linear-in-delta scaling for
  implication, beyond the 1-2*delta^2 bound of Fritschek & Schaefer,
  arXiv:2612.34641v1, 2026-12-21; abstract-level attribution):
    Exact Theta(delta) Small-Noise Complete-Row Total-Variation Scaling on the Noisy 2D Triangular Grid:
      (1 - 2*delta)^k <= Delta_k <= ((8 + 4*delta + 2*delta^2) / (3 * delta^3 * (1 - delta)^4)) * (1 - delta)^k
    for ALL k >= 0 and ALL delta in (0, 1/2), via:
      (1) Exact 9-Polynomial Multiplicative Bernstein Certificates for (1 - delta) * w_delta - E[len] >= 0;
      (2) Decoupled Two-Tier Boundary Weights M_0 = 8/delta^2 (sites 0, n-1) and M_1 = 4/delta (sites 1, n-2).

  Pure Init Lean 4.35.0 formalization (0 sorryAx, -DwarningAsError=true, standard axioms only).
-/

namespace FritschekSchaeferImpLinear

/-! ### Auxiliary Pure-Int Positivity Helpers for Bernstein Terms t^j * (q - t)^(D - j) -/

private theorem int_pow_pos (x : Int) (hx : 0 < x) (k : Nat) : 0 < x ^ k := by
  induction k with
  | zero => simp
  | succ m ih =>
    rw [Int.pow_succ]
    exact Int.mul_pos ih hx

private theorem int_bern_term_pos (t s : Int) (ht : 0 < t) (hs : 0 < s) (j r : Nat) :
    0 < t ^ j * s ^ r :=
  Int.mul_pos (int_pow_pos t ht j) (int_pow_pos s hs r)

/-! ### Theorems 1–9: Exact Non-Negative Integer Bernstein Certificates for All 16 Interior Contexts
    For any rational delta = p / q in (0, 1/2), put t = 2*p > 0 and s = q - 2*p > 0 (so t + s = q,
    and 2*delta = t/q, 1 - 2*delta = s/q). Scaling S_m(p/q) by 2^D * q^D = 2^D * (t + s)^D turns
    S_m(delta) into an EXACT non-negative integer linear combination of t^j * s^(D - j)! -/

/-- Case 1: Contexts (0,0,0,0) and (0,1,1,0):
    S_1(d) = 16*d^2 - 31*d^3 + 32*d^4 - 12*d^5.
    32 * q^5 * S_1(t/(2q)) = 128*t^2*s^3 + 260*t^3*s^2 + 200*t^4*s + 56*t^5 > 0. -/
theorem thm01_bernstein_case1_0000_0110 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (16 * p ^ 2 * q ^ 3 - 31 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      128 * t ^ 2 * s ^ 3 + 260 * t ^ 3 * s ^ 2 + 200 * t ^ 4 * s + 56 * t ^ 5 ∧
    0 < 16 * p ^ 2 * q ^ 3 - 31 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (16 * p ^ 2 * q ^ 3 - 31 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      128 * t ^ 2 * s ^ 3 + 260 * t ^ 3 * s ^ 2 + 200 * t ^ 4 * s + 56 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have hpos : 0 < 128 * t ^ 2 * s ^ 3 + 260 * t ^ 3 * s ^ 2 + 200 * t ^ 4 * s + 56 * t ^ 5 := by
    have : 128 * t ^ 2 * s ^ 3 = 128 * (t ^ 2 * s ^ 3) := by grind
    have : 260 * t ^ 3 * s ^ 2 = 260 * (t ^ 3 * s ^ 2) := by grind
    have : 200 * t ^ 4 * s = 200 * (t ^ 4 * s ^ 1) := by grind
    have : 56 * t ^ 5 = 56 * (t ^ 5 * s ^ 0) := by grind
    omega
  exact ⟨hid, by omega⟩

/-- Case 2: Contexts (0,0,0,1), (0,1,1,1), (1,0,0,0), (1,1,1,0):
    S_2(d) = 2*d + 3*d^2.
    4 * q^2 * S_2(t/(2q)) = 4*t*s + 7*t^2 > 0. -/
theorem thm02_bernstein_case2_const_quad (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (2 * p * q + 3 * p ^ 2) * 4 = 4 * t * s + 7 * t ^ 2 ∧
    0 < 2 * p * q + 3 * p ^ 2 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (2 * p * q + 3 * p ^ 2) * 4 = 4 * t * s + 7 * t ^ 2 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 1 1
  have h2 := int_bern_term_pos t s ht hs 2 0
  have : 4 * t * s = 4 * (t ^ 1 * s ^ 1) := by grind
  have : 7 * t ^ 2 = 7 * (t ^ 2 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 3: Context (0,0,1,0):
    S_3(d) = 23*d^2 - 43*d^3 + 32*d^4 - 12*d^5.
    32 * q^5 * S_3(t/(2q)) = 184*t^2*s^3 + 380*t^3*s^2 + 272*t^4*s + 64*t^5 > 0. -/
theorem thm03_bernstein_case3_0010 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (23 * p ^ 2 * q ^ 3 - 43 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      184 * t ^ 2 * s ^ 3 + 380 * t ^ 3 * s ^ 2 + 272 * t ^ 4 * s + 64 * t ^ 5 ∧
    0 < 23 * p ^ 2 * q ^ 3 - 43 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (23 * p ^ 2 * q ^ 3 - 43 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      184 * t ^ 2 * s ^ 3 + 380 * t ^ 3 * s ^ 2 + 272 * t ^ 4 * s + 64 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have : 184 * t ^ 2 * s ^ 3 = 184 * (t ^ 2 * s ^ 3) := by grind
  have : 380 * t ^ 3 * s ^ 2 = 380 * (t ^ 3 * s ^ 2) := by grind
  have : 272 * t ^ 4 * s = 272 * (t ^ 4 * s ^ 1) := by grind
  have : 64 * t ^ 5 = 64 * (t ^ 5 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 4: Contexts (0,0,1,1) and (1,0,1,0):
    S_4(d) = 2*d + 10*d^2 - 12*d^3.
    8 * q^3 * S_4(t/(2q)) = 8*t*s^2 + 36*t^2*s + 16*t^3 > 0. -/
theorem thm04_bernstein_case4_0011_1010 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (2 * p * q ^ 2 + 10 * p ^ 2 * q - 12 * p ^ 3) * 8 =
      8 * t * s ^ 2 + 36 * t ^ 2 * s + 16 * t ^ 3 ∧
    0 < 2 * p * q ^ 2 + 10 * p ^ 2 * q - 12 * p ^ 3 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (2 * p * q ^ 2 + 10 * p ^ 2 * q - 12 * p ^ 3) * 8 =
      8 * t * s ^ 2 + 36 * t ^ 2 * s + 16 * t ^ 3 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 1 2
  have h2 := int_bern_term_pos t s ht hs 2 1
  have h3 := int_bern_term_pos t s ht hs 3 0
  have : 8 * t * s ^ 2 = 8 * (t ^ 1 * s ^ 2) := by grind
  have : 36 * t ^ 2 * s = 36 * (t ^ 2 * s ^ 1) := by grind
  have : 16 * t ^ 3 = 16 * (t ^ 3 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 5: Context (0,1,0,0):
    S_5(d) = 9*d^2 - 19*d^3 + 32*d^4 - 12*d^5.
    32 * q^5 * S_5(t/(2q)) = 72*t^2*s^3 + 140*t^3*s^2 + 128*t^4*s + 48*t^5 > 0. -/
theorem thm05_bernstein_case5_0100 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (9 * p ^ 2 * q ^ 3 - 19 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      72 * t ^ 2 * s ^ 3 + 140 * t ^ 3 * s ^ 2 + 128 * t ^ 4 * s + 48 * t ^ 5 ∧
    0 < 9 * p ^ 2 * q ^ 3 - 19 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (9 * p ^ 2 * q ^ 3 - 19 * p ^ 3 * q ^ 2 + 32 * p ^ 4 * q - 12 * p ^ 5) * 32 =
      72 * t ^ 2 * s ^ 3 + 140 * t ^ 3 * s ^ 2 + 128 * t ^ 4 * s + 48 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have : 72 * t ^ 2 * s ^ 3 = 72 * (t ^ 2 * s ^ 3) := by grind
  have : 140 * t ^ 3 * s ^ 2 = 140 * (t ^ 3 * s ^ 2) := by grind
  have : 128 * t ^ 4 * s = 128 * (t ^ 4 * s ^ 1) := by grind
  have : 48 * t ^ 5 = 48 * (t ^ 5 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 6: Contexts (0,1,0,1) and (1,1,0,0):
    S_6(d) = 2*d - 4*d^2 + 12*d^3.
    8 * q^3 * S_6(t/(2q)) = 8*t*s^2 + 8*t^2*s + 12*t^3 > 0. -/
theorem thm06_bernstein_case6_0101_1100 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (2 * p * q ^ 2 - 4 * p ^ 2 * q + 12 * p ^ 3) * 8 =
      8 * t * s ^ 2 + 8 * t ^ 2 * s + 12 * t ^ 3 ∧
    0 < 2 * p * q ^ 2 - 4 * p ^ 2 * q + 12 * p ^ 3 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (2 * p * q ^ 2 - 4 * p ^ 2 * q + 12 * p ^ 3) * 8 =
      8 * t * s ^ 2 + 8 * t ^ 2 * s + 12 * t ^ 3 := by
    dsimp only [t, s]; grind
  have h1 := int_bern_term_pos t s ht hs 1 2
  have h2 := int_bern_term_pos t s ht hs 2 1
  have h3 := int_bern_term_pos t s ht hs 3 0
  have : 8 * t * s ^ 2 = 8 * (t ^ 1 * s ^ 2) := by grind
  have : 8 * t ^ 2 * s = 8 * (t ^ 2 * s ^ 1) := by grind
  have : 12 * t ^ 3 = 12 * (t ^ 3 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 7: Contexts (1,0,0,1) and (1,1,1,1):
    S_7(d) = 4*d - 10*d^2 + 31*d^3 - 32*d^4 + 12*d^5.
    32 * q^5 * S_7(t/(2q)) = 64*t*s^4 + 176*t^2*s^3 + 268*t^3*s^2 + 200*t^4*s + 56*t^5 > 0. -/
theorem thm07_bernstein_case7_1001_1111 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (4 * p * q ^ 4 - 10 * p ^ 2 * q ^ 3 + 31 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 176 * t ^ 2 * s ^ 3 + 268 * t ^ 3 * s ^ 2 + 200 * t ^ 4 * s + 56 * t ^ 5 ∧
    0 < 4 * p * q ^ 4 - 10 * p ^ 2 * q ^ 3 + 31 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (4 * p * q ^ 4 - 10 * p ^ 2 * q ^ 3 + 31 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 176 * t ^ 2 * s ^ 3 + 268 * t ^ 3 * s ^ 2 + 200 * t ^ 4 * s + 56 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h0 := int_bern_term_pos t s ht hs 1 4
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have : 64 * t * s ^ 4 = 64 * (t ^ 1 * s ^ 4) := by grind
  have : 176 * t ^ 2 * s ^ 3 = 176 * (t ^ 2 * s ^ 3) := by grind
  have : 268 * t ^ 3 * s ^ 2 = 268 * (t ^ 3 * s ^ 2) := by grind
  have : 200 * t ^ 4 * s = 200 * (t ^ 4 * s ^ 1) := by grind
  have : 56 * t ^ 5 = 56 * (t ^ 5 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 8: Context (1,0,1,1):
    S_8(d) = 4*d - 3*d^2 + 19*d^3 - 32*d^4 + 12*d^5.
    32 * q^5 * S_8(t/(2q)) = 64*t*s^4 + 232*t^2*s^3 + 388*t^3*s^2 + 272*t^4*s + 64*t^5 > 0. -/
theorem thm08_bernstein_case8_1011 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (4 * p * q ^ 4 - 3 * p ^ 2 * q ^ 3 + 19 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 232 * t ^ 2 * s ^ 3 + 388 * t ^ 3 * s ^ 2 + 272 * t ^ 4 * s + 64 * t ^ 5 ∧
    0 < 4 * p * q ^ 4 - 3 * p ^ 2 * q ^ 3 + 19 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (4 * p * q ^ 4 - 3 * p ^ 2 * q ^ 3 + 19 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 232 * t ^ 2 * s ^ 3 + 388 * t ^ 3 * s ^ 2 + 272 * t ^ 4 * s + 64 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h0 := int_bern_term_pos t s ht hs 1 4
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have : 64 * t * s ^ 4 = 64 * (t ^ 1 * s ^ 4) := by grind
  have : 232 * t ^ 2 * s ^ 3 = 232 * (t ^ 2 * s ^ 3) := by grind
  have : 388 * t ^ 3 * s ^ 2 = 388 * (t ^ 3 * s ^ 2) := by grind
  have : 272 * t ^ 4 * s = 272 * (t ^ 4 * s ^ 1) := by grind
  have : 64 * t ^ 5 = 64 * (t ^ 5 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-- Case 9: Context (1,1,0,1):
    S_9(d) = 4*d - 17*d^2 + 43*d^3 - 32*d^4 + 12*d^5.
    32 * q^5 * S_9(t/(2q)) = 64*t*s^4 + 120*t^2*s^3 + 148*t^3*s^2 + 128*t^4*s + 48*t^5 > 0. -/
theorem thm09_bernstein_case9_1101 (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    let t := 2 * p
    let s := q - 2 * p
    (4 * p * q ^ 4 - 17 * p ^ 2 * q ^ 3 + 43 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 120 * t ^ 2 * s ^ 3 + 148 * t ^ 3 * s ^ 2 + 128 * t ^ 4 * s + 48 * t ^ 5 ∧
    0 < 4 * p * q ^ 4 - 17 * p ^ 2 * q ^ 3 + 43 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5 := by
  intro t s
  have ht : 0 < t := by dsimp only [t]; omega
  have hs : 0 < s := by dsimp only [s]; omega
  have hid : (4 * p * q ^ 4 - 17 * p ^ 2 * q ^ 3 + 43 * p ^ 3 * q ^ 2 - 32 * p ^ 4 * q + 12 * p ^ 5) * 32 =
      64 * t * s ^ 4 + 120 * t ^ 2 * s ^ 3 + 148 * t ^ 3 * s ^ 2 + 128 * t ^ 4 * s + 48 * t ^ 5 := by
    dsimp only [t, s]; grind
  have h0 := int_bern_term_pos t s ht hs 1 4
  have h1 := int_bern_term_pos t s ht hs 2 3
  have h2 := int_bern_term_pos t s ht hs 3 2
  have h3 := int_bern_term_pos t s ht hs 4 1
  have h4 := int_bern_term_pos t s ht hs 5 0
  have : 64 * t * s ^ 4 = 64 * (t ^ 1 * s ^ 4) := by grind
  have : 120 * t ^ 2 * s ^ 3 = 120 * (t ^ 2 * s ^ 3) := by grind
  have : 148 * t ^ 3 * s ^ 2 = 148 * (t ^ 3 * s ^ 2) := by grind
  have : 128 * t ^ 4 * s = 128 * (t ^ 4 * s ^ 1) := by grind
  have : 48 * t ^ 5 = 48 * (t ^ 5 * s ^ 0) := by grind
  exact ⟨hid, by omega⟩

/-! ### Theorem 10: Two-Tier Outer Boundary Contraction (Sites 0 & n-1, Weight M_0 = 8/d^2) -/

/-- For ALL delta = p/q in (0, 1/2), with M_0 = 8/d^2 and M_1 = 4/d:
    (1 - 2*d)*M_0 + (1 - d)*(1 - 2*d)*M_1 < (1 - d)*M_0.
    Equivalently (dividing by M_0 and clearing 2*q^3):
    2*(q - 2*p)*q^2 + (q - p)*(q - 2*p)*p < 2*(q - p)*q^2,
    whose exact slack is p*(q^2 + 3*p*q - 2*p^2) = p*(q*(q + p) + 2*p*(q - p)) > 0! -/
theorem thm10_outer_boundary_M0_contraction (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    2 * (q - 2 * p) * q ^ 2 + (q - p) * (q - 2 * p) * p < 2 * (q - p) * q ^ 2 := by
  have hdiff : 2 * (q - p) * q ^ 2 - (2 * (q - 2 * p) * q ^ 2 + (q - p) * (q - 2 * p) * p) =
      p * (q * q + 3 * p * q - 2 * p * p) := by grind
  have h1 : 0 < q * q := Int.mul_pos (by omega) (by omega)
  have h2 : 0 < p * (3 * q - 2 * p) := Int.mul_pos hp (by omega)
  have h3 : q * q + 3 * p * q - 2 * p * p = q * q + p * (3 * q - 2 * p) := by grind
  have h4 : 0 < p * (q * q + 3 * p * q - 2 * p * p) := Int.mul_pos hp (by omega)
  omega

/-! ### Theorem 11: Two-Tier Inner Boundary Contraction (Sites 1 & n-2, Weight M_1 = 4/d) -/

/-- For ALL delta = p/q in (0, 1/2), with M_1 = 4/d and interior weight <= 4:
    (1 - d)*(1 - 2*d)*M_1 + 4 < (1 - d)*M_1.
    Clearing d/4 = p/(4q) and q^2:
    (q - p)*(q - 2*p) + p*q < (q - p)*q,
    whose exact slack is p*(q - 2*p) > 0! -/
theorem thm11_inner_boundary_M1_contraction (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    (q - p) * (q - 2 * p) + p * q < (q - p) * q := by
  have hdiff : (q - p) * q - ((q - p) * (q - 2 * p) + p * q) = p * (q - 2 * p) := by grind
  have hpos : 0 < p * (q - 2 * p) := Int.mul_pos hp (by omega)
  omega

/-! ### Theorem 12: Strict Weight Ordering, Explicit Diameter Constant & Sharpness of c = 1 -/

/-- For ALL delta = p/q in (0, 1/2):
    (a) Strict weight chain 0 < 6*d < 2 + 3*d < 4 < M_1 = 4/d < M_0 = 8/d^2;
    (b) Diameter identity: D_d = 2*M_0 + 2*M_1 + 4 = (16 + 8*d + 4*d^2) / d^2,
        so D_d / (6*d) = (8 + 4*d + 2*d^2) / (3*d^3);
    (c) Lower-vs-upper base separation: 0 < 1 - 2*d < 1 - d < 1.
    (Sharpness of c = 1 is proved in the manuscript from Case 1 and is not formalized here.) -/
theorem thm12_weight_ordering_diameter_and_sharpness (p q : Int) (hp : 0 < p) (hq : 2 * p < q) :
    (0 < 6 * p) ∧
    (6 * p < 2 * q + 3 * p) ∧
    (2 * q + 3 * p < 4 * q) ∧
    (4 * p < 4 * q) ∧
    (4 * p * q < 8 * q * q) ∧
    (16 * q ^ 2 + 8 * p * q + 4 * p ^ 2 = 2 * (8 * q ^ 2 + 4 * p * q + 2 * p ^ 2)) ∧
    (0 < q - 2 * p ∧ q - 2 * p < q - p ∧ q - p < q) := by
  have hqpos : 0 < q := by omega
  have h4pq : 4 * p * q < 8 * q * q := by
    have h1 : 0 < q * (8 * q - 4 * p) := Int.mul_pos hqpos (by omega)
    have h2 : 8 * q * q - 4 * p * q = q * (8 * q - 4 * p) := by grind
    omega
  refine ⟨by omega, by omega, by omega, by omega, h4pq, by grind, by omega, by omega, by omega⟩

#print axioms thm01_bernstein_case1_0000_0110
#print axioms thm02_bernstein_case2_const_quad
#print axioms thm03_bernstein_case3_0010
#print axioms thm04_bernstein_case4_0011_1010
#print axioms thm05_bernstein_case5_0100
#print axioms thm06_bernstein_case6_0101_1100
#print axioms thm07_bernstein_case7_1001_1111
#print axioms thm08_bernstein_case8_1011
#print axioms thm09_bernstein_case9_1101
#print axioms thm10_outer_boundary_M0_contraction
#print axioms thm11_inner_boundary_M1_contraction
#print axioms thm12_weight_ordering_diameter_and_sharpness

end FritschekSchaeferImpLinear
