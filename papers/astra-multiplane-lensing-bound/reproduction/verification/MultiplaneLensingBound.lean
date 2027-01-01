-- MultiplaneLensingBound.lean
-- Init-only Lean 4 formalization (zero Mathlib, zero axioms, zero sorry)
-- Universal BKK-Transfer-Matrix Upper Bound for K-Plane Point-Mass Gravitational Lensing

namespace MultiplaneLensingBound

/-- Exact 3-state tridiagonal prefix DP counting weighted matched subset pairs (A, B)
    with |A| = |B| and |a_i - b_i| <= 1 for all sorted pairs. -/
def tridiagStep (g : Nat) (s : Nat × Nat × Nat) : Nat × Nat × Nat :=
  let (dNeg, dZero, dPos) := s
  ( dZero * g + dNeg
  , dZero * (1 + g * g) + (dPos + dNeg) * g
  , dZero * g + dPos )

def tridiagState : List Nat → Nat × Nat × Nat
  | []      => (0, 1, 0)
  | g :: gs => tridiagStep g (tridiagState gs)

def tridiagDP (gs : List Nat) : Nat :=
  (tridiagState gs).2.1

/-- Collapsed 2x2 transfer matrix T(g) = [[1+g^2, g], [2g, 1]] starting at (1, 0). -/
def transferStep (g : Nat) (uv : Nat × Nat) : Nat × Nat :=
  let (u, v) := uv
  (u * (1 + g * g) + v * g, u * (2 * g) + v)

def transferState : List Nat → Nat × Nat
  | []      => (1, 0)
  | g :: gs => transferStep g (transferState gs)

def bkkUpperBound (gs : List Nat) : Nat :=
  (transferState gs).1

/-- Theorem C1: Exact equivalence between the 3-state tridiagonal Hall-matching DP
    and the 2x2 transfer matrix T(g) for all plane mass profiles gs : List Nat. -/
theorem tridiagState_invariant (gs : List Nat) :
    (tridiagState gs).1 = (tridiagState gs).2.2 ∧
    (tridiagState gs).2.1 = (transferState gs).1 ∧
    2 * (tridiagState gs).1 = (transferState gs).2 := by
  induction gs with
  | nil =>
    exact ⟨rfl, rfl, rfl⟩
  | cons g gs ih =>
    rcases ih with ⟨h_sym, hu, hv⟩
    dsimp [tridiagState, tridiagStep, transferState, transferStep]
    refine ⟨?_, ?_, ?_⟩
    · rw [h_sym]
    · rw [hu, ← hv, ← h_sym]
      have h2 : (tridiagState gs).1 + (tridiagState gs).1 = 2 * (tridiagState gs).1 := by omega
      rw [← h2, Nat.add_mul]
    · rw [hu, ← hv]
      have hmul : 2 * ((transferState gs).1 * g) = (transferState gs).1 * (2 * g) := by ac_rfl
      rw [Nat.mul_add, hmul]

theorem tridiagDP_eq_bkkUpperBound (gs : List Nat) :
    tridiagDP gs = bkkUpperBound gs :=
  (tridiagState_invariant gs).2.1

/-- Perry (arXiv:1911.01454v1 Eq. 5) exact (E_K, O_K) recurrence and quadratic bound E_K^2 + O_K^2. -/
def perryEOState : List Nat → Nat × Nat
  | []      => (1, 0)
  | g :: gs =>
    let (e, o) := perryEOState gs
    (e + g * o, o + g * e)

def perryUpperBound (gs : List Nat) : Nat :=
  let (e, o) := perryEOState gs
  e * e + o * o

/-- 2x2 transfer form of Perry's quadratic pair (E^2 + O^2, 2 E O). -/
def perryPairStep (g : Nat) (pq : Nat × Nat) : Nat × Nat :=
  let (p, q) := pq
  (p * (1 + g * g) + q * (2 * g), p * (2 * g) + q * (1 + g * g))

def perryPairState : List Nat → Nat × Nat
  | []      => (1, 0)
  | g :: gs => perryPairStep g (perryPairState gs)

private theorem eo_step_quad_1 (e o g : Nat) :
    (e + g * o) * (e + g * o) + (o + g * e) * (o + g * e) =
    (e * e + o * o) * (1 + g * g) + 2 * (e * o) * (2 * g) := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
  have t1 : g * o * e = e * o * g := by ac_rfl
  have t2 : e * (g * o) = e * o * g := by ac_rfl
  have t3 : g * e * o = e * o * g := by ac_rfl
  have t4 : o * (g * e) = e * o * g := by ac_rfl
  have t5 : g * o * (g * o) = o * o * (g * g) := by ac_rfl
  have t6 : g * e * (g * e) = e * e * (g * g) := by ac_rfl
  have t7 : 2 * (e * o) * (2 * g) = 4 * (e * o * g) := by ac_rfl
  rw [t1, t2, t3, t4, t5, t6, t7]
  omega

