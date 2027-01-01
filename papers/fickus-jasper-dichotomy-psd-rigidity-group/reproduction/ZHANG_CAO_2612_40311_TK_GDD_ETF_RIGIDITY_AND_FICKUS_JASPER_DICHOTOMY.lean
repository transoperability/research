/-
  REVIEW v1.0.2 — Functional Analysis / Combinatorial Design Theory
  Target: Yiwen Zhang & Haitao Cao, "Complex equiangular tight frames from group divisible
          T_k-designs", arXiv:2612.40311v1 [math.FA], 24 Dec 2026.

  Pure Init Lean 4.35.0 formalization (16/16 theorems, zero Mathlib, zero sorryAx,
  zero ofReduceBool, zero trustCompiler).
-/

namespace TkGddEtfRigidity

/-- Geometric sum U(q, m) = 1 + q + q^2 + ... + q^m for Theorem 1.1(iii). -/
def geomSum (q : Nat) : Nat → Nat
  | 0 => 1
  | m + 1 => geomSum q m + q ^ (m + 1)

/-- Auxiliary lemma: if d divides a and d divides b, then d divides a - b. -/
private theorem dvd_sub_of_dvd {d a b : Nat} (ha : d ∣ a) (hb : d ∣ b) : d ∣ (a - b) := by
  rcases ha with ⟨x, rfl⟩
  rcases hb with ⟨y, rfl⟩
  refine ⟨x - y, ?_⟩
  rw [Nat.mul_sub_left_distrib]

/-- Auxiliary lemma: if d divides a and b <= a and d divides a - b, then d divides b. -/
private theorem dvd_of_dvd_sub {d a b : Nat} (hle : b ≤ a) (ha : d ∣ a) (hsub : d ∣ (a - b)) :
    d ∣ b := by
  have h : b = a - (a - b) := (Nat.sub_sub_self hle).symm
  rw [h]
  exact dvd_sub_of_dvd ha hsub

/-- Auxiliary lemma: oddness implies coprimality with 2. -/
private theorem gcd_two_of_odd {q : Nat} (hodd : q % 2 = 1) : Nat.gcd q 2 = 1 := by
  have hdiv : Nat.gcd q 2 ∣ 2 := Nat.gcd_dvd_right q 2
  have hle : Nat.gcd q 2 ≤ 2 := Nat.le_of_dvd (by decide) hdiv
  have hne0 : Nat.gcd q 2 ≠ 0 := by
    intro h0
    have h20 : 2 = 0 := by
      have := Nat.gcd_dvd_right q 2
      rw [h0] at this
      exact Nat.zero_dvd.mp this
    omega
  have hne2 : Nat.gcd q 2 ≠ 2 := by
    intro h2
    have hq2 : 2 ∣ q := by
      have := Nat.gcd_dvd_left q 2
      rwa [h2] at this
    omega
  omega

/-- Auxiliary lemma: consecutive naturals are coprime (u and u - 1 for u >= 1). -/
private theorem gcd_consec {u : Nat} (hu : 1 ≤ u) : Nat.gcd u (u - 1) = 1 := by
  have h1 : Nat.gcd u (u - 1) ∣ u := Nat.gcd_dvd_left u (u - 1)
  have h2 : Nat.gcd u (u - 1) ∣ (u - 1) := Nat.gcd_dvd_right u (u - 1)
  have h3 : Nat.gcd u (u - 1) ∣ (u - (u - 1)) := dvd_sub_of_dvd h1 h2
  have h4 : u - (u - 1) = 1 := by omega
  rw [h4] at h3
  exact Nat.eq_one_of_dvd_one h3

/-- Auxiliary lemma: if q | u and gcd(u, v) = 1, then gcd(q, v) = 1. -/
private theorem gcd_one_of_dvd_left {q u v : Nat} (hqu : q ∣ u) (hcop : Nat.gcd u v = 1) :
    Nat.gcd q v = 1 := by
  have h1 : Nat.gcd q v ∣ u := Nat.dvd_trans (Nat.gcd_dvd_left q v) hqu
  have h2 : Nat.gcd q v ∣ v := Nat.gcd_dvd_right q v
  have h3 : Nat.gcd q v ∣ Nat.gcd u v := Nat.dvd_gcd h1 h2
  rw [hcop] at h3
  exact Nat.eq_one_of_dvd_one h3

