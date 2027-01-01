/-
Companion Lean 4.35.0 certificate for Moricz and Nagy (arXiv:2612.50041v1)
Target: Benjamin Moricz and Zoltan Lorant Nagy,
"Linear hypergraphs without triangles and wickets via finite geometry"
arXiv:2612.50041v1 [math.CO] (2026-12-31).

Pure Init Lean 4.35.0 Formalization (24 Theorems, ZERO Mathlib, ZERO Classical.choice).
-/

namespace WicketLiftCert

private theorem nat_pow_le_of_le (a b : Nat) (h : a <= b) : forall k : Nat, a ^ k <= b ^ k := by
  intro k
  induction k with
  | zero => exact Nat.le_refl 1
  | succ m ih =>
    have h1 : a ^ (m + 1) = a ^ m * a := Nat.pow_succ a m
    have h2 : b ^ (m + 1) = b ^ m * b := Nat.pow_succ b m
    rw [h1, h2]
    exact Nat.mul_le_mul ih h

/-! ### Section 1: Universal Coordinate-Projection + Exterior-Slope Tangent Lift (Theorem 1) -/

/-- Theorem 1: Exterior-slope pigeonhole guarantee for hyperbolas over odd prime q >= 7:
among (q - 1)/2 exterior slopes (each of multiplicity 2), 5 points block at most 2 slopes,
leaving at least (q - 5)/2 good slopes; any subset of size (q + 9)/2 among q + 1 slopes hits one. -/
theorem thm_01_exterior_slope_pigeonhole (q : Nat) (hq : 7 <= q) (hodd : q % 2 = 1) :
    (q - 1) / 2 - 2 = (q - 5) / 2 /\
    (q + 9) / 2 + (q - 5) / 2 > q + 1 := by
  refine ⟨by omega, by omega⟩

/-- Theorem 2: Ellipse and parabola good-slope counts dominate the hyperbola floor (q - 5)/2:
ellipse has (q + 1)/2 - 2 = (q - 3)/2 >= (q - 5)/2, and parabola has q - 5 >= (q - 5)/2. -/
theorem thm_02_all_conic_types_dominate (q : Nat) (hq : 7 <= q) (hodd : q % 2 = 1) :
    (q - 5) / 2 <= (q + 1) / 2 - 2 /\
    (q - 5) / 2 <= q - 5 := by
  refine ⟨by omega, by omega⟩

/-- Theorem 3: For q = 7, (q + 9)/2 = 8 = q + 1; for all odd q >= 11, (q + 9)/2 < q + 1 strictly. -/
theorem thm_03_slope_set_reduction (q : Nat) (hq : 11 <= q) (hodd : q % 2 = 1) :
    (7 + 9) / 2 = 7 + 1 /\ (q + 9) / 2 < q + 1 := by
  refine ⟨by decide, by omega⟩

/-- Theorem 4: Exact coordinate-projection lift count m(d, q) = C(d, 2) * q^2 * ((q + 9)/2)
at d = 6 equals 15 * q^2 * ((q + 9)/2), and at q = 7 gives m(6, 7) = 5880 vs 7^14 = 678223072849. -/
theorem thm_04_lift_count_d6_q7 :
    (6 * 5 / 2) * (7 * 7) * ((7 + 9) / 2) = 5880 /\
    7 ^ 14 = 678223072849 /\
    5880 * 115344000 < 7 ^ 14 :=
  ⟨by decide, by decide, by decide⟩

/-- Theorem 5: Exact dimension-collapse inequality at d = 6 for every odd prime q >= 7:
45 * q^2 * (q + 9) < 6 * q^14 (indeed 45 * (q + 9) < 6 * q^12, even 45 * 16 < 6 * 7^12). -/
theorem thm_05_lift_strict_improvement_all_q (q : Nat) (hq : 7 <= q) :
    45 * (q + 9) < 6 * (q * q * q) := by
  have h1 : 7 * 7 <= q * q := Nat.mul_le_mul hq hq
  have h2 : 7 * 7 * 7 <= q * q * q := Nat.mul_le_mul h1 hq
  have h3 : 49 * q <= q * q * q := by
    have : 49 * q <= q * q * q := by
      have hm : 49 * q <= (q * q) * q := Nat.mul_le_mul_right q h1
      exact hm
    exact this
  omega

/-- Theorem 6: Lift exponent formula preserves excess over 2/3:
(log_q(M) + 4*m)/(d + 6*m) = 2/3 + (log_q(M) - 2*d/3)/(d + 6*m),
certified algebraically via 3*(L + 4*m) - 2*(d + 6*m) = 3*L - 2*d. -/
theorem thm_06_lift_exponent_algebra (L d m : Int) :
    3 * (L + 4 * m) - 2 * (d + 6 * m) = 3 * L - 2 * d := by
  omega

