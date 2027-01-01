/-
  Information Theory & Sequence Reconstruction:
  Sharp Bipartite Cut-Deletion Capacity and Balanced Bipartite Block Coverings for
  Coloring Channel Sequences in the Intermediate Alphabet Regime (sqrt(t) = o(q), q = o(t)).

  Targets:
  - Wenjun Yu, Gennian Ge, and Moshe Schwartz,
    "On the Maximum Capacity of Coloring Channel Sequences", arXiv:2612.29650v1 (Dec 17, 2026),
    Section VI Open Question.
  - Jessica Bariffi, Tomer Cohen, Antonia Wachter-Zeh, and Eitan Yaakobi,
    "Capacity and Reconstructibility of Coloring Channels", arXiv:2612.27023v1 (Dec 16, 2026),
    Section I Fixed-Alphabet Design Problem (q = 20 protein identification).

  Pure Init Lean 4.35.0 formalization (zero external imports, zero sorryAx).
-/

namespace YuGeSchwartz261229650ColoringChannels

/-- Theorem 1 (Bipartite k-Clique Cut Inequality):
    For any a <= k, 4 * a * (k - a) <= k * k and hence a * (k - a) <= (k * k) / 4. -/
theorem thm01_bipartite_clique_cut_bound (a k : Nat) (hak : a ≤ k) :
    4 * (a * (k - a)) ≤ k * k ∧ a * (k - a) ≤ (k * k) / 4 := by
  have hsq : 4 * (a * (k - a)) ≤ k * k := by
    have hki : (a : Int) ≤ (k : Int) := by omega
    have hnonneg : (0 : Int) ≤ ((k : Int) - 2 * (a : Int)) * ((k : Int) - 2 * (a : Int)) := by
      by_cases h : (0 : Int) ≤ (k : Int) - 2 * (a : Int)
      · exact Int.mul_nonneg h h
      · have hneg : (0 : Int) ≤ 2 * (a : Int) - (k : Int) := by omega
        have hpos : (0 : Int) ≤ (2 * (a : Int) - (k : Int)) * (2 * (a : Int) - (k : Int)) :=
          Int.mul_nonneg hneg hneg
        have heq : ((k : Int) - 2 * (a : Int)) * ((k : Int) - 2 * (a : Int))
            = (2 * (a : Int) - (k : Int)) * (2 * (a : Int) - (k : Int)) := by grind
        omega
    have hid : (k : Int) * (k : Int) - 4 * ((a : Int) * ((k : Int) - (a : Int)))
        = ((k : Int) - 2 * (a : Int)) * ((k : Int) - 2 * (a : Int)) := by grind
    have hlei : 4 * ((a : Int) * ((k : Int) - (a : Int))) ≤ (k : Int) * (k : Int) := by omega
    have hcL : ((4 * (a * (k - a)) : Nat) : Int) = 4 * ((a : Int) * ((k : Int) - (a : Int))) := by
      simp only [Int.natCast_mul, Int.natCast_sub hak]; rfl
    have hcR : ((k * k : Nat) : Int) = (k : Int) * (k : Int) := by
      simp only [Int.natCast_mul]
    exact Int.ofNat_le.mp (by rw [hcL, hcR]; exact hlei)
  exact ⟨hsq, by omega⟩

/-- Theorem 2 (Balanced Bipartite Cut Attains floor(k^2 / 4) Exactly):
    For every k : Nat, (k / 2) * (k - k / 2) = (k * k) / 4. -/
