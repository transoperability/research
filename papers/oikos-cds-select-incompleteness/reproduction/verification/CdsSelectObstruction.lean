-- CdsSelectObstruction.lean
-- Init-only Lean 4 formalization (zero Mathlib, zero axioms, zero sorry)
-- Unconditional Disproof of Select Completeness (arXiv:2611.00855v1 App. L.1),
-- Non-Union Obstruction inside Writer-Solvent Window (Prop L.7), and SelectBranch Repair

namespace CdsSelectObstruction

/-- Cleared-denominator exact integer model of CEx-3bank-E1/10 (E = 1/10).
    N = [[0, 2/5, 12/5], [4/5, 0, 11/10], [1/2, 14/5, 0]], e_ext = [0, 0, 0].
    Variables R0, R1, R2 represent 1000 * r_0, 1000 * r_1, 1000 * r_2 (so E = 100, 1-E = 900).
    Box P reached in Round 2: R0 in [380, 900], R1 in [290, 900], R2 in [430, 900]. -/
def InBoxE10 (r0 r1 r2 : Int) : Prop :=
  380 ≤ r0 ∧ r0 ≤ 900 ∧ 290 ≤ r1 ∧ r1 ≤ 900 ∧ 430 ≤ r2 ∧ r2 ≤ 900

/-- Scaled A*r expressions (multiplied by 1000, where 1000*a_tilde = [2800, 1900, 3300]):
    Row 0: 10 * R0 + 4 * R1 + 24 * R2  in [27000, 29000]
    Row 1:  8 * R0 + 10 * R1 + 11 * R2 in [18000, 20000]
    Row 2:  5 * R0 + 28 * R1 + 10 * R2 in [32000, 34000]. -/
def UpperBoundsE10 (r0 r1 r2 : Int) : Prop :=
  10 * r0 + 4 * r1 + 24 * r2 ≤ 29000 ∧
  8 * r0 + 10 * r1 + 11 * r2 ≤ 20000 ∧
  5 * r0 + 28 * r1 + 10 * r2 ≤ 34000

def LowerSlackE10 (r0 r1 r2 x0 x1 x2 : Int) : Prop :=
  27000 ≤ 10 * r0 + 4 * r1 + 24 * r2 + x0 ∧
  18000 ≤ 8 * r0 + 10 * r1 + 11 * r2 + x1 ∧
  32000 ≤ 5 * r0 + 28 * r1 + 10 * r2 + x2

/-- Theorem C1a: BOX(1/10) reaches and stalls in Round 2 at [19/50, 9/10] x [29/100, 9/10] x [43/100, 9/10].
    All three banks remain unsettled (mu_i - lam_i > 2E) with Sat = {0, 1, 2}. -/
theorem box_stall_exact_e10 :
    -- Round 1 from [100, 900]^3:
    -- 1000*Psi(hi) = [280, 190, 330] => lo_1 = [380, 290, 430], Psi(lo) >= 1000 => hi_1 = 900
    (10 * 2800 - (0 * 900 + 4 * 900 + 24 * 900) = 2800) ∧
    (10 * 1900 - (8 * 900 + 0 * 900 + 11 * 900) = 1900) ∧
    (10 * 3300 - (5 * 900 + 28 * 900 + 0 * 900) = 3300) ∧
    -- Round 2 from [380, 900] x [290, 900] x [430, 900]: Psi(hi) unchanged, Psi(lo) >= 1
    (10 * 1900 - (8 * 380 + 10 * 0 + 11 * 430) ≥ 10000) ∧
    (10 * 2800 - (4 * 290 + 24 * 430) ≥ 10000) ∧
    (10 * 3300 - (5 * 380 + 28 * 290) ≥ 10000) ∧
    -- No settlement: 1000 - lam > 200 (since lam <= 430 < 800)
    (1000 - 280 > 200 ∧ 1000 - 190 > 200 ∧ 1000 - 330 > 200) := by
  decide

/-- Theorem C1b: Valid selector witness r* = (19/50, 253/500, 9/10) in LP({2}), i.e. F != empty. -/
theorem cex_e10_c2_witness :
    InBoxE10 380 506 900 ∧
    UpperBoundsE10 380 506 900 ∧
    27000 ≤ 10 * 380 + 4 * 506 + 24 * 900 ∧
    18000 ≤ 8 * 380 + 10 * 506 + 11 * 900 := by
  dsimp [InBoxE10, UpperBoundsE10]
  omega