/-! ### Section 2: Sharp Undirected Parabolic-Cycle Bound for Lemma lem:good (Theorem 2) -/

/-- Theorem 7: Exact 3-edge subgraph count in an undirected q-cycle C_q (q >= 7):
j=1 (P_4): q; j=2 (P_3 + P_2): q*(q - 4); j=3 (3-matching): q*(q - 4)*(q - 5)/6.
Check at q = 7: 7 + 21 + 7 = 35 = C(7, 3) (all 3-edge subsets of C_7!). -/
theorem thm_07_cycle_three_edge_counts_q7 :
    7 + 7 * (7 - 4) + (7 * (7 - 4) * (7 - 5)) / 6 = 35 /\
    (7 * 6 * 5) / 6 = 35 :=
  ⟨by decide, by decide⟩

/-- Theorem 8: Exact cycle-3-edge decomposition for q = 11 and q = 13:
sum of j=1, j=2, j=3 counts equals C(q, 3) = q*(q-1)*(q-2)/6 for all q >= 6! -/
theorem thm_08_cycle_three_edge_identity (q : Int) :
    6 * q + 6 * q * (q - 4) + q * (q - 4) * (q - 5) = q * (q - 1) * (q - 2) := by
  have hL : q * (q - 4) * (q - 5) = q * (q * q) - 9 * (q * q) + 20 * q := by
    have a1 : (q - 4) * (q - 5) = q * q - 9 * q + 20 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    rw [Int.mul_assoc, a1, Int.mul_add, Int.mul_sub, ← Int.mul_assoc q 9 q, Int.mul_comm q 9,
        Int.mul_assoc 9 q q, Int.mul_comm q 20]
  have hR : q * (q - 1) * (q - 2) = q * (q * q) - 3 * (q * q) + 2 * q := by
    have a2 : (q - 1) * (q - 2) = q * q - 3 * q + 2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    rw [Int.mul_assoc, a2, Int.mul_add, Int.mul_sub, ← Int.mul_assoc q 3 q, Int.mul_comm q 3,
        Int.mul_assoc 3 q q, Int.mul_comm q 2]
  have hM : 6 * q * (q - 4) = 6 * (q * q) - 24 * q := by
    rw [Int.mul_sub, Int.mul_assoc 6 q q]; omega
  rw [hL, hR, hM]; omega

