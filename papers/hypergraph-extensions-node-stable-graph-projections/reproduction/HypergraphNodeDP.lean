/-
  Arithmetic lemmas used by the hypergraph extensions of arXiv:2611.33672v1
  (Aden-Ali, Sealfon, Smith, Steinke, Ullman), footnote 1, p. 2.
  These are inequalities over Nat/Int only; the hypergraph and privacy arguments
  themselves are not formalized here.
-/

namespace HypergraphNodeDP

/-- Sum of a list of natural numbers. -/
def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

/-- Sum of squares of a list of natural numbers. -/
def listSumSq : List Nat → Nat
  | [] => 0
  | x :: xs => x * x + listSumSq xs

/-- Geometric sum: sum_{j=0}^{t-1} E^j. -/
def geomSum (E : Nat) : Nat → Nat
  | 0 => 0
  | t + 1 => 1 + E * geomSum E t

/-- Signed alternating geometric sum: sum_{j=0}^{L} (-1)^j * (r - 1)^j over Int. -/
def altGeomSum (r : Nat) : Nat → Int
  | 0 => 1
  | L + 1 =>
    let sign : Int := if (L + 1) % 2 == 0 then 1 else -1
    altGeomSum r L + sign * ((r - 1 : Nat) : Int) ^ (L + 1)

/-- Theorem 1: Linear rank-r hypergraph concurrent-composition sparsity bound:
    if at most D_hat hyperedges incident to v* are accepted and each has at most
    r - 1 vertices outside {v*}, total differing counter updates <= (r - 1) * D_hat. -/
theorem thm01_linear_hypergraph_sparsity (r D_hat accepted total_updates : Nat)
    (hacc : accepted ≤ D_hat) (hupd : total_updates ≤ accepted * (r - 1)) :
    total_updates ≤ (r - 1) * D_hat := by
  have h1 : accepted * (r - 1) ≤ D_hat * (r - 1) := Nat.mul_le_mul_right (r - 1) hacc
  rw [Nat.mul_comm D_hat (r - 1)] at h1
  exact Nat.le_trans hupd h1

/-- Theorem 2: Exact factor-r maximality of Algorithm 1-H on rank-r hypergraphs:
    for any D-bounded subhypergraph E* and output E_tilde, if
    |E* \ E_tilde| <= r * |E_tilde \ E*| and r >= 1, then |E*| <= r * |E_tilde|. -/
theorem thm02_hypergraph_approx_factor (r e_inter e_star_only e_tilde_only : Nat)
    (hr : 1 ≤ r) (hinc : e_star_only ≤ r * e_tilde_only) :
    e_inter + e_star_only ≤ r * (e_inter + e_tilde_only) := by
  have h1 : e_inter ≤ r * e_inter := by
    calc
      e_inter = 1 * e_inter := by simp
      _ ≤ r * e_inter := Nat.mul_le_mul_right e_inter hr
  rw [Nat.mul_add]
  grind

/-- Theorem 3: Exact quadratic privacy-budget split for Theorem 1's closed-form
    per-counter parameter eps_tilde: if 8*(r-1)*D*L*et^2 <= eps^2 and
    8*(r-1)*B*L*et <= eps^2, then 4*(r-1)*(D*et + B)*L*et <= eps^2. -/
theorem thm03_quad_privacy_budget_split (r D B L et eps : Nat)
    (h1 : 8 * (r - 1) * D * L * (et * et) ≤ eps * eps)
    (h2 : 8 * (r - 1) * B * L * et ≤ eps * eps) :
    4 * (r - 1) * (D * et + B) * L * et ≤ eps * eps := by
  have hexp : 2 * (4 * (r - 1) * (D * et + B) * L * et) =
      8 * (r - 1) * D * L * (et * et) + 8 * (r - 1) * B * L * et := by
    grind
  grind

/-- Theorem 4: Exact D-boundedness of every single-petal sunflower H_{i}:
    D - c background edges plus c petal edges equals D whenever c <= D. -/
theorem thm04_sunflower_base_degree (D c : Nat) (hc : c ≤ D) :
    (D - c) + c = D :=
  Nat.sub_add_cancel hc

