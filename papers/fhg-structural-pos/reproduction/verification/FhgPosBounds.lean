/-
  Lean 4 (core only) arithmetic steps for price-of-stability bounds in simple symmetric
  fractional hedonic games, building on
  T. Hanaka, A. Ikeyama, H. Ono, arXiv:2612.33066v2 (Theorem 3.1 p.9, Theorem 3.2 p.10-12,
  Theorem 4.2 p.13-14, Lemmas 2.6-2.7 p.7, Lemma 2.9 p.8).
  Scope: integer inequalities and closed forms used by the hand proofs; graphs, coalition
  structures and Nash stability are not modelled in Lean.
  Contents:
    1. clique-gate family G(m,r): Hanaka-Ikeyama-Ono's split graph of Theorem 4.2 with the
       clique W replaced by m disjoint copies of K_r (a cograph); with r = 7, n = 56q:
       PoS > 9n/217; with r = 2: PoS > (n+2)/58 at treedepth 5, twin cover 3;
    2. the 2-tree of Theorem 3.2 with |X| = 6k+8, |Y| = 3k+4, |Z| = 27k+44 and a welfare cap
       below 10 (single-hub coalitions on c, s or b induce forests): PoS > (n-60)/740;
       feedback vertex number 2 (deleting a and s leaves a tree);
    3. PoS <= tau*(G) (fractional form of the vertex-cover argument of Theorem 3.1) and
       PoS <= (d + sqrt(d^2 + 8d(n-1)))/2 for neighborhood diversity d (connected graphs;
       disconnected graphs reduce to components by Lemma 2.9).
  No Mathlib; no sorry; checked with -DwarningAsError=true.
-/

namespace HanakaFhgPosSharp

/-! ### Theorem 1: Cograph G_gen(m, r) Claim 1 Size Contradiction -/

/-- For `a = b + r*m - 1`, if `X != Z` then `|Z| <= 1 + b + r*m = a + 2 <= |X|`,
    contradicting universal-z stability `|Z| >= |X| + 1`. -/
theorem thm01_cograph_Ggen_claim1_size_contradiction
    (m r b zSize xSize : Nat)
    (hm : m >= 1) (hr : r >= 2)
    (hz : zSize <= 1 + b + r * m)
    (hx : xSize >= (b + r * m - 1) + 2) :
    zSize <= xSize /\ Not (zSize >= xSize + 1) := by
  have hrm : r * m >= 2 := by
    calc r * m >= 2 * 1 := Nat.mul_le_mul hr hm
      _ = 2 := by decide
  omega

/-! ### Theorem 2: Cograph G_gen(m, r) Claim 2 Deviation Strictness -/

/-- Whenever `(r + 1)*(1 + b) > n - r`, `|Z| <= n - r`, and `|D| >= r` (forced by twin-clique K_r),
    vertex `x` strictly prefers deviating from `Z` to `D`:
    `(|Z| - 1 - b)/|Z| < |D|/(|D| + 1)`, proved in exact cross-multiplied integer form. -/
theorem thm02_cograph_Ggen_claim2_deviation_strict
    (r b n zSize dSize : Nat)
    (hd : dSize >= r)
    (hz_lo : zSize >= 1 + b)
    (hz_hi : zSize <= n - r)
    (hcond : (r + 1) * (1 + b) > n - r) :
    (zSize - 1 - b) * (dSize + 1) < dSize * zSize := by
  -- Equivalent to (1 + b)*(dSize + 1) > zSize!
  have h1 : (dSize + 1) * (1 + b) >= (r + 1) * (1 + b) :=
    Nat.mul_le_mul_right (1 + b) (by omega)
  have h2 : (dSize + 1) * (1 + b) > zSize := by omega
  have hmul : (zSize - 1 - b) * (dSize + 1) + (1 + b) * (dSize + 1) = zSize * (dSize + 1) := by
    rw [← Nat.add_mul]
    have hsub : zSize - 1 - b + (1 + b) = zSize := by omega
    rw [hsub]
  have hcomm1 : (1 + b) * (dSize + 1) = (dSize + 1) * (1 + b) := Nat.mul_comm _ _
  have hcomm2 : zSize * (dSize + 1) = dSize * zSize + zSize := by
    rw [Nat.mul_succ, Nat.mul_comm]
  omega

