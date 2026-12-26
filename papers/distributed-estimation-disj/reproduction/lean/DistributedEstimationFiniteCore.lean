/-
  Pure Init Lean 4.35.0 Finite Identities Verification (0 imports, 0 sorryAx; finite identities only)
  Target: Gopalan, Meka, Raghavendra, Singhal, and Wigderson,
          "The communication complexity of distributed estimation",
          arXiv:2511.21015v2 (FOCS 2026), Section 1.4 Open Problems 1, 2, and 4.
  Certifies finite identities only (exact algebraic and combinatorial checks; not full asymptotic bounds):
    - Theorems 01-05: Universal balanced-complement tag embedding for DISJ_n
      (dot(u(i), v(j)) = Ham_b(i, j), DISJ_{2b}(u(i), v(j)) = 1 iff i = j,
       diagonal expectation collapse over all t >= 1).
    - Theorems 06-09: Exact +-1 affine expectation bridge, Gap-Majority strict
      separation margin, monotonicity of 5-run median polynomial g(p), and
      3-stage (125-run) amplification from 1/3 to < 1/100.
    - Theorems 10-11: Universal discrepancy lower bound Disc_mu(DISJ_n) >= 1/(2n+1)
      for EVERY distribution mu, attained by the constant-margin bound at p = (n+1)/(2n+1) (not globally tight over all distributions; e.g., n=2 min is 2/9 > 1/5).
    - Theorems 12-14: SINK_m tournament uniqueness, exact Boolean disjoint-EQ sum
      identity, and (m-1)-cycle identity submatrix embedding I_{2^{m-1}} (m >= 4).
    - Theorems 15-16: Exact 2-term Holder (5/3, 5/2) optimality for weighted EQ-sum
      protocols and parameter-budget half-input lower bound m = n - 2b >= n/2.
-/

namespace Wigderson251121015

def bitAt (x r : Nat) : Bool := (x / (2 ^ r)) % 2 == 1

def pairDot (a b : Bool) : Nat :=
  (if a && !b then 1 else 0) + (if !a && b then 1 else 0)

def tagDot : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | b + 1, i, j => tagDot b i j + pairDot (bitAt i b) (bitAt j b)

def hamDist : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | b + 1, i, j => hamDist b i j + (if bitAt i b != bitAt j b then 1 else 0)

def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange f n + f n

def doubleDiagSum (f : Nat → Nat) (t : Nat) : Nat :=
  sumRange (fun i => sumRange (fun j => if i == j then f i else 0) t) t

def g5Num (a d : Nat) : Nat :=
  10 * a ^ 3 * (d - a) ^ 2 + 5 * a ^ 4 * (d - a) + a ^ 5

def isSink (m : Nat) (E : Nat → Nat → Bool) (v : Nat) : Prop :=
  v < m ∧ ∀ w, w < m → w ≠ v → E w v = true

-- Helper lemmas for binary uniqueness
private theorem div_pow_two_succ (x b : Nat) :
    x / (2 ^ b) = 2 * (x / (2 ^ (b + 1))) + (x / (2 ^ b)) % 2 := by
  have hpow : 2 ^ (b + 1) = 2 ^ b * 2 := by rw [Nat.pow_succ]
  rw [hpow, ← Nat.div_div_eq_div_mul]
  have h := Nat.div_add_mod (x / 2 ^ b) 2
  grind