private theorem eo_step_quad_2 (e o g : Nat) :
    2 * ((e + g * o) * (o + g * e)) =
    (e * e + o * o) * (2 * g) + 2 * (e * o) * (1 + g * g) := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
  have t1 : e * (g * e) = e * e * g := by ac_rfl
  have t2 : g * o * o = o * o * g := by ac_rfl
  have t3 : g * o * (g * e) = e * o * (g * g) := by ac_rfl
  have t5 : (e * e) * (2 * g) = 2 * (e * e * g) := by ac_rfl
  have t6 : (o * o) * (2 * g) = 2 * (o * o * g) := by ac_rfl
  have t7 : 2 * (e * o) * (g * g) = 2 * (e * o * (g * g)) := by ac_rfl
  rw [t1, t2, t3, t5, t6, t7]
  omega

theorem perryPairState_eq (gs : List Nat) :
    perryPairState gs =
      let (e, o) := perryEOState gs
      (e * e + o * o, 2 * (e * o)) := by
  induction gs with
  | nil => rfl
  | cons g gs ih =>
    dsimp [perryPairState, perryEOState]
    rw [ih]
    dsimp [perryPairStep]
    exact Prod.ext (eo_step_quad_1 _ _ g).symm (eo_step_quad_2 _ _ g).symm

theorem perryUpperBound_eq_pair (gs : List Nat) :
    perryUpperBound gs = (perryPairState gs).1 := by
  dsimp [perryUpperBound]
  rw [perryPairState_eq]

/-- Theorem C2: Entrywise monotonicity & strict domination for all K >= 2, g_i >= 1. -/
theorem transferState_le_perryPair (gs : List Nat) :
    (transferState gs).1 ≤ (perryPairState gs).1 ∧
    (transferState gs).2 ≤ (perryPairState gs).2 := by
  induction gs with
  | nil => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | cons g gs ih =>
    rcases ih with ⟨hu, hv⟩
    dsimp [transferState, transferStep, perryPairState, perryPairStep]
    constructor
    · have h1 : (transferState gs).1 * (1 + g * g) ≤ (perryPairState gs).1 * (1 + g * g) :=
        Nat.mul_le_mul_right _ hu
      have h2 : (transferState gs).2 * g ≤ (perryPairState gs).2 * (2 * g) := by
        calc (transferState gs).2 * g
            ≤ (perryPairState gs).2 * g := Nat.mul_le_mul_right _ hv
          _ ≤ (perryPairState gs).2 * (2 * g) := Nat.mul_le_mul_left _ (by omega)
      exact Nat.add_le_add h1 h2
    · have h1 : (transferState gs).1 * (2 * g) ≤ (perryPairState gs).1 * (2 * g) :=
        Nat.mul_le_mul_right _ hu
      have h2 : (transferState gs).2 ≤ (perryPairState gs).2 * (1 + g * g) := by
        calc (transferState gs).2
            ≤ (perryPairState gs).2 := hv
          _ = (perryPairState gs).2 * 1 := (Nat.mul_one _).symm
          _ ≤ (perryPairState gs).2 * (1 + g * g) := Nat.mul_le_mul_left _ (by omega)
      exact Nat.add_le_add h1 h2

theorem transferState_pos_of_cons (g : Nat) (_hg : 1 ≤ g) (gs : List Nat) :
    1 ≤ (transferState (g :: gs)).1 ∧ 2 * g ≤ (transferState (g :: gs)).2 := by
  have hpos : ∀ xs : List Nat, 1 ≤ (transferState xs).1 := by
    intro xs
    induction xs with
    | nil => exact Nat.le_refl 1
    | cons x xs ih =>
      dsimp [transferState, transferStep]
      have hx : 1 ≤ 1 + x * x := by omega
      have hm : 1 ≤ (transferState xs).1 * (1 + x * x) :=
        Nat.le_trans ih (Nat.le_mul_of_pos_right _ hx)
      omega
  have ih := hpos gs
  dsimp [transferState, transferStep]
  have hx : 1 ≤ 1 + g * g := by omega
  constructor
  · have hm : 1 ≤ (transferState gs).1 * (1 + g * g) :=
      Nat.le_trans ih (Nat.le_mul_of_pos_right _ hx)
    omega
  · have hm : 1 * (2 * g) ≤ (transferState gs).1 * (2 * g) :=
      Nat.mul_le_mul_right (2 * g) ih
    have hg1 : 2 * g ≤ (transferState gs).1 * (2 * g) := by omega
    omega