/-- Theorem 5: Exact deterministic event-counting bound on the K-petal sunflower H_K:
    if M >= 1 petals simultaneously satisfy the full-retention event E_i together
    with all D - c background edges inside a D_hat-bounded output, then
    M * c <= D_hat - D + c. -/
theorem thm05_sunflower_event_counting (D D_hat c M : Nat)
    (hc : c ≤ D) (hD : D ≤ D_hat) (hdeg : (D - c) + M * c ≤ D_hat) :
    M * c ≤ D_hat - D + c := by
  grind

/-- Theorem 6: Exact integer pigeonhole averaging over a nonempty list:
    if listSum xs <= B and xs is nonempty, there exists p in xs with
    xs.length * p <= B. -/
theorem thm06_sunflower_pigeonhole_min :
    ∀ (xs : List Nat) (B : Nat), xs ≠ [] → listSum xs ≤ B →
      ∃ p, p ∈ xs ∧ xs.length * p ≤ B
  | [], _, hne, _ => False.elim (hne rfl)
  | [x], B, _, hsum =>
    ⟨x, List.Mem.head [], by simpa [listSum] using hsum⟩
  | x :: y :: ys, B, _, hsum => by
    have ih := thm06_sunflower_pigeonhole_min (y :: ys) (listSum (y :: ys))
      (by simp) (Nat.le_refl _)
    rcases ih with ⟨p, hp_mem, hp_le⟩
    by_cases hxp : x ≤ p
    · refine ⟨x, List.Mem.head _, ?_⟩
      have hmul : (y :: ys).length * x ≤ (y :: ys).length * p :=
        Nat.mul_le_mul_left _ hxp
      have hlen : (x :: y :: ys).length * x = x + (y :: ys).length * x := by
        simp [Nat.succ_mul]
        grind
      have hsum' : x + listSum (y :: ys) ≤ B := by simpa [listSum] using hsum
      grind
    · refine ⟨p, List.Mem.tail x hp_mem, ?_⟩
      have hlen : (x :: y :: ys).length * p = p + (y :: ys).length * p := by
        simp [Nat.succ_mul]
        grind
      have hsum' : x + listSum (y :: ys) ≤ B := by simpa [listSum] using hsum
      grind

/-- Theorem 7: Exact inductive t-step group-privacy chain:
    if P(m) <= E * P(m + 1) + Delta for every m < t, then
    P(0) <= E^t * P(t) + Delta * geomSum E t. -/
theorem thm07_group_privacy_chain (E Delta : Nat) (P : Nat → Nat) :
    ∀ t : Nat, (∀ m, m < t → P m ≤ E * P (m + 1) + Delta) →
      P 0 ≤ E ^ t * P t + Delta * geomSum E t
  | 0, _ => by simp [geomSum]
  | t + 1, hstep => by
    have ih := thm07_group_privacy_chain E Delta (fun m => P (m + 1)) t
      (fun m hm => hstep (m + 1) (Nat.succ_lt_succ hm))
    have h0 : P 0 ≤ E * P 1 + Delta := hstep 0 (Nat.zero_lt_succ t)
    have h1 : E * P 1 ≤ E * (E ^ t * P (t + 1) + Delta * geomSum E t) :=
      Nat.mul_le_mul_left E ih
    have hexp : E ^ (t + 1) * P (t + 1) = E * (E ^ t * P (t + 1)) := by
      rw [Nat.pow_succ]
      grind
    have hgeom : Delta * geomSum E (t + 1) = Delta + E * (Delta * geomSum E t) := by
      simp only [geomSum]
      grind
    rw [Nat.mul_add] at h1
    grind

/-- Theorem 8: Core Theorem 2 additive-slack lower bound:
    from 1 <= 2 * (D_hat - D + c) / (c * K) + 1/4 (integer-scaled:
    4 * c * K <= 8 * (D_hat - D + c) + c * K), deduce
    (3 * K - 8) * c <= 8 * (D_hat - D) for all K >= 3. -/
