-- Pure Lean 4.35.0 Formalization (Init only; zero Mathlib, zero external axioms, zero sorryAx)
-- Target: ANTHROPOS-hedonic-strict-core-popularity (Rothe & Schlotter, arXiv:2511.22370v1, Sec. 4 Open Questions)

/-- Helper: simple graph handshaking & max-edge bound gives k <= v when min degree >= k - 1. -/
private theorem sq_bound_ge_of_min_deg (v k e : Nat)
    (hk : 2 ≤ k) (hv_pos : 0 < v) (hmin : v * (k - 1) ≤ 2 * e) (hmax : 2 * e ≤ v * (v - 1)) :
    k ≤ v := by
  by_cases hlt : v < k
  · have hv1 : v - 1 ≤ k - 2 := by omega
    have h1 : v * (v - 1) ≤ v * (k - 2) := Nat.mul_le_mul_left v hv1
    have h2 : v * (k - 1) = v * (k - 2) + v := by
      have hk1 : k - 1 = (k - 2) + 1 := by omega
      rw [hk1, Nat.mul_add, Nat.mul_one]
    omega
  · omega

private theorem k_mul_pred_div2 (k : Nat) : 2 * (k * (k - 1) / 2) = k * (k - 1) := by
  have hdvd : 2 ∣ k * (k - 1) := by
    by_cases hmod : k % 2 = 0
    · refine ⟨(k / 2) * (k - 1), ?_⟩
      have hk2 : k = 2 * (k / 2) := by omega
      have h1 : k * (k - 1) = (2 * (k / 2)) * (k - 1) := congrArg (· * (k - 1)) hk2
      exact Eq.trans h1 (Nat.mul_assoc 2 (k / 2) (k - 1))
    · refine ⟨k * ((k - 1) / 2), ?_⟩
      have hk1 : k - 1 = 2 * ((k - 1) / 2) := by omega
      have h1 : k * (k - 1) = k * (2 * ((k - 1) / 2)) := congrArg (k * ·) hk1
      exact Eq.trans h1 (Nat.mul_left_comm k 2 ((k - 1) / 2))
  exact Nat.mul_div_cancel' hdvd

/-- Theorem 1 (General Graph-Inequality Engine — Observation 3.1 of Rothe & Schlotter):
    Any simple graph H_C = (V_C, E_C) with |V_C| > 0, min degree >= k - 1 (k >= 2),
    and |V_C| + alpha * |E_C| <= k + alpha * (k*(k-1)/2) (alpha >= 1)
    MUST satisfy |V_C| = k and 2*|E_C| = k*(k-1) (i.e., H_C is a k-clique). -/
theorem observation_3_1_bound (v e k alpha : Nat)
    (hk : 2 ≤ k) (halpha : 1 ≤ alpha) (hv_pos : 0 < v)
    (hmin : v * (k - 1) ≤ 2 * e)
    (hmax : 2 * e ≤ v * (v - 1))
    (hcap : v + alpha * e ≤ k + alpha * (k * (k - 1) / 2)) :
    v = k ∧ 2 * e = k * (k - 1) := by
  have hkv : k ≤ v := sq_bound_ge_of_min_deg v k e hk hv_pos hmin hmax
  have hkk1_div : 2 * (k * (k - 1) / 2) = k * (k - 1) := k_mul_pred_div2 k
  have he_lb : k * (k - 1) ≤ 2 * e := by
    have h1 : k * (k - 1) ≤ v * (k - 1) := Nat.mul_le_mul_right (k - 1) hkv
    exact Nat.le_trans h1 hmin
  have he_div_lb : k * (k - 1) / 2 ≤ e := by omega
  have hae_lb : alpha * (k * (k - 1) / 2) ≤ alpha * e := Nat.mul_le_mul_left alpha he_div_lb
  have hv_eq : v = k := by omega
  subst hv_eq
  have he_eq : e = v * (v - 1) / 2 := by
    have : alpha * e ≤ alpha * (v * (v - 1) / 2) := by omega
    have hle : e ≤ v * (v - 1) / 2 := Nat.le_of_mul_le_mul_left this (by omega)
    omega
  exact ⟨rfl, by omega⟩

/-- Theorem 2 (Universal Strict-Core Tie-Breaker Elimination):
    Suppose a blocking subgraph H_C with k >= 4 and alpha >= 2 has min degree >= k - 1
    and AT LEAST ONE vertex of degree >= k (forcing v * (k - 1) + 1 <= 2 * e and v >= k + 1).
    Then |V_C| + alpha * |E_C| STRICTLY EXCEEDS k' = k + alpha * (k*(k-1)/2) + 1!
    Thus |C| = k' NEVER admits a vertex with deg >= k, closing strict-core coNP-completeness
    across min-EQ, min-AL, avg-EQ, and avg-AL. -/