theorem bkk_strictly_lt_perry_all_ge2 (gOuter gInner : Nat) (ho : 1 ≤ gOuter) (hi : 1 ≤ gInner)
    (rest : List Nat) :
    bkkUpperBound (gOuter :: gInner :: rest) < perryUpperBound (gOuter :: gInner :: rest) := by
  rw [perryUpperBound_eq_pair]
  dsimp [bkkUpperBound]
  have ⟨h1_le, h2_le⟩ := transferState_le_perryPair (gInner :: rest)
  have ⟨_, h_vpos⟩ := transferState_pos_of_cons gInner hi rest
  have h2_lt_2g : (transferState (gInner :: rest)).2 * gOuter <
                  (perryPairState (gInner :: rest)).2 * (2 * gOuter) := by
    have hv1 : 1 ≤ (transferState (gInner :: rest)).2 := by omega
    have hv_prod : (transferState (gInner :: rest)).2 * gOuter <
                   (transferState (gInner :: rest)).2 * (2 * gOuter) := by
      have hg2 : gOuter < 2 * gOuter := by omega
      exact Nat.mul_lt_mul_of_pos_left hg2 hv1
    exact Nat.lt_of_lt_of_le hv_prod (Nat.mul_le_mul_right (2 * gOuter) h2_le)
  dsimp [transferState, transferStep, perryPairState, perryPairStep]
  exact Nat.add_lt_add_of_le_of_lt (Nat.mul_le_mul_right _ h1_le) h2_lt_2g

/-- Closed-form K = 2 gap identity: E_2^2 + O_2^2 = bkkUpperBound [g2, g1] + 2*g1*g2. -/
theorem k2_exact_gap (g1 g2 : Nat) :
    bkkUpperBound [g2, g1] + 2 * g1 * g2 = perryUpperBound [g2, g1] := by
  dsimp [bkkUpperBound, transferState, transferStep, perryUpperBound, perryEOState]
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.zero_mul, Nat.add_zero]
  have hd : 2 * g1 * g2 = 2 * (g1 * g2) := by ac_rfl
  have hf : g2 * g1 = g1 * g2 := Nat.mul_comm _ _
  have hj : g1 * g2 * (g1 * g2) = g1 * g1 * (g2 * g2) := by ac_rfl
  simp only [Nat.mul_zero, Nat.zero_add, Nat.add_zero]
  rw [hd, hf, hj]
  omega

/-- Theorem C3: Exact unit-mass (g_i = 1) closed formula 2 * 3^(K-1) for all K >= 1,
    strictly below Petters (1997) 2 * (4^(K-1) - 1) for all K >= 3. -/
theorem unit_mass_state_eq (k : Nat) :
    transferState (List.replicate (k + 1) 1) = (2 * 3 ^ k, 2 * 3 ^ k) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    change transferStep 1 (transferState (List.replicate (k + 1) 1)) =
      (2 * 3 ^ (k + 1), 2 * 3 ^ (k + 1))
    rw [ih]
    dsimp [transferStep]
    have hp : 3 ^ (k + 1) = 3 ^ k * 3 := Nat.pow_succ 3 k
    rw [hp]
    refine Prod.ext ?_ ?_ <;> omega

theorem unit_mass_exact (k : Nat) :
    bkkUpperBound (List.replicate (k + 1) 1) = 2 * 3 ^ k := by
  dsimp [bkkUpperBound]
  rw [unit_mass_state_eq]

private theorem pow3_lt_pow4_sub1 (m : Nat) : 3 ^ (m + 2) < 4 ^ (m + 2) - 1 := by
  induction m with
  | zero => decide
  | succ m ih =>
    have h3 : 3 ^ (m + 3) = 3 ^ (m + 2) * 3 := Nat.pow_succ 3 (m + 2)
    have h4 : 4 ^ (m + 3) = 4 ^ (m + 2) * 4 := Nat.pow_succ 4 (m + 2)
    have hp : 1 ≤ 4 ^ (m + 2) := Nat.pow_pos (by omega)
    rw [h3, h4]
    omega

theorem unit_mass_beats_petters (k : Nat) (hk : 2 ≤ k) :
    bkkUpperBound (List.replicate (k + 1) 1) < 2 * (4 ^ k - 1) := by
  rw [unit_mass_exact]
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 2 := ⟨k - 2, by omega⟩
  have h := pow3_lt_pow4_sub1 m
  omega

/-- Theorem C4: Universal spectral envelope for uniform mass count g >= 1:
    bkkUpperBound (replicate (k + 1) g) <= (1 + g^2) * (g^2 + 3)^k,
    where g^2 + 3 < (g + 1)^2 for all g >= 2. -/