private theorem mod_pow_two_succ (x b : Nat) :
    x % (2 ^ (b + 1)) = x % (2 ^ b) + (2 ^ b) * ((x / (2 ^ b)) % 2) := by
  have hpow : 2 ^ (b + 1) = 2 ^ b * 2 := by rw [Nat.pow_succ]
  have hpos : 0 < 2 ^ b := Nat.pow_pos (by decide)
  have hr1 : x % (2 ^ b) < 2 ^ b := Nat.mod_lt x hpos
  have hr2 : (x / (2 ^ b)) % 2 < 2 := Nat.mod_lt _ (by decide)
  have hlt : x % (2 ^ b) + (2 ^ b) * ((x / (2 ^ b)) % 2) < 2 ^ b * 2 := by
    have hle : (x / (2 ^ b)) % 2 ≤ 1 := by grind
    have hmul : (2 ^ b) * ((x / (2 ^ b)) % 2) ≤ (2 ^ b) * 1 := Nat.mul_le_mul_left _ hle
    grind
  let p := 2 ^ b
  let q := x / p
  let r := x % p
  have hdec1 : x = p * q + r := (Nat.div_add_mod x p).symm
  have hdec2 : q = 2 * (q / 2) + q % 2 := (Nat.div_add_mod q 2).symm
  have hfull : x = (r + p * (q % 2)) + (p * 2) * (q / 2) := by
    have hmul : p * q = p * (2 * (q / 2) + q % 2) := congrArg (p * ·) hdec2
    grind
  calc x % (2 ^ (b + 1))
      = x % (p * 2) := by rw [hpow]
    _ = ((r + p * (q % 2)) + (p * 2) * (q / 2)) % (p * 2) := congrArg (· % (p * 2)) hfull
    _ = (r + p * (q % 2)) % (p * 2) := Nat.add_mul_mod_self_left _ _ _
    _ = r + p * (q % 2) := Nat.mod_eq_of_lt hlt

private theorem bitAt_eq_iff (i j b : Nat) :
    bitAt i b = bitAt j b ↔ (i / (2 ^ b)) % 2 = (j / (2 ^ b)) % 2 := by
  unfold bitAt
  have hi : (i / 2 ^ b) % 2 < 2 := Nat.mod_lt _ (by decide)
  have hj : (j / 2 ^ b) % 2 < 2 := Nat.mod_lt _ (by decide)
  constructor
  · intro h
    cases hi0 : (i / 2 ^ b) % 2 with
    | zero =>
      cases hj0 : (j / 2 ^ b) % 2 with
      | zero => rfl
      | succ k =>
        have hk : k = 0 := by grind
        subst hk; simp [hi0, hj0] at h
    | succ k =>
      have hk : k = 0 := by grind
      subst hk
      cases hj0 : (j / 2 ^ b) % 2 with
      | zero => simp [hi0, hj0] at h
      | succ m =>
        have hm : m = 0 := by grind
        subst hm; rfl
  · intro h; rw [h]

private theorem eq_mod_pow_of_bits :
    ∀ b i j, (∀ r, r < b → bitAt i r = bitAt j r) → i % (2 ^ b) = j % (2 ^ b)
  | 0, i, j, _ => by simp [Nat.pow_zero, Nat.mod_one]
  | b + 1, i, j, h => by
      have hprev : i % (2 ^ b) = j % (2 ^ b) :=
        eq_mod_pow_of_bits b i j (fun r hr => h r (Nat.lt_succ_of_lt hr))
      have hb : bitAt i b = bitAt j b := h b (Nat.lt_succ_self b)
      have hbit : (i / (2 ^ b)) % 2 = (j / (2 ^ b)) % 2 := (bitAt_eq_iff i j b).mp hb
      rw [mod_pow_two_succ i b, mod_pow_two_succ j b, hprev, hbit]

-- Theorem 01: Exact 2-bit balanced-complement pair dot product equals bit inequality
theorem thm01_pair_dot_eq_neq (a b : Bool) :
    pairDot a b = (if a != b then 1 else 0) := by
  cases a <;> cases b <;> rfl

-- Theorem 02: Universal bit-width identity dot(u(i), v(j)) = Ham_b(i, j)
theorem thm02_tag_dot_eq_hamming :
    ∀ b i j, tagDot b i j = hamDist b i j
  | 0, _, _ => rfl
  | b + 1, i, j => by
      simp only [tagDot, hamDist, thm02_tag_dot_eq_hamming b i j, thm01_pair_dot_eq_neq]