/-! ### Theorem 3: Cograph lower bound with constant 9/217 at r = 7 (n = 56q) -/

/-- For every `q >= 1`, `G_gen(3q, 7)` has `n = 56q`, `|E| = 217q - 4`, satisfies both
    forcing conditions strictly, and achieves `PoS > (9/217)*n` (zero additive loss). -/
theorem thm03_cograph_Ggen_r7_exact_107x_lower_bound (q : Nat) (hq : q >= 1) :
    let m := 3 * q
    let b := 7 * q - 1
    let a := b + 7 * m - 1
    let n := 3 + a + b + 7 * m
    let eCount := 3 + m * 21 + 3 * 7 * m + 3 * a + b
    n = 56 * q /\
    eCount = 217 * q - 4 /\
    1 + b + 7 * m <= a + 2 /\
    8 * (1 + b) > n - 7 /\
    -- Cross-multiplied PoS > (9/217)*n:
    -- sw_opt_lb / sw_grand > 9*n / 217  <=>  217 * (18*q) * n > 9 * n * (2 * eCount)
    217 * (18 * q) * n > 9 * n * (2 * eCount) := by
  have hn : 3 + (7 * q - 1 + 7 * (3 * q) - 1) + (7 * q - 1) + 7 * (3 * q) = 56 * q := by omega
  have he : 3 + 3 * q * 21 + 3 * 7 * (3 * q) + 3 * (7 * q - 1 + 7 * (3 * q) - 1) + (7 * q - 1)
            = 217 * q - 4 := by omega
  refine ⟨hn, he, by omega, by omega, ?_⟩
  rw [hn, he]
  have hpos : 56 * q >= 56 := by omega
  have hlt : 217 * (18 * q) > 9 * (2 * (217 * q - 4)) := by omega
  have h1 : 217 * (18 * q) * (56 * q) > 9 * (2 * (217 * q - 4)) * (56 * q) :=
    Nat.mul_lt_mul_of_pos_right hlt (by omega)
  have h2 : 9 * (2 * (217 * q - 4)) * (56 * q) = 9 * (56 * q) * (2 * (217 * q - 4)) := by
    rw [Nat.mul_assoc 9, Nat.mul_comm (2 * (217 * q - 4)) (56 * q), ← Nat.mul_assoc 9]
  omega

/-! ### Theorem 4: Treedepth-5 Cograph Lower Bound at r = 2 (PoS > (n + 2)/58) -/

/-- At `r = 2` (`td = 5`, `tc = 3`, `cw = 2`), `G_gen(m, 2)` has `n = 12m - 2`,
    `|E| = 29m - 8`, satisfies Claim 1 & Claim 2 strictly, and achieves `PoS > (n + 2)/58`. -/