theorem thm08_slack_lower_bound_core (D D_hat c K : Nat) (hK : 3 ≤ K)
    (hgp : 4 * c * K ≤ 8 * (D_hat - D + c) + c * K) :
    (3 * K - 8) * c ≤ 8 * (D_hat - D) := by
  have hmul : (3 * K - 8) * c + 8 * c = 3 * (K * c) := by
    have h8 : 8 ≤ 3 * K := by grind
    rw [← Nat.add_mul, Nat.sub_add_cancel h8]
    grind
  have h4 : 4 * c * K = 4 * (K * c) := by grind
  have hcomm : c * K = K * c := Nat.mul_comm c K
  grind

/-- Theorem 9: Unrestricted hypergraph multiplicative blowup (c = D):
    when c = D and 8 * (D_hat - D) >= (3 * K - 8) * D with K >= 4 * q,
    we obtain 2 * D_hat >= 3 * q * D (multiplicative Ω(D / eps) blowup). -/
theorem thm09_unrestricted_hypergraph_blowup (D D_hat K q : Nat)
    (hD : D ≤ D_hat) (hK : 4 * q ≤ K) (hK3 : 3 ≤ K)
    (hbound : (3 * K - 8) * D ≤ 8 * (D_hat - D)) :
    3 * q * D ≤ 2 * D_hat := by
  have h1 : (3 * K - 8) * D + 8 * D = 3 * K * D := by
    have h8 : 8 ≤ 3 * K := by grind
    rw [← Nat.add_mul, Nat.sub_add_cancel h8]
  have h2 : 8 * (D_hat - D) + 8 * D = 8 * D_hat := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hD]
  have h3 : 12 * q * D ≤ 3 * K * D := by
    have h12 : 12 * q ≤ 3 * K := by grind
    exact Nat.mul_le_mul_right D h12
  have h12 : 12 * q * D = 4 * (3 * q * D) := by grind
  grind

/-- Theorem 10: Exact signed alternating geometric sum identity over Int:
    for all r >= 2 and all L : Nat,
    r * altGeomSum r L = 1 + (-1)^L * (r - 1)^(L + 1). -/
theorem thm10_alternating_geometric_identity (r : Nat) (hr : 2 ≤ r) :
    ∀ L : Nat,
      (r : Int) * altGeomSum r L =
        1 + (if L % 2 == 0 then (1 : Int) else -1) * ((r - 1 : Nat) : Int) ^ (L + 1)
  | 0 => by
    simp only [altGeomSum, Nat.zero_add, Int.pow_one]
    have h0 : (if (0 % 2 == 0) = true then (1 : Int) else -1) = 1 := rfl
    rw [h0]
    grind
  | L + 1 => by
    have ih := thm10_alternating_geometric_identity r hr L
    simp only [altGeomSum]
    have hr1 : ((r - 1 : Nat) : Int) = (r : Int) - 1 := by grind
    have hpow : ((r - 1 : Nat) : Int) ^ (L + 2) =
        ((r - 1 : Nat) : Int) ^ (L + 1) * ((r - 1 : Nat) : Int) := by
      rw [Int.pow_succ]
    by_cases hpar : L % 2 = 0
    · have hpar1 : (L + 1) % 2 = 1 := by grind
      have hb0 : (L % 2 == 0) = true := by simp [hpar]
      have hb1 : ((L + 1) % 2 == 0) = false := by simp [hpar1]
      rw [hb0] at ih
      rw [hb1]
      simp only [↓reduceIte, Bool.false_eq_true] at ih ⊢
      rw [Int.mul_add, ih, hpow, hr1]
      grind
    · have hpar1 : L % 2 = 1 := by grind
      have hpar2 : (L + 1) % 2 = 0 := by grind
      have hb1 : (L % 2 == 0) = false := by simp [hpar1]
      have hb2 : ((L + 1) % 2 == 0) = true := by simp [hpar2]
      rw [hb1] at ih
      rw [hb2]
      simp only [↓reduceIte, Bool.false_eq_true] at ih ⊢
      rw [Int.mul_add, ih, hpow, hr1]
      grind

/-- Theorem 11: Exact lower bound on the magnitude of the hypertree sensitivity
    multiplier for all r >= 3 and L >= 1:
    r * |altGeomSum r L| >= (r - 1)^(L + 1) - 1. -/