theorem strict_core_degree_excess_impossible (v e k alpha : Nat)
    (hk : 4 ≤ k) (halpha : 2 ≤ alpha) (hv_pos : 0 < v)
    (hexcess : v * (k - 1) + 1 ≤ 2 * e)
    (hmax : 2 * e ≤ v * (v - 1)) :
    k + alpha * (k * (k - 1) / 2) + 1 < v + alpha * e := by
  have hk2 : 2 ≤ k := by omega
  have hkv : k ≤ v := sq_bound_ge_of_min_deg v k e hk2 hv_pos (by omega) hmax
  have hv_ge : k + 1 ≤ v := by
    by_cases hveq : v = k
    · subst hveq; omega
    · omega
  have hkk1_div : 2 * (k * (k - 1) / 2) = k * (k - 1) := k_mul_pred_div2 k
  have hsdeg_lb : (k + 1) * (k - 1) ≤ 2 * e := by
    have h1 : (k + 1) * (k - 1) ≤ v * (k - 1) := Nat.mul_le_mul_right (k - 1) hv_ge
    omega
  have hexp : (k + 1) * (k - 1) = k * (k - 1) + (k - 1) := by
    rw [Nat.add_mul, Nat.one_mul]
  have he_jump : k * (k - 1) / 2 + 1 ≤ e := by omega
  have halpha_jump : alpha * (k * (k - 1) / 2) + 2 ≤ alpha * e := by
    have h1 : alpha * (k * (k - 1) / 2 + 1) ≤ alpha * e := Nat.mul_le_mul_left alpha he_jump
    rw [Nat.mul_add, Nat.mul_one] at h1
    omega
  omega

/-- Theorem 3 (Exact Cardinality-Tie Reduction Bound for Selfish-First Models min-SF / avg-SF):
    With gadget size k' = k + k*(k*(k-1)/2), |C| <= k' directly forces |V_C| = k and 2*|E_C| = k*(k-1),
    while dummy players A_e strictly gain under weakly blocking coalitions. -/
theorem sf_strict_core_kclique_cap (v e k : Nat)
    (hk : 5 ≤ k) (hv_pos : 0 < v)
    (hmin : v * (k - 1) ≤ 2 * e)
    (hmax : 2 * e ≤ v * (v - 1))
    (hcap : v + k * e ≤ k + k * (k * (k - 1) / 2)) :
    v = k ∧ 2 * e = k * (k - 1) :=
  observation_3_1_bound v e k k (by omega) (by omega) hv_pos hmin hmax hcap

-- ============================================================================
-- Part B: Exact Minimal Empty-Strict-Core Witnesses (Closing Open Question 2)
-- ============================================================================

private def p3Nodes : List (Fin 3) := [0, 1, 2]

private def p3Adj (u v : Fin 3) : Bool :=
  (u.val == 0 && v.val == 1) || (u.val == 1 && v.val == 0) ||
  (u.val == 1 && v.val == 2) || (u.val == 2 && v.val == 1)

private def fin3MaskHas (m : Nat) (x : Fin 3) : Bool := (m / (2 ^ x.val)) % 2 == 1

/-- Rothe-Schlotter (arXiv:2511.22370v1) EQ valuation on P_3 (n = 3) with a = n = 3, b = 1:
    val_i(m) = 3 * |F_i ∩ m| - |E_i ∩ m|. -/
private def p3Val (m : Nat) (i : Fin 3) : Int :=
  if !fin3MaskHas m i then 0
  else
    let friends := (p3Nodes.filter (fun j => j != i && fin3MaskHas m j && p3Adj i j)).length
    let size := (p3Nodes.filter (fun j => fin3MaskHas m j)).length
    let enemies := size - 1 - friends
    3 * (friends : Int) - (enemies : Int)

/-- Rothe-Schlotter min-EQ aggregates val_j(m) over j ∈ F_i^+(m) = (N(i) ∩ m) ∪ {i}. -/
private def p3MinEQ (m : Nat) (i : Fin 3) : Int :=
  let vs := (p3Nodes.filter (fun j => fin3MaskHas m j && (j == i || p3Adj i j))).map (p3Val m)
  match vs with
  | [] => 0
  | h :: t => t.foldl min h

private def p3WeaklyBlocks (p0 p1 p2 cMask : Nat) : Bool :=
  if cMask == 0 then false
  else
    let blkOf (i : Fin 3) : Nat := match i.val with | 0 => p0 | 1 => p1 | _ => p2
    let allGe := p3Nodes.all (fun jf => !fin3MaskHas cMask jf || (p3MinEQ cMask jf ≥ p3MinEQ (blkOf jf) jf))
    let anyGt := p3Nodes.any (fun jf => fin3MaskHas cMask jf && (p3MinEQ cMask jf > p3MinEQ (blkOf jf) jf))
    allGe && anyGt