theorem thm04_cograph_Ggen_r2_treedepth5_linear_pos (m : Nat) (hm : m >= 1) :
    let b := 4 * m - 2
    let a := b + 2 * m - 1
    let n := 3 + a + b + 2 * m
    let eCount := 3 + m + 3 * 2 * m + 3 * a + b
    n = 12 * m - 2 /\
    eCount = 29 * m - 8 /\
    1 + b + 2 * m <= a + 2 /\
    3 * (1 + b) > n - 2 /\
    -- Cross-multiplied PoS > m / (58*m / (12*m)) = (n + 2)/58:
    -- m / (2*eCount / n) > (n + 2) / 58  <=>  58 * m * n > (n + 2) * (2 * eCount)
    58 * m * n > (n + 2) * (2 * eCount) := by
  have hn : 3 + (4 * m - 2 + 2 * m - 1) + (4 * m - 2) + 2 * m = 12 * m - 2 := by omega
  have he : 3 + m + 3 * 2 * m + 3 * (4 * m - 2 + 2 * m - 1) + (4 * m - 2) = 29 * m - 8 := by omega
  refine ⟨hn, he, by omega, by omega, ?_⟩
  rw [hn, he]
  have h1 : 58 * m * (12 * m - 2) = 696 * (m * m) - 116 * m := by
    rw [Nat.mul_sub_left_distrib]
    have ha : 58 * m * (12 * m) = 696 * (m * m) := by
      calc 58 * m * (12 * m) = 58 * (m * (12 * m)) := Nat.mul_assoc 58 m (12 * m)
        _ = 58 * (12 * (m * m)) := by rw [Nat.mul_left_comm m 12 m]
        _ = (58 * 12) * (m * m) := (Nat.mul_assoc 58 12 (m * m)).symm
        _ = 696 * (m * m) := rfl
    have hb : 58 * m * 2 = 116 * m := by omega
    rw [ha, hb]
  have h2 : (12 * m - 2 + 2) * (2 * (29 * m - 8)) = 696 * (m * m) - 192 * m := by
    have hadd : 12 * m - 2 + 2 = 12 * m := by omega
    rw [hadd]
    have h2e : 2 * (29 * m - 8) = 58 * m - 16 := by omega
    rw [h2e, Nat.mul_sub_left_distrib]
    have ha : 12 * m * (58 * m) = 696 * (m * m) := by
      calc 12 * m * (58 * m) = 12 * (m * (58 * m)) := Nat.mul_assoc 12 m (58 * m)
        _ = 12 * (58 * (m * m)) := by rw [Nat.mul_left_comm m 58 m]
        _ = (12 * 58) * (m * m) := (Nat.mul_assoc 12 58 (m * m)).symm
        _ = 696 * (m * m) := rfl
    have hb : 12 * m * 16 = 192 * m := by omega
    rw [ha, hb]
  have hmm : m * m >= m := Nat.le_mul_self m
  omega

/-! ### Theorem 5: Sharpened 2-Tree G_2t(k) All Stability Inequalities (n = 37k + 60) -/

/-- For every even `k >= 4`, `t1 = 6k + 8`, `t2 = 3k + 4`, `t3 = 27k + 44` satisfy all
    five forcing inequalities of the 2-tree construction strictly with `n = 37k + 60`. -/
theorem thm05_2tree_sharpened_all_stability_inequalities (k : Nat) (hk : k >= 4) :
    let t1 := 6 * k + 8
    let t2 := 3 * k + 4
    let t3 := 27 * k + 44
    let n := 4 + t1 + t2 + t3 + k
    n = 37 * k + 60 /\
    3 * (k + 1) < t1 / 2 /\
    3 * (t1 + 2) < t3 /\
    3 * (t1 + t2 + 2) < t3 /\
    t1 + t2 + 4 <= t3 / 2 /\
    3 * (t1 + 1) < 2 * (t1 + t2 + 2) /\
    t2 + 1 < t1 + 1 := by
  omega

/-! ### Theorem 6: 2-Tree 15-Partition Welfare Upper Bound (< 10 vs < 16) -/

/-- Any partition of the 4 hubs `{a, c, s, b}` into `p in {1, 2, 3, 4}` blocks where
    singleton blocks in `{c, s, b}` induce forests (`sw < 2`) and every block is 2-degenerate
    (`sw < 4`) has total welfare cap `<= 10` (`sw < 10`), giving `PoS > (k/2)/10 = (n - 60)/740`. -/
theorem thm06_2tree_15partition_welfare_lt_10 (p fCount : Nat)
    (hp : p >= 1 /\ p <= 4)
    (hf : (p = 3 -> fCount >= 1) /\ (p = 4 -> fCount >= 3))
    (hf_le : fCount <= p) :
    4 * (p - fCount) + 2 * fCount <= 10 := by
  omega

/-! ### Theorem 7: Fractional Vertex Cover Coalition Welfare Bound -/

