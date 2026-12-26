/-
  AstraNyquistCadence.lean — Pure Init Lean 4 kernel formalization for Round 39
  (`ASTRA_FAULT_TOLERANT_NYQUIST_CADENCE`). Zero Mathlib, zero sorryAx.
-/

namespace AstraNyquistCadence

private theorem sub_one_mul_add (p x : Nat) (hp : 1 ≤ p) :
    (p - 1) * x + x = p * x := by
  calc
    (p - 1) * x + x = (p - 1) * x + 1 * x := by rw [Nat.one_mul]
    _ = ((p - 1) + 1) * x := by rw [← Nat.add_mul]
    _ = p * x := by rw [Nat.sub_add_cancel hp]

private theorem sub_p_mul_add (p q x : Nat) (hpq : p ≤ q) :
    (q - p) * x + p * x = q * x := by
  rw [← Nat.add_mul, Nat.sub_add_cancel hpq]

private theorem d_add_one_le_m (p m d : Nat) (hp : 2 ≤ p)
    (hbound : p * (d + 1) ≤ (p - 1) * m) :
    d + 1 ≤ m := by
  match Nat.lt_or_ge m (d + 1) with
  | Or.inr hge => exact hge
  | Or.inl hm =>
    have h1 : (p - 1) * m ≤ (p - 1) * (d + 1) := Nat.mul_le_mul_left _ (Nat.le_of_lt hm)
    have h2 : (p - 1) * (d + 1) + (d + 1) = p * (d + 1) := sub_one_mul_add p (d + 1) (by omega)
    omega

/-- Universal pigeonhole lower bound for a prime factor `p >= 2`:
    If `m <= p * occ_max` and every residue class mod `p` holds at most `m - (d + 1)` elements
    (`occ_max + d + 1 <= m`), then `p * (d + 1) <= (p - 1) * m`. -/
theorem pigeonhole_residue_lower_bound (p m occ_max d : Nat)
    (hp : 2 ≤ p)
    (hsum : m ≤ p * occ_max)
    (hres : occ_max + (d + 1) ≤ m) :
    p * (d + 1) ≤ (p - 1) * m := by
  have h1 : p * (occ_max + (d + 1)) ≤ p * m := Nat.mul_le_mul_left p hres
  rw [Nat.mul_add] at h1
  have hpm : (p - 1) * m + m = p * m := sub_one_mul_add p m (by omega)
  omega

/-- Monotonicity across prime divisors: if `p_min` satisfies the lower bound `p * (d + 1) <= (p - 1) * m`,
    then every prime divisor `q >= p` also satisfies `q * (d + 1) <= (q - 1) * m`. -/
theorem monotonicity_in_prime (p q m d : Nat)
    (hp : 2 ≤ p)
    (hpq : p ≤ q)
    (hbound : p * (d + 1) ≤ (p - 1) * m) :
    q * (d + 1) ≤ (q - 1) * m := by
  have hm : d + 1 ≤ m := d_add_one_le_m p m d hp hbound
  have hdiff : (q - p) * (d + 1) ≤ (q - p) * m := Nat.mul_le_mul_left _ hm
  have hq_lhs : (q - p) * (d + 1) + p * (d + 1) = q * (d + 1) := sub_p_mul_add p q (d + 1) hpq
  have hq_rhs : (q - p) * m + (p - 1) * m = (q - 1) * m := by
    rw [← Nat.add_mul]
    have hidx : (q - p) + (p - 1) = q - 1 := by omega
    rw [hidx]
  omega

/-- Consecutive interval upper bound: for any `m >= 1` and `p >= 2`, if `p * (d + 1) <= (p - 1) * m`,
    then the ceiling occupancy `(m + p - 1) / p` satisfies `(m + p - 1) / p + (d + 1) <= m`. -/
theorem consecutive_ceiling_feasible (p m d : Nat)
    (hp : 2 ≤ p)
    (hbound : p * (d + 1) ≤ (p - 1) * m) :
    (m + p - 1) / p + (d + 1) ≤ m := by
  have hp_pos : 0 < p := by omega
  have hm : d + 1 ≤ m := d_add_one_le_m p m d hp hbound
  have hpm : (p - 1) * m + m = p * m := sub_one_mul_add p m (by omega)
  have hpd_le : p * (d + 1) ≤ p * m := Nat.mul_le_mul_left p hm
  have hdiv : (m + p - 1) / p ≤ m - (d + 1) := by
    rw [Nat.div_le_iff_le_mul_add_pred hp_pos]
    have hmul_sub : p * (m - (d + 1)) = p * m - p * (d + 1) := Nat.mul_sub p m (d + 1)
    omega
  omega