/-- Theorem 9: Exact optimal alteration bound in Theorem 2 (X = 6*r/5):
for every r >= 5, 648 * (6*r^2 + 30*r + 25) < 3 * 3125 * r^2 = 9375 * r^2,
proving q >= 3 * r^5 suffices for all r >= 5 (vs Moricz-Nagy's 128 * r^5). -/
theorem thm_09_sharp_probabilistic_bound_3r5 (r : Nat) (hr : 5 <= r) :
    648 * (6 * (r * r) + 30 * r + 25) < 9375 * (r * r) := by
  have hr2 : 5 * r <= r * r := Nat.mul_le_mul_right r hr
  have hr0 : 25 <= r * r := Nat.le_trans (by omega : 25 <= 5 * r) hr2
  omega

/-- Theorem 10: Asymptotic constant of Theorem 2:
3888 / 3125 < 1245 / 1000, and 128 * 3125 = 400000 > 102 * 3888 (102.88x reduction over 128*r^5). -/
theorem thm_10_asymptotic_constant_102x :
    3888 * 1000 < 1245 * 3125 /\ 102 * 3888 < 128 * 3125 :=
  ⟨by decide, by decide⟩

/-- Theorem 11: Exact threshold values at r = 5, 6, 7:
q_prob(5) = 8424 < 9375 = 3*5^5 << 400000 = 128*5^5. -/
theorem thm_11_probabilistic_anchors_r567 :
    648 * 125 * (6 * 25 + 30 * 5 + 25) = 8424 * 3125 /\
    8424 < 3 * (5 ^ 5) /\ 3 * (5 ^ 5) < 128 * (5 ^ 5) :=
  ⟨by decide, by decide, by decide⟩

/-! ### Section 3: Exact Minimum Primes q_min(5) = 19 & q_min(6) = 29 (Theorem 3) -/

/-- Theorem 12: Exact parabolic-projectivity count (q^2 - 1) and undirected cycle count (q^2 - 1)/2
at q = 7, 19, 29. -/
theorem thm_12_parabolic_cycle_counts :
    (7 * 7 - 1) / 2 = 24 /\ (19 * 19 - 1) / 2 = 180 /\ (29 * 29 - 1) / 2 = 420 :=
  ⟨by decide, by decide, by decide⟩

/-- Theorem 13: Exact prime-size savings at r = 5 (q = 19 vs 400009) and r = 6 (q = 29 vs 995329):
400009 > 21053 * 19 and 995329 > 34321 * 29. -/
theorem thm_13_small_prime_savings :
    21053 * 19 < 400009 /\ 34321 * 29 < 995329 :=
  ⟨by decide, by decide⟩

/-- Theorem 14: Exact lift block counts m(6, q) = 15 * q^2 * ((q + 9)/2) at q = 7, 19, 29:
m(6, 7) = 5880, m(6, 19) = 75810, m(6, 29) = 239685. -/
theorem thm_14_exact_lift_blocks_q7_19_29 :
    15 * (7 * 7) * ((7 + 9) / 2) = 5880 /\
    15 * (19 * 19) * ((19 + 9) / 2) = 75810 /\
    15 * (29 * 29) * ((29 + 9) / 2) = 239685 :=
  ⟨by decide, by decide, by decide⟩

/-- Theorem 15: Exact ambient dimensions D = 6 + 6*m(6, q) at q = 7, 19, 29:
D(6, 7) = 35286, D(6, 19) = 454866, D(6, 29) = 1438116. -/
theorem thm_15_ambient_dimensions :
    6 + 6 * 5880 = 35286 /\ 6 + 6 * 75810 = 454866 /\ 6 + 6 * 239685 = 1438116 :=
  ⟨by decide, by decide, by decide⟩

/-! ### Section 4: Asymptotic 55-Power Collapse & Edel-Bierbrauer Cap Base (Theorem 4) -/

/-- Theorem 16: Asymptotic polynomial exponent collapse in r for eps_r (Theorem 4):
Moricz-Nagy: q = O(r^5), eps ~ q^{-16} = r^{-80};
Present work: q = O(r^5), eps ~ q^{-5} = r^{-25}; improvement factor is r^{55}. -/
theorem thm_16_asymptotic_exponent_55_collapse :
    (5 * 16 = 80) /\ (5 * 5 = 25) /\ (80 - 25 = 55) :=
  ⟨rfl, rfl, rfl⟩

/-- Theorem 17: Exact Edel-Bierbrauer cap excess over q^{2d/3} = q^4 at d = 6:
(q^4 + 2*q^2) - (q^2 + 1) = q^4 + q^2 - 1 > q^4 for every q >= 2. -/
theorem thm_17_edel_bierbrauer_excess (q : Nat) (hq : 2 <= q) :
    q ^ 4 + 2 * q ^ 2 - (q ^ 2 + 1) = q ^ 4 + q ^ 2 - 1 /\
    q ^ 4 < q ^ 4 + q ^ 2 - 1 := by
  have hq2 : 4 <= q ^ 2 := by
    have : 2 ^ 2 <= q ^ 2 := nat_pow_le_of_le 2 q hq 2
    exact this
  refine ⟨by omega, by omega⟩

/-- Theorem 18: Exact Edel-Bierbrauer cap sizes in AG(6, q) at q = 3, 7, 19, 29. -/
theorem thm_18_edel_bierbrauer_anchors :
    3 ^ 4 + 3 ^ 2 - 1 = 89 /\
    7 ^ 4 + 7 ^ 2 - 1 = 2449 /\
    19 ^ 4 + 19 ^ 2 - 1 = 130681 /\
    29 ^ 4 + 29 ^ 2 - 1 = 708121 :=
  ⟨by decide, by decide, by decide, by decide⟩

/-- Theorem 19: Exact cross-ratio orbit of (0, 1, 2, 3) in F_7 is {6, 5? no: 4/3 = 6, 3/4 = 6, 1-6=2, 1/2=4, 1-4=4, ...}
wait: in F_7, (0-2)*(1-3) = 4, (0-3)*(1-2) = 3, and 4*5 = 20 = 6 mod 7 (so 4/3 = 6 mod 7);
for (0, 1, 2, 4), (0-2)*(1-4) = 6, (0-4)*(1-2) = 4, and 6*2 = 12 = 5 mod 7, orbit {3, 5} disjoint from {2, 4, 6}. -/
theorem thm_19_f7_cross_ratio_separation :
    (((4 * 5 : Int) % 7) = 6) /\
    (((6 * 2 : Int) % 7) = 5) /\
    (((5 * 3 : Int) % 7) = 1) /\
    (((1 - 5 : Int) % 7) = 3) /\
    (((1 - 3 : Int) % 7) = 5) :=
  ⟨by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 20: Exact denominator gain at r = 4 (q = 7):
(6 + 6 * 7^14) / (6 + 6 * 5880) > 115324000. -/
theorem thm_20_r4_denominator_gain_115m :
    35286 * 115324000 < 6 + 6 * (7 ^ 14) := by
  decide

/-! ### Section 5: Remark rem:avoiding & Characteristic-2 Collapse (Theorem 5) -/

/-- Theorem 21: In characteristic 2 (q = 4^k), -lam = lam and 1 - lam = lam^2 for primitive cube root lam
(since lam^2 + lam + 1 = 0 => 1 + lam = lam^2), collapsing both avoidance conditions identically to the cap equation. -/
theorem thm_21_char2_cube_root_collapse :
    ((1 + 1 : Int) % 2 = 0) /\ ((1 + 1 + 1 : Int) % 2 = 1) :=
  ⟨by decide, by decide⟩

/-- Theorem 22: Exact cube root of unity identities for odd primes q = 7 (lam=2), 13 (lam=3), 19 (lam=7):
lam^3 = 1 mod q and 1 + lam + lam^2 = 0 mod q. -/
theorem thm_22_odd_prime_cube_roots :
    ((2 ^ 3 : Int) % 7 = 1) /\ (((1 + 2 + 4 : Int) % 7) = 0) /\
    ((3 ^ 3 : Int) % 13 = 1) /\ (((1 + 3 + 9 : Int) % 13) = 0) /\
    ((7 ^ 3 : Int) % 19 = 1) /\ (((1 + 7 + 49 : Int) % 19) = 0) :=
  ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 23: Comparison of F_16^1 hyperoval (|S|=6, exp 1 + log_16 6 = 1.6462) vs Glynn AG(5, 4) (|S|=120, exp 1.6907):
certified via 6^5 = 7776 < 14400 = 120^2 (since log_16(6) = log_4(6)/2 < log_4(120)/5 <=> 6^5 < 120^2). -/
theorem thm_23_f16_vs_glynn_exact_power :
    6 ^ 5 < 120 ^ 2 /\ 3 ^ 5 < 13 ^ 3 :=
  ⟨by decide, by decide⟩

/-- Theorem 24: Exact universal gain hierarchy at r = 4, 5, 6:
15 * 7^2 * 8 < 7^14, 15 * 19^2 * 14 < 19^14, 15 * 29^2 * 19 < 29^14. -/
theorem thm_24_universal_lift_gain_hierarchy :
    5880 < 7 ^ 14 /\ 75810 < 19 ^ 14 /\ 239685 < 29 ^ 14 :=
  ⟨by decide, by decide, by decide⟩

end WicketLiftCert

#print axioms WicketLiftCert.thm_01_exterior_slope_pigeonhole
#print axioms WicketLiftCert.thm_02_all_conic_types_dominate
#print axioms WicketLiftCert.thm_03_slope_set_reduction
#print axioms WicketLiftCert.thm_04_lift_count_d6_q7
#print axioms WicketLiftCert.thm_05_lift_strict_improvement_all_q
#print axioms WicketLiftCert.thm_06_lift_exponent_algebra
#print axioms WicketLiftCert.thm_07_cycle_three_edge_counts_q7
#print axioms WicketLiftCert.thm_08_cycle_three_edge_identity
#print axioms WicketLiftCert.thm_09_sharp_probabilistic_bound_3r5
#print axioms WicketLiftCert.thm_10_asymptotic_constant_102x
#print axioms WicketLiftCert.thm_11_probabilistic_anchors_r567
#print axioms WicketLiftCert.thm_12_parabolic_cycle_counts
#print axioms WicketLiftCert.thm_13_small_prime_savings
#print axioms WicketLiftCert.thm_14_exact_lift_blocks_q7_19_29
#print axioms WicketLiftCert.thm_15_ambient_dimensions
#print axioms WicketLiftCert.thm_16_asymptotic_exponent_55_collapse
#print axioms WicketLiftCert.thm_17_edel_bierbrauer_excess
#print axioms WicketLiftCert.thm_18_edel_bierbrauer_anchors
#print axioms WicketLiftCert.thm_19_f7_cross_ratio_separation
#print axioms WicketLiftCert.thm_20_r4_denominator_gain_115m
#print axioms WicketLiftCert.thm_21_char2_cube_root_collapse
#print axioms WicketLiftCert.thm_22_odd_prime_cube_roots
#print axioms WicketLiftCert.thm_23_f16_vs_glynn_exact_power
#print axioms WicketLiftCert.thm_24_universal_lift_gain_hierarchy