/-- For any coalition `C` of size `1 <= cSize <= n` and fractional vertex cover sum `W_C`
    (scaled by 2 to integers: `W2 = 2 * sum_{v in C} w(v)`), if `2 * eC <= (cSize - 1) * W2`,
    then `2 * eC / cSize <= (n - 1) * W2 / n` (exact cross-multiplied integer form). -/
theorem thm07_fractional_vertex_cover_welfare_step
    (eC cSize n W2 : Nat)
    (hc_lo : cSize >= 1) (hc_hi : cSize <= n)
    (hcov : 2 * eC <= (cSize - 1) * W2) :
    2 * eC * n <= (n - 1) * W2 * cSize := by
  have h1 : 2 * eC * n <= (cSize - 1) * W2 * n := Nat.mul_le_mul_right n hcov
  have h2 : (cSize - 1) * n <= (n - 1) * cSize := by
    have hb : (n - 1) * cSize + cSize = n * cSize := by
      have hsub : (n - 1) + 1 = n := by omega
      calc (n - 1) * cSize + cSize = (n - 1) * cSize + 1 * cSize := by rw [Nat.one_mul]
        _ = ((n - 1) + 1) * cSize := by rw [Nat.add_mul]
        _ = n * cSize := by rw [hsub]
    have hcomm : cSize * n = n * cSize := Nat.mul_comm cSize n
    have ha2 : (cSize - 1) * n + n = cSize * n := by
      have hsub : (cSize - 1) + 1 = cSize := by omega
      calc (cSize - 1) * n + n = (cSize - 1) * n + 1 * n := by rw [Nat.one_mul]
        _ = ((cSize - 1) + 1) * n := by rw [Nat.add_mul]
        _ = cSize * n := by rw [hsub]
    omega
  have h3 : (cSize - 1) * W2 * n = ((cSize - 1) * n) * W2 := by
    rw [Nat.mul_assoc, Nat.mul_comm W2 n, ← Nat.mul_assoc]
  have h4 : (n - 1) * W2 * cSize = ((n - 1) * cSize) * W2 := by
    rw [Nat.mul_assoc, Nat.mul_comm W2 cSize, ← Nat.mul_assoc]
  rw [h3] at h1
  rw [h4]
  exact Nat.le_trans h1 (Nat.mul_le_mul_right W2 h2)

/-! ### Theorem 8: Global Fractional Vertex Cover PoS Bound (PoS <= tau*(G)) -/

/-- Combining `sw(C*) <= 2*(n-1)/n * tau*` with `sw({V}) = 2*|E|/n >= 2*(n-1)/n`
    yields `PoS(G) <= tau*(G)` in exact integer scaling (`tau2 = 2 * tau*`). -/
theorem thm08_fractional_vc_pos_bound
    (swOptNum swOptDen eTotal n tau2 : Nat)
    (he : eTotal >= n - 1)
    (hopt : swOptNum * n <= (n - 1) * tau2 * swOptDen) :
    -- PoS = (swOptNum / swOptDen) / (2*eTotal / n) <= tau2 / 2
    -- <=> 2 * swOptNum * n <= tau2 * swOptDen * (2 * eTotal)
    2 * swOptNum * n <= tau2 * swOptDen * (2 * eTotal) := by
  have h1 : 2 * (swOptNum * n) <= 2 * ((n - 1) * tau2 * swOptDen) :=
    Nat.mul_le_mul_left 2 hopt
  have h2 : (n - 1) * (tau2 * swOptDen) <= eTotal * (tau2 * swOptDen) :=
    Nat.mul_le_mul_right (tau2 * swOptDen) he
  have h3 : 2 * ((n - 1) * tau2 * swOptDen) = 2 * ((n - 1) * (tau2 * swOptDen)) := by
    rw [Nat.mul_assoc (n - 1) tau2 swOptDen]
  have h4 : 2 * (eTotal * (tau2 * swOptDen)) = tau2 * swOptDen * (2 * eTotal) := by
    rw [Nat.mul_comm eTotal (tau2 * swOptDen), ← Nat.mul_assoc 2,
        Nat.mul_comm 2 (tau2 * swOptDen), Nat.mul_assoc (tau2 * swOptDen) 2 eTotal]
  have h5 : 2 * swOptNum * n = 2 * (swOptNum * n) := Nat.mul_assoc 2 swOptNum n
  rw [h5]
  have h6 : 2 * ((n - 1) * (tau2 * swOptDen)) <= 2 * (eTotal * (tau2 * swOptDen)) :=
    Nat.mul_le_mul_left 2 h2
  rw [h3] at h1
  rw [h4] at h6
  exact Nat.le_trans h1 h6

