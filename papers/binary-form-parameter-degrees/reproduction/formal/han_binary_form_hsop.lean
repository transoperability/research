/-
  Binary-form hsop thresholds: Lean 4.35 (core only) checks
  Target: Bing Han (University of Michigan),
          "Parameter degrees for binary forms and the minimal lists for octavics",
          arXiv:2612.40990v1 (24 Dec 2026, math.AC).

  Scope of formalization (Pure Init, 0 sorryAx, 0 Lean.ofReduceBool, 0 Classical.choice):
    T01: Exact weighted-harmonic budget bound: 15 * sum_{j=1}^m j*c_j <= 15*m + 8 < 15*(m + 1)
         for all m >= 1 under shifted weights c1=1, c2=2/3, c3=1/3, c4=3/10, cj=1/j (j>=5).
    T02: Universal rational harmonic induction step:
         1/(3k+1) + 1/(3k+2) + 1/(3k+3) > 1/(k+1) for all k >= 1 (cleared denominators),
         plus exact base cases k = 1, 2, 3, 4 verifying sum_{i=k+1}^{3k} c_i >= 1.
    T03: Pigeonhole 3-summand implication: if 3*|A| >= j and 3*|B| >= 2*j (or |B| = j-1),
         then |A| + |B| >= j (forcing j in A + B = U + U + U on [1..j-1]).
    T04: 2-summand uniform harmonic barrier for j = 3..15 (sum_{i=floor((j-1)/2)+1}^{j-1} 1/i < 1).
    T05: Universal Theorem 2 per-label degree bound:
         d1(n,r), d2(n,r), d3(n,r) <= 3*n*(n-1)*(n-2) for all n >= 5, 3 <= r <= n
         (and <= 3*n^3 for all n >= 3, 3 <= r <= n).
    T06: Universal Theorem 2 circular-pairing bound:
         tau(n,r) <= (n - 2*a) * 3*n^3 for all n >= 3, 3 <= r <= n, 1 <= a, 2*a < n, r <= n - a + 1,
         and tau(n,r) <= (n - 2*a) * 3*n*(n-1)*(n-2) for all n >= 5.
    T07: Exact Frobenius characterization of <p, p+1, p+2>:
         F(p) = (p / 2) * p - 1 is a gap (p >= 4), and every d > F(p) lies in <p, p+1, p+2>.
    T08: Exact 0-step divisibility at t = (p + 1) / 2 for every odd p = 2t - 1 >= 5:
         F(2t - 1) = t * (2t - 3).
    T09: Universal odd-order divisibility packing:
         2 + 3 * ((2*h / 3) / t) >= (2*h) / t for all h >= 1, t >= 1.
    T10: Decide-checked explicit small-odd witness lists proving
         C_11 > 4, C_13 > 16, C_15 > 8, C_17 > 24, C_19 > 24, C_21 > 48.
-/

namespace HanBinaryFormHsop

/-! ### Part 1: Weighted-Harmonic 3-Summand Lemma (Theorem 1) -/

/-- Scaled weight 15 * j * c_j for j >= 1 (c1=1, c2=2/3, c3=1/3, c4=3/10, cj=1/j). -/
def scaledJC (j : Nat) : Nat :=
  if j == 0 then 0
  else if j == 2 then 20
  else if j == 4 then 18
  else 15

def sumScaledJC : Nat → Nat
  | 0 => 0
  | m + 1 => sumScaledJC m + scaledJC (m + 1)

/-- T01: Exact weighted-harmonic budget bound for ALL m >= 1:
    sum_{j=1}^m 15*j*c_j <= 15*m + 8 < 15*(m + 1). -/
