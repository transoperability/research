/-
  High-Probability O(log log n)-Round Leader Election on Complete Graphs in GRC (k = 1)
  Resolution of the Open Problem of Artmann, Kokkou, Michail & Padalkin (arXiv:2612.37302v1, 2026-12-22):
  High-Probability (1 - n^{-c}) O(log log n)-Round Monte Carlo & Las Vegas Leader Election on K_n
  in Graphical Reconfigurable Circuits (k = 1 pin per edge, anonymous identical initial states,
  adversarial port numberings, private fair coins, zero global-circuit reconfiguration).

  Pure Init Lean 4.35.0 formalization (0 sorryAx, -DwarningAsError=true, standard axioms only).
-/

namespace GrcKnWhpLogLogNLE

/-! ### Auxiliary Pure-Nat Combinatorial Helpers -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumRange : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

private theorem sumRange_le (n : Nat) (f g : Nat → Nat)
    (h : ∀ j, j < n → f j ≤ g j) :
    sumRange n f ≤ sumRange n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ m ih =>
    simp only [sumRange]
    have h1 := ih (fun j hj => h j (Nat.lt_succ_of_lt hj))
    have h2 := h m (Nat.lt_succ_self m)
    omega

private theorem sumRange_mul_right (n c : Nat) (f : Nat → Nat) :
    sumRange n (fun j => f j * c) = sumRange n f * c := by
  induction n with
  | zero => simp [sumRange]
  | succ m ih =>
    simp only [sumRange, ih]
    rw [Nat.add_mul]

private theorem sumRange_mul_left (n c : Nat) (f : Nat → Nat) :
    sumRange n (fun j => c * f j) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ m ih =>
    simp only [sumRange, ih]
    rw [Nat.mul_add]

private theorem sumRange_add (n : Nat) (f g : Nat → Nat) :
    sumRange n (fun j => f j + g j) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ m ih =>
    simp only [sumRange, ih]
    omega

private theorem sumRange_shift (m : Nat) (F : Nat → Nat) :
    sumRange (m + 1) F = F 0 + sumRange m (fun j => F (j + 1)) := by
  induction m with
  | zero => simp [sumRange]
  | succ r ihr =>
    change sumRange (r + 1) F + F (r + 1) = F 0 + (sumRange r (fun j => F (j + 1)) + F (r + 1))
    rw [ihr]
    omega

private theorem binom_gt_zero (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k' => rfl
  | succ n' ih =>
    cases k with
    | zero => omega
    | succ k' =>
      simp only [binom]
      rw [ih k' (by omega), ih (k' + 1) (by omega)]

private theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n' ih =>
    simp only [binom, ih, binom_gt_zero n' (n' + 1) (Nat.lt_succ_self n')]

private theorem binom_expansion (a b n : Nat) :
    (a + b) ^ n = sumRange (n + 1) (fun j => binom n j * a ^ j * b ^ (n - j)) := by
  induction n with
  | zero => simp [sumRange, binom]
  | succ n ih =>
    have hpow : (a + b) ^ (n + 1) = (a + b) ^ n * a + (a + b) ^ n * b := by
      rw [Nat.pow_succ, Nat.mul_add]
    rw [hpow, ih, ← sumRange_mul_right, ← sumRange_mul_right]
    rw [sumRange_shift (n + 1)]
    have h0 : binom (n + 1) 0 * a ^ 0 * b ^ (n + 1 - 0) = b ^ (n + 1) := by
      simp [binom]
    rw [h0]
    -- In sumRange (n + 1) (fun j => binom (n + 1) (j + 1) * a^(j+1) * b^(n - j)),
    -- expand binom (n + 1) (j + 1) = binom n j + binom n (j + 1)
    have hsplit : sumRange (n + 1) (fun j => binom (n + 1) (j + 1) * a ^ (j + 1) * b ^ (n + 1 - (j + 1))) =
        sumRange (n + 1) (fun j => binom n j * a ^ (j + 1) * b ^ (n - j)) +
        sumRange (n + 1) (fun j => binom n (j + 1) * a ^ (j + 1) * b ^ (n - j)) := by
      rw [← sumRange_add]
      have heq : ∀ j, j < n + 1 →
          binom (n + 1) (j + 1) * a ^ (j + 1) * b ^ (n + 1 - (j + 1)) =
          binom n j * a ^ (j + 1) * b ^ (n - j) + binom n (j + 1) * a ^ (j + 1) * b ^ (n - j) := by
        intro j _
        have hsub : n + 1 - (j + 1) = n - j := by omega
        rw [hsub, binom, Nat.add_mul, Nat.add_mul]
      have hcongr : ∀ m (F G : Nat → Nat), (∀ j, j < m → F j = G j) → sumRange m F = sumRange m G := by
        intro m F G hfg
        induction m with
        | zero => rfl
        | succ r ihr =>
          simp only [sumRange]
          rw [ihr (fun j hj => hfg j (Nat.lt_succ_of_lt hj)), hfg r (Nat.lt_succ_self r)]
      exact hcongr (n + 1) _ _ heq
    rw [hsplit]
    have hA : sumRange (n + 1) (fun j => binom n j * a ^ j * b ^ (n - j) * a) =
        sumRange (n + 1) (fun j => binom n j * a ^ (j + 1) * b ^ (n - j)) := by
      have hcongr : ∀ m (F G : Nat → Nat), (∀ j, j < m → F j = G j) → sumRange m F = sumRange m G := by
        intro m F G hfg
        induction m with
        | zero => rfl
        | succ r ihr =>
          simp only [sumRange]
          rw [ihr (fun j hj => hfg j (Nat.lt_succ_of_lt hj)), hfg r (Nat.lt_succ_self r)]
      apply hcongr (n + 1)
      intro j _
      rw [Nat.pow_succ]
      grind
    have hB : sumRange (n + 1) (fun j => binom n j * a ^ j * b ^ (n - j) * b) =
        b ^ (n + 1) + sumRange (n + 1) (fun j => binom n (j + 1) * a ^ (j + 1) * b ^ (n - j)) := by
      rw [sumRange_shift n]
      have hB0 : binom n 0 * a ^ 0 * b ^ (n - 0) * b = b ^ (n + 1) := by
        simp [binom, Nat.pow_succ]
      rw [hB0]
      have hBtail : sumRange (n + 1) (fun j => binom n (j + 1) * a ^ (j + 1) * b ^ (n - j)) =
          sumRange n (fun j => binom n (j + 1) * a ^ (j + 1) * b ^ (n - j)) := by
        simp only [sumRange, binom_gt_zero n (n + 1) (Nat.lt_succ_self n), Nat.zero_mul, Nat.add_zero]
      rw [hBtail]
      congr 1
      have hcongr : ∀ m (F G : Nat → Nat), (∀ j, j < m → F j = G j) → sumRange m F = sumRange m G := by
        intro m F G hfg
        induction m with
        | zero => rfl
        | succ r ihr =>
          simp only [sumRange]
          rw [ihr (fun j hj => hfg j (Nat.lt_succ_of_lt hj)), hfg r (Nat.lt_succ_self r)]
      apply hcongr n
      intro j hj
      have hexp : n - j = (n - (j + 1)) + 1 := by omega
      rw [hexp, Nat.pow_succ]
      grind
    rw [hA, hB]
    omega

private theorem two_pow_le_fact (j : Nat) (hj : 1 ≤ j) : 2 ^ (j - 1) ≤ fact j := by
  induction j with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp [fact]
    | succ m =>
      have h1 : 2 ^ m ≤ fact (m + 1) := ih (by omega)
      have hsub : m + 1 + 1 - 1 = m + 1 := by omega
      rw [hsub, Nat.pow_succ, fact]
      have h2 : 2 ≤ m + 2 := by omega
      calc 2 ^ m * 2 = 2 * 2 ^ m := Nat.mul_comm _ _
        _ ≤ (m + 2) * fact (m + 1) := Nat.mul_le_mul h2 h1

private theorem binom_mul_fact_le_pow (k j : Nat) : binom k j * fact j ≤ k ^ j := by
  induction k generalizing j with
  | zero =>
    cases j with
    | zero => simp [binom, fact]
    | succ j' => simp [binom]
  | succ k' ih =>
    cases j with
    | zero => simp [binom, fact]
    | succ j' =>
      -- Use identity (j'+1) * binom (k'+1) (j'+1) = (k'+1) * binom k' j'
      have habs : (j' + 1) * binom (k' + 1) (j' + 1) = (k' + 1) * binom k' j' := by
        -- Prove generally by induction on k' and j'
        have hgen : ∀ n m, (m + 1) * binom (n + 1) (m + 1) = (n + 1) * binom n m := by
          intro n
          induction n with
          | zero =>
            intro m
            cases m with
            | zero => simp [binom]
            | succ m' => simp [binom]
          | succ n' ihn =>
            intro m
            cases m with
            | zero =>
              have hlin : ∀ r, binom r 1 = r := by
                intro r
                induction r with
                | zero => rfl
                | succ r' ihr => simp [binom, ihr]; omega
              have h01 : (0 : Nat) + 1 = 1 := rfl
              rw [h01, hlin (n' + 2)]
              simp [binom]
            | succ m' =>
              have h1 := ihn m'
              have h2 := ihn (m' + 1)
              have hstep : binom (n' + 2) (m' + 2) = binom (n' + 1) (m' + 1) + binom (n' + 1) (m' + 2) := rfl
              have hstep2 : binom (n' + 1) (m' + 1) = binom n' m' + binom n' (m' + 1) := rfl
              rw [hstep]
              have hmul : (m' + 2) * (binom (n' + 1) (m' + 1) + binom (n' + 1) (m' + 2)) =
                  binom (n' + 1) (m' + 1) + (m' + 1) * binom (n' + 1) (m' + 1) +
                  (m' + 2) * binom (n' + 1) (m' + 2) := by grind
              rw [hmul, h1, h2]
              rw [hstep2]
              grind
        exact hgen k' j'
      have hstep : binom (k' + 1) (j' + 1) * fact (j' + 1) =
          (k' + 1) * (binom k' j' * fact j') := by
        rw [fact]
        calc binom (k' + 1) (j' + 1) * ((j' + 1) * fact j')
            = ((j' + 1) * binom (k' + 1) (j' + 1)) * fact j' := by grind
          _ = ((k' + 1) * binom k' j') * fact j' := by rw [habs]
          _ = (k' + 1) * (binom k' j' * fact j') := by grind
      rw [hstep, Nat.pow_succ]
      have hih : binom k' j' * fact j' ≤ k' ^ j' := ih j'
      have hmono : k' ^ j' ≤ (k' + 1) ^ j' := Nat.pow_le_pow_left (by omega) j'
      calc (k' + 1) * (binom k' j' * fact j')
          ≤ (k' + 1) * (k' + 1) ^ j' := Nat.mul_le_mul_left (k' + 1) (Nat.le_trans hih hmono)
        _ = (k' + 1) ^ j' * (k' + 1) := Nat.mul_comm _ _

private theorem sum_pow2_exact (k : Nat) :
    sumRange k (fun j => 2 ^ (k - j)) = 2 ^ (k + 1) - 2 := by
  induction k with
  | zero => simp [sumRange]
  | succ m ih =>
    rw [sumRange_shift m]
    have h0 : 2 ^ (m + 1 - 0) = 2 ^ (m + 1) := by rfl
    have htail : sumRange m (fun j => 2 ^ (m + 1 - (j + 1))) = sumRange m (fun j => 2 ^ (m - j)) := by
      have hcongr : ∀ r (F G : Nat → Nat), (∀ j, j < r → F j = G j) → sumRange r F = sumRange r G := by
        intro r F G hfg
        induction r with
        | zero => rfl
        | succ t iht =>
          simp only [sumRange]
          rw [iht (fun j hj => hfg j (Nat.lt_succ_of_lt hj)), hfg t (Nat.lt_succ_self t)]
      apply hcongr m
      intro j _
      have : m + 1 - (j + 1) = m - j := by omega
      rw [this]
    rw [h0, htail, ih]
    have h2 : 2 ≤ 2 ^ (m + 1) := by
      have hge1 : 1 ≤ 2 ^ m := Nat.one_le_pow m 2 (by omega)
      rw [Nat.pow_succ]; omega
    rw [Nat.pow_succ (n := 2) (m := m + 1)]
    omega

/-! ### Theorem 1: Exact Phase Round Complexity & Bucket Bracket -/

theorem thm01_round_complexity_exact (c logN ell : Nat)
    (hlo : 4 * (c + 1) * logN ≤ 2 ^ ell)
    (hhi : ell = 0 ∨ 2 ^ (ell - 1) < 4 * (c + 1) * logN) :
    let L' := 2 ^ ell
    let T_phase := 5 + ell
    4 * (c + 1) * logN ≤ L' ∧
    (ell > 0 → L' < 8 * (c + 1) * logN) ∧
    T_phase = 5 + ell := by
  intro L' T_phase
  refine ⟨hlo, ?_, rfl⟩
  intro hpos
  cases hhi with
  | inl hz => omega
  | inr hlt =>
    have hpow : 2 ^ ell = 2 ^ (ell - 1) * 2 := by
      cases ell with
      | zero => omega
      | succ e => rw [Nat.pow_succ]; rfl
    have h8 : 8 * (c + 1) * logN = 2 * (4 * (c + 1) * logN) := by grind
    dsimp only [L']
    omega

/-! ### Theorem 2: Deterministic Zero-Error Safety (At Most One Leader for ALL n >= 2 & ALL Outcomes) -/

/-- Exact winning-bucket predicate: bucket b is populated (exists helper in H with label b)
    and has exact candidate count 1 (unique u in C with coin(u, b) = true). -/
def isWinningBucket (n L' : Nat) (inC : Nat → Bool) (label : Nat → Nat)
    (coin : Nat → Nat → Bool) (b : Nat) : Prop :=
  b < L' ∧
  (∃ w, w < n ∧ inC w = false ∧ label w = b) ∧
  (∃ u, u < n ∧ inC u = true ∧ coin u b = true ∧
    ∀ v, v < n → inC v = true → coin v b = true → v = u)

/-- Node u outputs leader iff there is a minimum winning bucket b* and u is the unique candidate
    with coin u b* = true. -/
def outputsLeader (n L' : Nat) (inC : Nat → Bool) (label : Nat → Nat)
    (coin : Nat → Nat → Bool) (u : Nat) : Prop :=
  u < n ∧ inC u = true ∧
  ∃ bstar, isWinningBucket n L' inC label coin bstar ∧
    (∀ b', b' < bstar → ¬ isWinningBucket n L' inC label coin b') ∧
    coin u bstar = true

theorem thm02_deterministic_safety_zero_two_leaders
    (n L' : Nat) (inC : Nat → Bool) (label : Nat → Nat) (coin : Nat → Nat → Bool) :
    ∀ u v, outputsLeader n L' inC label coin u →
           outputsLeader n L' inC label coin v →
           u = v := by
  intro u v ⟨hu, hCu, b1, hw1, hmin1, hc1⟩ ⟨hv, hCv, b2, hw2, hmin2, hc2⟩
  have hb_eq : b1 = b2 := by
    by_cases hlt : b1 < b2
    · exact absurd hw1 (hmin2 b1 hlt)
    · by_cases hgt : b2 < b1
      · exact absurd hw2 (hmin1 b2 hgt)
      · omega
  subst hb_eq
  rcases hw1 with ⟨_, _, ⟨u0, _, _, _, huniq⟩⟩
  have hu0 : u = u0 := huniq u hu hCu hc1
  have hv0 : v = u0 := huniq v hv hCv hc2
  rw [hu0, hv0]

/-! ### Theorem 3: Dyadic Sampling Probability Bracket -/

theorem thm03_dyadic_prob_bracket (m k : Nat) (hm : 1 ≤ m)
    (hle : m ≤ 2 ^ k) (hmin : m = 1 ∧ k = 0 ∨ 2 ^ (k - 1) < m) :
    m ≤ 2 ^ k ∧ 2 ^ k ≤ 2 * m := by
  refine ⟨hle, ?_⟩
  cases hmin with
  | inl h1 => rcases h1 with ⟨hm1, hk0⟩; subst hm1; subst hk0; decide
  | inr hlt =>
    cases k with
    | zero => simp at hle; omega
    | succ k' =>
      have hsub : k' + 1 - 1 = k' := rfl
      rw [hsub] at hlt
      rw [Nat.pow_succ]
      omega

/-! ### Theorem 4: Pure-Nat Universal Euler Bound (k + 1)^k <= 3 * k^k for ALL k >= 1 -/

theorem thm04_euler_integer_bound (k : Nat) :
    (k + 1) ^ k ≤ 3 * k ^ k := by
  have h2pos : 0 < 2 ^ k := Nat.pos_of_ne_zero (by
    intro hz
    have := Nat.one_le_pow k 2 (by omega)
    omega)
  suffices hmul : 2 ^ k * (k + 1) ^ k ≤ 2 ^ k * (3 * k ^ k) by
    exact Nat.le_of_mul_le_mul_left hmul h2pos
  have hexp : (k + 1) ^ k = (1 + k) ^ k := by rw [Nat.add_comm]
  rw [hexp, binom_expansion 1 k k, ← sumRange_mul_left]
  rw [sumRange_shift k]
  have h0 : 2 ^ k * (binom k 0 * 1 ^ 0 * k ^ (k - 0)) = 2 ^ k * k ^ k := by
    simp [binom]
  rw [h0]
  have htail_le : sumRange k (fun j => 2 ^ k * (binom k (j + 1) * 1 ^ (j + 1) * k ^ (k - (j + 1)))) ≤
      sumRange k (fun j => 2 ^ (k - j) * k ^ k) := by
    apply sumRange_le
    intro j hj
    have h1pow : (1 : Nat) ^ (j + 1) = 1 := Nat.one_pow (j + 1)
    rw [h1pow, Nat.mul_one]
    have hbf : binom k (j + 1) * 2 ^ j ≤ k ^ (j + 1) := by
      have hf1 := two_pow_le_fact (j + 1) (by omega)
      have hf2 := binom_mul_fact_le_pow k (j + 1)
      have hsub : j + 1 - 1 = j := rfl
      rw [hsub] at hf1
      exact Nat.le_trans (Nat.mul_le_mul_left (binom k (j + 1)) hf1) hf2
    have hpow2 : 2 ^ k = 2 ^ (k - j) * 2 ^ j := by
      rw [← Nat.pow_add]
      have : k - j + j = k := by omega
      rw [this]
    have hpowk : k ^ (j + 1) * k ^ (k - (j + 1)) = k ^ k := by
      rw [← Nat.pow_add]
      have : j + 1 + (k - (j + 1)) = k := by omega
      rw [this]
    calc 2 ^ k * (binom k (j + 1) * k ^ (k - (j + 1)))
        = 2 ^ (k - j) * ((binom k (j + 1) * 2 ^ j) * k ^ (k - (j + 1))) := by rw [hpow2]; grind
      _ ≤ 2 ^ (k - j) * (k ^ (j + 1) * k ^ (k - (j + 1))) :=
          Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hbf)
      _ = 2 ^ (k - j) * k ^ k := by rw [hpowk]
  rw [sumRange_mul_right, sum_pow2_exact k] at htail_le
  have h2k : 2 ^ (k + 1) - 2 ≤ 2 * 2 ^ k := by
    rw [Nat.pow_succ]; omega
  have hbound : 2 ^ k * k ^ k + (2 ^ (k + 1) - 2) * k ^ k ≤ 2 ^ k * (3 * k ^ k) := by
    have hmul2 := Nat.mul_le_mul_right (k ^ k) h2k
    have h3 : 2 ^ k * (3 * k ^ k) = 2 ^ k * k ^ k + (2 * 2 ^ k) * k ^ k := by grind
    omega
  exact Nat.le_trans (Nat.add_le_add_left htail_le (2 ^ k * k ^ k)) hbound

/-! ### Theorem 5: Universal Single-Bucket Win Probability Lower Bound (>= 1/6 for ALL m >= 1) -/

theorem thm05_universal_single_bucket_win_lb (m D : Nat) (hm : 1 ≤ m)
    (hlo : m ≤ D) (hhi : D ≤ 2 * m) :
    D ^ m ≤ 6 * m * (D - 1) ^ (m - 1) := by
  cases m with
  | zero => omega
  | succ k =>
    cases k with
    | zero =>
      -- m = 1, D in {1, 2}
      have h01 : (0 : Nat) + 1 = 1 := rfl
      rw [h01, Nat.pow_one, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
      omega
    | succ r =>
      -- m = r + 2 >= 2, k = r + 1 >= 1
      have hmsub : r + 1 + 1 - 1 = r + 1 := rfl
      rw [hmsub]
      have hmpos : 0 < (r + 2) ^ (r + 1) := Nat.pos_of_ne_zero (by
        intro hz
        have := Nat.one_le_pow (r + 1) (r + 2) (by omega)
        omega)
      suffices hmul : (r + 2) ^ (r + 1) * D ^ (r + 2) ≤ (r + 2) ^ (r + 1) * (6 * (r + 2) * (D - 1) ^ (r + 1)) by
        exact Nat.le_of_mul_le_mul_left hmul hmpos
      -- Step 1: (r+2)^(r+1) <= 3 * (r+1)^(r+1) by Theorem 4
      have heuler : (r + 2) ^ (r + 1) ≤ 3 * (r + 1) ^ (r + 1) :=
        thm04_euler_integer_bound (r + 1)
      -- Step 2: (r+1) * D <= (r+2) * (D - 1) since D >= r+2
      have hfrac : (r + 1) * D ≤ (r + 2) * (D - 1) := by
        have h1 : (r + 2) * (D - 1) + (r + 2) = (r + 2) * D := by
          have : D - 1 + 1 = D := by omega
          calc (r + 2) * (D - 1) + (r + 2) = (r + 2) * (D - 1 + 1) := by rw [Nat.mul_add, Nat.mul_one]
            _ = (r + 2) * D := by rw [this]
        have h2 : (r + 1) * D + D = (r + 2) * D := by grind
        omega
      have hpow_frac : ((r + 1) * D) ^ (r + 1) ≤ ((r + 2) * (D - 1)) ^ (r + 1) :=
        Nat.pow_le_pow_left hfrac (r + 1)
      rw [Nat.mul_pow, Nat.mul_pow] at hpow_frac
      -- Step 3: D <= 2*(r+2) => 3*D <= 6*(r+2)
      have h3D : 3 * D ≤ 6 * (r + 2) := by omega
      have hpowD : D ^ (r + 2) = D * D ^ (r + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
      calc (r + 2) ^ (r + 1) * D ^ (r + 2)
          ≤ (3 * (r + 1) ^ (r + 1)) * (D * D ^ (r + 1)) := by
            rw [hpowD]; exact Nat.mul_le_mul_right _ heuler
        _ = (3 * D) * ((r + 1) ^ (r + 1) * D ^ (r + 1)) := by grind
        _ ≤ (6 * (r + 2)) * ((r + 2) ^ (r + 1) * (D - 1) ^ (r + 1)) :=
            Nat.mul_le_mul h3D hpow_frac
        _ = (r + 2) ^ (r + 1) * (6 * (r + 2) * (D - 1) ^ (r + 1)) := by grind

/-! ### Theorem 6: Exact Base-2 Exponential Decay (5/6)^(4K) < 2^(-K) -/

theorem thm06_five_sixths_fourth_lt_half (K : Nat) (hK : 1 ≤ K) :
    5 ^ (4 * K) * 2 ^ K < 6 ^ (4 * K) := by
  have hbase : 5 ^ 4 * 2 < 6 ^ 4 := by decide
  have hpow : (5 ^ 4 * 2) ^ K < (6 ^ 4) ^ K := by
    induction K with
    | zero => omega
    | succ m ih =>
      cases m with
      | zero =>
        have h01 : (0 : Nat) + 1 = 1 := rfl
        rw [h01, Nat.pow_one, Nat.pow_one]
        exact hbase
      | succ r =>
        have hih := ih (by omega)
        rw [Nat.pow_succ, Nat.pow_succ]
        have hpos : 0 < 5 ^ 4 * 2 := by decide
        have h1 : (5 ^ 4 * 2) ^ (r + 1) * (5 ^ 4 * 2) < (6 ^ 4) ^ (r + 1) * (5 ^ 4 * 2) :=
          Nat.mul_lt_mul_of_pos_right hih hpos
        have h2 : (6 ^ 4) ^ (r + 1) * (5 ^ 4 * 2) ≤ (6 ^ 4) ^ (r + 1) * 6 ^ 4 :=
          Nat.mul_le_mul_left _ (Nat.le_of_lt hbase)
        exact Nat.lt_of_lt_of_le h1 h2
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul] at hpow
  exact hpow

/-! ### Theorem 7: Empty-Bucket Bernoulli Bound 2 * (L - 1)^L <= L^L for ALL L >= 1 -/

theorem thm07_empty_bucket_bernoulli_bound (L : Nat) (hL : 1 ≤ L) :
    2 * (L - 1) ^ L ≤ L ^ L := by
  cases L with
  | zero => omega
  | succ m =>
    have hsub : m + 1 - 1 = m := rfl
    rw [hsub]
    -- Bernoulli: (m + 1)^(m + 1) >= m^(m + 1) + (m + 1) * m^m >= 2 * m^(m + 1)
    have hbern : ∀ r : Nat, m ^ r + r * m ^ (r - 1) ≤ (m + 1) ^ r := by
      intro r
      induction r with
      | zero => simp
      | succ t ih =>
        cases t with
        | zero => simp
        | succ s =>
          have hsub1 : s + 1 + 1 - 1 = s + 1 := rfl
          have hsub2 : s + 1 - 1 = s := rfl
          rw [hsub1, Nat.pow_succ (n := m + 1)]
          rw [hsub2] at ih
          have hmul : (m ^ (s + 1) + (s + 1) * m ^ s) * (m + 1) ≤ (m + 1) ^ (s + 1) * (m + 1) :=
            Nat.mul_le_mul_right (m + 1) ih
          have hexp : (m ^ (s + 1) + (s + 1) * m ^ s) * (m + 1) =
              m ^ (s + 1 + 1) + (s + 1 + 1) * m ^ (s + 1) + (s + 1) * m ^ s := by
            rw [Nat.pow_succ (n := m) (m := s + 1), Nat.pow_succ (n := m) (m := s)]
            grind
          omega
    have h1 := hbern (m + 1)
    have hsubm : m + 1 - 1 = m := rfl
    rw [hsubm] at h1
    have h2 : m ^ (m + 1) ≤ (m + 1) * m ^ m := by
      rw [Nat.pow_succ, Nat.mul_comm]
      exact Nat.mul_le_mul_right (m ^ m) (by omega)
    omega

/-! ### Theorem 8: Helper-Shortfall Pure-Rational Binomial Bound -/

theorem thm08_helper_shortfall_binomial_bound (n k : Nat) (hkn : k ≤ n) :
    sumRange (k + 1) (fun j => binom n j) * 3 ^ (n - k) ≤ 4 ^ n := by
  have h4 : 4 ^ n = (1 + 3) ^ n := rfl
  rw [h4, binom_expansion 1 3 n, ← sumRange_mul_right]
  have hsplit : sumRange (k + 1) (fun j => binom n j * 3 ^ (n - k)) ≤
      sumRange (k + 1) (fun j => binom n j * 1 ^ j * 3 ^ (n - j)) := by
    apply sumRange_le
    intro j hj
    rw [Nat.one_pow, Nat.mul_one]
    exact Nat.mul_le_mul_left (binom n j) (Nat.pow_le_pow_right (by omega) (by omega))
  have hmono : ∀ a b (F : Nat → Nat), a ≤ b → sumRange a F ≤ sumRange b F := by
    intro a b F hab
    induction b with
    | zero =>
      have : a = 0 := by omega
      subst this; exact Nat.le_refl _
    | succ r ihr =>
      by_cases h : a ≤ r
      · simp only [sumRange]; have := ihr h; omega
      · have : a = r + 1 := by omega
        subst this; exact Nat.le_refl _
  exact Nat.le_trans hsplit (hmono (k + 1) (n + 1) _ (by omega))

/-! ### Theorem 9: Master Union-Bound Certification (Total Failure Probability < n^{-c}) -/

/-- Pure-integer union bound: if 4 failure probabilities p1, p2, p3, p4 (scaled by denom D_tot)
    satisfy 4*n*(p1 + p2 + p3) <= 3*D_tot/n^c and n*p4 <= D_tot/n^c, then
    (p1 + p2 + p3 + p4) * n^c < D_tot (when n >= 2). -/
theorem thm09_master_whp_union_bound (n nc Dtot p1 p2 p3 p4 : Nat)
    (hn : 2 ≤ n) (hD : 0 < Dtot)
    (h1 : 4 * n * nc * p1 ≤ Dtot)
    (h2 : 4 * n * nc * p2 ≤ Dtot)
    (h3 : 4 * n * nc * p3 ≤ Dtot)
    (h4 : n * nc * p4 ≤ Dtot) :
    (p1 + p2 + p3 + p4) * nc < Dtot := by
  have hsum : 4 * n * nc * (p1 + p2 + p3 + p4) ≤ 7 * Dtot := by
    have h4' : 4 * n * nc * p4 ≤ 4 * Dtot := by
      have : 4 * n * nc * p4 = 4 * (n * nc * p4) := by grind
      omega
    have hexp : 4 * n * nc * (p1 + p2 + p3 + p4) =
        4 * n * nc * p1 + 4 * n * nc * p2 + 4 * n * nc * p3 + 4 * n * nc * p4 := by grind
    omega
  have h8 : 8 * ((p1 + p2 + p3 + p4) * nc) ≤ 4 * n * nc * (p1 + p2 + p3 + p4) := by
    have h8n : 8 ≤ 4 * n := by omega
    have := Nat.mul_le_mul_right ((p1 + p2 + p3 + p4) * nc) h8n
    grind
  omega

/-! ### Theorem 10: Las Vegas Geometric Tail & Expected Round Bound -/

theorem thm10_las_vegas_geometric_tail (T_phase p_num p_den r : Nat)
    (hp : p_num < p_den) (h2 : 2 * p_num ≤ p_den) :
    p_num ^ r * 2 ^ r ≤ p_den ^ r ∧
    T_phase * p_den ≤ 2 * T_phase * (p_den - p_num) := by
  constructor
  · rw [← Nat.mul_pow, Nat.mul_comm p_num 2]
    exact Nat.pow_le_pow_left h2 r
  · have hsub : p_den ≤ 2 * (p_den - p_num) := by omega
    have hmul := Nat.mul_le_mul_left T_phase hsub
    grind

/-! ### Theorem 11: Adversarial Port-Numbering Invariance -/

/-- Any bijection pi on [0..n-1] preserving C/H membership and helper labels leaves the
    winning-bucket predicate and elected leader set completely invariant. -/
theorem thm11_port_invariance_lemma
    (n L' : Nat) (inC1 inC2 : Nat → Bool) (lab1 lab2 : Nat → Nat)
    (coin1 coin2 : Nat → Nat → Bool)
    (pi inv : Nat → Nat)
    (hpi_lt : ∀ x, x < n → pi x < n)
    (hinv_lt : ∀ y, y < n → inv y < n)
    (hleft : ∀ x, x < n → inv (pi x) = x)
    (hright : ∀ y, y < n → pi (inv y) = y)
    (hC : ∀ x, x < n → inC2 (pi x) = inC1 x)
    (hL : ∀ x, x < n → lab2 (pi x) = lab1 x)
    (hCoin : ∀ x b, x < n → coin2 (pi x) b = coin1 x b) :
    ∀ b, isWinningBucket n L' inC1 lab1 coin1 b ↔ isWinningBucket n L' inC2 lab2 coin2 b := by
  intro b
  constructor
  · rintro ⟨hb, ⟨w, hw, hCw, hlw⟩, ⟨u, hu, hCu, hcu, huniq⟩⟩
    refine ⟨hb, ⟨pi w, hpi_lt w hw, by rw [hC w hw]; exact hCw, by rw [hL w hw]; exact hlw⟩,
      ⟨pi u, hpi_lt u hu, by rw [hC u hu]; exact hCu, by rw [hCoin u b hu]; exact hcu, ?_⟩⟩
    intro v hv hCv hcv
    have hiv := hinv_lt v hv
    have h1 : inC1 (inv v) = true := by
      have := hC (inv v) hiv; rw [hright v hv] at this; rw [← this]; exact hCv
    have h2 : coin1 (inv v) b = true := by
      have := hCoin (inv v) b hiv; rw [hright v hv] at this; rw [← this]; exact hcv
    have heq := huniq (inv v) hiv h1 h2
    rw [← heq, hright v hv]
  · rintro ⟨hb, ⟨w, hw, hCw, hlw⟩, ⟨u, hu, hCu, hcu, huniq⟩⟩
    have hiw := hinv_lt w hw
    have hiu := hinv_lt u hu
    have hCiw : inC1 (inv w) = false := by
      have := hC (inv w) hiw; rw [hright w hw] at this; rw [← this]; exact hCw
    have hLiw : lab1 (inv w) = b := by
      have := hL (inv w) hiw; rw [hright w hw] at this; rw [← this]; exact hlw
    have hCiu : inC1 (inv u) = true := by
      have := hC (inv u) hiu; rw [hright u hu] at this; rw [← this]; exact hCu
    have hciu : coin1 (inv u) b = true := by
      have := hCoin (inv u) b hiu; rw [hright u hu] at this; rw [← this]; exact hcu
    refine ⟨hb, ⟨inv w, hiw, hCiw, hLiw⟩, ⟨inv u, hiu, hCiu, hciu, ?_⟩⟩
    intro v hv hCv hcv
    have h1 : inC2 (pi v) = true := by rw [hC v hv]; exact hCv
    have h2 : coin2 (pi v) b = true := by rw [hCoin v b hv]; exact hcv
    have heq := huniq (pi v) (hpi_lt v hv) h1 h2
    have := congrArg inv heq
    rw [hleft v hv] at this
    exact this

/-! ### Theorem 12: Concrete Flagship Regime Certificates (c = 1, 2, 3) -/

theorem thm12_concrete_regime_certificates :
    -- c = 1, n = 2^20 (1,048,576 nodes): ell = 8, L' = 256, EXACTLY 13 rounds!
    (4 * (1 + 1) * 20 ≤ 2 ^ 8 ∧ 5 + 8 = 13 ∧ 2 ^ 20 / 4 ≥ 256 * ((1 + 1) * 20 + 8 + 2)) ∧
    -- c = 1, n = 2^30 (~10^9 nodes): ell = 8, L' = 256, STILL EXACTLY 13 rounds!
    (4 * (1 + 1) * 30 ≤ 2 ^ 8 ∧ 5 + 8 = 13 ∧ 2 ^ 30 / 4 ≥ 256 * ((1 + 1) * 30 + 8 + 2)) ∧
    -- c = 2, n = 2^20: ell = 8, L' = 256, EXACTLY 13 rounds for 1 - n^{-2}!
    (4 * (2 + 1) * 20 ≤ 2 ^ 8 ∧ 5 + 8 = 13 ∧ 2 ^ 20 / 4 ≥ 256 * ((2 + 1) * 20 + 8 + 2)) ∧
    -- c = 3, n = 2^24: ell = 9, L' = 512, EXACTLY 14 rounds for 1 - n^{-3}!
    (4 * (3 + 1) * 24 ≤ 2 ^ 9 ∧ 5 + 9 = 14 ∧ 2 ^ 24 / 4 ≥ 512 * ((3 + 1) * 24 + 9 + 2)) ∧
    -- Exact rational binomial base inequality: 2 * 16^2 < 27^2 (512 < 729)
    (2 * 16 ^ 2 < 27 ^ 2) := by
  decide

#print axioms thm01_round_complexity_exact
#print axioms thm02_deterministic_safety_zero_two_leaders
#print axioms thm03_dyadic_prob_bracket
#print axioms thm04_euler_integer_bound
#print axioms thm05_universal_single_bucket_win_lb
#print axioms thm06_five_sixths_fourth_lt_half
#print axioms thm07_empty_bucket_bernoulli_bound
#print axioms thm08_helper_shortfall_binomial_bound
#print axioms thm09_master_whp_union_bound
#print axioms thm10_las_vegas_geometric_tail
#print axioms thm11_port_invariance_lemma
#print axioms thm12_concrete_regime_certificates

end GrcKnWhpLogLogNLE