theorem uniform_invariant (g : Nat) (k : Nat) :
    g * (transferState (List.replicate (k + 1) g)).2 ≤
      2 * (transferState (List.replicate (k + 1) g)).1 ∧
    (transferState (List.replicate (k + 1) g)).1 ≤ (1 + g * g) * (g * g + 3) ^ k := by
  induction k with
  | zero =>
    dsimp [List.replicate, transferState, transferStep]
    constructor
    · have h1 : 1 * (2 * g) = 2 * g := Nat.one_mul _
      have h2 : g * (2 * g) = 2 * (g * g) := by ac_rfl
      have h3 : 1 * (1 + g * g) = 1 + g * g := Nat.one_mul _
      rw [h1, h2, h3]
      omega
    · simp [Nat.mul_one, Nat.one_mul]
  | succ k ih =>
    rcases ih with ⟨hinv, hub⟩
    change g * (transferStep g (transferState (List.replicate (k + 1) g))).2 ≤
             2 * (transferStep g (transferState (List.replicate (k + 1) g))).1 ∧
           (transferStep g (transferState (List.replicate (k + 1) g))).1 ≤
             (1 + g * g) * (g * g + 3) ^ (k + 1)
    dsimp [transferStep]
    constructor
    · have hmul : g * ((transferState (List.replicate (k + 1) g)).1 * (2 * g) +
                       (transferState (List.replicate (k + 1) g)).2) =
                  2 * ((transferState (List.replicate (k + 1) g)).1 * (g * g)) +
                  g * (transferState (List.replicate (k + 1) g)).2 := by
        rw [Nat.mul_add]
        have h1 : g * ((transferState (List.replicate (k + 1) g)).1 * (2 * g)) =
                  2 * ((transferState (List.replicate (k + 1) g)).1 * (g * g)) := by ac_rfl
        rw [h1]
      have hu_mul : 2 * ((transferState (List.replicate (k + 1) g)).1 * (1 + g * g) +
                         (transferState (List.replicate (k + 1) g)).2 * g) =
                    2 * (transferState (List.replicate (k + 1) g)).1 +
                    2 * ((transferState (List.replicate (k + 1) g)).1 * (g * g)) +
                    2 * ((transferState (List.replicate (k + 1) g)).2 * g) := by
        simp only [Nat.mul_add, Nat.mul_one]
      rw [hmul, hu_mul]
      omega
    · have hu_step :
          (transferState (List.replicate (k + 1) g)).1 * (1 + g * g) +
          (transferState (List.replicate (k + 1) g)).2 * g ≤
          (transferState (List.replicate (k + 1) g)).1 * (g * g + 3) := by
        have hvg : (transferState (List.replicate (k + 1) g)).2 * g =
                   g * (transferState (List.replicate (k + 1) g)).2 := Nat.mul_comm _ _
        have hadd : (transferState (List.replicate (k + 1) g)).1 * (g * g + 3) =
                    (transferState (List.replicate (k + 1) g)).1 * (1 + g * g) +
                    2 * (transferState (List.replicate (k + 1) g)).1 := by
          simp only [Nat.mul_add, Nat.mul_one]
          omega
        rw [hvg, hadd]
        exact Nat.add_le_add_left hinv _
      have hpow : (transferState (List.replicate (k + 1) g)).1 * (g * g + 3) ≤
                  (1 + g * g) * (g * g + 3) ^ (k + 1) := by
        have hp : (g * g + 3) ^ (k + 1) = (g * g + 3) ^ k * (g * g + 3) := Nat.pow_succ _ k
        rw [hp, ← Nat.mul_assoc]
        exact Nat.mul_le_mul_right _ hub
      exact Nat.le_trans hu_step hpow

theorem uniform_envelope (g k : Nat) :
    bkkUpperBound (List.replicate (k + 1) g) ≤ (1 + g * g) * (g * g + 3) ^ k :=
  (uniform_invariant g k).2

theorem uniform_base_lt_perry_base (g : Nat) (hg : 2 ≤ g) :
    g * g + 3 < (g + 1) * (g + 1) := by
  have h : (g + 1) * (g + 1) = g * g + 2 * g + 1 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega
  omega

/-- Concrete card-target witness for K = 2, g1 = g2 = 2: 33 < 41. -/
theorem k2_g2_witness :
    bkkUpperBound [2, 2] = 33 ∧ perryUpperBound [2, 2] = 41 := by
  exact ⟨rfl, rfl⟩

#print axioms tridiagDP_eq_bkkUpperBound
#print axioms bkk_strictly_lt_perry_all_ge2
#print axioms k2_exact_gap
#print axioms unit_mass_exact
#print axioms unit_mass_beats_petters
#print axioms uniform_envelope
#print axioms uniform_base_lt_perry_base
#print axioms k2_g2_witness

end MultiplaneLensingBound