theorem thm11_hypertree_sensitivity_magnitude (r L : Nat) (hr : 3 ≤ r) :
    ((r - 1 : Nat) : Int) ^ (L + 1) - 1 ≤ (r : Int) * (altGeomSum r L).natAbs := by
  have hid := thm10_alternating_geometric_identity r (by grind) L
  have hmul_abs : (r : Int) * (altGeomSum r L).natAbs = (r : Int) * altGeomSum r L ∨
      (r : Int) * (altGeomSum r L).natAbs = -((r : Int) * altGeomSum r L) := by
    by_cases hsign : 0 ≤ altGeomSum r L
    · left
      have : ((altGeomSum r L).natAbs : Int) = altGeomSum r L := by grind
      rw [this]
    · right
      have : ((altGeomSum r L).natAbs : Int) = -(altGeomSum r L) := by grind
      rw [this, Int.mul_neg]
  by_cases hpar : L % 2 = 0
  · have hb0 : (L % 2 == 0) = true := by simp [hpar]
    rw [hb0] at hid
    simp only [↓reduceIte, Int.one_mul] at hid
    have hnonneg : 0 ≤ ((r - 1 : Nat) : Int) ^ (L + 1) := by
      have : (0 : Int) ≤ ((r - 1 : Nat) : Int) := by grind
      exact Int.pow_nonneg this
    have hpos_rhs : 0 ≤ (r : Int) * (altGeomSum r L).natAbs :=
      Int.mul_nonneg (by grind) (by grind)
    grind
  · have hpar1 : L % 2 = 1 := by grind
    have hb1 : (L % 2 == 0) = false := by simp [hpar1]
    rw [hb1] at hid
    simp only [Bool.false_eq_true, ↓reduceIte] at hid
    have hge1 : 1 ≤ ((r - 1 : Nat) : Int) ^ (L + 1) := by
      have hbase : (1 : Int) ≤ ((r - 1 : Nat) : Int) := by grind
      clear hid hmul_abs hb1
      induction (L + 1) with
      | zero => simp
      | succ k ihk =>
        rw [Int.pow_succ]
        have : (1 : Int) * 1 ≤ ((r - 1 : Nat) : Int) ^ k * ((r - 1 : Nat) : Int) :=
          Int.mul_le_mul ihk hbase (by grind) (by grind)
        simpa using this
    have hpos_rhs : 0 ≤ (r : Int) * (altGeomSum r L).natAbs :=
      Int.mul_nonneg (by grind) (by grind)
    grind

/-- Theorem 12: Sorted-Greedy (Algorithm 3) strictly violates D-Lipschitzness
    for EVERY r >= 3 and EVERY D >= 1 already at depth L = 2:
    altGeomSum r 2 = 1 - (r - 1) + (r - 1)^2 >= 3, so D * |altGeomSum r 2| >= 3 * D > D. -/
theorem thm12_hypertree_exceeds_D (r D : Nat) (hr : 3 ≤ r) :
    3 * D ≤ D * (altGeomSum r 2).natAbs := by
  have heval : altGeomSum r 2 = 1 + (-1) * ((r - 1 : Nat) : Int) ^ 1 +
      (1 : Int) * ((r - 1 : Nat) : Int) ^ 2 := by
    rfl
  have hge3 : (3 : Int) ≤ altGeomSum r 2 := by
    rw [heval]
    have hr1 : ((r - 1 : Nat) : Int) = (r : Int) - 1 := by grind
    rw [hr1]
    have hsq : ((r : Int) - 1) ^ 2 = (r : Int) * (r : Int) - 2 * (r : Int) + 1 := by grind
    have h1 : ((r : Int) - 1) ^ 1 = (r : Int) - 1 := Int.pow_one _
    rw [hsq, h1]
    have hprod : 3 * (r : Int) ≤ (r : Int) * (r : Int) := by
      have h3 : (3 : Int) ≤ (r : Int) := by grind
      have hpos : (0 : Int) ≤ (r : Int) := by grind
      exact Int.mul_le_mul_of_nonneg_right h3 hpos
    grind
  have hnat : 3 ≤ (altGeomSum r 2).natAbs := by grind
  have hmul : D * 3 ≤ D * (altGeomSum r 2).natAbs := Nat.mul_le_mul_left D hnat
  grind