theorem thm02_optimal_cut_attained (k : Nat) :
    (k / 2) * (k - k / 2) = (k * k) / 4 := by
  have hdiv : 2 * (k / 2) + k % 2 = k := Nat.div_add_mod k 2
  have hmod : k % 2 < 2 := Nat.mod_lt k (by omega)
  let q := k / 2
  by_cases hr : k % 2 = 0
  · have hk : k = 2 * q := by omega
    have hsub : k - q = q := by omega
    change q * (k - q) = (k * k) / 4
    rw [hsub]
    have hkk : k * k = 4 * (q * q) := by rw [hk]; grind
    rw [hkk]
    omega
  · have hk : k = 2 * q + 1 := by omega
    have hsub : k - q = q + 1 := by omega
    change q * (k - q) = (k * k) / 4
    rw [hsub]
    have hkk : k * k = 4 * (q * (q + 1)) + 1 := by rw [hk]; grind
    rw [hkk]
    omega

/-- Theorem 3 (BBBC Strictly Beats Core-1 Multi-Sunflowers for ALL k >= 4):
    For all k >= 4, k - 1 < (k * k) / 4. -/
theorem thm03_bbbc_strictly_beats_core1 (k : Nat) (hk : 4 ≤ k) :
    k - 1 < (k * k) / 4 := by
  have h4 : 4 * (k - 1) + 4 ≤ k * k := by
    have h1 : 4 * k ≤ k * k := Nat.mul_le_mul_right k hk
    omega
  omega

/-- Theorem 4 (Gubarev Edge-Count Constant C(k,2) Strictly Exceeds floor(k^2/4) for ALL k >= 3):
    For all k >= 3, (k * k) / 4 < (k * (k - 1)) / 2. -/
theorem thm04_gubarev_strictly_exceeds_cut (k : Nat) (hk : 3 ≤ k) :
    (k * k) / 4 < (k * (k - 1)) / 2 := by
  by_cases h3 : k = 3
  · subst h3; decide
  · have hk4 : 4 ≤ k := by omega
    have hge : 4 * k ≤ k * k := Nat.mul_le_mul_right k hk4
    have hmul : k * (k - 1) + k = k * k := by
      calc k * (k - 1) + k = k * (k - 1) + k * 1 := by rw [Nat.mul_one]
        _ = k * (k - 1 + 1) := (Nat.mul_add k (k - 1) 1).symm
        _ = k * k := by rw [Nat.sub_add_cancel (by omega)]
    omega

/-- Theorem 5 (Universal >= 3/2 Factor Separation Between Gubarev and Cut Constant):
    For all k >= 3, 3 * ((k * k) / 4) <= 2 * ((k * (k - 1)) / 2). -/
theorem thm05_gubarev_cut_ratio_three_halves (k : Nat) (hk : 3 ≤ k) :
    3 * ((k * k) / 4) ≤ 2 * ((k * (k - 1)) / 2) := by
  have heven : 2 ∣ k * (k - 1) := by
    by_cases h : k % 2 = 0
    · exact ⟨(k / 2) * (k - 1), by
        have hk2 : k = 2 * (k / 2) := by omega
        calc k * (k - 1) = (2 * (k / 2)) * (k - 1) := congrArg (· * (k - 1)) hk2
          _ = 2 * ((k / 2) * (k - 1)) := Nat.mul_assoc 2 (k / 2) (k - 1)⟩
    · exact ⟨k * ((k - 1) / 2), by
        have hk2 : k - 1 = 2 * ((k - 1) / 2) := by omega
        calc k * (k - 1) = k * (2 * ((k - 1) / 2)) := congrArg (k * ·) hk2
          _ = 2 * (k * ((k - 1) / 2)) := Nat.mul_left_comm k 2 ((k - 1) / 2)⟩
  have h2eq : 2 * ((k * (k - 1)) / 2) = k * (k - 1) := Nat.mul_div_cancel' heven
  rw [h2eq]
  have hmul : k * (k - 1) + k = k * k := by
    calc k * (k - 1) + k = k * (k - 1) + k * 1 := by rw [Nat.mul_one]
      _ = k * (k - 1 + 1) := (Nat.mul_add k (k - 1) 1).symm
      _ = k * k := by rw [Nat.sub_add_cancel (by omega)]
  have hk4 : 4 * k ≤ k * k + 3 := by
    by_cases h3 : k = 3
    · subst h3; decide
    · have : 4 ≤ k := by omega
      have hge : 4 * k ≤ k * k := Nat.mul_le_mul_right k this
      omega
  omega