/-- Consecutive integers `{0, ..., m - 1}` place strictly fewer than `(m + p - 1) / p` quotients
    `q` satisfying `q * p + r < m` for any remainder `r < p`. -/
theorem consecutive_quotient_bound (p m r q : Nat)
    (hp : 0 < p)
    (hqr : q * p + r < m) :
    q < (m + p - 1) / p := by
  have hq1 : (q + 1) * p = q * p + p := by rw [Nat.add_mul, Nat.one_mul]
  have h1 : (q + 1) * p ≤ m + p - 1 := by omega
  have hdm := Nat.div_add_mod (m + p - 1) p
  have hmod : (m + p - 1) % p ≤ p - 1 := Nat.le_pred_of_lt (Nat.mod_lt _ hp)
  have hcomm : p * ((m + p - 1) / p) = (m + p - 1) / p * p := Nat.mul_comm _ _
  have h2 : (q + 1) * p ≤ (m + p - 1) / p * p + (p - 1) := by omega
  match Nat.lt_or_ge q ((m + p - 1) / p) with
  | Or.inl hlt => exact hlt
  | Or.inr hle =>
    have hmul : (m + p - 1) / p * p + p ≤ q * p + p := Nat.add_le_add_right (Nat.mul_le_mul_right p hle) p
    omega

/-- Even-2-Prime Window Invariance bottleneck cut inequality (`c = d + 1`):
    In the bipartite Hall condition between parity classes (`demand 2*c`) and `Z_q` residue capacities (`cap c`),
    either a heavy column absorbs capacity `c` while complement `>= c` supplies the rest,
    or every column is light so total available slots `>= 2*c`. -/
theorem even_two_prime_cut_sufficient (c heaviest rest : Nat)
    (h_heavy_case : c ≤ heaviest → c ≤ rest)
    (h_light_case : heaviest < c → 2 * c ≤ heaviest + rest) :
    2 * c ≤ Nat.min c heaviest + rest := by
  by_cases h : c ≤ heaviest
  · have hm : Nat.min c heaviest = c := Nat.min_eq_left h
    rw [hm]
    have hr := h_heavy_case h
    omega
  · have hlt : heaviest < c := Nat.lt_of_not_le h
    have hm : Nat.min c heaviest = heaviest := Nat.min_eq_right (Nat.le_of_lt hlt)
    rw [hm]
    exact h_light_case hlt

/-- Concrete Odd-2-Prime witness (`L = 15 = 3 * 5`, `d = 1`, `W = {0, 6, 7, 13}`):
    No 3-element subset of `W` achieves `d_Ny >= 1`, whereas `W` itself (`m = 4 > 3 = m*(15, 1)`) succeeds. -/
private def w15 : List Nat := [0, 6, 7, 13]

private def okCadence (T : List Nat) (primes : List Nat) (d : Nat) : Bool :=
  primes.all fun p =>
    (List.range p).all fun r =>
      (T.filter (fun t => t % p != r)).length ≥ d + 1

theorem odd_2prime_15_d1_exceeds_3 :
    okCadence [0, 6, 7] [3, 5] 1 = false ∧
    okCadence [0, 6, 13] [3, 5] 1 = false ∧
    okCadence [0, 7, 13] [3, 5] 1 = false ∧
    okCadence [6, 7, 13] [3, 5] 1 = false ∧
    okCadence w15 [3, 5] 1 = true := by
  decide

/-- Concrete 3-Prime witness (`L = 30 = 2 * 3 * 5`, `d = 0`, `W = {0, 16, 21, 25}`):
    Every pair in `W` collapses modulo 2, 3, or 5 (`m = 2` fails), whereas `3` elements `{0, 16, 21}` succeed
    (`m*(30, 0; W) = 3 > 2 = m*_LP`, matching `Theorem B` `M*(30, 1; W) = 1 < 2`). -/
theorem three_prime_30_d0_witness :
    okCadence [0, 16] [2, 3, 5] 0 = false ∧
    okCadence [0, 21] [2, 3, 5] 0 = false ∧
    okCadence [0, 25] [2, 3, 5] 0 = false ∧
    okCadence [16, 21] [2, 3, 5] 0 = false ∧
    okCadence [16, 25] [2, 3, 5] 0 = false ∧
    okCadence [21, 25] [2, 3, 5] 0 = false ∧
    okCadence [0, 16, 21] [2, 3, 5] 0 = true := by
  decide

#print axioms pigeonhole_residue_lower_bound
#print axioms monotonicity_in_prime
#print axioms consecutive_ceiling_feasible
#print axioms consecutive_quotient_bound
#print axioms even_two_prime_cut_sufficient
#print axioms odd_2prime_15_d1_exceeds_3
#print axioms three_prime_30_d0_witness

end AstraNyquistCadence
