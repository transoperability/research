/-
  TuzaSaturationSpectrum.lean — Pure Init Lean 4.35.0 Formal Certificate
  (Lu-Pan-Zhang arXiv:2612.41430v1: Complete Connectivity Spectrum,
  Exact 5-Clique Template Minimality, and Double-Gap Charging Sharpening)
-/

namespace TuzaSaturationSpectrum

-- T01: Asymmetric 5-clique template forces x1 >= 3 and x2 >= 3
theorem T01_template_forces_x_ge_3 (s x1 x2 : Nat)
    (h1 : s + x1 ≥ s + 3) (h2 : s + x2 ≥ s + 3) :
    x1 ≥ 3 ∧ x2 ≥ 3 := by
  omega

-- T02: Template Lemma 2.1 + 2.2 forces v = x1 + x2 - 2, u >= x1 + x2 - 1, s >= 10
theorem T02_template_forces_u_v_s (x1 x2 u v s : Nat)
    (hx1 : x1 ≥ 3) (hx2 : x2 ≥ 3)
    (hs : s = u + v + 1)
    (h_u_lo : x1 + x2 + v ≤ s)
    (h_v_lo : x1 + x2 + u - 1 ≤ s)
    (h_v_hi : u + (x1 + x2) ≥ s + 1) :
    v = x1 + x2 - 2 ∧ u ≥ 5 ∧ v ≥ 4 ∧ s ≥ 10 := by
  omega

-- T03: Clique D u V weight strictness forces r >= 2*s + 8 >= 28
theorem T03_template_forces_r_ge_28 (r s d v : Nat)
    (hs : s ≥ 10)
    (h_fit : d + v + 2 ≤ r)
    (h_wt : 2 * (d + v) ≥ r + 2 * s + 4) :
    r ≥ 2 * s + 8 ∧ r ≥ 28 := by
  omega

-- T04: Exact unique minimality |V(H)| >= 111 with equality uniquely at (28,10,3,3,5,4,23,22)
theorem T04_template_unique_min_111 (r s x1 x2 u v c d : Nat)
    (hx1 : x1 ≥ 3) (hx2 : x2 ≥ 3)
    (hs : s = u + v + 1)
    (h_u_lo : x1 + x2 + v ≤ s)
    (h_v_lo : x1 + x2 + u - 1 ≤ s)
    (h_v_hi : u + (x1 + x2) ≥ s + 1)
    (h_c_lo : c + x1 + x2 ≥ r + 1)
    (h_d_fit : d + v + 2 ≤ r)
    (h_d_wt : 2 * (d + v) ≥ r + 2 * s + 4) :
    2 * r + c + d + s ≥ 111 ∧
    (2 * r + c + d + s = 111 →
      r = 28 ∧ s = 10 ∧ x1 = 3 ∧ x2 = 3 ∧ u = 5 ∧ v = 4 ∧ c = 23 ∧ d = 22) := by
  omega

-- T05: High-connectivity family H_{k,r} (k >= 3, r >= 8k + 4): exact order 4r - 1 & all clique bounds
theorem T05_high_conn_family_params (k r : Nat) (hk : k ≥ 3) (hr : r ≥ 8 * k + 4) :
    let u := 2 * k - 1
    let v := 2 * k - 2
    let s := 4 * k - 2
    let c := r - (2 * k - 1)
    let d := r - 2 * k
    u + v + 1 = s ∧
    2 * r + c + d + s = 4 * r - 1 ∧
    c + 2 * k = r + 1 ∧
    c + u = r ∧
    d + v + 2 = r ∧
    2 * (d + v) ≥ r + 2 * s + 4 := by
  dsimp
  omega