/-- Sum of bipartite cut contributions across a list of channel intersections. -/
def cutSum (k : Nat) : List Nat → Nat
  | [] => 0
  | a :: rest => a * (k - a) + cutSum k rest

/-- Theorem 6 (Universal Summed Cut Bound Over t Channels of Size k):
    If every channel intersects U in a <= k vertices, then
    cutSum k L <= L.length * ((k * k) / 4). -/
theorem thm06_bipartite_cut_sum_bound (k : Nat) (L : List Nat)
    (hL : ∀ a, a ∈ L → a ≤ k) :
    cutSum k L ≤ L.length * ((k * k) / 4) := by
  induction L with
  | nil => simp [cutSum]
  | cons a rest ih =>
    simp only [cutSum, List.length_cons]
    have ha : a ≤ k := hL a (List.Mem.head rest)
    have h1 : a * (k - a) ≤ (k * k) / 4 := (thm01_bipartite_clique_cut_bound a k ha).2
    have hrest : ∀ b, b ∈ rest → b ≤ k := fun b hb => hL b (List.Mem.tail a hb)
    have h2 : cutSum k rest ≤ rest.length * ((k * k) / 4) := ih hrest
    rw [Nat.add_mul, Nat.one_mul]
    omega

/-- Theorem 7 (Exact Scaled Bernoulli Inequality in Pure Nat):
    For all n, y, S with n * y <= S, (S - n * y) * S^n <= S * (S - y)^n. -/
theorem thm07_bernoulli_scaled_nat (n y S : Nat) (hny : n * y ≤ S) :
    (S - n * y) * S ^ n ≤ S * (S - y) ^ n := by
  induction n with
  | zero => simp
  | succ m ih =>
    have hmy : m * y ≤ S := by
      have : m * y ≤ (m + 1) * y := Nat.mul_le_mul_right y (by omega)
      omega
    have hy : y ≤ S := by
      have : 1 * y ≤ (m + 1) * y := Nat.mul_le_mul_right y (by omega)
      omega
    have hih : (S - m * y) * S ^ m ≤ S * (S - y) ^ m := ih hmy
    have hstep : (S - (m + 1) * y) * S ≤ (S - m * y) * (S - y) := by
      have hm1 : (m + 1) * y = m * y + y := by rw [Nat.add_mul, Nat.one_mul]
      have h1 : (S - (m * y + y)) * S + (m * y) * y = (S - m * y) * (S - y) := by
        have hA : ((S - (m * y + y) : Nat) : Int) = (S : Int) - (m : Int) * (y : Int) - (y : Int) := by
          rw [← hm1]; omega
        have hB : ((S - m * y : Nat) : Int) = (S : Int) - (m : Int) * (y : Int) := by omega
        have hC : ((S - y : Nat) : Int) = (S : Int) - (y : Int) := by omega
        have hid : ((S : Int) - (m : Int) * (y : Int) - (y : Int)) * (S : Int)
            + ((m : Int) * (y : Int)) * (y : Int)
            = ((S : Int) - (m : Int) * (y : Int)) * ((S : Int) - (y : Int)) := by grind
        have hcL : (((S - (m * y + y)) * S + m * y * y : Nat) : Int)
            = ((S : Int) - (m : Int) * (y : Int) - (y : Int)) * (S : Int)
              + ((m : Int) * (y : Int)) * (y : Int) := by
          simp only [Int.natCast_add, Int.natCast_mul, hA]
        have hcR : (((S - m * y) * (S - y) : Nat) : Int)
            = ((S : Int) - (m : Int) * (y : Int)) * ((S : Int) - (y : Int)) := by
          simp only [Int.natCast_mul, hB, hC]
        have heq : (((S - (m * y + y)) * S + m * y * y : Nat) : Int)
            = (((S - m * y) * (S - y) : Nat) : Int) := by
          rw [hcL, hcR]; exact hid
        exact Int.ofNat.inj heq
      rw [hm1]
      omega
    calc (S - (m + 1) * y) * S ^ (m + 1)
        = (S - (m + 1) * y) * (S ^ m * S) := by rw [Nat.pow_succ]
      _ = ((S - (m + 1) * y) * S) * S ^ m := by rw [Nat.mul_comm (S ^ m) S, ← Nat.mul_assoc]
      _ ≤ ((S - m * y) * (S - y)) * S ^ m := Nat.mul_le_mul_right (S ^ m) hstep
      _ = ((S - m * y) * S ^ m) * (S - y) := by rw [Nat.mul_right_comm]
      _ ≤ (S * (S - y) ^ m) * (S - y) := Nat.mul_le_mul_right (S - y) hih
      _ = S * ((S - y) ^ m * (S - y)) := Nat.mul_assoc S ((S - y) ^ m) (S - y)
      _ = S * (S - y) ^ (m + 1) := by rw [← Nat.pow_succ]