/-- Theorem 13: Exact r = 3, D = 1 hypertree vertex count n(L) = 2^(L+2) - 1
    and linear-in-n sensitivity bound: 6 * |altGeomSum 3 L| + 2 >= n(L) + 1. -/
theorem thm13_r3_d1_vertex_and_ratio (L : Nat) :
    (2 : Int) ^ (L + 2) ≤ 6 * ((altGeomSum 3 L).natAbs : Int) + 2 := by
  have hmag := thm11_hypertree_sensitivity_magnitude 3 L (by decide)
  have hpow : ((2 : Int) ^ (L + 2)) = 2 * ((2 : Int) ^ (L + 1)) := by
    rw [Int.pow_succ]
    grind
  have h32 : ((3 - 1 : Nat) : Int) = 2 := by decide
  rw [h32] at hmag
  grind

/-- Theorem 14: Exact stretch-1 (D-Lipschitz) stability of the fractional LP
    extension f_tilde_LP on hypergraphs of ANY rank r >= 2:
    if opt' = w_keep + w_drop, w_keep <= opt <= opt', and w_drop <= D,
    then 0 <= opt' - opt <= D. -/
theorem thm14_lp_lipschitz_extension (opt opt' w_keep w_drop D : Int)
    (hsum : opt' = w_keep + w_drop) (hkeep : w_keep ≤ opt)
    (hmon : opt ≤ opt') (hdrop_hi : w_drop ≤ D) :
    0 ≤ opt' - opt ∧ opt' - opt ≤ D := by
  grind

/-- Theorem 15: Exact heterogeneous co-degree L2 convexity bound:
    if every vertex co-degree k_u in xs satisfies k_u <= c, then
    listSumSq xs <= c * listSum xs. -/
theorem thm15_codegree_convexity_l2 (c : Nat) :
    ∀ xs : List Nat, (∀ x, x ∈ xs → x ≤ c) → listSumSq xs ≤ c * listSum xs
  | [], _ => by simp [listSumSq, listSum]
  | x :: xs, hbound => by
    have hx : x ≤ c := hbound x (List.Mem.head xs)
    have ih := thm15_codegree_convexity_l2 c xs (fun y hy => hbound y (List.Mem.tail x hy))
    have hxx : x * x ≤ c * x := Nat.mul_le_mul_right x hx
    simp only [listSumSq, listSum, Nat.mul_add]
    grind

/-- Theorem 16: Direct quantitative separation at r = 3, c = D, K = 5 (eps = 1/8):
    Theorem 2 forces 8 * (D_hat - D) >= 7 * D, hence for every D >= 16,
    8 * (D_hat - D) >= 112 (growing linearly in D), separating unrestricted
    hypergraphs from graphs (c = 1). -/
theorem thm16_graph_vs_hypergraph_separation (D D_hat : Nat) (hD : 16 ≤ D)
    (hgp : 4 * D * 5 ≤ 8 * (D_hat - D + D) + D * 5) :
    7 * D ≤ 8 * (D_hat - D) ∧ 112 ≤ 8 * (D_hat - D) := by
  have hcore := thm08_slack_lower_bound_core D D_hat D 5 (by decide) hgp
  have h35 : 3 * 5 - 8 = 7 := by decide
  rw [h35] at hcore
  grind

#print axioms thm01_linear_hypergraph_sparsity
#print axioms thm02_hypergraph_approx_factor
#print axioms thm03_quad_privacy_budget_split
#print axioms thm04_sunflower_base_degree
#print axioms thm05_sunflower_event_counting
#print axioms thm06_sunflower_pigeonhole_min
#print axioms thm07_group_privacy_chain
#print axioms thm08_slack_lower_bound_core
#print axioms thm09_unrestricted_hypergraph_blowup
#print axioms thm10_alternating_geometric_identity
#print axioms thm11_hypertree_sensitivity_magnitude
#print axioms thm12_hypertree_exceeds_D
#print axioms thm13_r3_d1_vertex_and_ratio
#print axioms thm14_lp_lipschitz_extension
#print axioms thm15_codegree_convexity_l2
#print axioms thm16_graph_vs_hypergraph_separation

end HypergraphNodeDP