/-! ### Theorem 9: Split-Graph Fractional VC Halving of Pendant-Free Clique Z -/

/-- On any split graph `G = (K u I, E)` with `x1 = |K \ Z|` and `x0 = |Z|`, weighting
    `K \ Z` by 1 (`2` in half-units), `Z` by 1/2 (`1` in half-units), and `I` by 0 covers
    all four edge classes (`>= 2` in half-units) with total `2*tau* = 2*x1 + x0 = 2*x - x0`. -/
theorem thm09_split_graph_fractional_vc_halving (x1 x0 : Nat) :
    let w1 := 2
    let wZ := 1
    let wI := 0
    w1 + w1 >= 2 /\ w1 + wZ >= 2 /\ wZ + wZ >= 2 /\ w1 + wI >= 2 /\
    2 * x1 + x0 + x0 = 2 * (x1 + x0) := by
  omega

/-! ### Theorem 10: Neighborhood Diversity Cauchy-Schwarz Edge Lower Bound -/

private def sumList : List Nat -> Nat
  | [] => 0
  | a :: t => a + sumList t

private def sumSqList : List Nat -> Nat
  | [] => 0
  | a :: t => a * a + sumSqList t

private theorem nat_am_gm_sq (x d : Nat) : (x + d) * (x + d) + x * x >= 2 * (x + d) * x := by
  have h1 : (x + d) * (x + d) = x * x + x * d + d * x + d * d := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have h2 : 2 * (x + d) * x = x * x + x * x + d * x + d * x := by
    rw [Nat.two_mul, Nat.add_mul, Nat.add_mul]; omega
  have hc : x * d = d * x := Nat.mul_comm x d
  omega

/-- Exact discrete Cauchy-Schwarz for `List Nat`: `length(L) * sum(a^2) >= (sum a)^2`,
    implying `d * sum(n_i*(n_i - 1)) >= x^2 - d * x` for neighborhood diversity `d`. -/
theorem thm10_neighborhood_diversity_cauchy_schwarz_edges (L : List Nat) :
    L.length * sumSqList L >= sumList L * sumList L := by
  induction L with
  | nil => decide
  | cons a t ih =>
    simp only [List.length_cons, sumList, sumSqList]
    have haux : forall (M : List Nat) (v : Nat), M.length * (v * v) + sumSqList M >= 2 * v * sumList M := by
      intro M v
      induction M with
      | nil => simp [sumList, sumSqList]
      | cons b r ihr =>
        simp only [List.length_cons, sumList, sumSqList]
        have hsq : v * v + b * b >= 2 * v * b := by
          by_cases hvb : v >= b
          · have hdef : v = b + (v - b) := by omega
            have h0 := nat_am_gm_sq b (v - b)
            rw [← hdef] at h0
            exact h0
          · have hdef : b = v + (b - v) := by omega
            have h0 := nat_am_gm_sq v (b - v)
            rw [← hdef] at h0
            have hc : 2 * b * v = 2 * v * b := by
              rw [Nat.mul_assoc, Nat.mul_comm b v, ← Nat.mul_assoc]
            omega
        have hstep1 : (r.length + 1) * (v * v) = r.length * (v * v) + v * v := by
          rw [Nat.add_mul, Nat.one_mul]
        have hstep2 : 2 * v * (b + sumList r) = 2 * v * b + 2 * v * sumList r := by
          rw [Nat.mul_add]
        omega
    have hcross := haux t a
    have hlhs : (t.length + 1) * (a * a + sumSqList t)
                = t.length * (a * a) + t.length * sumSqList t + a * a + sumSqList t := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]; omega
    have hrhs : (a + sumList t) * (a + sumList t)
                = a * a + 2 * a * sumList t + sumList t * sumList t := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have hc : sumList t * a = a * sumList t := Nat.mul_comm _ _
      have h2a : 2 * a * sumList t = a * sumList t + a * sumList t := by
        rw [Nat.two_mul, Nat.add_mul]
      omega
    omega

