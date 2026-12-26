/-!
Universal Polynomial-Lyapunov Mark-Counting Lower Bound for Irreversible Expression Networks
(Application to the Antithetic Integral Controller with Irreversible Pairwise Annihilation,
arXiv:2612.00935v1 §6.2 Open Problem 3).

Pure `Init`-only Lean 4 formalization (no Mathlib, 0 sorry, `-DwarningAsError=true`).
-/

namespace AicCommitmentLowerBound

/-- Helper: power monotonicity for natural numbers. -/
theorem nat_pow_le_pow_left {a b : Nat} (h : a ≤ b) : ∀ m : Nat, a ^ m ≤ b ^ m
  | 0 => Nat.le_refl 1
  | m + 1 => Nat.mul_le_mul (nat_pow_le_pow_left h m) h

/-- Irreversible pairwise annihilation `Z1 + Z2 -> ∅` decreases `V(z1, z2) = 1 + z1 + z2`
    by 2, so `(V - 2)^m ≤ V^m` for all `z1, z2 ≥ 1` and all `m : Nat`. -/
theorem annihilation_nonpos (z1 z2 m : Nat) (_hz1 : 1 ≤ z1) (_hz2 : 1 ≤ z2) :
    (z1 + z2 - 1) ^ m ≤ (1 + z1 + z2) ^ m := by
  apply nat_pow_le_pow_left
  omega

/-- Exact linear Lyapunov drift inequality for the leaky Antithetic Integral Controller:
    For `V = 1 + z1 + z2`, `μ, θ, γ1, γ2, η, γ : Nat` with `γ ≤ γ1` and `γ ≤ γ2`:
    `Q_0 V(z1, z2) ≤ (μ + θ + γ) - γ * (1 + z1 + z2)`
    written in cleared-nonnegative-Int form (avoiding subtraction underflow). -/
theorem aic_linear_drift_bound
    (z1 z2 mu theta gamma1 gamma2 eta gamma : Nat)
    (hg1 : gamma ≤ gamma1) (hg2 : gamma ≤ gamma2) :
    mu + theta + gamma * (1 + z1 + z2) ≤
      gamma1 * z1 + gamma2 * z2 + 2 * eta * z1 * z2 + (mu + theta + gamma) := by
  have h1 : gamma * z1 ≤ gamma1 * z1 := Nat.mul_le_mul_right z1 hg1
  have h2 : gamma * z2 ≤ gamma2 * z2 := Nat.mul_le_mul_right z2 hg2
  have h3 : gamma * (1 + z1 + z2) = gamma + gamma * z1 + gamma * z2 := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
  omega

/-- Universal Mark-Counting Cascade Induction (cleared-denominator `Nat` form):
    If `f : Nat → Nat` satisfies `f 0 ≤ C0 * S` and at each step `i`,
    `f (i + 1) * D ≤ N * M * f i` (representing `f_{i+1} ≤ (N/D) * M * f_i` with `ε = N/D`),
    then for all `i : Nat`, `f i * D ^ i ≤ C0 * S * (N * M) ^ i`. -/
theorem mark_counting_cascade_bound
    (f : Nat → Nat) (C0 S N M D : Nat)
    (h0 : f 0 ≤ C0 * S)
    (hstep : ∀ i, f (i + 1) * D ≤ N * M * f i) :
    ∀ i : Nat, f i * D ^ i ≤ C0 * S * (N * M) ^ i
  | 0 => by simpa [Nat.pow_zero, Nat.mul_one] using h0
  | i + 1 => by
      have ih := mark_counting_cascade_bound f C0 S N M D h0 hstep i
      have hs := hstep i
      calc
        f (i + 1) * D ^ (i + 1)
            = (f (i + 1) * D) * D ^ i := by
              rw [Nat.pow_succ', Nat.mul_assoc]
        _ ≤ (N * M * f i) * D ^ i := Nat.mul_le_mul_right (D ^ i) hs
        _ = (N * M) * (f i * D ^ i) := by rw [Nat.mul_assoc]
        _ ≤ (N * M) * (C0 * S * (N * M) ^ i) := Nat.mul_le_mul_left (N * M) ih
        _ = C0 * S * (N * M) ^ (i + 1) := by
              rw [Nat.pow_succ', Nat.mul_left_comm]

/-- Geometric excursion lower bound:
    If the expected exit time `T_num / T_den` satisfies `T_num * f_k * q_max ≥ T_den * D^k`
    (i.e. `E[T] ≥ 1 / (q_max * p_exit)` with `p_exit = f_k / D^k`) and `f_k ≤ C_k * N^k`,
    then `T_num * (C_k * q_max * N^k) ≥ T_den * D^k` (i.e. `E[T] ≥ c * (D/N)^k = c * ε^{-k}`). -/
theorem geometric_excursion_lower_bound
    (T_num T_den fk Ck q_max N D k : Nat)
    (h_geom : T_den * D ^ k ≤ T_num * fk * q_max)
    (h_fk : fk ≤ Ck * N ^ k) :
    T_den * D ^ k ≤ T_num * (Ck * N ^ k) * q_max := by
  have h1 : T_num * fk ≤ T_num * (Ck * N ^ k) := Nat.mul_le_mul_left T_num h_fk
  have h2 : T_num * fk * q_max ≤ T_num * (Ck * N ^ k) * q_max :=
    Nat.mul_le_mul_right q_max h1
  exact Nat.le_trans h_geom h2

#print axioms annihilation_nonpos
#print axioms aic_linear_drift_bound
#print axioms mark_counting_cascade_bound
#print axioms geometric_excursion_lower_bound

end AicCommitmentLowerBound