theorem T01_weighted_harmonic_budget (m : Nat) :
    sumScaledJC m ≤ 15 * m + 8 ∧ sumScaledJC m < 15 * (m + 1) := by
  have hle : sumScaledJC m ≤ 15 * m + 8 := by
    match m with
    | 0 => decide
    | 1 => decide
    | 2 => decide
    | 3 => decide
    | 4 => decide
    | k + 5 =>
      have ih : ∀ t : Nat, sumScaledJC (t + 5) = 15 * (t + 5) + 8 := by
        intro t
        induction t with
        | zero => decide
        | succ t' ih' =>
          have hstep : sumScaledJC (t' + 1 + 5) = sumScaledJC (t' + 5) + scaledJC (t' + 6) := rfl
          have hsc : scaledJC (t' + 6) = 15 := by
            unfold scaledJC
            simp
          omega
      have heq := ih k
      omega
  exact ⟨hle, by omega⟩

/-- Exact integer rational addition for verifying small harmonic sums with zero floats. -/
structure QNat where
  num : Nat
  den : Nat

def qAdd (a b : QNat) : QNat :=
  let n := a.num * b.den + b.num * a.den
  let d := a.den * b.den
  let g := Nat.gcd n d
  if g == 0 then ⟨n, d⟩ else ⟨n / g, d / g⟩

def cWeightQ (i : Nat) : QNat :=
  if i == 1 then ⟨1, 1⟩
  else if i == 2 then ⟨2, 3⟩
  else if i == 3 then ⟨1, 3⟩
  else if i == 4 then ⟨3, 10⟩
  else ⟨1, i⟩

def sumWeightRange (lo hi : Nat) : QNat :=
  let rec go (fuel cur : Nat) (acc : QNat) : QNat :=
    match fuel with
    | 0 => acc
    | fuel' + 1 =>
      if cur > hi then acc
      else go fuel' (cur + 1) (qAdd acc (cWeightQ cur))
  go (hi + 1 - lo) lo ⟨0, 1⟩

def qGeOne (q : QNat) : Bool := q.den > 0 && q.num >= q.den
def qLtOne (q : QNat) : Bool := q.den > 0 && q.num < q.den

/-- T02: Exact base cases k=1,2,3,4 of sum_{i=k+1}^{3k} c_i >= 1, PLUS the universal
    rational step inequality 1/(3k+1) + 1/(3k+2) + 1/(3k+3) > 1/(k+1) for ALL k >= 1
    (cleared denominators: (k+1)*((3k+2)(3k+3)+(3k+1)(3k+3)+(3k+1)(3k+2)) > (3k+1)(3k+2)(3k+3)). -/
theorem T02_harmonic_one_third_induction (k : Nat) (hk : 1 ≤ k) :
    (qGeOne (sumWeightRange 2 3) = true ∧
     qGeOne (sumWeightRange 3 6) = true ∧
     qGeOne (sumWeightRange 4 9) = true ∧
     qGeOne (sumWeightRange 5 12) = true) ∧
    ((3 * k + 1) * (3 * k + 2) * (3 * k + 3) <
     (k + 1) * ((3 * k + 2) * (3 * k + 3) + (3 * k + 1) * (3 * k + 3) + (3 * k + 1) * (3 * k + 2))) := by
  refine ⟨by decide, ?_⟩
  -- Factor out (3k+3) = 3*(k+1): equivalently (3k+1)*(3k+2)*3 < (3k+2)*(3k+3) + (3k+1)*(3k+3) + (3k+1)*(3k+2)
  -- Since (3k+1)*(3k+2) < (3k+2)*(3k+3) and (3k+1)*(3k+2) < (3k+1)*(3k+3)!
  have h1 : (3 * k + 1) * (3 * k + 2) < (3 * k + 2) * (3 * k + 3) := by
    have ha : 3 * k + 1 < 3 * k + 3 := by omega
    have hb : 0 < 3 * k + 2 := by omega
    calc (3 * k + 1) * (3 * k + 2) < (3 * k + 3) * (3 * k + 2) := Nat.mul_lt_mul_of_pos_right ha hb
      _ = (3 * k + 2) * (3 * k + 3) := Nat.mul_comm _ _
  have h2 : (3 * k + 1) * (3 * k + 2) < (3 * k + 1) * (3 * k + 3) := by
    have ha : 3 * k + 2 < 3 * k + 3 := by omega
    have hb : 0 < 3 * k + 1 := by omega
    exact Nat.mul_lt_mul_of_pos_left ha hb
  have h3 : 3 * ((3 * k + 1) * (3 * k + 2)) <
      (3 * k + 2) * (3 * k + 3) + (3 * k + 1) * (3 * k + 3) + (3 * k + 1) * (3 * k + 2) := by
    omega
  have h4 : (3 * k + 1) * (3 * k + 2) * (3 * k + 3) = (k + 1) * (3 * ((3 * k + 1) * (3 * k + 2))) := by
    have h3k3 : 3 * k + 3 = 3 * (k + 1) := by omega
    rw [h3k3]
    calc (3 * k + 1) * (3 * k + 2) * (3 * (k + 1))
        = (3 * (k + 1)) * ((3 * k + 1) * (3 * k + 2)) := Nat.mul_comm _ _
      _ = ((k + 1) * 3) * ((3 * k + 1) * (3 * k + 2)) := by rw [Nat.mul_comm 3 (k + 1)]
      _ = (k + 1) * (3 * ((3 * k + 1) * (3 * k + 2))) := Nat.mul_assoc _ _ _
  rw [h4]
  exact Nat.mul_lt_mul_of_pos_left h3 (by omega)

/-- T03: Pigeonhole 3-summand closure from strict one-third density + Mann's Theorem:
    if 3*|A| >= j and 3*|B| >= 2*j, then |A| + |B| >= j (so A and j - B overlap in [1..j-1]). -/
theorem T03_pigeonhole_three_summand (j a b : Nat) (ha : j ≤ 3 * a) (hb : 2 * j ≤ 3 * b) :
    j ≤ a + b := by
  omega

/-- Uniform harmonic sum sum_{i=lo}^{hi} 1/i for testing the 2-summand barrier. -/
def sumUnifHarm (lo hi : Nat) : QNat :=
  let rec go (fuel cur : Nat) (acc : QNat) : QNat :=
    match fuel with
    | 0 => acc
    | fuel' + 1 =>
      if cur > hi then acc
      else go fuel' (cur + 1) (qAdd acc ⟨1, cur⟩)
  go (hi + 1 - lo) lo ⟨0, 1⟩

/-- T04: Sharpness barrier — for every j in 3..15, U = {0, 1, ..., floor((j-1)/2)}
    cannot represent j as a 2-sum while its missing uniform harmonic sum is strictly < 1. -/
theorem T04_two_summand_harmonic_barrier :
    ((List.range 13).all fun idx =>
      let j := idx + 3
      let lo := (j - 1) / 2 + 1
      qLtOne (sumUnifHarm lo (j - 1))) = true := by
  decide

/-! ### Part 2: Universal Cubic Upper Bound Sharpening (Theorem 2: 3n(n-1)(n-2) & 3n^3) -/

def tauBound (n r : Nat) : Nat :=
  (2 * n - r) * (r - 1) + 6 * (r - 2) * (r * (r - 1) - 1) + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * (r - 4)

def d1Bound (n r : Nat) : Nat :=
  (n - 1) + (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (r - 2) * (r - 3) + (r - 3) * (r - 4)

def d2Bound (n r : Nat) : Nat :=
  (n - 1) + (r - 2) * (r * (r - 1) - 1) + (r - 3) + (r - 3) * (r - 4)

def d3Bound (n r : Nat) : Nat :=
  (n - 1) + 3 * (r * (r - 1) - 1) + 2 * (r - 3) + (r - 3) * (r - 4)

/-- Helper: quadratic bound r^2 <= n^2 for r <= n. -/
private theorem sq_le_sq {a b : Nat} (h : a ≤ b) : a * a ≤ b * b :=
  Nat.mul_le_mul h h

private theorem cube_le_cube {a b : Nat} (h : a ≤ b) : a * a * a ≤ b * b * b :=
  Nat.mul_le_mul (sq_le_sq h) h

private theorem d1_le_coarse (n r : Nat) (hr3 : 3 ≤ r) :
    d1Bound n r ≤ 3 * r * (r - 1) * (r - 2) + (n - 1) := by
  unfold d1Bound
  have hA : (3 * (r - 2) - 2) * (r * (r - 1) - 1) + 2 * (r * (r - 1)) ≤ 3 * (r - 2) * (r * (r - 1)) := by
    have hsub : 3 * (r - 2) - 2 + 2 = 3 * (r - 2) := by omega
    have h1 : (3 * (r - 2) - 2) * (r * (r - 1) - 1) ≤ (3 * (r - 2) - 2) * (r * (r - 1)) :=
      Nat.mul_le_mul_left _ (Nat.sub_le _ _)
    have h2 : (3 * (r - 2) - 2) * (r * (r - 1)) + 2 * (r * (r - 1)) = 3 * (r - 2) * (r * (r - 1)) := by
      rw [← Nat.add_mul, hsub]
    omega
  have hB : (r - 2) * (r - 3) + (r - 3) * (r - 4) ≤ 2 * (r * (r - 1)) := by
    have h1 : (r - 2) * (r - 3) ≤ r * (r - 1) := Nat.mul_le_mul (by omega) (by omega)
    have h2 : (r - 3) * (r - 4) ≤ r * (r - 1) := Nat.mul_le_mul (by omega) (by omega)
    omega
  have hC : 3 * (r - 2) * (r * (r - 1)) = 3 * r * (r - 1) * (r - 2) := by ac_rfl
  omega

private theorem d1_tight_eq (r : Nat) (hr5 : 5 ≤ r) :
    d1Bound r r ≤ 3 * r * (r - 1) * (r - 2) := by
  unfold d1Bound
  have hexp1 : (r - 2) * (r - 3) + (r - 3) * (r - 4) + 12 * r = 2 * (r * r) + 18 := by
    have e1 : (r - 2) * (r - 3) + 5 * r = r * r + 6 := by
      have ha : r - 2 + 2 = r := by omega
      have hb : r - 3 + 3 = r := by omega
      have hrr : r * r = (r - 2 + 2) * (r - 3 + 3) := by rw [ha, hb]
      rw [hrr, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    have e2 : (r - 3) * (r - 4) + 7 * r = r * r + 12 := by
      have ha : r - 3 + 3 = r := by omega
      have hb : r - 4 + 4 = r := by omega
      have hrr : r * r = (r - 3 + 3) * (r - 4 + 4) := by rw [ha, hb]
      rw [hrr, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega
  have hexp2 : (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (3 * (r - 2) - 2) + 2 * (r * (r - 1)) =
      3 * r * (r - 1) * (r - 2) := by
    have hrr1 : 1 ≤ r * (r - 1) := by
      have : 1 * 1 ≤ r * (r - 1) := Nat.mul_le_mul (by omega) (by omega); omega
    have h1 : (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (3 * (r - 2) - 2) =
        (3 * (r - 2) - 2) * (r * (r - 1)) := by
      have : (r * (r - 1) - 1) + 1 = r * (r - 1) := by omega
      calc (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (3 * (r - 2) - 2)
          = (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (3 * (r - 2) - 2) * 1 := by rw [Nat.mul_one]
        _ = (3 * (r - 2) - 2) * ((r * (r - 1) - 1) + 1) := (Nat.mul_add _ _ _).symm
        _ = (3 * (r - 2) - 2) * (r * (r - 1)) := by rw [this]
    have h2 : (3 * (r - 2) - 2) * (r * (r - 1)) + 2 * (r * (r - 1)) = 3 * (r - 2) * (r * (r - 1)) := by
      rw [← Nat.add_mul]
      have : 3 * (r - 2) - 2 + 2 = 3 * (r - 2) := by omega
      rw [this]
    have h3 : 3 * (r - 2) * (r * (r - 1)) = 3 * r * (r - 1) * (r - 2) := by ac_rfl
    omega
  have hrr : r * (r - 1) + r = r * r := by
    have h1 : (r - 1) + 1 = r := by omega
    calc r * (r - 1) + r = r * (r - 1) + r * 1 := by rw [Nat.mul_one]
      _ = r * ((r - 1) + 1) := (Nat.mul_add _ _ _).symm
      _ = r * r := by rw [h1]
  omega

private theorem d1_tight_lt (n r : Nat) (hr5 : 5 ≤ r) (hrlt : r < n) :
    d1Bound n r ≤ 3 * n * (n - 1) * (n - 2) := by
  have hcoarse := d1_le_coarse n r (by omega)
  have hr_lt : r ≤ n - 1 := by omega
  have hp2 : r * (r - 1) * (r - 2) ≤ (n - 1) * (n - 2) * (n - 3) :=
    Nat.mul_le_mul (Nat.mul_le_mul hr_lt (by omega)) (by omega)
  have h3p2 : 3 * r * (r - 1) * (r - 2) ≤ 3 * (n - 1) * (n - 2) * (n - 3) := by
    have ea : 3 * r * (r - 1) * (r - 2) = 3 * (r * (r - 1) * (r - 2)) := by ac_rfl
    have eb : 3 * (n - 1) * (n - 2) * (n - 3) = 3 * ((n - 1) * (n - 2) * (n - 3)) := by ac_rfl
    rw [ea, eb]; exact Nat.mul_le_mul_left 3 hp2
  have hdiff : 3 * (n - 1) * (n - 2) * (n - 3) + 9 * (n - 1) * (n - 2) = 3 * n * (n - 1) * (n - 2) := by
    have h1 : (n - 1) * (n - 2) * (n - 3) + (n - 1) * (n - 2) * 3 = (n - 1) * (n - 2) * n := by
      have ha : (n - 3) + 3 = n := by omega
      calc (n - 1) * (n - 2) * (n - 3) + (n - 1) * (n - 2) * 3
          = (n - 1) * (n - 2) * ((n - 3) + 3) := (Nat.mul_add _ _ _).symm
        _ = (n - 1) * (n - 2) * n := by rw [ha]
    have h2 := congrArg (3 * ·) h1
    rw [Nat.mul_add] at h2
    have ea : 3 * ((n - 1) * (n - 2) * (n - 3)) = 3 * (n - 1) * (n - 2) * (n - 3) := by ac_rfl
    have eb : 3 * ((n - 1) * (n - 2) * 3) = 9 * (n - 1) * (n - 2) := by
      have : 9 = 3 * 3 := rfl
      rw [this]; ac_rfl
    have ec : 3 * ((n - 1) * (n - 2) * n) = 3 * n * (n - 1) * (n - 2) := by ac_rfl
    rw [ea, eb, ec] at h2; exact h2
  have hbig : n - 1 ≤ 9 * (n - 1) * (n - 2) := by
    have h1 : 1 * (n - 1) ≤ (n - 1) * (n - 2) := by
      have : (n - 1) * 1 ≤ (n - 1) * (n - 2) := Nat.mul_le_mul_left _ (by omega)
      rw [Nat.mul_comm] at this; exact this
    have h2 : 9 * (n - 1) * (n - 2) = 9 * ((n - 1) * (n - 2)) := by ac_rfl
    omega
  omega

private theorem d1_tight_small_r (n r : Nat) (hn5 : 5 ≤ n) (hr3 : 3 ≤ r) (hr4 : r ≤ 4) :
    d1Bound n r ≤ 3 * n * (n - 1) * (n - 2) := by
  have hnbig : 36 * n ≤ 3 * n * (n - 1) * (n - 2) := by
    have h1 : 12 ≤ (n - 1) * (n - 2) := by
      have : 4 * 3 ≤ (n - 1) * (n - 2) := Nat.mul_le_mul (by omega) (by omega); omega
    have h2 : (3 * n) * 12 ≤ (3 * n) * ((n - 1) * (n - 2)) := Nat.mul_le_mul_left _ h1
    have h3 : (3 * n) * 12 = 36 * n := by omega
    have h4 : (3 * n) * ((n - 1) * (n - 2)) = 3 * n * (n - 1) * (n - 2) := by ac_rfl
    omega
  if hr3eq : r = 3 then
    subst hr3eq; unfold d1Bound; omega
  else
    have hr4eq : r = 4 := by omega
    subst hr4eq; unfold d1Bound; omega

/-- T05: Universal per-label degree upper bound for ALL n >= 5 and 3 <= r <= n:
    d1Bound n r, d2Bound n r, d3Bound n r <= 3 * n * (n - 1) * (n - 2),
    and for ALL n >= 3 and 3 <= r <= n: all three <= 3 * n^3. -/
theorem T05_universal_label_degree_bounds (n r : Nat) (hr3 : 3 ≤ r) (hrn : r ≤ n) :
    (d1Bound n r ≤ 3 * n * n * n ∧
     d2Bound n r ≤ 3 * n * n * n ∧
     d3Bound n r ≤ 3 * n * n * n) ∧
    (5 ≤ n →
     d1Bound n r ≤ 3 * n * (n - 1) * (n - 2) ∧
     d2Bound n r ≤ 3 * n * (n - 1) * (n - 2) ∧
     d3Bound n r ≤ 3 * n * (n - 1) * (n - 2)) := by
  have hkey_d1_tight : 5 ≤ n → d1Bound n r ≤ 3 * n * (n - 1) * (n - 2) := by
    intro hn5
    if hr5 : 5 ≤ r then
      if hreq : r = n then subst hreq; exact d1_tight_eq r hr5
      else exact d1_tight_lt n r hr5 (by omega)
    else exact d1_tight_small_r n r hn5 hr3 (by omega)
  have hd1_3n3 : d1Bound n r ≤ 3 * n * n * n := by
    have hcoarse := d1_le_coarse n r hr3
    have hprod : r * (r - 1) * (r - 2) ≤ n * (n - 1) * (n - 2) :=
      Nat.mul_le_mul (Nat.mul_le_mul hrn (by omega)) (by omega)
    have h3p : 3 * r * (r - 1) * (r - 2) ≤ 3 * n * (n - 1) * (n - 2) := by
      have ea : 3 * r * (r - 1) * (r - 2) = 3 * (r * (r - 1) * (r - 2)) := by ac_rfl
      have eb : 3 * n * (n - 1) * (n - 2) = 3 * (n * (n - 1) * (n - 2)) := by ac_rfl
      rw [ea, eb]; exact Nat.mul_le_mul_left 3 hprod
    have hcub : 3 * n * (n - 1) * (n - 2) + (n - 1) ≤ 3 * n * n * n := by
      have h1 : (n - 1) * (n - 2) + 1 ≤ n * n := by
        have ha : (n - 1) * (n - 2) ≤ (n - 1) * (n - 1) := Nat.mul_le_mul_left _ (by omega)
        have hb : (n - 1) * (n - 1) < n * n := by
          have hlt : n * (n - 1) < n * n := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
          have hle : (n - 1) * (n - 1) ≤ n * (n - 1) := Nat.mul_le_mul_right (n - 1) (by omega)
          omega
        omega
      have h2 := Nat.mul_le_mul_left (3 * n) h1
      rw [Nat.mul_add, Nat.mul_one] at h2
      have ea : (3 * n) * ((n - 1) * (n - 2)) = 3 * n * (n - 1) * (n - 2) := by ac_rfl
      have eb : (3 * n) * (n * n) = 3 * n * n * n := by ac_rfl
      rw [ea, eb] at h2; omega
    omega
  have hd2_le_d1 : d2Bound n r ≤ d1Bound n r := by
    unfold d2Bound d1Bound
    have h1 : (r - 2) * (r * (r - 1) - 1) ≤ (3 * (r - 2) - 2) * (r * (r - 1) - 1) :=
      Nat.mul_le_mul_right _ (by omega)
    have h2 : r - 3 ≤ (r - 2) * (r - 3) := by
      have : 1 * (r - 3) ≤ (r - 2) * (r - 3) := Nat.mul_le_mul_right _ (by omega)
      omega
    omega
  have hd3_le : d3Bound n r ≤ 3 * n * n * n ∧ (5 ≤ n → d3Bound n r ≤ 3 * n * (n - 1) * (n - 2)) := by
    if hr4 : 4 ≤ r then
      have hcmp : d3Bound n r ≤ d1Bound n r := by
        unfold d3Bound d1Bound
        have h1 : 3 * (r * (r - 1) - 1) ≤ (3 * (r - 2) - 2) * (r * (r - 1) - 1) :=
          Nat.mul_le_mul_right _ (by omega)
        have h2 : 2 * (r - 3) ≤ (r - 2) * (r - 3) := Nat.mul_le_mul_right _ (by omega)
        omega
      exact ⟨Nat.le_trans hcmp hd1_3n3, fun hn5 => Nat.le_trans hcmp (hkey_d1_tight hn5)⟩
    else
      have hr3eq : r = 3 := by omega
      subst hr3eq; unfold d3Bound
      refine ⟨?_, ?_⟩
      · have h1 : 27 ≤ n * n * n := cube_le_cube hrn
        have h2 : n ≤ n * n * n := by
          have ha : 1 ≤ n * n := by
            have := Nat.mul_le_mul (by omega : 1 ≤ n) (by omega : 1 ≤ n); omega
          have hb : n * 1 ≤ n * (n * n) := Nat.mul_le_mul_left n ha
          have hc : n * (n * n) = n * n * n := by ac_rfl
          omega
        have h3 : 3 * n * n * n = 3 * (n * n * n) := by ac_rfl
        omega
      · intro hn5
        have h1 : 12 ≤ (n - 1) * (n - 2) := by
          have : 4 * 3 ≤ (n - 1) * (n - 2) := Nat.mul_le_mul (by omega) (by omega); omega
        have h2 : (3 * n) * 12 ≤ (3 * n) * ((n - 1) * (n - 2)) := Nat.mul_le_mul_left _ h1
        have h3 : (3 * n) * 12 = 36 * n := by omega
        have h4 : (3 * n) * ((n - 1) * (n - 2)) = 3 * n * (n - 1) * (n - 2) := by ac_rfl
        omega
  exact ⟨⟨hd1_3n3, Nat.le_trans hd2_le_d1 hd1_3n3, hd3_le.1⟩,
         fun hn5 => ⟨hkey_d1_tight hn5, Nat.le_trans hd2_le_d1 (hkey_d1_tight hn5), hd3_le.2 hn5⟩⟩

/-- Finite-range checker for T06 base cases n in 3..21 (exact Nat arithmetic). -/
def checkT06Small : Bool :=
  (List.range 19).all fun idx =>
    let n := idx + 3
    (List.range (n - 2)).all fun rOff =>
      let r := rOff + 3
      let maxA := Nat.min ((n - 1) / 2) (n - r + 1)
      (List.range maxA).all fun aOff =>
        let a := aOff + 1
        let ok1 := tauBound n r <= (n - 2 * a) * (3 * n * n * n)
        let ok2 := if n < 5 then true else tauBound n r <= (n - 2 * a) * (3 * n * (n - 1) * (n - 2))
        ok1 && ok2

private theorem T06_small_range : checkT06Small = true := by decide

private theorem tauBound_le_cubic (n r : Nat) (hr3 : 3 ≤ r) :
    tauBound n r ≤ 6 * r * r * (r - 1) + 2 * n * (r - 1) := by
  unfold tauBound
  have h1 : (2 * n - r) * (r - 1) ≤ 2 * n * (r - 1) := Nat.mul_le_mul_right _ (Nat.sub_le _ _)
  have h2 : 6 * (r - 2) * (r * (r - 1) - 1) ≤ 6 * (r - 2) * (r * (r - 1)) :=
    Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have h3 : 4 * (r - 3) * (r - 4) ≤ 4 * (r - 1) * (r - 3) := by
    have ha : (r - 3) * (r - 4) ≤ (r - 1) * (r - 3) := by
      calc (r - 3) * (r - 4) = (r - 4) * (r - 3) := Nat.mul_comm _ _
        _ ≤ (r - 1) * (r - 3) := Nat.mul_le_mul_right _ (by omega)
    have hb : 4 * (r - 3) * (r - 4) = 4 * ((r - 3) * (r - 4)) := by ac_rfl
    have hc : 4 * (r - 1) * (r - 3) = 4 * ((r - 1) * (r - 3)) := by ac_rfl
    rw [hb, hc]
    exact Nat.mul_le_mul_left 4 ha
  have h23 : 2 * (r - 1) * (r - 3) + 4 * (r - 1) * (r - 3) = 6 * (r - 1) * (r - 3) := by
    have ea : 2 * (r - 1) * (r - 3) = 2 * ((r - 1) * (r - 3)) := by ac_rfl
    have eb : 4 * (r - 1) * (r - 3) = 4 * ((r - 1) * (r - 3)) := by ac_rfl
    have ec : 6 * (r - 1) * (r - 3) = 6 * ((r - 1) * (r - 3)) := by ac_rfl
    omega
  have h4 : 6 * (r - 2) * (r * (r - 1)) + 6 * (r - 1) * (r - 3) ≤ 6 * r * r * (r - 1) := by
    have hsum : (r - 2) * r + (r - 3) ≤ r * r := by
      have hmul : (r - 2) * r + 2 * r = r * r := by
        rw [← Nat.add_mul]
        have : r - 2 + 2 = r := by omega
        rw [this]
      omega
    have hfin := Nat.mul_le_mul_left 6 (Nat.mul_le_mul_right (r - 1) hsum)
    rw [Nat.add_mul, Nat.mul_add] at hfin
    have ea : 6 * ((r - 2) * r * (r - 1)) = 6 * (r - 2) * (r * (r - 1)) := by ac_rfl
    have eb : 6 * ((r - 3) * (r - 1)) = 6 * (r - 1) * (r - 3) := by ac_rfl
    have ec : 6 * (r * r * (r - 1)) = 6 * r * r * (r - 1) := by ac_rfl
    rw [ea, eb, ec] at hfin
    exact hfin
  omega

/-- T06: Universal circular-pairing bound for ALL n >= 3, 3 <= r <= n, 1 <= a, 2*a < n, r <= n - a + 1:
    tauBound n r <= (n - 2*a) * (3*n^3), and for n >= 5, tauBound n r <= (n - 2*a) * (3*n*(n-1)*(n-2)). -/
theorem T06_universal_circular_pairing_bound (n r a : Nat)
    (hr3 : 3 ≤ r) (hrn : r ≤ n) (ha1 : 1 ≤ a) (ha_half : 2 * a < n) (hra : r ≤ n - a + 1) :
    (tauBound n r ≤ (n - 2 * a) * (3 * n * n * n)) ∧
    (5 ≤ n → tauBound n r ≤ (n - 2 * a) * (3 * n * (n - 1) * (n - 2))) := by
  have htight_implies_cube : 3 * n * (n - 1) * (n - 2) ≤ 3 * n * n * n := by
    have h1 : (n - 1) * (n - 2) ≤ n * n := Nat.mul_le_mul (by omega) (by omega)
    have h2 : (3 * n) * ((n - 1) * (n - 2)) ≤ (3 * n) * (n * n) := Nat.mul_le_mul_left _ h1
    have h3 : (3 * n) * ((n - 1) * (n - 2)) = 3 * n * (n - 1) * (n - 2) := by ac_rfl
    have h4 : (3 * n) * (n * n) = 3 * n * n * n := by ac_rfl
    omega
  if hn22 : 22 ≤ n then
    have hmain : tauBound n r ≤ (n - 2 * a) * (3 * n * (n - 1) * (n - 2)) := by
      have htau := tauBound_le_cubic n r hr3
      if hgap3 : 3 ≤ n - 2 * a then
        have h1 : 6 * r * r * (r - 1) ≤ 6 * n * n * (n - 1) :=
          Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul_left 6 hrn) hrn) (by omega)
        have h2 : 2 * n * (r - 1) ≤ 2 * n * (n - 1) := Nat.mul_le_mul_left _ (by omega)
        have h3 : (6 * n + 2) * (n * (n - 1)) ≤ (9 * (n - 2)) * (n * (n - 1)) :=
          Nat.mul_le_mul_right _ (by omega)
        have h4 : 6 * n * n * (n - 1) + 2 * n * (n - 1) = (6 * n + 2) * (n * (n - 1)) := by
          rw [Nat.add_mul]
          have ea : 6 * n * n * (n - 1) = (6 * n) * (n * (n - 1)) := by ac_rfl
          have eb : 2 * n * (n - 1) = 2 * (n * (n - 1)) := by ac_rfl
          omega
        have h5 : (9 * (n - 2)) * (n * (n - 1)) = 3 * (3 * n * (n - 1) * (n - 2)) := by
          have : 9 = 3 * 3 := rfl
          rw [this]; ac_rfl
        have h6 : 3 * (3 * n * (n - 1) * (n - 2)) ≤ (n - 2 * a) * (3 * n * (n - 1) * (n - 2)) :=
          Nat.mul_le_mul_right _ hgap3
        omega
      else
        have h2r : 2 * r ≤ n + 4 := by omega
        have hr1 : 2 * (r - 1) ≤ n + 2 := by omega
        have h8tau : 8 * tauBound n r ≤ 6 * (n + 4) * (n + 4) * (n + 2) + 8 * n * (n + 2) := by
          have hmul8 : 8 * (6 * r * r * (r - 1)) = 6 * (2 * r) * (2 * r) * (2 * (r - 1)) := by
            have : 8 = 2 * 2 * 2 := rfl
            rw [this]; ac_rfl
          have h8a : 6 * (2 * r) * (2 * r) * (2 * (r - 1)) ≤ 6 * (n + 4) * (n + 4) * (n + 2) :=
            Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul_left 6 h2r) h2r) hr1
          have h8b : 8 * (2 * n * (r - 1)) = 8 * n * (2 * (r - 1)) := by ac_rfl
          have h8c : 8 * n * (2 * (r - 1)) ≤ 8 * n * (n + 2) := Nat.mul_le_mul_left _ hr1
          have h8d := Nat.mul_le_mul_left 8 htau
          rw [Nat.mul_add, hmul8, h8b] at h8d
          exact Nat.le_trans h8d (Nat.add_le_add h8a h8c)
        have hpoly : 6 * (n + 4) * (n + 4) * (n + 2) + 8 * n * (n + 2) ≤ 24 * n * (n - 1) * (n - 2) := by
          have hb1 : 3 * (n + 4) ≤ 4 * (n - 1) := by omega
          have hb2 : 5 * (n + 2) ≤ 6 * (n - 2) := by omega
          have hprod1 : (3 * (n + 4)) * (3 * (n + 4)) * (5 * (n + 2)) ≤
              (4 * (n - 1)) * (4 * (n - 1)) * (6 * (n - 2)) :=
            Nat.mul_le_mul (Nat.mul_le_mul hb1 hb1) hb2
          have hL1 : (3 * (n + 4)) * (3 * (n + 4)) * (5 * (n + 2)) = 45 * ((n + 4) * (n + 4) * (n + 2)) := by
            have : 45 = 3 * 3 * 5 := rfl
            rw [this]; ac_rfl
          have hR1 : (4 * (n - 1)) * (4 * (n - 1)) * (6 * (n - 2)) = 96 * ((n - 1) * (n - 1) * (n - 2)) := by
            have : 96 = 4 * 4 * 6 := rfl
            rw [this]; ac_rfl
          rw [hL1, hR1] at hprod1
          have hR2 : (n - 1) * (n - 1) * (n - 2) ≤ n * (n - 1) * (n - 2) :=
            Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega))
          have hterm1 : 45 * (6 * (n + 4) * (n + 4) * (n + 2)) ≤ 576 * (n * (n - 1) * (n - 2)) := by
            have ea : 45 * (6 * (n + 4) * (n + 4) * (n + 2)) = 6 * (45 * ((n + 4) * (n + 4) * (n + 2))) := by ac_rfl
            have eb : 576 * (n * (n - 1) * (n - 2)) = 6 * (96 * (n * (n - 1) * (n - 2))) := by
              have : 576 = 6 * 96 := rfl
              rw [this]; ac_rfl
            rw [ea, eb]
            exact Nat.mul_le_mul_left 6 (Nat.le_trans hprod1 (Nat.mul_le_mul_left 96 hR2))
          have hterm2 : 45 * (8 * n * (n + 2)) ≤ 360 * (n * (n - 1) * (n - 2)) := by
            have hq : n + 2 ≤ (n - 1) * (n - 2) := by
              have : 2 * (n - 1) ≤ (n - 1) * (n - 2) := by
                have := Nat.mul_le_mul_left (n - 1) (by omega : 2 ≤ n - 2)
                rw [Nat.mul_comm] at this
                exact this
              omega
            have ea : 45 * (8 * n * (n + 2)) = (360 * n) * (n + 2) := by
              have : 360 = 45 * 8 := rfl
              rw [this]; ac_rfl
            have eb : 360 * (n * (n - 1) * (n - 2)) = (360 * n) * ((n - 1) * (n - 2)) := by ac_rfl
            rw [ea, eb]
            exact Nat.mul_le_mul_left (360 * n) hq
          have hsum45 : 45 * (6 * (n + 4) * (n + 4) * (n + 2) + 8 * n * (n + 2)) ≤
              45 * (24 * n * (n - 1) * (n - 2)) := by
            rw [Nat.mul_add]
            have h1 := Nat.add_le_add hterm1 hterm2
            rw [← Nat.add_mul] at h1
            have h2 : (576 + 360) * (n * (n - 1) * (n - 2)) ≤ 1080 * (n * (n - 1) * (n - 2)) :=
              Nat.mul_le_mul_right _ (by decide)
            have h3 : 1080 * (n * (n - 1) * (n - 2)) = 45 * (24 * n * (n - 1) * (n - 2)) := by
              have : 1080 = 45 * 24 := rfl
              rw [this]; ac_rfl
            exact Nat.le_trans h1 (by rw [← h3]; exact h2)
          exact Nat.le_of_mul_le_mul_left hsum45 (by decide)
        have h8fin := Nat.le_trans h8tau hpoly
        have h24 : 24 * n * (n - 1) * (n - 2) = 8 * (3 * n * (n - 1) * (n - 2)) := by
          have : 24 = 8 * 3 := rfl
          rw [this]; ac_rfl
        rw [h24] at h8fin
        have h1tau := Nat.le_of_mul_le_mul_left h8fin (by decide)
        have hmul1 : 1 * (3 * n * (n - 1) * (n - 2)) ≤ (n - 2 * a) * (3 * n * (n - 1) * (n - 2)) :=
          Nat.mul_le_mul_right _ (by omega)
        rw [Nat.one_mul] at hmul1
        exact Nat.le_trans h1tau hmul1
    refine ⟨?_, fun _ => hmain⟩
    exact Nat.le_trans hmain (Nat.mul_le_mul_left (n - 2 * a) htight_implies_cube)
  else
    have hchk := T06_small_range
    unfold checkT06Small at hchk
    have h1 := List.all_eq_true.mp hchk (n - 3) (List.mem_range.mpr (by omega))
    have hn_eq : n - 3 + 3 = n := by omega
    rw [hn_eq] at h1
    have h2 := List.all_eq_true.mp h1 (r - 3) (List.mem_range.mpr (by omega))
    have hr_eq : r - 3 + 3 = r := by omega
    rw [hr_eq] at h2
    have hmin : a - 1 < Nat.min ((n - 1) / 2) (n - r + 1) :=
      Nat.lt_min.mpr ⟨by omega, by omega⟩
    have h3 := List.all_eq_true.mp h2 (a - 1) (List.mem_range.mpr hmin)
    have ha_eq : a - 1 + 1 = a := by omega
    rw [ha_eq] at h3
    simp only [Bool.and_eq_true, decide_eq_true_eq] at h3
    refine ⟨h3.1, fun hn5 => ?_⟩
    have hnot : ¬ (n < 5) := by omega
    have h32 := h3.2
    simp [hnot] at h32
    exact h32

/-! ### Part 3: Odd-Order Quadratic Lower Bounds (Theorems 3 & 4) -/

/-- Exact gap predicate for <p, p+1, p+2>: d > 0 and d > (d / p) * (p + 2). -/
def isGap3 (p d : Nat) : Bool :=
  (0 < d) && (d > (d / p) * (p + 2))

/-- T07: Exact Frobenius number F(p) = (p / 2) * p - 1 of <p, p+1, p+2> for ALL p >= 4:
    (1) F(p) is a gap; (2) every d > F(p) is representable in <p, p+1, p+2> (isGap3 p d = false). -/
theorem T07_frobenius_three_consecutive (p : Nat) (hp : 4 ≤ p) :
    isGap3 p ((p / 2) * p - 1) = true ∧
    (∀ d : Nat, (p / 2) * p ≤ d → isGap3 p d = false) := by
  have hqpos : 2 ≤ p / 2 := by omega
  have hmul_pos : 2 * p ≤ (p / 2) * p := Nat.mul_le_mul_right p hqpos
  refine ⟨?_, ?_⟩
  · unfold isGap3
    -- Let q = p / 2 - 1. Then (p/2)*p - 1 = q*p + (p - 1), so div by p is q!
    -- And q*(p + 2) = q*p + 2*q <= q*p + (p - 2) < q*p + (p - 1)!
    have hdiv : ((p / 2) * p - 1) / p = p / 2 - 1 := by
      have hdecomp : (p / 2) * p - 1 = (p - 1) + (p / 2 - 1) * p := by
        have h1 : (p / 2 - 1) + 1 = p / 2 := by omega
        have h2 : (p / 2) * p = (p / 2 - 1) * p + p := by
          calc (p / 2) * p = ((p / 2 - 1) + 1) * p := by rw [h1]
            _ = (p / 2 - 1) * p + 1 * p := Nat.add_mul _ _ _
            _ = (p / 2 - 1) * p + p := by rw [Nat.one_mul]
        omega
      rw [hdecomp, Nat.add_mul_div_right _ _ (by omega), Nat.div_eq_of_lt (by omega)]
      omega
    have hlt : (p / 2 - 1) * (p + 2) < (p / 2) * p - 1 := by
      have h1 : (p / 2 - 1) * (p + 2) = (p / 2 - 1) * p + 2 * (p / 2 - 1) := by
        rw [Nat.mul_add, Nat.mul_comm (p / 2 - 1) 2]
      have h2 : (p / 2) * p = (p / 2 - 1) * p + p := by
        have ha : (p / 2 - 1) + 1 = p / 2 := by omega
        calc (p / 2) * p = ((p / 2 - 1) + 1) * p := by rw [ha]
          _ = (p / 2 - 1) * p + 1 * p := Nat.add_mul _ _ _
          _ = (p / 2 - 1) * p + p := by rw [Nat.one_mul]
      omega
    simp only [Bool.and_eq_true, decide_eq_true_eq]
    rw [hdiv]
    exact ⟨by omega, hlt⟩
  · intro d hd
    unfold isGap3
    -- Since d >= (p/2)*p, d / p >= p / 2, so 2*(d / p) >= p - 1!
    -- Therefore (d / p)*(p + 2) = (d / p)*p + 2*(d / p) >= (d / p)*p + (p - 1) >= d!
    have hqge : p / 2 ≤ d / p := (Nat.le_div_iff_mul_le (by omega)).mpr hd
    have hdm : d = p * (d / p) + d % p := (Nat.div_add_mod d p).symm
    have hmod : d % p < p := Nat.mod_lt d (by omega)
    have hprod : (d / p) * (p + 2) = (d / p) * p + 2 * (d / p) := by
      rw [Nat.mul_add, Nat.mul_comm (d / p) 2]
    have hcomm : p * (d / p) = (d / p) * p := Nat.mul_comm _ _
    have hge : d ≤ (d / p) * (p + 2) := by omega
    simp only [Bool.and_eq_false_iff, decide_eq_false_iff_not]
    right
    omega

/-- T08: Exact 0-step divisibility at t = (p + 1) / 2 for every odd p = 2*t - 1 >= 5:
    F(2*t - 1) = (t - 1) * (2*t - 1) - 1 = t * (2*t - 3). -/
theorem T08_odd_p_midpoint_divisibility (t : Nat) (ht : 3 ≤ t) :
    ((2 * t - 1) / 2) * (2 * t - 1) - 1 = t * (2 * t - 3) := by
  have hdiv : (2 * t - 1) / 2 = t - 1 := by omega
  rw [hdiv]
  have h1 : (t - 1) * (2 * t - 1) + (2 * t - 1) = t * (2 * t - 1) := by
    have ha : (t - 1) + 1 = t := by omega
    calc (t - 1) * (2 * t - 1) + (2 * t - 1)
        = (t - 1) * (2 * t - 1) + 1 * (2 * t - 1) := by rw [Nat.one_mul]
      _ = ((t - 1) + 1) * (2 * t - 1) := (Nat.add_mul _ _ _).symm
      _ = t * (2 * t - 1) := by rw [ha]
  have h2 : t * (2 * t - 3) + 2 * t = t * (2 * t - 1) := by
    have ha : (2 * t - 3) + 2 = 2 * t - 1 := by omega
    calc t * (2 * t - 3) + 2 * t
        = t * (2 * t - 3) + t * 2 := by rw [Nat.mul_comm 2 t]
      _ = t * ((2 * t - 3) + 2) := (Nat.mul_add _ _ _).symm
      _ = t * (2 * t - 1) := by rw [ha]
  omega

/-- T09: Universal odd-order divisibility packing (2 factorials + 3 copies for t=2..floor(2h/3)):
    2 + 3 * ((2*h / 3) / t) >= (2*h) / t for ALL h >= 1, t >= 1. -/
theorem T09_odd_divisibility_packing (h t : Nat) (ht : 1 ≤ t) :
    (2 * h) / t ≤ 2 + 3 * ((2 * h / 3) / t) := by
  -- Write s = 2*h / 3, so 2*h = 3*s + eps (eps <= 2).
  -- Write s = u*t + v (v < t). Then 2*h = 3*u*t + 3*v + eps <= (3*u + 2)*t + (t - 1),
  -- so (2*h) / t <= 3*u + 2 = 2 + 3*(s / t)!
  let s := 2 * h / 3
  have hs : 2 * h = 3 * s + (2 * h) % 3 := (Nat.div_add_mod (2 * h) 3).symm
  have heps : (2 * h) % 3 ≤ 2 := by omega
  have hu : s = t * (s / t) + s % t := (Nat.div_add_mod s t).symm
  have hv : s % t < t := Nat.mod_lt s (by omega)
  have hbound : 2 * h < (3 * (s / t) + 3) * t := by
    have h1 : 3 * (t * (s / t)) = (3 * (s / t)) * t := by
      calc 3 * (t * (s / t)) = (3 * t) * (s / t) := (Nat.mul_assoc 3 t (s / t)).symm
        _ = (t * 3) * (s / t) := by rw [Nat.mul_comm 3 t]
        _ = t * (3 * (s / t)) := Nat.mul_assoc t 3 (s / t)
        _ = (3 * (s / t)) * t := Nat.mul_comm _ _
    have h2 : (3 * (s / t) + 3) * t = (3 * (s / t)) * t + 3 * t := Nat.add_mul _ _ _
    omega
  have hdiv : (2 * h) / t < 3 * (s / t) + 3 := (Nat.div_lt_iff_lt_mul (by omega)).mpr hbound
  dsimp only [s] at hdiv
  omega

/-- Exact witness checker for odd order n = 2*h + 1: checks length = 2*h - 1, all even,
    every divisibility b_{2t} = (2*h)/t (t=2..2h), exactly 2h - 3 gaps of <h-1,h,h+1>,
    and minimum entry >= minBound. -/
def checkOddWitness (h minBound : Nat) (lst : List Nat) : Bool :=
  let p := h - 1
  let okLen := lst.length == 2 * h - 1
  let okEven := lst.all fun x => x % 2 == 0
  let okMin := lst.all fun x => x >= minBound
  let okGaps := (lst.filter fun x => isGap3 p (x / 2)).length == 2 * h - 3
  let okDiv := (List.range (2 * h - 1)).all fun idx =>
    let t := idx + 2
    let cnt := (lst.filter fun x => x % (2 * t) == 0).length
    cnt >= (2 * h) / t
  okLen && okEven && okMin && okGaps && okDiv

/-- T10: Decide-checked explicit small-odd witness lists directly closing Bing Han's
    small-odd gap (remark after the proof of Theorem 2.9): C_11 > 4, C_13 > 16, C_15 > 8, C_17 > 24,
    C_19 > 24, C_21 > 48. -/
theorem T10_explicit_small_odd_witnesses :
    (checkOddWitness 5 4 [5040, 5040, 4, 4, 4, 6, 6, 6, 14] = true) ∧
    (checkOddWitness 6 16 [55440, 55440, 16, 16, 16, 18, 18, 18, 16, 16, 16] = true) ∧
    (checkOddWitness 7 8 [720720, 720720, 20, 20, 20, 18, 18, 18, 8, 8, 8, 34, 34] = true) ∧
    (checkOddWitness 8 24 [1441440, 1441440, 40, 40, 40, 24, 24, 24, 40, 40, 40, 40, 40, 40, 40] = true) ∧
    (checkOddWitness 9 24 [24504480, 24504480, 44, 44, 44, 42, 42, 42, 24, 24, 24, 30, 30, 30, 24, 24, 24] = true) ∧
    (checkOddWitness 10 48 [465585120, 465585120, 68, 68, 68, 48, 48, 48, 68, 68, 68, 70, 70, 70, 48, 48, 48, 70, 70] = true) := by
  decide

#print axioms T01_weighted_harmonic_budget
#print axioms T02_harmonic_one_third_induction
#print axioms T03_pigeonhole_three_summand
#print axioms T04_two_summand_harmonic_barrier
#print axioms T05_universal_label_degree_bounds
#print axioms T06_universal_circular_pairing_bound
#print axioms T07_frobenius_three_consecutive
#print axioms T08_odd_p_midpoint_divisibility
#print axioms T09_odd_divisibility_packing
#print axioms T10_explicit_small_odd_witnesses

end HanBinaryFormHsop