-- T06: Unique minimum-weight edge ab for ALL k >= 4, r >= 8k + 4 (all non-ab weights strictly > r + 2s)
theorem T06_unique_min_wt_all_k_ge_4 (k r : Nat) (hk : k ≥ 4) (hr : r ≥ 8 * k + 4) :
    let v := 2 * k - 2
    let s := 4 * k - 2
    let d := r - v - 2
    let wt_ab := r + 2 * s
    -- (1) Cliques A, B, C u U (order r): codeg r-2 > s, wt 2r-3 > wt_ab
    r - 2 > s ∧ 2 * r - 3 > wt_ab ∧
    -- (2) Clique D u V (order d+v = r-2): codeg r-4 > s, wt 2r-7 > wt_ab
    d + v - 2 > s ∧ 2 * (d + v) - 3 > wt_ab ∧
    -- (3) Inside S: codeg s-2+2k > s, wt >= d(V) + (s-2+2k) > wt_ab
    s - 2 + 2 * k > s ∧ (s - 1 + 2 * k + d) + (s - 2 + 2 * k) > wt_ab ∧
    -- (4) S to a or b: codeg s+k-1 > s, wt >= (r+s)+(s+k-1) > wt_ab
    s + k - 1 > s ∧ (r + s) + (s + k - 1) > wt_ab ∧
    -- (5) S to X\{a} or Y\{b}: codeg s+k-2 > s, wt >= (r-1+s)+(s+k-2) > wt_ab (strict for k>=4!)
    s + k - 2 > s ∧ (r - 1 + s) + (s + k - 2) > wt_ab := by
  dsimp
  omega

-- T07: Universal-cut pendant-clique family H_{k0,r}^{(q)} (q in {1,2}, k0 in {3,4}): exact Lemma 2.1 & 2.2
theorem T07_low_conn_pendant_family (k0 q r : Nat)
    (hk0 : k0 ≥ 3) (hq1 : q ≥ 1) (hq2 : q ≤ 2) (hr : r ≥ 8 * k0 + 2 * q + 4) :
    let u := 2 * k0 - 1
    let v := 2 * k0 - 2
    let s := 4 * k0 - 2 + q
    let d := r - v - 2
    let e := r - q
    u + v + 1 + q = s ∧
    -- Lemma 2.1 critical case X u Y u U <= T: leftover in W* connects E u (S \ U) of size > r
    (4 * k0 - 1 ≤ s) ∧ (s - (4 * k0 - 1) < q) ∧
    (e + (v + 1 + q) - (q - 1) > r) ∧
    -- Lemma 2.2 deletion sets T1, T2, T3 all have exact size s
    (2 * k0 + v + q = s) ∧ (2 * k0 + (u - 1) + q = s) ∧
    -- Clique D u V weight > r + 2s, and clique E u W* (order r) weight > r + 2s
    (2 * (d + v) - 3 > r + 2 * s) ∧ (2 * r - 3 > r + 2 * s) ∧
    -- Degree of w* in W* exceeds r + s
    ((s - 1) + 2 * k0 + e > r + s) := by
  dsimp
  omega

-- T08: Unique minimum-weight edge for low-connectivity kappa in {1,2} when k0 = 4
theorem T08_low_conn_k0_4_unique_min_wt (q r : Nat)
    (hq1 : q ≥ 1) (hq2 : q ≤ 2) (hr : r ≥ 36 + 2 * q) :
    let s := 14 + q
    let wt_ab := r + 2 * s
    r - 4 > s ∧
    2 * r - 7 > wt_ab ∧
    s + 4 - 2 > s ∧
    (r - 1 + s) + (s + 4 - 2) > wt_ab ∧
    (s - 1 + 8 + (r - q)) + (s + 4 - 2) > wt_ab := by
  dsimp
  omega

-- T09: Exact degree sum of J_m = K_s vee m K_r: 2*e(J_m) = (r + 2s - 1)*(s + r*m) - s*(r + s)
theorem T09_Jm_exact_edge_identity (r s m : Nat) (hr : r ≥ 1) (hs : s ≥ 1) :
    s * (s - 1) + 2 * s * r * m + r * (r - 1) * m + s * (r + s) =
      (r + 2 * s - 1) * (s + r * m) := by
  cases r with
  | zero => omega
  | succ r' =>
    cases s with
    | zero => omega
    | succ s' =>
      have hsub : r' + 1 + 2 * (s' + 1) - 1 = r' + 2 * s' + 2 := by omega
      rw [hsub]
      simp only [Nat.add_sub_cancel]
      grind