/-- Auxiliary lemma: mod (q + 1) of geometric sum U(q, m) alternates between 1 and 0. -/
private theorem geomSum_mod (q m : Nat) (hq : 1 ≤ q) :
    geomSum q m % (q + 1) = if m % 2 = 0 then 1 else 0 := by
  induction m with
  | zero =>
    simp only [geomSum]
    exact Nat.mod_eq_of_lt (by omega)
  | succ m ih =>
    have hpow : q ^ (m + 1) % (q + 1) = if (m + 1) % 2 = 0 then 1 else q := by
      clear ih
      induction m with
      | zero =>
        rw [Nat.pow_one]
        exact Nat.mod_eq_of_lt (by omega)
      | succ n ihn =>
        have hstep : q ^ (n + 2) % (q + 1) = ((q ^ (n + 1) % (q + 1)) * q) % (q + 1) := by
          rw [Nat.pow_succ, Nat.mul_mod, Nat.mod_eq_of_lt (by omega : q < q + 1)]
        rw [hstep, ihn]
        by_cases hpar : (n + 1) % 2 = 0
        · have hpar2 : (n + 2) % 2 ≠ 0 := by omega
          simp only [hpar, hpar2, ↓reduceIte, Nat.one_mul]
          exact Nat.mod_eq_of_lt (by omega)
        · have hpar2 : (n + 2) % 2 = 0 := by omega
          simp only [hpar, hpar2, ↓reduceIte]
          have hqq : q * q = (q - 1) * (q + 1) + 1 := by
            have hZ : ((q * q : Nat) : Int) = (((q - 1) * (q + 1) + 1 : Nat) : Int) := by grind
            exact Int.ofNat.inj hZ
          rw [hqq, Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod]
          exact Nat.mod_eq_of_lt (by omega)
    simp only [geomSum]
    rw [Nat.add_mod, ih, hpow]
    by_cases hm : m % 2 = 0
    · have hm1 : (m + 1) % 2 ≠ 0 := by omega
      simp only [hm, hm1, ↓reduceIte]
      have h1q : 1 + q = q + 1 := by omega
      rw [h1q, Nat.mod_self]
    · have hm1 : (m + 1) % 2 = 0 := by omega
      simp only [hm, hm1, ↓reduceIte, Nat.zero_add]
      exact Nat.mod_eq_of_lt (by omega)

/-- Theorem 1: Regime bounds 2d < N < d^2 for all k >= 5 and u >= k (integer-cleared). -/
theorem thm01_regime_bounds (k u : Nat) (hk : 5 ≤ k) (hu : k ≤ u) :
    4 * u * ((k - 2) * u + 2) < k * (u + 1) * ((k - 2) * u + 2) ∧
    k * k * (u + 1) < 2 * u * u * ((k - 2) * u + 2) := by
  constructor
  · have hpos : 0 < (k - 2) * u + 2 := by omega
    have hlt : 4 * u < k * (u + 1) := by
      have h1 : 5 * u ≤ k * u := Nat.mul_le_mul_right u hk
      have h2 : k * u + k = k * (u + 1) := by grind
      omega
    exact Nat.mul_lt_mul_of_pos_right hlt hpos
  · have h1 : k * k ≤ u * u := Nat.mul_le_mul hu hu
    have h2 : 3 ≤ k - 2 := by omega
    have h3 : 3 * u ≤ (k - 2) * u := Nat.mul_le_mul_right u h2
    have h4 : 6 * u < 2 * ((k - 2) * u + 2) := by omega
    have h5 : k * k * (u + 1) < k * k * (6 * u) := by
      have hkk : 0 < k * k := Nat.mul_pos (by omega) (by omega)
      exact Nat.mul_lt_mul_of_pos_left (by omega) hkk
    have h6 : k * k * (6 * u) ≤ u * u * (2 * ((k - 2) * u + 2)) :=
      Nat.mul_le_mul h1 (Nat.le_of_lt h4)
    have h7 : u * u * (2 * ((k - 2) * u + 2)) = 2 * u * u * ((k - 2) * u + 2) := by grind
    omega