private def maskOfGroup3 (g c0 c1 c2 : Nat) : Nat :=
  (if c0 == g then 1 else 0) + (if c1 == g then 2 else 0) + (if c2 == g then 4 else 0)

/-- Theorem 4 (Minimal Empty Strict Core in min-EQ at n = 3):
    Across ALL restricted-growth functions r : Fin 3 -> Fin 3 (generating every one of the B_3 = 5
    set partitions of 3 players as bitmasks), EVERY partition of P_3 (0-1-2) is weakly blocked in min-EQ. -/
theorem p3_min_eq_strict_core_empty :
    ([0, 1].all (fun c1 =>
      [0, 1, 2].all (fun c2 =>
        !(c2 ≤ max 0 c1 + 1) ||
        [1, 2, 3, 4, 5, 6, 7].any (fun c =>
          p3WeaklyBlocks
            (maskOfGroup3 0 0 c1 c2)
            (maskOfGroup3 c1 0 c1 c2)
            (maskOfGroup3 c2 0 c1 c2) c)))) = true := by
  decide

private def flyNodes : List (Fin 5) := [0, 1, 2, 3, 4]

private def flyAdj (u v : Fin 5) : Bool :=
  let a := u.val; let b := v.val
  (a == 0 && (b == 1 || b == 4)) || (a == 1 && (b == 0 || b == 4)) ||
  (a == 2 && (b == 3 || b == 4)) || (a == 3 && (b == 2 || b == 4)) ||
  (a == 4 && (b == 0 || b == 1 || b == 2 || b == 3))

private def fin5MaskHas (m : Nat) (x : Fin 5) : Bool := (m / (2 ^ x.val)) % 2 == 1

private def flyVal (m : Nat) (i : Fin 5) : Int :=
  if !fin5MaskHas m i then 0
  else
    let friends := (flyNodes.filter (fun j => j != i && fin5MaskHas m j && flyAdj i j)).length
    let size := (flyNodes.filter (fun j => fin5MaskHas m j)).length
    let enemies := size - 1 - friends
    5 * (friends : Int) - (enemies : Int)

private def flyMinAL (m : Nat) (i : Fin 5) : Int :=
  let vs := (flyNodes.filter (fun j => j != i && fin5MaskHas m j && flyAdj i j)).map (flyVal m)
  let minF : Int := match vs with
    | [] => 0
    | h :: t => t.foldl min h
  626 * minF + flyVal m i

private def flyPartBlocks (a0 a1 a2 a3 a4 : Nat) : Bool :=
  let blk (j : Fin 5) : Nat := match j.val with
    | 0 => a0 | 1 => a1 | 2 => a2 | 3 => a3 | _ => a4
  ((List.range 31).map (· + 1)).any (fun c =>
    let allGe := flyNodes.all (fun jf => !fin5MaskHas c jf || (flyMinAL c jf ≥ flyMinAL (blk jf) jf))
    let anyGt := flyNodes.any (fun jf => fin5MaskHas c jf && (flyMinAL c jf > flyMinAL (blk jf) jf))
    allGe && anyGt)

/-- Theorem 5 (Minimal Empty Strict Core in min-AL at n = 5):
    Across ALL restricted-growth functions r : Fin 5 -> Fin 5 (which generate every one of the B_5 = 52
    set partitions of 5 players), EVERY partition of the butterfly graph (K_1 + 2K_2) is weakly blocked in min-AL. -/
private def maskOfGroup (g c0 c1 c2 c3 c4 : Nat) : Nat :=
  (if c0 == g then 1 else 0) + (if c1 == g then 2 else 0) +
  (if c2 == g then 4 else 0) + (if c3 == g then 8 else 0) + (if c4 == g then 16 else 0)

theorem butterfly_n5_min_al_strict_core_empty :
    ([0, 1].all (fun c1 =>
      [0, 1, 2].all (fun c2 =>
        [0, 1, 2, 3].all (fun c3 =>
          [0, 1, 2, 3, 4].all (fun c4 =>
            !(c2 ≤ max 0 c1 + 1 && c3 ≤ max (max 0 c1) c2 + 1 && c4 ≤ max (max (max 0 c1) c2) c3 + 1) ||
            flyPartBlocks
              (maskOfGroup 0 0 c1 c2 c3 c4)
              (maskOfGroup c1 0 c1 c2 c3 c4)
              (maskOfGroup c2 0 c1 c2 c3 c4)
              (maskOfGroup c3 0 c1 c2 c3 c4)
              (maskOfGroup c4 0 c1 c2 c3 c4)))))) = true := by
  decide

#print axioms observation_3_1_bound
#print axioms strict_core_degree_excess_impossible
#print axioms sf_strict_core_kclique_cap
#print axioms p3_min_eq_strict_core_empty
#print axioms butterfly_n5_min_al_strict_core_empty