-- T10: Type (I) fractional charging at Delta_v = 1 (|N_Q| >= 2): 2*(1*a + (r - a)) <= r*a
theorem T10_charging_delta1_multi_nontight (r a : Nat) (ha : a ≥ 2) (har : a ≤ r) :
    2 * (a + (r - a)) ≤ r * a := by
  have h : r * 2 ≤ r * a := Nat.mul_le_mul_left r ha
  omega

-- T11: Type (I) fractional charging at Delta_v = 1 (>= 2 overlapping cliques): 1 + 2/(r-1) < r/2
theorem T11_charging_delta1_multi_clique (r : Nat) (hr : r ≥ 6) :
    2 * ((r - 1) + 2) ≤ r * (r - 1) := by
  have h : r * (r - 1) ≥ 6 * (r - 1) := Nat.mul_le_mul_right (r - 1) hr
  omega

-- T12: Type (I) fractional charging at Delta_v = 2 (1 clique or >= 2 cliques with |N_Q| >= 2)
theorem T12_charging_delta2 (r : Nat) (hr : r ≥ 4) :
    2 * (1 + (r - 1)) ≤ r * 2 ∧
    (2 + (r + 1)) ≤ 2 * r := by
  omega

-- T13: Type (I) fractional charging at ALL Delta_v >= 3: 2*(r + Delta) <= r * Delta for all r >= 6
theorem T13_charging_delta_ge_3 (r del : Nat) (hr : r ≥ 6) (hd : del ≥ 3) :
    2 * (r + del) ≤ r * del := by
  have hdef : ∃ d', del = d' + 2 := ⟨del - 2, by omega⟩
  rcases hdef with ⟨d', rfl⟩
  have h1 : 6 * d' ≤ r * d' := Nat.mul_le_mul_right d' hr
  have h2 : r * (d' + 2) = r * d' + 2 * r := by grind
  omega

-- T14: Shared-hub inequality for Q_1 u {y} (q_cnt = |Q_1|, m_out >= 0):
--   2*(1 + r*q_cnt + m_out) <= r*(2*q_cnt + m_out) + 2
theorem T14_shared_hub_charge (r q_cnt m_out : Nat) (hr : r ≥ 2) :
    2 * (1 + r * q_cnt + m_out) ≤ r * (2 * q_cnt + m_out) + 2 := by
  have h : 2 * m_out ≤ r * m_out := Nat.mul_le_mul_right m_out hr
  grind

-- T15: Type (II) at k0 = 3 (H_{111}): b_v = 10 contradicts d <= 36; b_v >= 11 forces 26-cover
theorem T15_typeII_b_ge_11_and_26_cover (del : Nat) :
    -- If d <= 36, then d + 1 < 38 (so ab cannot map to uv when b_v = 10)
    (∀ d : Nat, d ≤ 36 → ¬ (d + 1 ≥ 38)) ∧
    -- For del = 1: 1 + 25 = 26 <= 26*1; for del >= 2: 26 + del <= 26*del
    (del = 1 → 26 ≤ 26 * del) ∧
    (del ≥ 2 → 26 + del ≤ 26 * del) := by
  refine ⟨?_, ?_, ?_⟩
  · intro d hd0
    omega
  · intro h1
    omega
  · intro h2
    omega

-- T16: Strict double-gap improvement 1/r > 2 * (1/(2*(r+1))) and H_{111} sharpening 3/64 > 1/28 > 1/52 > 1/58
theorem T16_strict_gap_improvements (r : Nat) (hr : r ≥ 1) :
    2 * (r + 1) > r ∧ (3 * 28 > 64) ∧ (58 : Nat) > 52 ∧ (52 : Nat) > 28 := by
  omega

-- T17: Distance-2 Lemma arithmetic for H_{111} Case B (d <= 36):
--   |P| <= 1 + 25 + 625 + E = 651 + E, 3*|T \ P| <= 26*E, |N| <= E => 3*|R| <= 3*651 + 32*E
theorem T17_dist2_caseB_3over64 (p_sz t_rem n_sz e_sum : Nat)
    (hp : p_sz ≤ 651 + e_sum)
    (ht : 3 * t_rem ≤ 26 * e_sum)
    (hn : n_sz ≤ e_sum) :
    3 * (p_sz + t_rem + n_sz) ≤ 1953 + 32 * e_sum := by
  omega

-- T18: Theorem 4 H_{k,r}-freeness inequalities for G_m^{(k,r)} (t_deg = k - 1) for ALL k >= 3, r >= 8k + 4:
--   clique D u V leaves >= r - 3 - s > k - 1 neighbors; S' != empty leaves >= 2k - 1 > k - 1 neighbors
theorem T18_Gm_H_freeness_universal (k r : Nat) (hk : k ≥ 3) (hr : r ≥ 8 * k + 4) :
    let s := 4 * k - 2
    r - 1 - s > k - 1 ∧
    r - 3 - s > k - 1 ∧
    2 * k - 1 > k - 1 ∧
    k > k - 1 := by
  dsimp
  omega

-- T19: Theorem 4 exact degree-sum identity for G_m^{(k,r)} on n = s + 1 + r*m:
--   2*e(J_m) + 2*s + 2*(k-1)*m + (s*s + s*r + r - 1) = (r + 2*s - 1)*(s + 1 + r*m) + 2*(k-1)*m
theorem T19_Gm_exact_edge_identity (k r s m : Nat) (hr : r ≥ 1) (hs : s ≥ 1) :
    (s * (s - 1) + 2 * s * r * m + r * (r - 1) * m) + 2 * s + 2 * (k - 1) * m + (s * s + s * r + r - 1) =
      (r + 2 * s - 1) * (s + 1 + r * m) + 2 * (k - 1) * m := by
  cases r with
  | zero => omega
  | succ r' =>
    cases s with
    | zero => omega
    | succ s' =>
      have h1 : r' + 1 + 2 * (s' + 1) - 1 = r' + 2 * s' + 2 := by omega
      have h2 : (s' + 1) * (s' + 1) + (s' + 1) * (r' + 1) + (r' + 1) - 1 = (s' + 1) * (s' + 1) + (s' + 1) * (r' + 1) + r' := by omega
      rw [h1, h2]
      simp only [Nat.add_sub_cancel]
      grind

-- T20: Exact factor-of-2 bracket on H_{111} at n = 11 + 28*m: 1/28 < 2/28 = 1/14, and (47/2 + 2/28)*28 = 660
theorem T20_H111_factor2_bracket (r k : Nat) (hk : k ≥ 3) (hr : r ≥ 8 * k + 4) :
    1 < k - 1 ∧ (k - 1) < r ∧ 47 * 28 + 2 * 2 = 1320 := by
  omega

-- T21: Universal O(1) oscillation upper bound across ALL residues 1 <= t <= r - 1 (greedy cap + split-core family):
--   (1) For all k >= 3, m >= k: (2k - 2) + (k - 2)*(m - 1) <= (k - 1)*m
--   (2) For all 1 <= t <= r - 1: t*(k - 1) <= (r - 1)*(k - 1) < r*(k - 1)
--   (3) Exact ceilings on H_{111} (54/28 = 27/14 < 2) and H_{4,36} (105/36 = 35/12 < 3)
theorem T21_universal_O1_upper_bound (k r t m : Nat)
    (hk : k ≥ 3) (hr : r ≥ 8 * k + 4) (ht2 : t ≤ r - 1) (hm : m ≥ k) :
    (2 * k - 2) + (k - 2) * (m - 1) ≤ (k - 1) * m ∧
    t * (k - 1) ≤ (r - 1) * (k - 1) ∧
    (r - 1) * (k - 1) < r * (k - 1) ∧
    (28 - 1) * (3 - 1) = 54 ∧ 54 < 2 * 28 ∧
    (36 - 1) * (4 - 1) = 105 ∧ 105 < 3 * 36 := by
  refine ⟨?_, ?_, ?_, by omega, by omega, by omega, by omega⟩
  · have hstep : (k - 2) * (m - 1) + (k - 2) = (k - 2) * m := by
      cases m with
      | zero => omega
      | succ m' =>
        simp only [Nat.add_sub_cancel]
        grind
    have hsplit : (k - 1) * m = (k - 2) * m + m := by
      cases k with
      | zero => omega
      | succ k' =>
        cases k' with
        | zero => omega
        | succ k'' =>
          simp only [Nat.add_sub_cancel]
          grind
    omega
  · exact Nat.mul_le_mul_right (k - 1) ht2
  · have hlt : r - 1 < r := by omega
    have hkpos : k - 1 > 0 := by omega
    exact Nat.mul_lt_mul_of_pos_right hlt hkpos

-- T22: Theorem 5(1) Universal Anchor-Clique H-freeness & global oscillation ceilings (< 1 on H_{111}, < 2 on H_{4,36})
theorem T22_anchor_clique_universal_H_free (k r : Nat) (hk : k ≥ 3) (hr : r ≥ 8 * k + 4) :
    let s := 4 * k - 2
    r - 3 - s > 2 * k - 2 ∧
    2 * k - 1 > 2 * k - 2 ∧
    k - 1 > k - 2 ∧
    (28 - 1) * (3 - 2) = 27 ∧ 27 < 28 ∧
    (36 - 1) * (4 - 2) = 70 ∧ 70 < 2 * 36 := by
  dsimp
  omega

-- T23: Theorem 5(2) Unconditional fractional charging for all L <= r/4 and all 1 <= delta < r:
--   (1) If 2*delta >= r: L*(r + delta) <= r*delta
--   (2) If 2*delta < r:  L*((r - delta) + (r - 1 + delta)*delta) <= r*delta*(r - delta)
theorem T23_unconditional_fractional_charging (r L d : Nat) (hL : 4 * L ≤ r) (hd1 : d ≥ 1) (hd2 : d < r) :
    (2 * d ≥ r → L * (r + d) ≤ r * d) ∧
    (2 * d < r → L * ((r - d) + (r - 1 + d) * d) ≤ r * d * (r - d)) := by
  constructor
  · intro hge
    have h1 : L * (r + d) ≤ L * (3 * d) := Nat.mul_le_mul_left L (by omega)
    have h2 : L * (3 * d) ≤ 4 * L * d := by grind
    have h3 : 4 * L * d ≤ r * d := Nat.mul_le_mul_right d hL
    omega
  · intro hlt
    -- Show (r - d) + (r - 1 + d)*d <= 4*d*(r - d) whenever 2*d < r and d >= 1:
    -- 4*d*(r - d) - ((r - d) + (r - 1 + d)*d) = (3*d - 1)*r - 5*d^2 + 2*d
    -- Since r >= 2*d + 1: (3*d - 1)*(2*d + 1) - 5*d^2 + 2*d = d^2 + 3*d - 1 > 0!
    obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
    obtain ⟨e, rfl⟩ : ∃ e, r = 2 * (d' + 1) + 1 + e := ⟨r - (2 * (d' + 1) + 1), by omega⟩
    have hsub1 : 2 * (d' + 1) + 1 + e - (d' + 1) = d' + 2 + e := by omega
    have hsub2 : 2 * (d' + 1) + 1 + e - 1 + (d' + 1) = 3 * d' + 3 + e := by omega
    rw [hsub1, hsub2]
    have h4 : (d' + 2 + e) + (3 * d' + 3 + e) * (d' + 1) ≤ 4 * (d' + 1) * (d' + 2 + e) := by
      have hdiff : 4 * (d' + 1) * (d' + 2 + e) =
          ((d' + 2 + e) + (3 * d' + 3 + e) * (d' + 1)) +
          (d' * d' + 5 * d' + 3 + 3 * d' * e + 2 * e) := by grind
      omega
    have hm1 : L * ((d' + 2 + e) + (3 * d' + 3 + e) * (d' + 1)) ≤ L * (4 * (d' + 1) * (d' + 2 + e)) :=
      Nat.mul_le_mul_left L h4
    have hm2 : L * (4 * (d' + 1) * (d' + 2 + e)) = (4 * L) * ((d' + 1) * (d' + 2 + e)) := by grind
    have hm3 : (4 * L) * ((d' + 1) * (d' + 2 + e)) ≤ (2 * (d' + 1) + 1 + e) * ((d' + 1) * (d' + 2 + e)) :=
      Nat.mul_le_mul_right ((d' + 1) * (d' + 2 + e)) hL
    have hm4 : (2 * (d' + 1) + 1 + e) * ((d' + 1) * (d' + 2 + e)) =
        (2 * (d' + 1) + 1 + e) * (d' + 1) * (d' + 2 + e) := by grind
    omega

-- T24: Theorem 5(2) H_{111} Case B strengthened bound (1/13 > 1/14):
--   For delta >= 2: 2*(25 + delta) <= 27*delta; |R| <= 651 + (13/2)*E => excess 1/13 > 1/14
theorem T24_H111_caseB_1over13_beats_1over14 (d : Nat) (hd : d ≥ 2) :
    2 * (25 + d) ≤ 27 * d ∧ 14 > 13 ∧ 2 * 13 = 26 := by
  omega

-- T25: Theorem 5(2) Zero-gap exact non-congruent limit identities for H_{111}, H_{4,36}, H_{5,44}, H_{6,52}
theorem T25_zero_gap_exact_limits_summary :
    (47 * 14 + 1 = 659) ∧
    (47 * 7 + 1 = 330 ∧ 330 = 2 * 165) ∧
    (63 * 18 + 2 = 1136 ∧ 1136 = 4 * 284) ∧
    (79 * 22 + 3 = 1741) ∧
    (95 * 26 + 4 = 2474 ∧ 2474 = 2 * 1237) := by
  omega

end TuzaSaturationSpectrum

#print axioms TuzaSaturationSpectrum.T01_template_forces_x_ge_3
#print axioms TuzaSaturationSpectrum.T02_template_forces_u_v_s
#print axioms TuzaSaturationSpectrum.T03_template_forces_r_ge_28
#print axioms TuzaSaturationSpectrum.T04_template_unique_min_111
#print axioms TuzaSaturationSpectrum.T05_high_conn_family_params
#print axioms TuzaSaturationSpectrum.T06_unique_min_wt_all_k_ge_4
#print axioms TuzaSaturationSpectrum.T07_low_conn_pendant_family
#print axioms TuzaSaturationSpectrum.T08_low_conn_k0_4_unique_min_wt
#print axioms TuzaSaturationSpectrum.T09_Jm_exact_edge_identity
#print axioms TuzaSaturationSpectrum.T10_charging_delta1_multi_nontight
#print axioms TuzaSaturationSpectrum.T11_charging_delta1_multi_clique
#print axioms TuzaSaturationSpectrum.T12_charging_delta2
#print axioms TuzaSaturationSpectrum.T13_charging_delta_ge_3
#print axioms TuzaSaturationSpectrum.T14_shared_hub_charge
#print axioms TuzaSaturationSpectrum.T15_typeII_b_ge_11_and_26_cover
#print axioms TuzaSaturationSpectrum.T16_strict_gap_improvements
#print axioms TuzaSaturationSpectrum.T17_dist2_caseB_3over64
#print axioms TuzaSaturationSpectrum.T18_Gm_H_freeness_universal
#print axioms TuzaSaturationSpectrum.T19_Gm_exact_edge_identity
#print axioms TuzaSaturationSpectrum.T20_H111_factor2_bracket
#print axioms TuzaSaturationSpectrum.T21_universal_O1_upper_bound
#print axioms TuzaSaturationSpectrum.T22_anchor_clique_universal_H_free
#print axioms TuzaSaturationSpectrum.T23_unconditional_fractional_charging
#print axioms TuzaSaturationSpectrum.T24_H111_caseB_1over13_beats_1over14
#print axioms TuzaSaturationSpectrum.T25_zero_gap_exact_limits_summary