/-- Theorem 2: Exact integer-cleared identities for d - 1, N - 1, and d(d-1)/(N-1). -/
theorem thm02_d_minus_1_and_N_minus_1_identities (k u d N : Nat)
    (hk : 3 ≤ k) (hu : 2 ≤ u)
    (hd : k * d = u * ((k - 2) * u + 2))
    (hN : 2 * N = (u + 1) * ((k - 2) * u + 2)) :
    k * (d - 1) = (u - 1) * ((k - 2) * u + k) ∧
    2 * (N - 1) = u * ((k - 2) * u + k) ∧
    k * k * d * (d - 1) = 2 * (N - 1) * (u - 1) * ((k - 2) * u + 2) := by
  have hd1 : 1 ≤ d := by
    cases d with
    | zero =>
      have hpos : 0 < u * ((k - 2) * u + 2) := Nat.mul_pos (by omega) (by omega)
      omega
    | succ _ => omega
  have hN1 : 1 ≤ N := by
    cases N with
    | zero =>
      have hpos : 0 < (u + 1) * ((k - 2) * u + 2) := Nat.mul_pos (by omega) (by omega)
      omega
    | succ _ => omega
  have hEq1 : k * (d - 1) = (u - 1) * ((k - 2) * u + k) := by
    have hk_sub : k * (d - 1) = k * d - k := by rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    rw [hk_sub, hd]
    have hle : k ≤ u * ((k - 2) * u + 2) := by
      have h2 : k - 2 ≤ (k - 2) * u := Nat.le_mul_of_pos_right (k - 2) (by omega)
      have h3 : k ≤ (k - 2) * u + 2 := by omega
      exact Nat.le_trans h3 (Nat.le_mul_of_pos_left _ (by omega))
    have hZ : ((u * ((k - 2) * u + 2) - k : Nat) : Int) =
        (((u - 1) * ((k - 2) * u + k) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  have hEq2 : 2 * (N - 1) = u * ((k - 2) * u + k) := by
    have h2_sub : 2 * (N - 1) = 2 * N - 2 := by rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    rw [h2_sub, hN]
    have hle : 2 ≤ (u + 1) * ((k - 2) * u + 2) := by
      have : 2 ≤ (k - 2) * u + 2 := by omega
      exact Nat.le_trans this (Nat.le_mul_of_pos_left _ (by omega))
    have hZ : (((u + 1) * ((k - 2) * u + 2) - 2 : Nat) : Int) =
        ((u * ((k - 2) * u + k) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  refine ⟨hEq1, hEq2, ?_⟩
  have hLHS : k * k * d * (d - 1) = (k * d) * (k * (d - 1)) := by grind
  rw [hLHS, hd, hEq1, hEq2]
  grind

/-- Theorem 3: Exact divisibility dichotomy k^2 | (u-1)((k-2)u+2) iff k | (u-1) for odd k. -/
theorem thm03_fickus_jasper_divisibility_iff (k u : Nat)
    (hk : 3 ≤ k) (hk_odd : k % 2 = 1) (hu : 1 ≤ u) (hdiv : k ∣ u * (u - 1)) :
    (k * k) ∣ ((u - 1) * ((k - 2) * u + 2)) ↔ k ∣ (u - 1) := by
  have hle_ku : 2 * (u - 1) ≤ k * u := by
    have h1 : 2 * u ≤ k * u := Nat.mul_le_mul_right u (by omega)
    omega
  have hrew : (k - 2) * u + 2 = k * u - 2 * (u - 1) := by
    have hZ : (((k - 2) * u + 2 : Nat) : Int) = ((k * u - 2 * (u - 1) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  constructor
  · intro hkk
    let g := Nat.gcd k (u - 1)
    have hg_pos : 0 < g := Nat.gcd_pos_of_pos_left (u - 1) (by omega)
    have hgk : g ∣ k := Nat.gcd_dvd_left k (u - 1)
    have hgu : g ∣ (u - 1) := Nat.gcd_dvd_right k (u - 1)
    rcases hgk with ⟨q, hkq⟩
    rcases hgu with ⟨r, hur⟩
    have hcop_qr : Nat.gcd q r = 1 := by
      have h1 : Nat.gcd (g * q) (g * r) = g * Nat.gcd q r := Nat.gcd_mul_left g q r
      have h2 : Nat.gcd (g * q) (g * r) = g := by rw [← hkq, ← hur]
      have h3 : g * Nat.gcd q r = g * 1 := by rw [← h1, h2, Nat.mul_one]
      exact Nat.eq_of_mul_eq_mul_left hg_pos h3
    have hq_dvd_ur : q ∣ u * r := by
      rcases hdiv with ⟨t, ht⟩
      refine ⟨t, ?_⟩
      have h1 : g * (u * r) = g * (q * t) := by
        have : u * (u - 1) = g * (u * r) := by rw [hur]; grind
        rw [← this, ht, hkq]; grind
      exact Nat.eq_of_mul_eq_mul_left hg_pos h1
    have hq_dvd_u : q ∣ u := (Nat.Coprime.dvd_of_dvd_mul_right hcop_qr) hq_dvd_ur
    have hcop_qu1 : Nat.gcd q (u - 1) = 1 := gcd_one_of_dvd_left hq_dvd_u (gcd_consec hu)
    have hq_dvd_k : q ∣ k := ⟨g, by rw [hkq, Nat.mul_comm]⟩
    have hq_dvd_prod : q ∣ (u - 1) * (k * u - 2 * (u - 1)) := by
      rw [← hrew]
      exact Nat.dvd_trans hq_dvd_k (Nat.dvd_trans (Nat.dvd_mul_right k k) hkk)
    have hq_dvd_diff : q ∣ (k * u - 2 * (u - 1)) :=
      (Nat.Coprime.dvd_of_dvd_mul_left hcop_qu1) hq_dvd_prod
    have hq_dvd_ku : q ∣ k * u := Nat.dvd_trans hq_dvd_k (Nat.dvd_mul_right k u)
    have hq_dvd_2u1 : q ∣ 2 * (u - 1) := dvd_of_dvd_sub hle_ku hq_dvd_ku hq_dvd_diff
    have hq_odd : q % 2 = 1 := by
      have hne0 : q % 2 ≠ 0 := by
        intro hq0
        have hq2 : 2 ∣ q := Nat.dvd_of_mod_eq_zero hq0
        have hk2 : 2 ∣ k := Nat.dvd_trans hq2 hq_dvd_k
        omega
      omega
    have hq_dvd_2 : q ∣ 2 := (Nat.Coprime.dvd_of_dvd_mul_right hcop_qu1) hq_dvd_2u1
    have hq_dvd_1 : q ∣ 1 := by
      have hcop_q2 : Nat.gcd q 2 = 1 := gcd_two_of_odd hq_odd
      have h1 : q ∣ Nat.gcd q 2 := Nat.dvd_gcd (Nat.dvd_refl q) hq_dvd_2
      rwa [hcop_q2] at h1
    have hq1 : q = 1 := Nat.eq_one_of_dvd_one hq_dvd_1
    have hkg : k = g := by rw [hkq, hq1, Nat.mul_one]
    rw [hkg]
    exact ⟨r, hur⟩
  · intro hku
    rcases hku with ⟨m, hm⟩
    have hle : 2 * m ≤ u := by
      have h3m : 3 * m ≤ k * m := Nat.mul_le_mul_right m hk
      omega
    rw [hrew, hm]
    refine ⟨m * (u - 2 * m), ?_⟩
    have hle2 : 2 * (k * m) ≤ k * u := by
      have := Nat.mul_le_mul_left k hle
      grind
    have hZ : (((k * m) * (k * u - 2 * (k * m)) : Nat) : Int) =
        (((k * k) * (m * (u - 2 * m)) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ

/-- Theorem 4: Exact radical identity and K_+ = k/2, K_- = k(u+1)/(2(u-1)) identities. -/
theorem thm04_K_plus_and_K_minus_identities (k u d N : Nat)
    (hk : 3 ≤ k) (hu : 2 ≤ u)
    (hd : k * d = u * ((k - 2) * u + 2))
    (hN : 2 * N = (u + 1) * ((k - 2) * u + 2)) :
    2 * k * (N - d) = ((k - 2) * u + 2) * ((k - 2) * u + k) ∧
    k * k * d * (N - d) = (N - 1) * ((k - 2) * u + 2) * ((k - 2) * u + 2) ∧
    2 * (k * d + ((k - 2) * u + 2)) = 4 * N := by
  have hdN : d ≤ N := by
    have h1 : 2 * (k * d) ≤ 2 * (k * N) := by
      have : 2 * u ≤ k * (u + 1) := by
        have : 3 * u ≤ k * u := Nat.mul_le_mul_right u hk
        have : k * u + k = k * (u + 1) := by grind
        omega
      have hmul := Nat.mul_le_mul_right ((k - 2) * u + 2) this
      have hL : 2 * (k * d) = 2 * u * ((k - 2) * u + 2) := by rw [hd]; grind
      have hR : 2 * (k * N) = k * (u + 1) * ((k - 2) * u + 2) := by
        have : 2 * (k * N) = k * (2 * N) := by grind
        rw [this, hN]; grind
      omega
    have hk2 : 0 < 2 * k := by omega
    have hL : 2 * k * d = 2 * (k * d) := by grind
    have hR : 2 * k * N = 2 * (k * N) := by grind
    exact Nat.le_of_mul_le_mul_left (by omega : 2 * k * d ≤ 2 * k * N) hk2
  have hNd : 2 * k * (N - d) = ((k - 2) * u + 2) * ((k - 2) * u + k) := by
    have hsub : 2 * k * (N - d) = k * (2 * N) - 2 * (k * d) := by
      rw [Nat.mul_sub_left_distrib]
      grind
    rw [hsub, hN, hd]
    have hle : 2 * (u * ((k - 2) * u + 2)) ≤ k * ((u + 1) * ((k - 2) * u + 2)) := by
      have : 2 * u ≤ k * (u + 1) := by
        have : 3 * u ≤ k * u := Nat.mul_le_mul_right u hk
        have : k * u + k = k * (u + 1) := by grind
        omega
      have hmul := Nat.mul_le_mul_right ((k - 2) * u + 2) this
      grind
    have hZ : ((k * ((u + 1) * ((k - 2) * u + 2)) - 2 * (u * ((k - 2) * u + 2)) : Nat) : Int) =
        ((((k - 2) * u + 2) * ((k - 2) * u + k) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  have hN1 := (thm02_d_minus_1_and_N_minus_1_identities k u d N hk hu hd hN).2.1
  refine ⟨hNd, ?_, ?_⟩
  · have h2 : 2 * (k * k * d * (N - d)) = 2 * ((N - 1) * ((k - 2) * u + 2) * ((k - 2) * u + 2)) := by
      have hL : 2 * (k * k * d * (N - d)) = (k * d) * (2 * k * (N - d)) := by grind
      have hR : 2 * ((N - 1) * ((k - 2) * u + 2) * ((k - 2) * u + 2)) =
          (2 * (N - 1)) * ((k - 2) * u + 2) * ((k - 2) * u + 2) := by grind
      rw [hL, hd, hNd, hR, hN1]
      grind
    omega
  · rw [hd]
    have hN' : (2 * (N : Int)) = (((u + 1) * ((k - 2) * u + 2) : Nat) : Int) := by
      have := congrArg (fun x : Nat => (x : Int)) hN
      simpa using this
    have hZ : ((2 * (u * ((k - 2) * u + 2) + ((k - 2) * u + 2)) : Nat) : Int) =
        ((4 * N : Nat) : Int) := by
      grind
    exact Int.ofNat.inj hZ

/-- Theorem 5: For odd k >= 5 and odd u >= k, K_- is an integer iff u = 2k + 1. -/
theorem thm05_K_minus_unique_solution (k u : Nat)
    (hk : 5 ≤ k) (hk_odd : k % 2 = 1) (hu_odd : u % 2 = 1) (huk : k ≤ u) :
    (2 * (u - 1)) ∣ (k * (u + 1)) ↔ u = 2 * k + 1 := by
  constructor
  · intro hdiv
    rcases hdiv with ⟨K, hK⟩
    have hKu : k * (u + 1) = k * (u - 1) + 2 * k := by
      have hZ : ((k * (u + 1) : Nat) : Int) = ((k * (u - 1) + 2 * k : Nat) : Int) := by grind
      exact Int.ofNat.inj hZ
    have h2K : (2 * K - k) * (u - 1) = 2 * k := by
      have hge : k * (u - 1) ≤ 2 * K * (u - 1) := by
        have : 2 * (u - 1) * K = 2 * K * (u - 1) := by grind
        omega
      have hk2K : k ≤ 2 * K := Nat.le_of_mul_le_mul_right hge (by omega : 0 < u - 1)
      have h1_nat : 2 * (u - 1) * K = k * (u - 1) + 2 * k := by omega
      have h1 : ((2 * (u - 1) * K : Nat) : Int) = ((k * (u - 1) + 2 * k : Nat) : Int) :=
        congrArg (fun x : Nat => (x : Int)) h1_nat
      have hZ : (((2 * K - k) * (u - 1) : Nat) : Int) = ((2 * k : Nat) : Int) := by
        grind
      exact Int.ofNat.inj hZ
    have hodd_m : (2 * K - k) % 2 = 1 := by
      have hge : k * (u - 1) ≤ 2 * K * (u - 1) := by
        have : 2 * (u - 1) * K = 2 * K * (u - 1) := by grind
        omega
      have hk2K : k ≤ 2 * K := Nat.le_of_mul_le_mul_right hge (by omega : 0 < u - 1)
      omega
    have hm_pos : 1 ≤ 2 * K - k := by omega
    by_cases heq : u = k
    · rw [heq] at h2K
      have hm_le : 2 * K - k ≤ 2 := by
        by_cases h : 2 * K - k ≤ 2
        · exact h
        · have h3 : 3 ≤ 2 * K - k := by omega
          have hmul : 3 * (k - 1) ≤ (2 * K - k) * (k - 1) := Nat.mul_le_mul_right (k - 1) h3
          omega
      have hm1 : 2 * K - k = 1 := by omega
      rw [hm1, Nat.one_mul] at h2K
      omega
    · have hu_ge : k + 2 ≤ u := by omega
      have hm_lt : 2 * K - k < 2 := by
        cases Nat.lt_or_ge (2 * K - k) 2 with
        | inl h => exact h
        | inr hge2 =>
          have hmul : 2 * (k + 1) ≤ (2 * K - k) * (u - 1) :=
            Nat.mul_le_mul hge2 (by omega : k + 1 ≤ u - 1)
          omega
      have hm1 : 2 * K - k = 1 := by omega
      rw [hm1, Nat.one_mul] at h2K
      omega
  · intro hu_eq
    rw [hu_eq]
    refine ⟨(k + 1) / 2, ?_⟩
    have hk2 : 2 * ((k + 1) / 2) = k + 1 := by omega
    have h1 : 2 * (2 * k + 1 - 1) * ((k + 1) / 2) = 2 * k * (2 * ((k + 1) / 2)) := by grind
    rw [h1, hk2]
    grind

/-- Theorem 6: All of Zhang-Cao Theorem 1.1(i), (ii), and (iv) for even q >= 4 violate k | (u-1). -/
theorem thm06_thm11_i_ii_iv_counterexamples (q a : Nat) (hq : 4 ≤ q) (ha : 2 ≤ a) :
    ¬ ((q + 1) ∣ ((q + 1) - 1)) ∧
    ¬ ((q + 1) ∣ ((q * q * q + 1) - 1)) ∧
    ¬ ((q + 1) ∣ ((q + 1) ^ a - 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have hle : q + 1 ≤ q := Nat.le_of_dvd (by omega) (by simpa using h)
    omega
  · intro h
    have hsub : (q * q * q + 1) - 1 = q * q * q := by omega
    rw [hsub] at h
    have hmod : (q * q * q) % (q + 1) = q := by
      have hle1 : q ≤ q * q := Nat.le_mul_self q
      have h2 : q * q * q = (q * q - q) * (q + 1) + q := by
        have hZ : ((q * q * q : Nat) : Int) = (((q * q - q) * (q + 1) + q : Nat) : Int) := by grind
        exact Int.ofNat.inj hZ
      rw [h2, Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod]
      exact Nat.mod_eq_of_lt (by omega)
    have h0 : (q * q * q) % (q + 1) = 0 := Nat.mod_eq_zero_of_dvd h
    omega
  · intro h
    have hpow_dvd : (q + 1) ∣ (q + 1) ^ a := by
      cases a with
      | zero => omega
      | succ n => exact ⟨(q + 1) ^ n, by rw [Nat.pow_succ, Nat.mul_comm]⟩
    have hge1 : 1 ≤ (q + 1) ^ a := Nat.one_le_pow a (q + 1) (by omega)
    have h1 : (q + 1) ∣ 1 := dvd_of_dvd_sub hge1 hpow_dvd h
    have hle : q + 1 ≤ 1 := Nat.le_of_dvd (by decide) h1
    omega

/-- Theorem 7: Exact parity dichotomy for Theorem 1.1(iii): (q+1) | (U(q,m) - 1) iff m is even. -/
theorem thm07_thm11_iii_parity_dichotomy (q m : Nat) (hq : 4 ≤ q) :
    (q + 1) ∣ (geomSum q m - 1) ↔ m % 2 = 0 := by
  have hge1 : 1 ≤ geomSum q m := by
    induction m with
    | zero => simp [geomSum]
    | succ n ih => simp [geomSum]; omega
  have hmod := geomSum_mod q m (by omega)
  have hsub_mod : (geomSum q m - 1) % (q + 1) = 0 ↔ geomSum q m % (q + 1) = 1 := by
    have hdiv_eq : geomSum q m = (geomSum q m - 1) + 1 := (Nat.sub_add_cancel hge1).symm
    constructor
    · intro h0
      rw [hdiv_eq, Nat.add_mod, h0, Nat.zero_add, Nat.mod_mod]
      exact Nat.mod_eq_of_lt (by omega)
    · intro h1
      have hrem : (geomSum q m - 1) % (q + 1) < q + 1 := Nat.mod_lt _ (by omega)
      have hadd : ((geomSum q m - 1) % (q + 1) + 1) % (q + 1) = 1 := by
        have h1m : 1 % (q + 1) = 1 := Nat.mod_eq_of_lt (by omega)
        have hsum := Nat.add_mod (geomSum q m - 1) 1 (q + 1)
        rw [h1m, ← hdiv_eq, h1] at hsum
        exact hsum.symm
      by_cases hlt : (geomSum q m - 1) % (q + 1) + 1 < q + 1
      · rw [Nat.mod_eq_of_lt hlt] at hadd; omega
      · have heq : (geomSum q m - 1) % (q + 1) + 1 = q + 1 := by omega
        rw [heq, Nat.mod_self] at hadd; omega
  rw [Nat.dvd_iff_mod_eq_zero, hsub_mod, hmod]
  by_cases hm : m % 2 = 0
  · simp [hm]
  · simp [hm]

/-- Theorem 8: Exact half-dichotomy for Theorem 1.2 (k = 5, u = 20m + 5 vs u = 20m + 1). -/
theorem thm08_thm12_k5_half_dichotomy (m : Nat) :
    ¬ (5 ∣ ((20 * m + 5) - 1)) ∧ (5 ∣ ((20 * m + 1) - 1)) := by
  constructor
  · omega
  · exact ⟨4 * m, by omega⟩

/-- Theorem 9: Matching/independence lower bound u >= k (odd k) and u >= k - 1 (even k). -/
theorem thm09_independence_lower_bound (m u : Nat) (hm : 1 ≤ m) :
    (m * (2 * m + 1) ≤ u * m → 2 * m + 1 ≤ u) ∧
    (m * (2 * m - 1) ≤ u * m → 2 * m - 1 ≤ u) := by
  constructor
  · intro h
    have h' : (2 * m + 1) * m ≤ u * m := by grind
    exact Nat.le_of_mul_le_mul_right h' (by omega)
  · intro h
    have h' : (2 * m - 1) * m ≤ u * m := by grind
    exact Nat.le_of_mul_le_mul_right h' (by omega)

/-- Theorem 10: Affine-plane parameter identities at u = k and even-boundary uniqueness k = 4. -/
theorem thm10_affine_plane_parameter_identity (k : Nat) (hk : 3 ≤ k) :
    k * (k - 2) + 1 = (k - 1) * (k - 1) ∧
    k * (k - 2) + k = k * (k - 1) ∧
    (k % 2 = 0 → ((k * (k - 1)) ∣ ((k - 2) * (k - 1) * (k - 2)) ↔ k = 4)) := by
  refine ⟨?_, ?_, ?_⟩
  · have hZ : ((k * (k - 2) + 1 : Nat) : Int) = (((k - 1) * (k - 1) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  · have hZ : ((k * (k - 2) + k : Nat) : Int) = ((k * (k - 1) : Nat) : Int) := by grind
    exact Int.ofNat.inj hZ
  · intro hev
    constructor
    · intro hdiv
      rcases hdiv with ⟨t, ht⟩
      have hk1 : 0 < k - 1 := by omega
      have hkd : k ∣ (k - 2) * (k - 2) := by
        refine ⟨t, ?_⟩
        have h1 : (k - 1) * ((k - 2) * (k - 2)) = (k - 1) * (k * t) := by grind
        exact Nat.eq_of_mul_eq_mul_left hk1 h1
      have h4 : (k - 2) * (k - 2) + 4 * k = k * k + 4 := by
        have hZ : (((k - 2) * (k - 2) + 4 * k : Nat) : Int) = ((k * k + 4 : Nat) : Int) := by grind
        exact Int.ofNat.inj hZ
      have hk_dvd_4 : k ∣ 4 := by
        rcases hkd with ⟨s, hs⟩
        have hle : k * k ≤ k * s + 4 * k := by omega
        have hsub : k * s + 4 * k - k * k = 4 := by omega
        have h1 : k ∣ (k * s + 4 * k) := ⟨s + 4, by grind⟩
        have h2 : k ∣ (k * k) := ⟨k, rfl⟩
        rw [← hsub]
        exact dvd_sub_of_dvd h1 h2
      have hle4 : k ≤ 4 := Nat.le_of_dvd (by decide) hk_dvd_4
      omega
    · intro hk4
      rw [hk4]
      exact ⟨1, by decide⟩

/-- Theorem 11: Universal Sustik-Tropp identities and N = 2d uniqueness at (k, u) = (3, 3). -/
theorem thm11_sustik_tropp_universal_identities (k u d N : Nat)
    (hk : 3 ≤ k) (hu : 3 ≤ u)
    (hd : k * d = u * ((k - 2) * u + 2))
    (hN : 2 * N = (u + 1) * ((k - 2) * u + 2)) :
    d * (N - 1) = u * u * (N - d) ∧
    4 * (N - d) * (N - 1) = d * ((k - 2) * u + k) * ((k - 2) * u + k) ∧
    (N = 2 * d ↔ k = 3 ∧ u = 3) := by
  have hN1 := (thm02_d_minus_1_and_N_minus_1_identities k u d N hk (by omega) hd hN).2.1
  have hNd := (thm04_K_plus_and_K_minus_identities k u d N hk (by omega) hd hN).1
  refine ⟨?_, ?_, ?_⟩
  · have hmul : 2 * k * (d * (N - 1)) = 2 * k * (u * u * (N - d)) := by
      have hL : 2 * k * (d * (N - 1)) = (k * d) * (2 * (N - 1)) := by grind
      have hR : 2 * k * (u * u * (N - d)) = u * u * (2 * k * (N - d)) := by grind
      rw [hL, hd, hN1, hR, hNd]
      grind
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < 2 * k) hmul
  · have hmul : k * (4 * (N - d) * (N - 1)) = k * (d * ((k - 2) * u + k) * ((k - 2) * u + k)) := by
      have hL : k * (4 * (N - d) * (N - 1)) = (2 * k * (N - d)) * (2 * (N - 1)) := by grind
      have hR : k * (d * ((k - 2) * u + k) * ((k - 2) * u + k)) =
          (k * d) * ((k - 2) * u + k) * ((k - 2) * u + k) := by grind
      rw [hL, hNd, hN1, hR, hd]
      grind
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < k) hmul
  · constructor
    · intro hN2d
      have hpos : 0 < (k - 2) * u + 2 := by omega
      have heq : k * (u + 1) * ((k - 2) * u + 2) = 4 * u * ((k - 2) * u + 2) := by
        have h1 : k * (2 * N) = 4 * (k * d) := by rw [hN2d]; grind
        rw [hN, hd] at h1
        grind
      have hku : k * (u + 1) = 4 * u := Nat.eq_of_mul_eq_mul_right hpos heq
      by_cases hk3 : k = 3
      · rw [hk3] at hku; omega
      · have hk4 : 4 ≤ k := by omega
        have h4u : 4 * (u + 1) ≤ k * (u + 1) := Nat.mul_le_mul_right (u + 1) hk4
        omega
    · rintro ⟨rfl, rfl⟩
      omega

/-- Theorem 12: Exact mod-4 real-ETF dichotomy and mod-8 Hadamard gap for odd k >= 3. -/
theorem thm12_real_etf_mod4_and_hadamard_gap (k u : Nat)
    (hk : 3 ≤ k) (hk_odd : k % 2 = 1) (hu_odd : u % 2 = 1)
    (hdiv : (k * (k - 1)) ∣ ((k - 2) * u * (u - 1))) :
    (((k - 2) * u + k) % 4 = 2 ↔ k % 4 = 3 ∧ u % 4 = 3) ∧
    (4 ∣ ((u + 1) / 2) ↔ u % 8 = 7) := by
  constructor
  · have hmod_cases : k % 4 = 1 ∨ k % 4 = 3 := by omega
    have hu_cases : u % 4 = 1 ∨ u % 4 = 3 := by omega
    have hprod : ((k - 2) * u + k) % 4 = (((k - 2) % 4) * (u % 4) % 4 + k % 4) % 4 := by
      rw [Nat.add_mod, Nat.mul_mod]
    rcases hmod_cases with hk1 | hk3 <;> rcases hu_cases with hu1 | hu3
    · have hkm2 : (k - 2) % 4 = 3 := by omega
      rw [hprod, hkm2, hk1, hu1]
      decide
    · have h4k1 : 4 ∣ (k - 1) := Nat.dvd_of_mod_eq_zero (by omega)
      have h4prod : 4 ∣ ((k - 2) * u * (u - 1)) :=
        Nat.dvd_trans h4k1 (Nat.dvd_trans (Nat.dvd_mul_left (k - 1) k) hdiv)
      have h4mod : ((k - 2) * u * (u - 1)) % 4 = 0 := Nat.mod_eq_zero_of_dvd h4prod
      have h1 : ((k - 2) * u * (u - 1)) % 4 =
          ((((k - 2) * u) % 4) * ((u - 1) % 4)) % 4 := Nat.mul_mod ((k - 2) * u) (u - 1) 4
      have h2 : ((k - 2) * u) % 4 = (((k - 2) % 4) * (u % 4)) % 4 := Nat.mul_mod (k - 2) u 4
      have hkm2 : (k - 2) % 4 = 3 := by omega
      have hum1 : (u - 1) % 4 = 2 := by omega
      rw [hkm2, hu3] at h2
      rw [h2, hum1] at h1
      omega
    · have hkm2 : (k - 2) % 4 = 1 := by omega
      rw [hprod, hkm2, hk3, hu1]
      decide
    · have hkm2 : (k - 2) % 4 = 1 := by omega
      rw [hprod, hkm2, hk3, hu3]
      decide
  · omega

/-- Theorem 13: Exact Section 3 Welch-bound identity c2 - 1 = (k + 1) s / (t + k - 1). -/
theorem thm13_sec3_exact_welch_c2_identity (t k c2 : Int)
    (ht : 2 ≤ t) (hk : 2 ≤ k) :
    let s := 1 + t * (k - 1)
    let r := 1 + t * k
    let v := k * s
    let b := r * s
    let dNum := b * (t + k) + t * (t * k + 1)
    let N := v * (r + 1) + r * c2
    dNum * (r * r + N - 1) = (t + k) * N * r * r ↔
      (t + k - 1) * (c2 - 1) = (k + 1) * s := by
  intro s r v b dNum N
  have hfac :
      dNum * (r * r + N - 1) - (t + k) * N * r * r =
      -(t * r * r) * ((t + k - 1) * (c2 - 1) - (k + 1) * s) := by
    grind
  have htr_pos : 0 < t * r * r := by
    have htk : 0 < t * k := Int.mul_pos (by omega) (by omega)
    have hr : 0 < r := by show 0 < 1 + t * k; omega
    exact Int.mul_pos (Int.mul_pos (by omega) hr) hr
  constructor
  · intro heq
    have h0 : -(t * r * r) * ((t + k - 1) * (c2 - 1) - (k + 1) * s) = 0 := by omega
    have hne : -(t * r * r) ≠ 0 := by omega
    have hzero : (t + k - 1) * (c2 - 1) - (k + 1) * s = 0 := by
      rcases Int.mul_eq_zero.mp h0 with h1 | h2
      · exact absurd h1 hne
      · exact h2
    omega
  · intro hrel
    have h0 : (t + k - 1) * (c2 - 1) - (k + 1) * s = 0 := by omega
    rw [h0, Int.mul_zero] at hfac
    omega

/-- Theorem 14: Exact Section 3 complex-PSD obstruction for all t >= 3 and k >= 2. -/
theorem thm14_sec3_psd_obstruction_identity (t k s : Int)
    (ht : 3 ≤ t) (hk : 2 ≤ k) (hs : 1 ≤ s) :
    (t + k - 1) * s - (k + 1) * s * (t - 1) = -(k * (t - 2) * s) ∧
    (t + k - 1) * s < (k + 1) * s * (t - 1) := by
  have hid : (t + k - 1) * s - (k + 1) * s * (t - 1) = -(k * (t - 2) * s) := by grind
  refine ⟨hid, ?_⟩
  have hpos : 0 < k * (t - 2) * s := Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)
  omega

/-- Theorem 15: Unique integer solution at t = 2 is k = 4, giving (4,28,9,7,2,3,8,66,352). -/
theorem thm15_sec3_unique_t2_k4 (k : Nat) (hk : 2 ≤ k) :
    ((k + 2) ∣ (2 * (2 * k + 1)) ↔ k = 4) ∧
    (1 + 2 * (4 - 1) = 7 ∧ 1 + 2 * 4 = 9 ∧ 4 * 7 = 28 ∧ 9 * 7 + 3 = 66 ∧ 28 * 10 + 9 * 8 = 352) := by
  refine ⟨?_, by decide⟩
  constructor
  · intro hdiv
    have h1 : (k + 2) ∣ 4 * (k + 2) := ⟨4, by grind⟩
    have hle : 2 * (2 * k + 1) ≤ 4 * (k + 2) := by omega
    have hsub : 4 * (k + 2) - 2 * (2 * k + 1) = 6 := by omega
    have hdvd6 : (k + 2) ∣ 6 := by
      rw [← hsub]
      exact dvd_sub_of_dvd h1 hdiv
    have hle6 : k + 2 ≤ 6 := Nat.le_of_dvd (by decide) hdvd6
    match k, hk, hle6, hdvd6 with
    | 2, _, _, hd => exact absurd hd (by decide)
    | 3, _, _, hd => exact absurd hd (by decide)
    | 4, _, _, _ => rfl
    | k + 5, _, hle6, _ => omega
  · intro hk4
    rw [hk4]
    exact ⟨3, by decide⟩

/-- Theorem 16: Complete classification of Zhang-Cao's ETF(66, 352) (Welch, FJ negative, ST, Gerzon). -/
theorem thm16_etf_66_352_classification :
    66 * (81 + 351) = 352 * 81 ∧
    352 * 3 = 6 * (3 * 66 - 22) ∧
    ¬ ((3 * 66 + 22) ∣ (352 * 3)) ∧
    ¬ (351 ∣ (66 * 65)) ∧
    66 * 351 = 9 * 9 * (352 - 66) ∧
    (352 - 66) * 351 = 39 * 39 * 66 ∧
    3 * (3 + 1) / 2 < 9 ∧
    ¬ (4 ∣ 10) := by
  decide

#print axioms thm01_regime_bounds
#print axioms thm02_d_minus_1_and_N_minus_1_identities
#print axioms thm03_fickus_jasper_divisibility_iff
#print axioms thm04_K_plus_and_K_minus_identities
#print axioms thm05_K_minus_unique_solution
#print axioms thm06_thm11_i_ii_iv_counterexamples
#print axioms thm07_thm11_iii_parity_dichotomy
#print axioms thm08_thm12_k5_half_dichotomy
#print axioms thm09_independence_lower_bound
#print axioms thm10_affine_plane_parameter_identity
#print axioms thm11_sustik_tropp_universal_identities
#print axioms thm12_real_etf_mod4_and_hadamard_gap
#print axioms thm13_sec3_exact_welch_c2_identity
#print axioms thm14_sec3_psd_obstruction_identity
#print axioms thm15_sec3_unique_t2_k4
#print axioms thm16_etf_66_352_classification

end TkGddEtfRigidity