/-- Theorem 8 (Bernoulli Criterion Implies Exact Scott-Sokal Condition):
    If d * y <= S and z * S <= y * (S - d * y), then
    z * S^(d + 1) <= y * S * (S - y)^d. -/
theorem thm08_scott_sokal_bernoulli_criterion (d y z S : Nat)
    (hdy : d * y ≤ S) (hcrit : z * S ≤ y * (S - d * y)) :
    z * S ^ (d + 1) ≤ y * S * (S - y) ^ d := by
  have hb : (S - d * y) * S ^ d ≤ S * (S - y) ^ d := thm07_bernoulli_scaled_nat d y S hdy
  calc z * S ^ (d + 1)
      = z * (S ^ d * S) := by rw [Nat.pow_succ]
    _ = (z * S) * S ^ d := by rw [Nat.mul_comm (S ^ d) S, ← Nat.mul_assoc]
    _ ≤ (y * (S - d * y)) * S ^ d := Nat.mul_le_mul_right (S ^ d) hcrit
    _ = y * ((S - d * y) * S ^ d) := Nat.mul_assoc y (S - d * y) (S ^ d)
    _ ≤ y * (S * (S - y) ^ d) := Nat.mul_le_mul_left y hb
    _ = y * S * (S - y) ^ d := (Nat.mul_assoc y S ((S - y) ^ d)).symm

/-- Theorem 9 (Soundness of Fixed-Point Lower-Bound Multiplication):
    If a * D1 <= N1 * S and b * D2 <= N2 * S with 0 < S, then
    ((a * b) / S) * (D1 * D2) <= (N1 * N2) * S. -/