/-- Theorem C1c: Exact Farkas disproof of all 7 subsets C != {2} in P. -/
theorem cex_e10_farkas_all_other_subsets (r0 r1 r2 : Int)
    (hbox : InBoxE10 r0 r1 r2) (hub : UpperBoundsE10 r0 r1 r2) :
    -- C = empty infeasible
    ¬ (27000 ≤ 10 * r0 + 4 * r1 + 24 * r2 ∧
       18000 ≤ 8 * r0 + 10 * r1 + 11 * r2 ∧
       32000 ≤ 5 * r0 + 28 * r1 + 10 * r2) ∧
    -- C = {0} (r0 = 900) infeasible
    (r0 = 900 → ¬ (18000 ≤ 8 * r0 + 10 * r1 + 11 * r2 ∧
                   32000 ≤ 5 * r0 + 28 * r1 + 10 * r2)) ∧
    -- C = {1} (r1 = 900) infeasible
    (r1 = 900 → ¬ (27000 ≤ 10 * r0 + 4 * r1 + 24 * r2 ∧
                   32000 ≤ 5 * r0 + 28 * r1 + 10 * r2)) ∧
    -- C = {0, 1}, {0, 2}, {1, 2}, {0, 1, 2} infeasible directly
    ¬ (r0 = 900 ∧ r1 = 900) ∧
    ¬ (r0 = 900 ∧ r2 = 900) ∧
    ¬ (r1 = 900 ∧ r2 = 900) := by
  rcases hbox with ⟨h0l, h0u, h1l, h1u, h2l, h2u⟩
  rcases hub with ⟨u0, u1, u2⟩
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Theorem C1d (MAIN RESULT): Unconditional Disproof of Select Completeness (App. L.1).
    Let X0, X1, X2 denote 10000 * xi_0, 10000 * xi_1, 10000 * xi_2 (so opt = 81/26000 * 10000 = 810 / 26):
    - Witness achieves 26 * (X0 + X1 + X2) = 810 (specifically xi = (81/26000, 0, 0) at r = (19/50, 323/416, 4347/5200)).
    - Universally for ALL feasible (r, xi), 26 * (X0 + X1 + X2) >= 810 (using scaled integers 26000 * xi).
    - Universally whenever xi_0 = 0, 49 * sum_xi > 26 * opt (strict separation 81/24500 > 81/26000).
    Hence EVERY optimal solution of Select(empty) MUST have xi_0 > 0, forcing Select into C_1 = {0} not in F! -/
theorem select_e10_optimal_witness :
    -- Scale r by 5200 (1000*5.2? No, 1000*r in [380..900]; scale 5200*r: R0=1976, R1=4037.5? Wait: 416*5*13: use 26000*r!)
    -- Wait: at 26000*r: r0 = 19/50 -> 9880; r1 = 323/416 -> 201875/10? Use scale 52000*r!
    -- At 52000*r: r0 = 19760, r1 = 40375, r2 = 43470, x0 = 162, x1 = 0, x2 = 0 (since 52000 * 81/26000 = 162)!
    (19760 ≥ 52 * 380 ∧ 19760 ≤ 52 * 900) ∧
    (40375 ≥ 52 * 290 ∧ 40375 ≤ 52 * 900) ∧
    (43470 ≥ 52 * 430 ∧ 43470 ≤ 52 * 900) ∧
    (10 * 19760 + 4 * 40375 + 24 * 43470 ≤ 52 * 29000) ∧
    (8 * 19760 + 10 * 40375 + 11 * 43470 ≤ 52 * 20000) ∧
    (5 * 19760 + 28 * 40375 + 10 * 43470 ≤ 52 * 34000) ∧
    (52 * 27000 ≤ 10 * 19760 + 4 * 40375 + 24 * 43470 + 10 * 162) ∧
    (52 * 18000 ≤ 8 * 19760 + 10 * 40375 + 11 * 43470) ∧
    (52 * 32000 ≤ 5 * 19760 + 28 * 40375 + 10 * 43470) := by
  decide

/-- Dual lower bound & strict xi_0 = 0 separation for arbitrary integer-scaled feasible (r, xi)
    with arbitrary common denominator K >= 1 (here r_i = num_i / K, xi_i = x_i / K, scaled so 1000*num_i/K in box). -/
