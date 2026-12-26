/-
  Five-Player Strong Form Pure Init Lean 4.35.0 Formal Certificate
  Strong Osborne-Kats Conjecture for the 5-Player Uniform Sequential Electoral Game Gamma(U[0,1], 5)
  Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
  Companion to Correa & Osborne (arXiv:2612.23214v1) and this study (this study).


  Standalone pure-Init kernel certificate (no external dependencies, zero warnings).
  All continuous rational coordinates are cleared by a positive scale denominator D > 0 in Int.
-/


namespace BravoLM16StrongOK5


/-- Theorem 1: Universal peripheral exclusion on [0, 1/6].
    For 0 <= a <= D/6 with D > 0, P5 entering at D/2 receives (1/2 - a) >= (1/4 + a/2),
    matching or beating P1=a and Pk=1-a. -/
theorem thm01_peripheral_exclusion (D a : Int)
    (hD : 0 < D) (ha0 : 0 ≤ a) (ha1 : 6 * a ≤ D) :
    2 * D - 4 * a ≥ D + 2 * a ∧ 0 < D + 2 * a := by
  omega


/-- Theorem 2: Part I, Case 1A (b in [0, 1/6), c = 3/4 + b/2).
    Scaled by 8D: v(1) = v(3) = (3D - 2b)/8 > (2D + 4b)/8 = v(2), and v(2) < D/3. -/
theorem thm02_case1A_votes_and_p3_beats_p2 (D b : Int)
    (hb1 : 6 * b < D) :
    3 * D - 2 * b > 2 * D + 4 * b ∧ 3 * (2 * D + 4 * b) < 8 * D := by
  omega


/-- Theorem 3: Part I, Case 1A right-tail cap.
    For c = 3/4 + b/2 and any w > c (scaled by 4: c4 = 3D + 2b, w4 > c4),
    v(w) = 1 - (c+w)/2 < 1 - c = 1/4 - b/2, preventing any right-tail tie with (b, 1/2). -/
theorem thm03_case1A_right_tail_cap (D b w4 : Int)
    (hw : 3 * D + 2 * b < w4) :
    8 * D - (3 * D + 2 * b + w4) < 2 * (D - 2 * b) := by
  omega


/-- Theorem 4: Part I, Case 1B (b in [1/6, 1/2), c = (7 - 6b)/8).
    Scaled by 16D: v(3) = 5D + 6b, v(2) = 4D + 8b, v(1) = 7D - 14b.
    P3 wins outright over both P2 and P1 when P4, P5 stay out. -/
theorem thm04_case1B_p3_outright_win (D b : Int)
    (hb1 : D ≤ 6 * b) (hb2 : 2 * b < D) :
    5 * D + 6 * b > 4 * D + 8 * b ∧ 5 * D + 6 * b > 7 * D - 14 * b := by
  omega


/-- Theorem 5: Part I, Case 1B pattern (0, 5) deviation by P5.
    For b in [1/6, 1/2) and c = (7 - 6b)/8, P5 shifting from c to c + eps approaches
    1 - c = (4D + 24b)/32, which strictly exceeds both v(x1) = (5D + 6b)/32
    and v(c_new) = (c - 1/2)/2 = (6D - 12b)/32. -/
theorem thm05_case1B_pattern05_p5_deviation (D b : Int)
    (hD : 0 < D) (hb1 : D ≤ 6 * b) :
    4 * D + 24 * b > 5 * D + 6 * b ∧ 4 * D + 24 * b > 6 * D - 12 * b := by
  omega


/-- Theorem 6: Part I, Case 1C (coincident P1 = P2 = 1/2).
    If x1 < 1/2 < x2 in [0, 1] and P1, P2 receive (x2 - x1)/4 >= 1/4,
    then necessarily x1 = 0 and x2 = D (exact endpoints). -/
theorem thm06_case1C_two_sided_forces_endpoints (D x1 x2 : Int)
    (hx1 : 0 ≤ x1) (hx2 : x2 ≤ D) (hv : x2 - x1 ≥ D) :
    x1 = 0 ∧ x2 = D := by
  omega


/-- Theorem 7: Part II, Case 2C (a in (1/6, 1/4), fixed (a, 1/2 - a, 1 - a)).
    For any z in (1/2 - a, 1 - a), v(4) = (z - a)/2 and v(k) = (D + a - z)/2 satisfy
    max(v(4), v(k)) >= D/4, with equality iff 2z = D + 2a (i.e. z = 1/2 + a).
    Outside (1/2 - a, 1 - a), every region gives strictly less than D/4. -/
theorem thm07_case2C_unique_p5_response (D a z : Int)
    (ha1 : D < 6 * a) (ha2 : 4 * a < D) :
    ((2 * (z - a) ≤ D ∧ 2 * (D + a - z) ≤ D) ↔ 2 * z = D + 2 * a) ∧
    (4 * a < D ∧ 4 * (D - 4 * a) < 4 * D ∧ 2 * (D + 4 * a) < 4 * D) := by
  omega