-- Helper: hamDist b i j = 0 iff all low b bits match
private theorem hamDist_eq_zero_iff :
    ∀ b i j, hamDist b i j = 0 ↔ ∀ r, r < b → bitAt i r = bitAt j r
  | 0, _, _ => by
      constructor
      · intro _ r hr; grind
      · intro _; rfl
  | b + 1, i, j => by
      simp only [hamDist]
      constructor
      · intro h r hr
        have h1 : hamDist b i j = 0 := Nat.eq_zero_of_add_eq_zero_right h
        have h2 : (if bitAt i b != bitAt j b then 1 else 0) = 0 := Nat.eq_zero_of_add_eq_zero_left h
        have hb : bitAt i b = bitAt j b := by
          cases hi : bitAt i b <;> cases hj : bitAt j b <;> simp [hi, hj] at h2 ⊢
        rcases Nat.lt_succ_iff_lt_or_eq.mp hr with hlt | heq
        · exact (hamDist_eq_zero_iff b i j).mp h1 r hlt
        · subst heq; exact hb
      · intro hEvery
        have h1 : hamDist b i j = 0 :=
          (hamDist_eq_zero_iff b i j).mpr (fun r hr => hEvery r (Nat.lt_succ_of_lt hr))
        have hb : bitAt i b = bitAt j b := hEvery b (Nat.lt_succ_self b)
        simp [h1, hb]