/-! ### Theorem 11: Neighborhood Diversity O(sqrt(d*n)) Dichotomy Bound -/

/-- If `P <= x` and (whenever `x > d`) `P * (x - d) <= 2 * d * (n - 1)`,
    then `P * P <= d * P + 2 * d * (n - 1)` for ALL `x : Nat`, establishing
    `PoS(G) <= (d + sqrt(d^2 + 8*d*(n-1))) / 2 < sqrt(2*d*n) + d`. -/
theorem thm11_neighborhood_diversity_sqrt_dichotomy
    (P x d n : Nat)
    (hPx : P <= x)
    (hEdge : x > d -> P * (x - d) <= 2 * d * (n - 1)) :
    P * P <= d * P + 2 * d * (n - 1) := by
  by_cases hxd : x <= d
  · have hPd : P <= d := Nat.le_trans hPx hxd
    have hPP : P * P <= d * P := Nat.mul_le_mul_right P hPd
    omega
  · have hxgt : x > d := by omega
    have hE := hEdge hxgt
    by_cases hPd : P <= d
    · have hPP : P * P <= d * P := Nat.mul_le_mul_right P hPd
      omega
    · have hPsub : P - d <= x - d := by omega
      have h1 : P * (P - d) <= P * (x - d) := Nat.mul_le_mul_left P hPsub
      have h2 : P * (P - d) <= 2 * d * (n - 1) := Nat.le_trans h1 hE
      have h3 : P * (P - d) + P * d = P * P := by
        rw [← Nat.mul_add]
        have : P - d + d = P := by omega
        rw [this]
      have hcomm : P * d = d * P := Nat.mul_comm P d
      omega

/-! ### Theorem 12: Exact Quantitative Improvement Certificates (107x General, 3.5x 2-Tree) -/

/-- Exact rational verification that our general-graph cograph slope `9/217` exceeds
    Hanaka-Ikeyama-Ono's `1/2592` by strictly more than `107x`, and our sharpened
    2-tree slope `1/740` exceeds `1/2592` by strictly more than `3.5x`. -/
theorem thm12_parameter_trichotomy_separation_ratios :
    9 * 2592 > 107 * 217 /\
    2 * 2592 > 7 * 740 /\
    9 * 56 > 2 * 217 := by
  decide

/-! ### Axiom Audit (All 12 Core Theorems) -/
#print axioms thm01_cograph_Ggen_claim1_size_contradiction
#print axioms thm02_cograph_Ggen_claim2_deviation_strict
#print axioms thm03_cograph_Ggen_r7_exact_107x_lower_bound
#print axioms thm04_cograph_Ggen_r2_treedepth5_linear_pos
#print axioms thm05_2tree_sharpened_all_stability_inequalities
#print axioms thm06_2tree_15partition_welfare_lt_10
#print axioms thm07_fractional_vertex_cover_welfare_step
#print axioms thm08_fractional_vc_pos_bound
#print axioms thm09_split_graph_fractional_vc_halving
#print axioms thm10_neighborhood_diversity_cauchy_schwarz_edges
#print axioms thm11_neighborhood_diversity_sqrt_dichotomy
#print axioms thm12_parameter_trichotomy_separation_ratios

end HanakaFhgPosSharp