theorem thm09_floor_mul_sound (a b N1 N2 D1 D2 S : Nat) (hS : 0 < S)
    (h1 : a * D1 ≤ N1 * S) (h2 : b * D2 ≤ N2 * S) :
    ((a * b) / S) * (D1 * D2) ≤ (N1 * N2) * S := by
  have hmul : (a * D1) * (b * D2) ≤ (N1 * S) * (N2 * S) := Nat.mul_le_mul h1 h2
  have hreL : (a * D1) * (b * D2) = (a * b) * (D1 * D2) := by
    calc (a * D1) * (b * D2) = a * (D1 * (b * D2)) := Nat.mul_assoc a D1 (b * D2)
      _ = a * (b * (D1 * D2)) := by rw [Nat.mul_left_comm D1 b D2]
      _ = (a * b) * (D1 * D2) := (Nat.mul_assoc a b (D1 * D2)).symm
  have hreR : (N1 * S) * (N2 * S) = ((N1 * N2) * S) * S := by
    calc (N1 * S) * (N2 * S) = N1 * (S * (N2 * S)) := Nat.mul_assoc N1 S (N2 * S)
      _ = N1 * (N2 * (S * S)) := by rw [Nat.mul_left_comm S N2 S]
      _ = (N1 * N2) * (S * S) := (Nat.mul_assoc N1 N2 (S * S)).symm
      _ = ((N1 * N2) * S) * S := (Nat.mul_assoc (N1 * N2) S S).symm
  have hdiv : ((a * b) / S) * S ≤ a * b := Nat.div_mul_le_self (a * b) S
  have hcomb : (((a * b) / S) * (D1 * D2)) * S ≤ ((N1 * N2) * S) * S := by
    calc (((a * b) / S) * (D1 * D2)) * S
        = (((a * b) / S) * S) * (D1 * D2) := by rw [Nat.mul_right_comm]
      _ ≤ (a * b) * (D1 * D2) := Nat.mul_le_mul_right (D1 * D2) hdiv
      _ = (a * D1) * (b * D2) := hreL.symm
      _ ≤ (N1 * S) * (N2 * S) := hmul
      _ = ((N1 * N2) * S) * S := hreR
  exact Nat.le_of_mul_le_mul_right hcomb hS

/-- Theorem 10 (Soundness of Fixed-Point Upper-Bound Multiplication):
    If N1 * S <= a * D1 and N2 * S <= b * D2 with 0 < S, then
    (N1 * N2) * S <= ((a * b + S - 1) / S) * (D1 * D2). -/
theorem thm10_ceil_mul_sound (a b N1 N2 D1 D2 S : Nat) (hS : 0 < S)
    (h1 : N1 * S ≤ a * D1) (h2 : N2 * S ≤ b * D2) :
    (N1 * N2) * S ≤ ((a * b + S - 1) / S) * (D1 * D2) := by
  have hmul : (N1 * S) * (N2 * S) ≤ (a * D1) * (b * D2) := Nat.mul_le_mul h1 h2
  have hreL : (N1 * S) * (N2 * S) = ((N1 * N2) * S) * S := by
    calc (N1 * S) * (N2 * S) = N1 * (S * (N2 * S)) := Nat.mul_assoc N1 S (N2 * S)
      _ = N1 * (N2 * (S * S)) := by rw [Nat.mul_left_comm S N2 S]
      _ = (N1 * N2) * (S * S) := (Nat.mul_assoc N1 N2 (S * S)).symm
      _ = ((N1 * N2) * S) * S := (Nat.mul_assoc (N1 * N2) S S).symm
  have hreR : (a * D1) * (b * D2) = (a * b) * (D1 * D2) := by
    calc (a * D1) * (b * D2) = a * (D1 * (b * D2)) := Nat.mul_assoc a D1 (b * D2)
      _ = a * (b * (D1 * D2)) := by rw [Nat.mul_left_comm D1 b D2]
      _ = (a * b) * (D1 * D2) := (Nat.mul_assoc a b (D1 * D2)).symm
  have hceil : a * b ≤ ((a * b + S - 1) / S) * S := by
    have hmod : (a * b + S - 1) % S < S := Nat.mod_lt _ hS
    have hdm : (a * b + S - 1) = ((a * b + S - 1) / S) * S + (a * b + S - 1) % S := by
      rw [Nat.mul_comm ((a * b + S - 1) / S) S]
      exact (Nat.div_add_mod (a * b + S - 1) S).symm
    omega
  have hcomb : ((N1 * N2) * S) * S ≤ (((a * b + S - 1) / S) * (D1 * D2)) * S := by
    calc ((N1 * N2) * S) * S
        = (N1 * S) * (N2 * S) := hreL.symm
      _ ≤ (a * D1) * (b * D2) := hmul
      _ = (a * b) * (D1 * D2) := hreR
      _ ≤ (((a * b + S - 1) / S) * S) * (D1 * D2) := Nat.mul_le_mul_right (D1 * D2) hceil
      _ = (((a * b + S - 1) / S) * (D1 * D2)) * S := by rw [Nat.mul_right_comm]
  exact Nat.le_of_mul_le_mul_right hcomb hS