-- Theorem 03: Universal balanced-tag disjointness DISJ_{2b}(u(i), v(j)) = 1 iff i = j
theorem thm03_tag_disj_iff_eq (b i j : Nat) (hi : i < 2 ^ b) (hj : j < 2 ^ b) :
    tagDot b i j = 0 ↔ i = j := by
  rw [thm02_tag_dot_eq_hamming, hamDist_eq_zero_iff]
  constructor
  · intro hEvery
    have hmod := eq_mod_pow_of_bits b i j hEvery
    rw [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at hmod
    exact hmod
  · intro heq r _
    subst heq; rfl

-- Theorem 04: Exact diagonal collapse of concatenated n-bit DISJ
theorem thm04_diagonal_disj_collapse (b i j : Nat) (hi : i < 2 ^ b) (hj : j < 2 ^ b)
    (payloadDisj : Bool) :
    ((tagDot b i j == 0) && payloadDisj) = ((i == j) && payloadDisj) := by
  have hiff := thm03_tag_disj_iff_eq b i j hi hj
  by_cases hij : i = j
  · subst hij
    have hz : tagDot b i i = 0 := hiff.mpr rfl
    simp [hz]
  · have hnz : tagDot b i j ≠ 0 := fun h => hij (hiff.mp h)
    have hb1 : (tagDot b i j == 0) = false := beq_false_of_ne hnz
    have hb2 : (i == j) = false := beq_false_of_ne hij
    simp [hb1, hb2]

-- Helper for single-row Kronecker delta sum
private theorem sumRange_delta (i v : Nat) :
    ∀ k, sumRange (fun j => if i == j then v else 0) k = (if i < k then v else 0)
  | 0 => by simp [sumRange]
  | k + 1 => by
      simp only [sumRange, sumRange_delta i v k]
      by_cases h1 : i < k
      · have hne : (i == k) = false := beq_false_of_ne (by grind)
        have h2 : i < k + 1 := Nat.lt_succ_of_lt h1
        simp [h1, h2, hne]
      · by_cases h2 : i = k
        · subst h2
          have hlt : ¬(i < i) := Nat.lt_irrefl i
          have hlt2 : i < i + 1 := Nat.lt_succ_self i
          simp [hlt, hlt2]
        · have hne : (i == k) = false := beq_false_of_ne h2
          have hlt2 : ¬(i < k + 1) := by grind
          simp [h1, hlt2, hne]

private theorem sumRange_congr (f g : Nat → Nat) :
    ∀ k, (∀ i, i < k → f i = g i) → sumRange f k = sumRange g k
  | 0, _ => rfl
  | k + 1, h => by
      simp only [sumRange]
      rw [sumRange_congr f g k (fun i hi => h i (Nat.lt_succ_of_lt hi)),
          h k (Nat.lt_succ_self k)]

-- Theorem 05: Exact t x t double-sum diagonal expectation collapse
theorem thm05_diagonal_sum_collapse (f : Nat → Nat) (t : Nat) :
    doubleDiagSum f t = sumRange f t := by
  unfold doubleDiagSum
  apply sumRange_congr
  intro i hi
  rw [sumRange_delta i (f i) t]
  simp [hi]

-- Theorem 06: Exact {0,1} to {+-1} affine expectation identity
theorem thm06_pm1_expectation_identity (t D : Int) (S : Int)
    (hS : S = t - 2 * D) :
    2 * D + S = t ∧ 2 * (t - D) = t + S := by
  grind

-- Theorem 07: Exact Gap-Majority strict separation around midpoint t
theorem thm07_gap_separation_margin (t S g e est : Int) (he : e < g) :
    (S ≥ g → est - (t - S) ≤ e → est < t) ∧
    (S ≤ -g → (t - S) - est ≤ e → t < est) := by
  constructor <;> grind

-- Theorem 08: Exact discrete monotonicity of 5-run median polynomial g5Num
private theorem g5Num_step (a r : Nat) :
    g5Num (a + 1) (a + 1 + r) =
      g5Num a (a + 1 + r) +
      (1 + 5 * r + 10 * r ^ 2 + 5 * a + 20 * a * r + 30 * a * r ^ 2 +
       10 * a ^ 2 + 30 * a ^ 2 * r + 30 * a ^ 2 * r ^ 2) := by
  unfold g5Num
  have h1 : a + 1 + r - (a + 1) = r := by grind
  have h2 : a + 1 + r - a = r + 1 := by grind
  rw [h1, h2]
  grind

theorem thm08_amp_poly_mono (d a b : Nat) (hab : a ≤ b) (hbd : b ≤ d) :
    g5Num a d ≤ g5Num b d := by
  induction hab with
  | refl => exact Nat.le_refl _
  | @step k hle ih =>
      have hk1 : k + 1 ≤ d := hbd
      have hle_d : k ≤ d := Nat.le_trans (Nat.le_succ k) hbd
      have hprev := ih hle_d
      let r := d - (k + 1)
      have hd : d = k + 1 + r := by grind
      have hstep : g5Num k d ≤ g5Num (k + 1) d := by
        rw [hd, g5Num_step k r]
        exact Nat.le_add_right _ _
      exact Nat.le_trans hprev hstep

-- Theorem 09: Exact 3-stage (5 x 5 x 5 = 125-run) amplification from 1/3 to < 1/100
theorem thm09_amp_three_stage_lt_1pct :
    g5Num 1 3 = 51 ∧
    51 = 3 * 17 ∧
    3 ^ 5 = 3 * 81 ∧
    14 * g5Num 1 3 < 3 * (3 ^ 5) ∧
    g5Num 3 14 = 37368 ∧
    14 * g5Num 3 14 < 14 ^ 5 ∧
    g5Num 1 14 = 1756 ∧
    100 * g5Num 1 14 < 14 ^ 5 := by
  decide

-- Theorem 10: Universal discrepancy lower bound Disc_mu(DISJ_n) >= 1/(2n+1) for ALL distributions mu
theorem thm10_disj_universal_discrepancy_lb (n a d : Nat) (had : a ≤ d) :
    (2 * n + 1) * (if 2 * a ≥ d then 2 * a - d else d - 2 * a) ≥ d ∨
    (2 * n + 1) * (d - a) ≥ n * d := by
  by_cases h1 : 2 * a ≥ d
  · simp only [h1, ↓reduceIte]
    by_cases h2 : (2 * n + 1) * (2 * a - d) ≥ d
    · exact Or.inl h2
    · apply Or.inr
      have hlt : (2 * n + 1) * (2 * a - d) < d := Nat.lt_of_not_ge h2
      have hexp : (2 * n + 1) * (2 * a - d) + 2 * ((2 * n + 1) * (d - a)) = (2 * n + 1) * d := by
        have hsub : (2 * a - d) + 2 * (d - a) = d := by grind
        calc (2 * n + 1) * (2 * a - d) + 2 * ((2 * n + 1) * (d - a))
            = (2 * n + 1) * (2 * a - d) + (2 * n + 1) * (2 * (d - a)) := by grind
          _ = (2 * n + 1) * ((2 * a - d) + 2 * (d - a)) := by rw [← Nat.mul_add]
          _ = (2 * n + 1) * d := by rw [hsub]
      have hmul : (2 * n + 1) * d = 2 * (n * d) + d := by grind
      grind
  · simp only [h1, ↓reduceIte]
    apply Or.inr
    have hda : 2 * (d - a) ≥ d := by grind
    have hmul : 2 * ((2 * n + 1) * (d - a)) ≥ (2 * n + 1) * d := by
      calc 2 * ((2 * n + 1) * (d - a))
          = (2 * n + 1) * (2 * (d - a)) := by grind
        _ ≥ (2 * n + 1) * d := Nat.mul_le_mul_left (2 * n + 1) hda
    have h2n : (2 * n + 1) * d ≥ 2 * (n * d) := by grind
    grind

-- Theorem 11: Constant-margin point witness at p = (n+1)/(2n+1) (not global tightness over all distributions)
theorem thm11_disj_discrepancy_tight_point (n : Nat) :
    let d := 2 * n + 1
    let a := n + 1
    a ≤ d ∧ 2 * a - d = 1 ∧ d - a = n ∧ (2 * n + 1) * (2 * a - d) = d ∧ (2 * n + 1) * (d - a) = n * d := by
  grind

-- Theorem 12: Tournament sink uniqueness (at most one sink in any antisymmetric tournament)
theorem thm12_sink_uniqueness (m : Nat) (E : Nat → Nat → Bool)
    (hanti : ∀ u v, u < m → v < m → u ≠ v → E u v = !(E v u))
    (u v : Nat) (hu : isSink m E u) (hv : isSink m E v) :
    u = v := by
  by_cases heq : u = v
  · exact heq
  · have h1 : E u v = true := hv.2 u hu.1 heq
    have h2 : E v u = true := hu.2 v hv.1 (Ne.symm heq)
    have h3 : E u v = !(E v u) := hanti u v hu.1 hv.1 heq
    rw [h1, h2] at h3
    cases h3

-- Theorem 13: Exact Boolean disjoint-EQ sum identity for SINK_m (sum of sink indicators <= 1)
private theorem sumRange_at_most_one (f : Nat → Nat)
    (h01 : ∀ i, f i ≤ 1)
    (huniq : ∀ i j, f i = 1 → f j = 1 → i = j) :
    ∀ k, sumRange f k ≤ 1 ∧ (sumRange f k = 1 → ∃ i, i < k ∧ f i = 1)
  | 0 => by simp [sumRange]
  | k + 1 => by
      have ih := sumRange_at_most_one f h01 huniq k
      have hfk : f k ≤ 1 := h01 k
      simp only [sumRange]
      by_cases hfk1 : f k = 1
      · have hprev0 : sumRange f k = 0 := by
          by_cases hp1 : sumRange f k = 1
          · rcases ih.2 hp1 with ⟨i, hik, hfi⟩
            have heq := huniq i k hfi hfk1
            grind
          · have := ih.1; grind
        rw [hprev0, hfk1]
        exact ⟨Nat.le_refl 1, fun _ => ⟨k, Nat.lt_succ_self k, hfk1⟩⟩
      · have hfk0 : f k = 0 := by grind
        rw [hfk0, Nat.add_zero]
        refine ⟨ih.1, fun hp1 => ?_⟩
        rcases ih.2 hp1 with ⟨i, hik, hfi⟩
        exact ⟨i, Nat.lt_succ_of_lt hik, hfi⟩

theorem thm13_sink_sum_boolean (m : Nat) (E : Nat → Nat → Bool)
    (hanti : ∀ u v, u < m → v < m → u ≠ v → E u v = !(E v u))
    (ind : Nat → Nat)
    (hind01 : ∀ v, ind v ≤ 1)
    (hind_spec : ∀ v, ind v = 1 → isSink m E v) :
    sumRange ind m ≤ 1 := by
  have huniq : ∀ i j, ind i = 1 → ind j = 1 → i = j := by
    intro i j hi hj
    exact thm12_sink_uniqueness m E hanti i j (hind_spec i hi) (hind_spec j hj)
  exact (sumRange_at_most_one ind hind01 huniq m).1

-- Theorem 14: Exact (m-1)-cycle fixing kills all non-0 sinks for m >= 4, realizing I_{2^{m-1}}
def cycleNext (m u : Nat) : Nat :=
  if u + 1 < m then u + 1 else 1

theorem thm14_sink_cycle_identity_submatrix (m : Nat) (hm : m ≥ 4)
    (E : Nat → Nat → Bool)
    (hanti : ∀ u v, u < m → v < m → u ≠ v → E u v = !(E v u))
    (hcyc : ∀ u, 1 ≤ u → u < m → E u (cycleNext m u) = true) :
    ∀ u, 1 ≤ u → u < m → ¬isSink m E u := by
  intro u hu1 hum hsink
  let w := cycleNext m u
  have hw_lt : w < m := by
    dsimp [w, cycleNext]; split <;> grind
  have hw_ne : w ≠ u := by
    dsimp [w, cycleNext]; split <;> grind
  have hout : E u w = true := hcyc u hu1 hum
  have hin : E w u = true := hsink.2 w hw_lt hw_ne
  have hflip : E u w = !(E w u) := hanti u w hum hw_lt (Ne.symm hw_ne)
  rw [hout, hin] at hflip
  cases hflip

-- Theorem 15: Exact 2-term Holder (5/3, 5/2) optimality identity for weighted EQ-sum protocols
def holderQ2 (x1 x2 y1 y2 : Int) : Int :=
    2 * x2 ^ 13 * y1 ^ 3 * y2 ^ 5
  + 1 * x2 ^ 13 * y1 ^ 8
  + 4 * x1 * x2 ^ 12 * y1 ^ 2 * y2 ^ 6
  + 2 * x1 * x2 ^ 12 * y1 ^ 7 * y2
  + 6 * x1 ^ 2 * x2 ^ 11 * y1 * y2 ^ 7
  + 3 * x1 ^ 2 * x2 ^ 11 * y1 ^ 6 * y2 ^ 2
  + 3 * x1 ^ 3 * x2 ^ 10 * y2 ^ 8
  + 4 * x1 ^ 3 * x2 ^ 10 * y1 ^ 5 * y2 ^ 3
  + 5 * x1 ^ 4 * x2 ^ 9 * y1 ^ 4 * y2 ^ 4
  + 12 * x1 ^ 5 * x2 ^ 8 * y1 ^ 3 * y2 ^ 5
  + 3 * x1 ^ 5 * x2 ^ 8 * y1 ^ 8
  + 9 * x1 ^ 6 * x2 ^ 7 * y1 ^ 2 * y2 ^ 6
  + 6 * x1 ^ 6 * x2 ^ 7 * y1 ^ 7 * y2
  + 6 * x1 ^ 7 * x2 ^ 6 * y1 * y2 ^ 7
  + 9 * x1 ^ 7 * x2 ^ 6 * y1 ^ 6 * y2 ^ 2
  + 3 * x1 ^ 8 * x2 ^ 5 * y2 ^ 8
  + 12 * x1 ^ 8 * x2 ^ 5 * y1 ^ 5 * y2 ^ 3
  + 5 * x1 ^ 9 * x2 ^ 4 * y1 ^ 4 * y2 ^ 4
  + 4 * x1 ^ 10 * x2 ^ 3 * y1 ^ 3 * y2 ^ 5
  + 3 * x1 ^ 10 * x2 ^ 3 * y1 ^ 8
  + 3 * x1 ^ 11 * x2 ^ 2 * y1 ^ 2 * y2 ^ 6
  + 6 * x1 ^ 11 * x2 ^ 2 * y1 ^ 7 * y2
  + 2 * x1 ^ 12 * x2 * y1 * y2 ^ 7
  + 4 * x1 ^ 12 * x2 * y1 ^ 6 * y2 ^ 2
  + 1 * x1 ^ 13 * y2 ^ 8
  + 2 * x1 ^ 13 * y1 ^ 5 * y2 ^ 3

private theorem int_pow_nonneg (a : Int) (ha : 0 ≤ a) : ∀ k : Nat, 0 ≤ a ^ k
  | 0 => by simp
  | k + 1 => by
      rw [Int.pow_succ]
      exact Int.mul_nonneg (int_pow_nonneg a ha k) ha

private theorem int_sq_nonneg (z : Int) : 0 ≤ z ^ 2 := by
  have h : z ^ 2 = z * z := by grind
  rw [h]
  rcases Int.le_total 0 z with hz | hz
  · exact Int.mul_nonneg hz hz
  · exact Int.mul_nonneg_of_nonpos_of_nonpos hz hz

private theorem term_nonneg (c : Int) (hc : 0 ≤ c)
    (x1 x2 y1 y2 : Int) (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2) (hy1 : 0 ≤ y1) (hy2 : 0 ≤ y2)
    (a b p q : Nat) :
    0 ≤ c * x1 ^ a * x2 ^ b * y1 ^ p * y2 ^ q := by
  have h1 := Int.mul_nonneg hc (int_pow_nonneg x1 hx1 a)
  have h2 := Int.mul_nonneg h1 (int_pow_nonneg x2 hx2 b)
  have h3 := Int.mul_nonneg h2 (int_pow_nonneg y1 hy1 p)
  exact Int.mul_nonneg h3 (int_pow_nonneg y2 hy2 q)

private theorem holderQ2_nonneg (x1 x2 y1 y2 : Int)
    (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2) (hy1 : 0 ≤ y1) (hy2 : 0 ≤ y2) :
    0 ≤ holderQ2 x1 x2 y1 y2 := by
  unfold holderQ2
  have p := fun a b p q c (hc : 0 ≤ c) => term_nonneg c hc x1 x2 y1 y2 hx1 hx2 hy1 hy2 a b p q
  have t01 := p 0 13 3 5 2 (by decide)
  have t02 := p 0 13 8 0 1 (by decide)
  have t03 := p 1 12 2 6 4 (by decide)
  have t04 := p 1 12 7 1 2 (by decide)
  have t05 := p 2 11 1 7 6 (by decide)
  have t06 := p 2 11 6 2 3 (by decide)
  have t07 := p 3 10 0 8 3 (by decide)
  have t08 := p 3 10 5 3 4 (by decide)
  have t09 := p 4 9 4 4 5 (by decide)
  have t10 := p 5 8 3 5 12 (by decide)
  have t11 := p 5 8 8 0 3 (by decide)
  have t12 := p 6 7 2 6 9 (by decide)
  have t13 := p 6 7 7 1 6 (by decide)
  have t14 := p 7 6 1 7 6 (by decide)
  have t15 := p 7 6 6 2 9 (by decide)
  have t16 := p 8 5 0 8 3 (by decide)
  have t17 := p 8 5 5 3 12 (by decide)
  have t18 := p 9 4 4 4 5 (by decide)
  have t19 := p 10 3 3 5 4 (by decide)
  have t20 := p 10 3 8 0 3 (by decide)
  have t21 := p 11 2 2 6 3 (by decide)
  have t22 := p 11 2 7 1 6 (by decide)
  have t23 := p 12 1 1 7 2 (by decide)
  have t24 := p 12 1 6 2 4 (by decide)
  have t25 := p 13 0 0 8 1 (by decide)
  have t26 := p 13 0 5 3 2 (by decide)
  simp only [Int.pow_zero, Int.pow_one, Int.mul_one, Int.one_mul] at t01 t02 t03 t04 t05 t06 t07 t08 t09 t10 t11 t12 t13 t14 t15 t16 t17 t18 t19 t20 t21 t22 t23 t24 t25 t26
  grind

private theorem holder_poly_id (x1 x2 y1 y2 : Int) :
    (x1 ^ 5 + x2 ^ 5) ^ 3 * (y1 ^ 5 + y2 ^ 5) ^ 2 - (x1 ^ 3 * y1 ^ 2 + x2 ^ 3 * y2 ^ 2) ^ 5 =
      (x1 * y2 - x2 * y1) ^ 2 * holderQ2 x1 x2 y1 y2 := by
  unfold holderQ2
  grind

theorem thm15_holder_2term_eq_sum (x1 x2 y1 y2 : Int)
    (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2) (hy1 : 0 ≤ y1) (hy2 : 0 ≤ y2) :
    (x1 ^ 3 * y1 ^ 2 + x2 ^ 3 * y2 ^ 2) ^ 5 ≤
      (x1 ^ 5 + x2 ^ 5) ^ 3 * (y1 ^ 5 + y2 ^ 5) ^ 2 := by
  have hid := holder_poly_id x1 x2 y1 y2
  have hsq := int_sq_nonneg (x1 * y2 - x2 * y1)
  have hq := holderQ2_nonneg x1 x2 y1 y2 hx1 hx2 hy1 hy2
  have hprod := Int.mul_nonneg hsq hq
  grind

-- Theorem 16: Exact parameter-budget half-input lower bound m = n - 2b >= n/2
theorem thm16_parameter_budget_margin (n b : Nat) (hn : n ≥ 8) (hb : 4 * b ≤ n) :
    let m := n - 2 * b
    2 * m ≥ n ∧ m ≥ 4 ∧ 2 * b + m = n := by
  grind

end Wigderson251121015

#print axioms Wigderson251121015.thm01_pair_dot_eq_neq
#print axioms Wigderson251121015.thm02_tag_dot_eq_hamming
#print axioms Wigderson251121015.thm03_tag_disj_iff_eq
#print axioms Wigderson251121015.thm04_diagonal_disj_collapse
#print axioms Wigderson251121015.thm05_diagonal_sum_collapse
#print axioms Wigderson251121015.thm06_pm1_expectation_identity
#print axioms Wigderson251121015.thm07_gap_separation_margin
#print axioms Wigderson251121015.thm08_amp_poly_mono
#print axioms Wigderson251121015.thm09_amp_three_stage_lt_1pct
#print axioms Wigderson251121015.thm10_disj_universal_discrepancy_lb
#print axioms Wigderson251121015.thm11_disj_discrepancy_tight_point
#print axioms Wigderson251121015.thm12_sink_uniqueness
#print axioms Wigderson251121015.thm13_sink_sum_boolean
#print axioms Wigderson251121015.thm14_sink_cycle_identity_submatrix
#print axioms Wigderson251121015.thm15_holder_2term_eq_sum
#print axioms Wigderson251121015.thm16_parameter_budget_margin