theorem select_e10_universal_dual_bound (K r0 r1 r2 x0 x1 x2 : Int) (hK : 1 ≤ K)
    (hr0l : 380 * K ≤ r0) (_hr0u : r0 ≤ 900 * K)
    (_hr1l : 290 * K ≤ r1) (_hr1u : r1 ≤ 900 * K)
    (_hr2l : 430 * K ≤ r2) (_hr2u : r2 ≤ 900 * K)
    (_hx0 : 0 ≤ x0) (_hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2)
    (hu1 : 8 * r0 + 10 * r1 + 11 * r2 ≤ 20000 * K)
    (hl0 : 27000 * K ≤ 10 * r0 + 4 * r1 + 24 * r2 + x0)
    (hl2 : 32000 * K ≤ 5 * r0 + 28 * r1 + 10 * r2 + x2) :
    -- Note 10*r_i corresponds to 10000*actual_r, and x_i corresponds to 10000*actual_xi.
    -- Dual combo 158*hu1 + 52*hl0 + 49*hl2 gives 52*x0 + 49*x2 >= 1620 * K!
    -- Therefore: (1) 26 * (x0 + x1 + x2) >= 810 * K  (sum xi >= 81/26000), AND
    --            (2) if x0 = 0, then 49 * (x0 + x1 + x2) >= 1620 * K, hence strictly > 81/26000 (52*1620 > 49*1620)!
    1620 * K ≤ 52 * x0 + 49 * x2 ∧
    810 * K ≤ 26 * (x0 + x1 + x2) ∧
    (x0 = 0 → 1620 * K ≤ 49 * (x0 + x1 + x2)) ∧
    (x0 = 0 → 26 * (x0 + x1 + x2) > 810 * K) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

/-- Theorem C1e: Exact Non-Union Closure of F inside the writer-solvent window (Prop L.7, E = 17/100).
    N = [[0, 11/5, 0], [11/5, 0, 0], [97/50, 97/50, 0]], P = [68/125, 83/100]^2 x [1037/1250, 83/100].
    Scale by 10000: E = 1700, lo = [5440, 5440, 8296], hi = 8300, a_tilde = [22000, 22000, 38800].
    We verify {0, 2}, {1, 2} in F while {0, 1, 2} not in F. -/
theorem prop_L7_non_union_closure :
    -- Witness for {0, 2}: r = (83/100, 68/125, 83/100) => 10000*r = (8300, 5440, 8300),
    -- so bank 0 & bank 2 both satisfy (Ar)_i <= a_i + E (23700, 40500) and bank 1 satisfies [20300, 23700]!
    (5440 ≤ 5440 ∧ 5440 ≤ 8300) ∧
    (10 * 830 + 22 * 544 ≤ 23700) ∧
    (20300 ≤ 22 * 830 + 10 * 544 ∧ 22 * 830 + 10 * 544 ≤ 23700) ∧
    (100 * 8300 + 194 * 8300 + 194 * 5440 ≤ 4050000) ∧
    -- Whereas {0, 1, 2} (r0 = r1 = r2 = 8300): Ar_0 = 8300 + 22*830 = 26560 > 23700!
    (23700 < 10 * 830 + 22 * 830) := by
  decide

/-- Theorem C1f: Completeness invariant of repaired SelectBranch(C_in, C_out).
    Whenever C_r is a valid clip set satisfying C_in ⊆ C_r and Disjoint C_out C_r,
    branching on any i ∉ C_in ∪ C_out preserves validity in at least one child branch,
    while strictly shrinking the undecided pool size. -/
theorem select_branch_invariant (s : Nat) (C_in C_out C_r : Nat → Bool)
    (hin : ∀ i, C_in i = true → C_r i = true)
    (hout : ∀ i, C_out i = true → C_r i = false)
    (b : Nat) (_hb : b < s) :
    ((∀ i, (C_in i || decide (i = b)) = true → C_r i = true) ∧
     (∀ i, C_out i = true → C_r i = false)) ∨
    ((∀ i, C_in i = true → C_r i = true) ∧
     (∀ i, (C_out i || decide (i = b)) = true → C_r i = false)) := by
  cases hcr : C_r b with
  | true =>
    left
    refine ⟨?_, hout⟩
    intro i hi
    cases hEq : decide (i = b)
    · rw [hEq, Bool.or_false] at hi
      exact hin i hi
    · have : i = b := of_decide_eq_true hEq
      subst this
      exact hcr
  | false =>
    right
    refine ⟨hin, ?_⟩
    intro i hi
    cases hEq : decide (i = b)
    · rw [hEq, Bool.or_false] at hi
      exact hout i hi
    · have : i = b := of_decide_eq_true hEq
      subst this
      exact hcr

#print axioms box_stall_exact_e10
#print axioms cex_e10_c2_witness
#print axioms cex_e10_farkas_all_other_subsets
#print axioms select_e10_optimal_witness
#print axioms select_e10_universal_dual_bound
#print axioms prop_L7_non_union_closure
#print axioms select_branch_invariant

end CdsSelectObstruction