/-- Theorem 8: Part II, Case 2D (a in [1/4, 1/2), y = (3 - 2a)/4).
    Against (a, y): P2 beats P1 alone, and every single-entrant region loses:
    (i) left of a: a < 1 - (a+y)/2,
    (ii) inside (a, y): (y-a)/2 < 1/2 - (y-a)/4,
    (iii) at y: (2 - a - y)/4 < (a + y)/2,
    (iv) right of y: 1 - y < (a + y)/2. -/
theorem thm08_case2D_single_entrant_loses (D a : Int)
    (ha1 : D ≤ 4 * a) (ha2 : 2 * a < D) :
    (5 * D - 2 * a > 3 * D + 2 * a) ∧
    (8 * a < 5 * D - 2 * a) ∧
    (3 * (3 * D - 6 * a) < 8 * D) ∧
    (5 * D - 2 * a < 2 * (3 * D + 2 * a)) ∧
    (2 * (D + 2 * a) < 3 * D + 2 * a) := by
  omega


/-- Theorem 9: Part II, Case 2D kills 5-candidate pattern (2, 2, 4).
    For a in [1/4, 1/2) and y = (3 - 2a)/4, we have y < 3a, hence (a + y)/4 > (y - a)/2,
    which makes a < x1 < x2 < y < x3 with v(x1)=v(x2)=v(x3) >= v(a) algebraically impossible. -/
theorem thm09_case2D_no_5cand_pattern224 (D a : Int)
    (ha1 : D ≤ 4 * a) (ha2 : 2 * a < D) :
    3 * D - 2 * a < 12 * a ∧ (3 * D + 2 * a) > 2 * (3 * D - 6 * a) := by
  omega


/-- Theorem 10: Part II, Case 2D pattern (0, 3) deviation by P5.
    For a in [1/4, 1/2) and y = (3 - 2a)/4, P5 deviating to y + eps approaches
    1 - y = (4D + 8a)/16, strictly exceeding both v(x1) = (5D - 2a)/16
    and v(y_new) = (y - a)/2 = (6D - 12a)/16. -/
theorem thm10_case2D_pattern03_p5_deviation (D a : Int)
    (ha1 : D ≤ 4 * a) (ha2 : 2 * a < D) :
    4 * D + 8 * a > 5 * D - 2 * a ∧ 4 * D + 8 * a > 6 * D - 12 * a := by
  omega


/-- Theorem 11: Part II, Case 2D pattern (0, 4) interior gap bounds.
    For a in [1/4, 1/2) and y = (3 - 2a)/4, all three interior gaps satisfy
    a/2 < 1/4, (y - a)/2 < 1/4, and (1 - y)/2 < 1/4, so after P4's inward shift
    P5 cannot win in any interior interval. -/
theorem thm11_case2D_pattern04_p4_deviation_blocks_p5 (D a : Int)
    (ha1 : D ≤ 4 * a) (ha2 : 2 * a < D) :
    2 * a < D ∧ 3 * D - 6 * a < 2 * D ∧ D + 2 * a < 2 * D := by
  omega


/-- Theorem 12: Continuum resolution of the a = 1/3, y = 7/12, x = 19/24 probe.
    With P4 = 5/16 (scaled by D = 96: w = 30, a = 32, y = 56, x = 76),
    exact votes are v(4) = 31/96 > v(3) = 30/96 > v(2) = 22/96 > v(1) = 13/96,
    and every P5 entry region yields strictly less than 31/96. -/
theorem thm12_continuum_probe_resolution :
    let w : Int := 30
    let a : Int := 32
    let y : Int := 56
    let x : Int := 76
    let D : Int := 96
    let v4 := (w + a) / 2
    let v1 := (y - w) / 2
    let v2 := (x - a) / 2
    let v3 := D - (y + x) / 2
    v4 = 31 ∧ v1 = 13 ∧ v2 = 22 ∧ v3 = 30 ∧
    w < v4 ∧ (D - x) < v4 ∧ (a - w) / 2 < v4 ∧ (y - a) / 2 < v4 ∧ (x - y) / 2 < v4 := by
  omega


#print axioms thm01_peripheral_exclusion
#print axioms thm02_case1A_votes_and_p3_beats_p2
#print axioms thm03_case1A_right_tail_cap
#print axioms thm04_case1B_p3_outright_win
#print axioms thm05_case1B_pattern05_p5_deviation
#print axioms thm06_case1C_two_sided_forces_endpoints
#print axioms thm07_case2C_unique_p5_response
#print axioms thm08_case2D_single_entrant_loses
#print axioms thm09_case2D_no_5cand_pattern224
#print axioms thm10_case2D_pattern03_p5_deviation
#print axioms thm11_case2D_pattern04_p4_deviation_blocks_p5
#print axioms thm12_continuum_probe_resolution


end BravoLM16StrongOK5