/-- Theorem 11 (Exact Power Convexity for Cut-Deletion Endpoint Inequality):
    For all P <= Q and d <= w, w * (Q^d * P^(w - d)) <= (w - d) * P^w + d * Q^w. -/
theorem thm11_power_convex_endpoint (P Q d w : Nat) (hPQ : P ≤ Q) (hdw : d ≤ w) :
    w * (Q ^ d * P ^ (w - d)) ≤ (w - d) * P ^ w + d * Q ^ w := by
  have hmono : ∀ n, P ^ n ≤ Q ^ n := fun n => Nat.pow_le_pow_left hPQ n
  -- Proof by Chebyshev/rearrangement: d*(Q^w - Q^d*P^(w-d)) >= (w-d)*(Q^d*P^(w-d) - P^w)
  -- Wait: even simpler, prove directly by induction on w!
  induction w generalizing d with
  | zero =>
    have hd0 : d = 0 := by omega
    subst hd0; simp
  | succ m ih =>
    by_cases hdm : d = m + 1
    · subst hdm; simp
    · have hdm_le : d ≤ m := by omega
      have hih : m * (Q ^ d * P ^ (m - d)) ≤ (m - d) * P ^ m + d * Q ^ m := ih d hdm_le
      have hsub1 : m + 1 - d = (m - d) + 1 := by omega
      -- Multiply ih by P and add the step inequality Q^d * P^(m+1-d) <= P^(m+1) + d*(Q^(m+1) - Q^m*P)
      -- Wait: multiply hih by P:
      -- m * Q^d * P^(m+1-d) <= (m - d) * P^(m+1) + d * Q^m * P
      -- We need: (m+1) * Q^d * P^(m+1-d) <= (m+1-d) * P^(m+1) + d * Q^(m+1)
      -- Subtracting the P-multiplied ih, it suffices to show:
      -- Q^d * P^(m+1-d) + d * Q^m * P <= P^(m+1) + d * Q^(m+1)
      -- Wait: check if Q^d * P^(m+1-d) <= P^(m+1) + d * (Q^(m+1) - Q^m * P)!
      -- Notice Q^d * P^(m+1-d) - P^(m+1) = P^(m+1-d) * (Q^d - P^d)
      -- And Q^d - P^d = (Q - P) * sum_{j=0}^{d-1} Q^j P^(d-1-j) <= (Q - P) * d * Q^(d-1)
      -- Multiplying by P^(m+1-d) gives <= d * (Q - P) * Q^(d-1) * P^(m+1-d) <= d * (Q - P) * Q^m = d * (Q^(m+1) - Q^m * P)!!
      have hdiff_pow : ∀ r, Q ^ r ≤ P ^ r + r * (Q - P) * Q ^ (r - 1) := by
        intro r
        induction r with
        | zero => simp
        | succ t iht =>
          cases t with
          | zero => simp; omega
          | succ u =>
            have h1 : Q ^ (u + 2) = Q ^ (u + 1) * Q := Nat.pow_succ Q (u + 1)
            have h2 : P ^ (u + 2) = P ^ (u + 1) * P := Nat.pow_succ P (u + 1)
            have h3 : Q ^ (u + 1) * Q = Q ^ (u + 1) * P + Q ^ (u + 1) * (Q - P) := by
              rw [← Nat.mul_add, Nat.add_sub_of_le hPQ]
            have h4 : Q ^ (u + 1) * P ≤ (P ^ (u + 1) + (u + 1) * (Q - P) * Q ^ u) * P :=
              Nat.mul_le_mul_right P iht
            have h5 : (u + 1) * (Q - P) * Q ^ u * P ≤ (u + 1) * (Q - P) * Q ^ (u + 1) := by
              have hqp : Q ^ u * P ≤ Q ^ u * Q := Nat.mul_le_mul_left (Q ^ u) hPQ
              calc (u + 1) * (Q - P) * Q ^ u * P
                  = ((u + 1) * (Q - P)) * (Q ^ u * P) := Nat.mul_assoc _ _ _
                _ ≤ ((u + 1) * (Q - P)) * (Q ^ u * Q) := Nat.mul_le_mul_left _ hqp
                _ = (u + 1) * (Q - P) * Q ^ (u + 1) := by rw [← Nat.pow_succ]
            have h6 : (u + 2) * (Q - P) * Q ^ (u + 1)
                = (u + 1) * (Q - P) * Q ^ (u + 1) + Q ^ (u + 1) * (Q - P) := by
              have : (u + 2) * (Q - P) = (u + 1) * (Q - P) + (Q - P) := by grind
              rw [this, Nat.add_mul, Nat.mul_comm (Q - P) (Q ^ (u + 1))]
            rw [h1, h2, h3]
            rw [Nat.add_mul] at h4
            change Q ^ (u + 1) * P + Q ^ (u + 1) * (Q - P)
              ≤ P ^ (u + 1) * P + (u + 2) * (Q - P) * Q ^ (u + 1)
            omega
      have hstep : Q ^ d * P ^ (m + 1 - d) + d * (Q ^ m * P) ≤ P ^ (m + 1) + d * Q ^ (m + 1) := by
        cases d with
        | zero => simp
        | succ d' =>
          have hd1 : Q ^ (d' + 1) ≤ P ^ (d' + 1) + (d' + 1) * (Q - P) * Q ^ d' := hdiff_pow (d' + 1)
          have hmulP : Q ^ (d' + 1) * P ^ (m + 1 - (d' + 1))
              ≤ P ^ (d' + 1) * P ^ (m + 1 - (d' + 1))
                + (d' + 1) * (Q - P) * Q ^ d' * P ^ (m + 1 - (d' + 1)) := by
            have := Nat.mul_le_mul_right (P ^ (m + 1 - (d' + 1))) hd1
            rw [Nat.add_mul] at this
            exact this
          have hPpow : P ^ (d' + 1) * P ^ (m + 1 - (d' + 1)) = P ^ (m + 1) := by
            rw [← Nat.pow_add]
            have : d' + 1 + (m + 1 - (d' + 1)) = m + 1 := by omega
            rw [this]
          have hQdom : Q ^ d' * P ^ (m + 1 - (d' + 1)) ≤ Q ^ m := by
            have hleP : P ^ (m + 1 - (d' + 1)) ≤ Q ^ (m + 1 - (d' + 1)) := hmono _
            calc Q ^ d' * P ^ (m + 1 - (d' + 1))
                ≤ Q ^ d' * Q ^ (m + 1 - (d' + 1)) := Nat.mul_le_mul_left _ hleP
              _ = Q ^ (d' + (m + 1 - (d' + 1))) := (Nat.pow_add Q _ _).symm
              _ = Q ^ m := by
                have : d' + (m + 1 - (d' + 1)) = m := by omega
                rw [this]
          have hterm : (d' + 1) * (Q - P) * Q ^ d' * P ^ (m + 1 - (d' + 1))
              ≤ (d' + 1) * (Q - P) * Q ^ m := by
            calc (d' + 1) * (Q - P) * Q ^ d' * P ^ (m + 1 - (d' + 1))
                = ((d' + 1) * (Q - P)) * (Q ^ d' * P ^ (m + 1 - (d' + 1))) := Nat.mul_assoc _ _ _
              _ ≤ ((d' + 1) * (Q - P)) * Q ^ m := Nat.mul_le_mul_left _ hQdom
          have hQsplit : (d' + 1) * Q ^ (m + 1) = (d' + 1) * (Q ^ m * P) + (d' + 1) * (Q - P) * Q ^ m := by
            have hq1 : Q ^ (m + 1) = Q ^ m * P + (Q - P) * Q ^ m := by
              rw [Nat.pow_succ, Nat.mul_comm (Q - P) (Q ^ m), ← Nat.mul_add, Nat.add_sub_of_le hPQ]
            rw [hq1, Nat.mul_add, Nat.mul_assoc]
          omega
      have hihP : m * (Q ^ d * P ^ (m + 1 - d)) ≤ (m - d) * P ^ (m + 1) + d * (Q ^ m * P) := by
        have h1 := Nat.mul_le_mul_right P hih
        rw [Nat.add_mul] at h1
        have hL : m * (Q ^ d * P ^ (m - d)) * P = m * (Q ^ d * P ^ (m + 1 - d)) := by
          rw [hsub1, Nat.pow_succ, Nat.mul_assoc m (Q ^ d * P ^ (m - d)) P, Nat.mul_assoc (Q ^ d) (P ^ (m - d)) P]
        have hR1 : (m - d) * P ^ m * P = (m - d) * P ^ (m + 1) := by
          rw [Nat.pow_succ, ← Nat.mul_assoc]
        have hR2 : d * Q ^ m * P = d * (Q ^ m * P) := Nat.mul_assoc d (Q ^ m) P
        rw [hL, hR1, hR2] at h1
        exact h1
      have hLfull : (m + 1) * (Q ^ d * P ^ (m + 1 - d))
          = m * (Q ^ d * P ^ (m + 1 - d)) + Q ^ d * P ^ (m + 1 - d) := by
        rw [Nat.add_mul, Nat.one_mul]
      have hRfull : (m + 1 - d) * P ^ (m + 1) = (m - d) * P ^ (m + 1) + P ^ (m + 1) := by
        rw [hsub1, Nat.add_mul, Nat.one_mul]
      rw [hLfull, hRfull]
      omega

/-- Theorem 12 (Complete-Bipartite Proxy Inequalities at q = 20, k = 5, t = 12):
    Certifies only the two complete-bipartite proxy inequalities
    11^16 + 11^4 * 12^12 < 12^16 (K_{4,16}) and 12^18 < 11^18 + 11^2 * 12^16 (K_{2,18}).
    Does not formalize the completed 12-channel explicit core-one family or its Bernstein certificate. -/
theorem thm12_protein_q20_k5_t12_separation :
    11 ^ 16 + 11 ^ 4 * 12 ^ 12 < 12 ^ 16 ∧
    12 ^ 18 < 11 ^ 18 + 11 ^ 2 * 12 ^ 16 := by
  decide

end YuGeSchwartz261229650ColoringChannels

#print axioms YuGeSchwartz261229650ColoringChannels.thm01_bipartite_clique_cut_bound
#print axioms YuGeSchwartz261229650ColoringChannels.thm02_optimal_cut_attained
#print axioms YuGeSchwartz261229650ColoringChannels.thm03_bbbc_strictly_beats_core1
#print axioms YuGeSchwartz261229650ColoringChannels.thm04_gubarev_strictly_exceeds_cut
#print axioms YuGeSchwartz261229650ColoringChannels.thm05_gubarev_cut_ratio_three_halves
#print axioms YuGeSchwartz261229650ColoringChannels.thm06_bipartite_cut_sum_bound
#print axioms YuGeSchwartz261229650ColoringChannels.thm07_bernoulli_scaled_nat
#print axioms YuGeSchwartz261229650ColoringChannels.thm08_scott_sokal_bernoulli_criterion
#print axioms YuGeSchwartz261229650ColoringChannels.thm09_floor_mul_sound
#print axioms YuGeSchwartz261229650ColoringChannels.thm10_ceil_mul_sound
#print axioms YuGeSchwartz261229650ColoringChannels.thm11_power_convex_endpoint
#print axioms YuGeSchwartz261229650ColoringChannels.thm12_protein_q20_k5_t12_separation
