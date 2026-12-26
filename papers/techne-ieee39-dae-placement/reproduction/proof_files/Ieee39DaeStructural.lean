/-
  Universal Full-DAE Prolongation Counting Law & IEEE 39-Bus Lower Bounds
  Pure Init-only Lean 4.35.0 (0 sorry, 0 Mathlib/external dependencies).

  Model parameters for ANY non-Kron 4th-order + IEEE Type-1 exciter DAE grid:
  - N_b : number of buses (N_b >= N_g)
  - N_g : number of generator buses
  - q   : prolongation order (q >= 0 derivatives of DAE)
  - g   : number of measured generator buses (0 <= g <= N_g)
  - u   : number of measured non-generator buses (0 <= g + u <= N_b)

  Full-DAE prolonged unknowns and equations (per verified symbolic scripts):
    vars(N_b, N_g, q, g, u) = 17*N_g + 3*(q + 1)*(N_b + N_g - 2*g - u)
    eqs(N_b, N_g, q, g, u)  = 12*N_g + 2*N_g*q + 2*N_b*(q + 1) + (N_b + N_g - 2*g - u)*(q + 1)
-/

def fullDaeVars (N_b N_g q g u : Nat) : Nat :=
  17 * N_g + 3 * (q + 1) * (N_b + N_g - 2 * g - u)

def fullDaeEqs (N_b N_g q g u : Nat) : Nat :=
  12 * N_g + 2 * N_g * q + 2 * N_b * (q + 1) + (N_b + N_g - 2 * g - u) * (q + 1)

/-- Universal Deficit Invariant (arbitrary grid topology):
    In integer arithmetic, vars(N_b, N_g, q, g, u) - eqs(N_b, N_g, q, g, u)
    equals 7*N_g - 2*(q + 1)*(2*g + u), completely independent of N_b! -/
theorem universal_full_dae_gap_identity
    (N_b N_g q g u : Int) :
    (17 * N_g + 3 * (q + 1) * (N_b + N_g - 2 * g - u))
    - (12 * N_g + 2 * N_g * q + 2 * N_b * (q + 1) + (N_b + N_g - 2 * g - u) * (q + 1))
    = 7 * N_g - 2 * (q + 1) * (2 * g + u) := by
  let D := N_b + N_g - 2 * g - u
  have h1 : 3 * (q + 1) * D - D * (q + 1) = 2 * ((q + 1) * D) := by
    have hc : D * (q + 1) = (q + 1) * D := Int.mul_comm D (q + 1)
    have ha : 3 * (q + 1) * D = 3 * ((q + 1) * D) := Int.mul_assoc 3 (q + 1) D
    omega
  have ha : (q + 1) * D = (q + 1) * N_b + (q + 1) * N_g - (q + 1) * (2 * g + u) := by
    have d1 : D = N_b + (N_g - (2 * g + u)) := by dsimp [D]; omega
    rw [d1, Int.mul_add, Int.mul_sub]
    omega
  have hb : 2 * N_b * (q + 1) = 2 * ((q + 1) * N_b) := by
    rw [Int.mul_assoc, Int.mul_comm N_b (q + 1)]
  have hc : 2 * (q + 1) * N_g = 2 * N_g * q + 2 * N_g := by
    rw [Int.mul_assoc, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_comm q N_g, ← Int.mul_assoc 2 N_g q]
  have hd : 2 * (q + 1) * (2 * g + u) = 2 * ((q + 1) * (2 * g + u)) :=
    Int.mul_assoc 2 (q + 1) (2 * g + u)
  have he : 2 * (q + 1) * N_g = 2 * ((q + 1) * N_g) :=
    Int.mul_assoc 2 (q + 1) N_g
  dsimp [D] at h1 ha
  omega

/-- Universal Necessary Condition: If full column rank is possible (eqs >= vars),
    then necessarily 2*(q + 1)*(2*g + u) >= 7*N_g. -/
theorem universal_necessary_pmu_weight
    (N_b N_g q g u : Int)
    (h_full : 12 * N_g + 2 * N_g * q + 2 * N_b * (q + 1) + (N_b + N_g - 2 * g - u) * (q + 1)
           >= 17 * N_g + 3 * (q + 1) * (N_b + N_g - 2 * g - u)) :
    2 * (q + 1) * (2 * g + u) >= 7 * N_g := by
  have hid := universal_full_dae_gap_identity N_b N_g q g u
  omega

/-- IEEE 39-bus (N_b = 39, N_g = 10) at q = 3:
    Every subset with |S| = g + u <= 4 is strictly underdetermined (gap >= 6 > 0). -/
theorem ieee39_size_le_4_impossible
    (g u : Int) (_hg : 0 <= g) (_hu : 0 <= u) (hsize : g + u <= 4) :
    7 * 10 - 2 * (3 + 1) * (2 * g + u) >= 6 := by
  omega

/-- IEEE 39-bus (N_b = 39, N_g = 10) at q = 3:
    Pure non-generator placement (g = 0) with u <= 8 is strictly underdetermined (gap >= 6 > 0). -/
theorem ieee39_nongen_le_8_impossible
    (u : Int) (hu : u <= 8) :
    7 * 10 - 2 * (3 + 1) * (2 * 0 + u) >= 6 := by
  omega

/-- Exact IEEE 39-bus Nat witness values matching python/ solver dimensions:
    (1) S = {} gives 758 vars, 688 eqs (gap = 70),
    (2) Case 3B (g = 9, u = 0) gives 542 vars, 616 eqs,
    (3) Minimum size-5 generator set (g = 5, u = 0) gives 638 vars, 648 eqs,
    (4) Minimum size-9 non-generator set (g = 0, u = 9) gives 650 vars, 652 eqs,
    (5) Minimum mixed size-5 set (g = 4, u = 1) gives 650 vars, 652 eqs. -/
theorem ieee39_exact_dimensions_check :
    fullDaeVars 39 10 3 0 0 = 758 ∧ fullDaeEqs 39 10 3 0 0 = 688 ∧
    fullDaeVars 39 10 3 9 0 = 542 ∧ fullDaeEqs 39 10 3 9 0 = 616 ∧
    fullDaeVars 39 10 3 5 0 = 638 ∧ fullDaeEqs 39 10 3 5 0 = 648 ∧
    fullDaeVars 39 10 3 0 9 = 650 ∧ fullDaeEqs 39 10 3 0 9 = 652 ∧
    fullDaeVars 39 10 3 4 1 = 650 ∧ fullDaeEqs 39 10 3 4 1 = 652 ∧
    fullDaeVars 9 3 3 2 0 = 147 ∧ fullDaeEqs 9 3 3 2 0 = 158 := by
  decide

#print axioms universal_full_dae_gap_identity
#print axioms universal_necessary_pmu_weight
#print axioms ieee39_size_le_4_impossible
#print axioms ieee39_nongen_le_8_impossible
#print axioms ieee39_exact_dimensions_check
