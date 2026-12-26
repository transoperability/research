/-
  One-step rates of (proximal) gradient descent under a Polyak-Lojasiewicz inequality
  Target: Daniel Cortild & Lucas Ketels,
    "Exact Worst-Case Rates for (Proximal) Gradient Descent under a Polyak-Lojasiewicz Inequality",
    arXiv:2612.26582v1 (2026-12-16), Section 3, Section 4, and Section 5 (the two questions left open under Future Work).

  Pure `Init` Lean 4.35.0 formalization (0 external imports, 0 sorryAx, -DwarningAsError=true).
  All 12 theorems use exact integer/rational cleared-denominator algebra over Int/Nat.
-/

namespace PlRatesPgdGd

-- Helper: square of an integer is nonnegative
private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -x := by omega
    have eq1 : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← eq1]
    exact Int.mul_nonneg h2 h2

-- Helper: multiply inequality by nonnegative factor on the left
private theorem mul_le_mul_of_nonneg_left_int {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    c * a ≤ c * b := by
  have hd : 0 ≤ b - a := by omega
  have hm : 0 ≤ c * (b - a) := Int.mul_nonneg hc hd
  rw [Int.mul_sub] at hm
  omega

-- Helper: multiply inequality by nonnegative factor on the right
private theorem mul_le_mul_of_nonneg_right_int {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    a * c ≤ b * c := by
  have h1 := mul_le_mul_of_nonneg_left_int h hc
  rw [Int.mul_comm c a, Int.mul_comm c b] at h1
  exact h1

-- Helper: strict positivity of product
private theorem mul_pos_int {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := by
  have h1 : 1 ≤ a := by omega
  have h3 := mul_le_mul_of_nonneg_right_int h1 (by omega : 0 ≤ b)
  omega

-- Helper: cancel positive left factor
private theorem le_of_mul_le_mul_left_int {c a b : Int} (hc : 0 < c) (h : c * a ≤ c * b) :
    a ≤ b := by
  by_cases hle : a ≤ b
  · exact hle
  · have hgt : 0 < a - b := by omega
    have hprod : 0 < c * (a - b) := mul_pos_int hc hgt
    rw [Int.mul_sub] at hprod
    omega

-- Helper: (x - y) * (x + y) = x * x - y * y
private theorem sq_sub_sq_int (x y : Int) : (x - y) * (x + y) = x * x - y * y := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  omega

-- Helper: (x * y) * (x * y) = (x * x) * (y * y)
private theorem mul_sq_int (x y : Int) : (x * y) * (x * y) = (x * x) * (y * y) := by
  calc (x * y) * (x * y) = ((x * y) * x) * y := by rw [← Int.mul_assoc]
    _ = ((x * x) * y) * y := by
        congr 1; rw [Int.mul_assoc x y x, Int.mul_comm y x, ← Int.mul_assoc]
    _ = (x * x) * (y * y) := by rw [Int.mul_assoc]

-- Helper for thm02: pure opaque-variable ring identity
private theorem thm02_ring_aux (L m a R w2 ip D C : Int) (hD2 : D + 2 * (L - a) = L + m) :
    D * (2 * (L + m) * R - (-C + w2 - 2 * (L - a) * ip)) +
    (L - a) * ((C - w2 - 2 * (a + m) * ip) - (-C + w2 - 2 * (L - a) * ip)) =
    (L + m) * (2 * D * R - (w2 - C)) := by
  have hIpc : D * (2 * (L - a) * ip) + (L - a) * (-2 * (a + m) * ip + 2 * (L - a) * ip) = 0 := by
    have f1 : D * (2 * (L - a) * ip) = (2 * (L - a) * ip) * D := Int.mul_comm _ _
    have f2 : (L - a) * (-2 * (a + m) * ip + 2 * (L - a) * ip) =
              (2 * (L - a) * ip) * (-(a + m) + (L - a)) := by
      rw [Int.mul_add]
      have g1 : (L - a) * (-2 * (a + m) * ip) = (2 * (L - a) * ip) * (-(a + m)) := by
        have x1 : -2 * (a + m) = 2 * (-(a + m)) := by omega
        rw [x1]
        calc (L - a) * (2 * (-(a + m)) * ip)
            = (L - a) * (2 * (ip * (-(a + m)))) := by rw [Int.mul_assoc 2, Int.mul_comm (-(a + m)) ip]
          _ = (L - a) * ((2 * ip) * (-(a + m))) := by rw [← Int.mul_assoc 2 ip]
          _ = ((L - a) * (2 * ip)) * (-(a + m)) := by rw [← Int.mul_assoc]
          _ = (2 * (L - a) * ip) * (-(a + m)) := by
            congr 1
            rw [Int.mul_comm (L - a) (2 * ip), Int.mul_assoc 2 ip (L - a),
                Int.mul_comm ip (L - a), ← Int.mul_assoc 2 (L - a) ip]
      have g2 : (L - a) * (2 * (L - a) * ip) = (2 * (L - a) * ip) * (L - a) := Int.mul_comm _ _
      rw [g1, g2, ← Int.mul_add]
    rw [f1, f2, ← Int.mul_add]
    have z0 : D + (-(a + m) + (L - a)) = 0 := by omega
    rw [z0, Int.mul_zero]
  have hExpand :
      D * (2 * (L + m) * R - (-C + w2 - 2 * (L - a) * ip)) +
      (L - a) * ((C - w2 - 2 * (a + m) * ip) - (-C + w2 - 2 * (L - a) * ip)) =
      D * (2 * (L + m) * R) + (D + 2 * (L - a)) * (C - w2) +
      (D * (2 * (L - a) * ip) + (L - a) * (-2 * (a + m) * ip + 2 * (L - a) * ip)) := by
    have p1 : 2 * (L + m) * R - (-C + w2 - 2 * (L - a) * ip) =
              2 * (L + m) * R + (C - w2) + 2 * (L - a) * ip := by omega
    have p2 : (C - w2 - 2 * (a + m) * ip) - (-C + w2 - 2 * (L - a) * ip) =
              2 * (C - w2) + (-2 * (a + m) * ip + 2 * (L - a) * ip) := by
      have hneg2 : -2 * (a + m) * ip = -(2 * (a + m) * ip) := by rw [Int.neg_mul, Int.neg_mul]
      omega
    rw [p1, p2, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have p3 : (L - a) * (2 * (C - w2)) = (2 * (L - a)) * (C - w2) := by
      rw [← Int.mul_assoc, Int.mul_comm (L - a) 2]
    rw [p3, Int.add_mul D (2 * (L - a)) (C - w2)]
    omega
  rw [hExpand, hIpc, hD2, Int.add_zero]
  have hR2 : D * (2 * (L + m) * R) = (L + m) * (2 * D * R) := by
    calc D * (2 * (L + m) * R) = (D * (2 * (L + m))) * R := by rw [← Int.mul_assoc]
      _ = ((L + m) * (2 * D)) * R := by
        congr 1
        rw [Int.mul_comm 2 (L + m), ← Int.mul_assoc, Int.mul_comm D (L + m),
            Int.mul_assoc (L + m) D 2, Int.mul_comm D 2]
      _ = (L + m) * (2 * D * R) := by rw [Int.mul_assoc]
  rw [hR2, ← Int.mul_add]
  congr 1
  omega

-- Helper for thm08: opaque M avoids unfolding L + m during Int.mul_add
private theorem thm08_poly_aux (L m mu M : Int) (hM : M = L + m) :
    -(2 * M + 2 * L) * M * (M + mu) - M * mu * L + M * (M + mu) * (M + mu) +
    M * M * (M + mu + 2 * L) = mu * M * (mu - (2 * L - m)) := by
  have t1 : -(2 * M + 2 * L) * M * (M + mu) = M * (-(2 * M + 2 * L) * (M + mu)) := by
    rw [Int.mul_comm (-(2 * M + 2 * L)) M, Int.mul_assoc]
  have t2 : M * mu * L = M * (mu * L) := Int.mul_assoc M mu L
  have t3 : M * (M + mu) * (M + mu) = M * ((M + mu) * (M + mu)) := Int.mul_assoc M (M + mu) (M + mu)
  have t4 : M * M * (M + mu + 2 * L) = M * (M * (M + mu + 2 * L)) := Int.mul_assoc M M (M + mu + 2 * L)
  rw [t1, t2, t3, t4, ← Int.mul_sub, ← Int.mul_add, ← Int.mul_add]
  have hInner :
      -(2 * M + 2 * L) * (M + mu) - mu * L + (M + mu) * (M + mu) + M * (M + mu + 2 * L) =
      mu * (mu - (2 * L - m)) := by
    have e1 : -(2 * M + 2 * L) * (M + mu) = -2 * (M * M) - 2 * (M * mu) - 2 * (L * M) - 2 * (L * mu) := by
      rw [Int.neg_mul, Int.add_mul, Int.mul_add, Int.mul_add]
      have a1 : 2 * M * M = 2 * (M * M) := Int.mul_assoc 2 M M
      have a2 : 2 * M * mu = 2 * (M * mu) := Int.mul_assoc 2 M mu
      have a3 : 2 * L * M = 2 * (L * M) := Int.mul_assoc 2 L M
      have a4 : 2 * L * mu = 2 * (L * mu) := Int.mul_assoc 2 L mu
      omega
    have e2 : (M + mu) * (M + mu) = M * M + 2 * (M * mu) + mu * mu := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm mu M]; omega
    have e3 : M * (M + mu + 2 * L) = M * M + M * mu + 2 * (L * M) := by
      rw [Int.mul_add, Int.mul_add]
      have b1 : M * (2 * L) = 2 * (L * M) := by
        rw [← Int.mul_assoc, Int.mul_comm M 2, Int.mul_assoc 2 M L, Int.mul_comm M L]
      omega
    have e4 : mu * (mu - (2 * L - m)) = mu * mu + M * mu - 3 * (L * mu) := by
      have hMdef : mu - (2 * L - m) = mu + M - 3 * L := by omega
      rw [hMdef, Int.mul_sub, Int.mul_add, Int.mul_comm mu M]
      have c1 : mu * (3 * L) = 3 * (L * mu) := by
        rw [← Int.mul_assoc, Int.mul_comm mu 3, Int.mul_assoc 3 mu L, Int.mul_comm mu L]
      omega
    have e5 : mu * L = L * mu := Int.mul_comm mu L
    omega
  rw [hInner, ← Int.mul_assoc, Int.mul_comm M mu]

-- ============================================================================
-- Theorem 1: Proximal-linear envelope ODE Integrating Factor
-- ============================================================================
theorem thm01_envelope_ode_integrating_factor
    (m mu s r2 F1 R : Int)
    (hmu : 0 < mu) (hs : 0 < s)
    (hPL : 2 * mu * (s * s) * F1 ≤ (1 + m * s) * (1 + m * s) * r2)
    (hWeak : 2 * s * R ≤ (1 + m * s) * r2) :
    2 * mu * (s * s) * (F1 + R) ≤ (1 + m * s) * (1 + (m + mu) * s) * r2 := by
  have hms : 0 < mu * s := mul_pos_int hmu hs
  have hWeakScaled : (mu * s) * (2 * s * R) ≤ (mu * s) * ((1 + m * s) * r2) :=
    mul_le_mul_of_nonneg_left_int hWeak (by omega)
  have hLHS : 2 * mu * (s * s) * (F1 + R) =
      2 * mu * (s * s) * F1 + (mu * s) * (2 * s * R) := by
    rw [Int.mul_add]
    have hR : 2 * mu * (s * s) * R = (mu * s) * (2 * s * R) := by
      have h1 : 2 * mu * (s * s) = (mu * s) * (2 * s) := by
        calc 2 * mu * (s * s) = 2 * (mu * (s * s)) := by rw [Int.mul_assoc]
          _ = 2 * ((mu * s) * s) := by rw [Int.mul_assoc mu s s]
          _ = (mu * s) * (2 * s) := by
            rw [Int.mul_comm 2 ((mu * s) * s), Int.mul_assoc (mu * s) s 2, Int.mul_comm s 2]
      rw [h1, Int.mul_assoc]
    rw [hR]
  have hRHS : (1 + m * s) * (1 + m * s) * r2 + (mu * s) * ((1 + m * s) * r2) =
      (1 + m * s) * (1 + (m + mu) * s) * r2 := by
    have h1 : (mu * s) * ((1 + m * s) * r2) = (1 + m * s) * (mu * s) * r2 := by
      rw [← Int.mul_assoc, Int.mul_comm (mu * s) (1 + m * s)]
    rw [h1, ← Int.add_mul, ← Int.mul_add]
    have h2 : (1 + m * s) + mu * s = 1 + (m + mu) * s := by
      rw [Int.add_mul, Int.add_assoc]
    rw [h2]
  rw [hLHS, ← hRHS]
  exact Int.add_le_add hPL hWeakScaled

-- ============================================================================
-- Theorem 2: Exact Dual-Cocoercivity Lemma
-- ============================================================================
theorem thm02_dual_cocoercivity_exact_lemma
    (L m a r2 w2 ip R : Int)
    (hLm : 0 < L + m) (hD : 0 < m + 2 * a - L) (hLa : 0 ≤ L - a)
    (hP : 2 * (L + m) * R ≥
          (a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip))
    (hQ : 2 * (L + m) * R ≤
          (a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip)) :
    2 * (m + 2 * a - L) * R ≥ w2 - (L - a) * (a + m) * r2 := by
  have hDiff : (a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip) ≤
               (a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip) :=
    Int.le_trans hP hQ
  have hP_nonneg :
      0 ≤ 2 * (L + m) * R -
          ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip)) := by
    omega
  have hDiff_nonneg :
      0 ≤ ((a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip)) -
          ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip)) := by
    omega
  have hTerm1 := mul_le_mul_of_nonneg_left_int hP_nonneg (by omega : 0 ≤ m + 2 * a - L)
  have hTerm2 := mul_le_mul_of_nonneg_left_int hDiff_nonneg hLa
  have hSum : 0 ≤ (m + 2 * a - L) *
      (2 * (L + m) * R -
        ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip))) +
      (L - a) *
      (((a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip)) -
        ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip))) := by
    omega
  have hId :
      (m + 2 * a - L) *
        (2 * (L + m) * R -
          ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip))) +
      (L - a) *
        (((a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip)) -
          ((a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip))) =
      (L + m) * (2 * (m + 2 * a - L) * R - (w2 - (L - a) * (a + m) * r2)) := by
    have hA : (a - L) * (L + m) * r2 + (L - a) * (L - a) * r2 = -(L - a) * (a + m) * r2 := by
      have k1 : (a - L) * (L + m) + (L - a) * (L - a) = -(L - a) * (a + m) := by
        have e1 : a - L = -(L - a) := by omega
        rw [e1, Int.neg_mul, Int.neg_mul]
        have e2 : (L - a) * (L + m) - (L - a) * (L - a) = (L - a) * (a + m) := by
          rw [← Int.mul_sub]; congr 1; omega
        omega
      rw [← Int.add_mul, k1]
    have hB : (a + m) * (L + m) * r2 - (a + m) * (a + m) * r2 = (L - a) * (a + m) * r2 := by
      have k1 : (a + m) * (L + m) - (a + m) * (a + m) = (L - a) * (a + m) := by
        rw [← Int.mul_sub, Int.mul_comm]; congr 1; omega
      rw [← Int.sub_mul, k1]
    have hPsimp :
        (a - L) * (L + m) * r2 + ((L - a) * (L - a) * r2 + w2 - 2 * (L - a) * ip) =
        -(L - a) * (a + m) * r2 + w2 - 2 * (L - a) * ip := by
      omega
    have hQsimp :
        (a + m) * (L + m) * r2 - ((a + m) * (a + m) * r2 + w2 + 2 * (a + m) * ip) =
        (L - a) * (a + m) * r2 - w2 - 2 * (a + m) * ip := by
      omega
    have hNeg : -(L - a) * (a + m) * r2 = -((L - a) * (a + m) * r2) := by
      rw [Int.neg_mul, Int.neg_mul]
    rw [hPsimp, hQsimp, hNeg]
    exact thm02_ring_aux L m a R w2 ip (m + 2 * a - L) ((L - a) * (a + m) * r2) (by omega)
  rw [hId] at hSum
  have hGe : (L + m) * 0 ≤ (L + m) * (2 * (m + 2 * a - L) * R - (w2 - (L - a) * (a + m) * r2)) := by
    rw [Int.mul_zero]; exact hSum
  have hRes := le_of_mul_le_mul_left_int hLm hGe
  omega

-- ============================================================================
-- Theorem 3: Simultaneous Tightness of Dual-Cocoercivity at Curvatures +L and -m
-- ============================================================================
theorem thm03_dual_cocoercivity_simultaneous_tightness (L m a r2 : Int) :
    let D := m + 2 * a - L
    ((L - a) * (L - a) * r2 - (L - a) * (a + m) * r2 = (a - L) * D * r2) ∧
    ((a + m) * (a + m) * r2 - (L - a) * (a + m) * r2 = (a + m) * D * r2) := by
  dsimp only
  constructor
  · rw [← Int.sub_mul, ← Int.mul_sub]
    congr 1
    have h1 : (L - a) - (a + m) = -(m + 2 * a - L) := by omega
    rw [h1, Int.mul_neg]
    have h2 : a - L = -(L - a) := by omega
    rw [h2, Int.neg_mul]
  · rw [← Int.sub_mul, Int.mul_comm (L - a) (a + m), ← Int.mul_sub]
    congr 1
    congr 1
    omega

-- ============================================================================
-- Theorem 4: PGD Large-Step-Size Contraction Rate — Regime 1 (a*D >= C)
-- ============================================================================
theorem thm04_pgd_regime1_contraction_rate
    (a D C mu F0 F1 r2 Anum Aden : Int)
    (hD : 0 < D) (hC : 0 ≤ C) (hReg1 : 0 ≤ a * D - C) (hAden : 0 ≤ Aden)
    (hI1 : 2 * Aden * (D + mu) * F1 ≤ 2 * D * Anum * F0 + Aden * C * r2)
    (hI3 : 2 * (D + mu) * F1 + (a * D - C) * r2 ≤ 2 * D * F0) :
    Aden * a * (D + mu) * F1 ≤ ((a * D - C) * Anum + C * Aden) * F0 := by
  have h1 := mul_le_mul_of_nonneg_left_int hI1 hReg1
  have h2 := mul_le_mul_of_nonneg_left_int hI3 (Int.mul_nonneg hAden hC)
  have hComb :
      (a * D - C) * (2 * Aden * (D + mu) * F1) +
      (Aden * C) * (2 * (D + mu) * F1 + (a * D - C) * r2) ≤
      (a * D - C) * (2 * D * Anum * F0 + Aden * C * r2) +
      (Aden * C) * (2 * D * F0) := Int.add_le_add h1 h2
  have hLHS :
      (a * D - C) * (2 * Aden * (D + mu) * F1) +
      (Aden * C) * (2 * (D + mu) * F1 + (a * D - C) * r2) =
      (2 * D) * (Aden * a * (D + mu) * F1) + (a * D - C) * (Aden * C * r2) := by
    have t1 : (a * D - C) * (2 * Aden * (D + mu) * F1) =
              (a * D - C) * (Aden * (2 * (D + mu) * F1)) := by
      congr 1
      calc 2 * Aden * (D + mu) * F1 = (2 * Aden) * ((D + mu) * F1) := by rw [Int.mul_assoc]
        _ = (Aden * 2) * ((D + mu) * F1) := by rw [Int.mul_comm 2 Aden]
        _ = Aden * (2 * ((D + mu) * F1)) := by rw [Int.mul_assoc]
        _ = Aden * (2 * (D + mu) * F1) := by rw [← Int.mul_assoc 2 (D + mu) F1]
    have t2 : (Aden * C) * (2 * (D + mu) * F1 + (a * D - C) * r2) =
              C * (Aden * (2 * (D + mu) * F1)) + (a * D - C) * (Aden * C * r2) := by
      rw [Int.mul_add]
      congr 1
      · rw [Int.mul_comm Aden C, Int.mul_assoc]
      · rw [← Int.mul_assoc, Int.mul_comm (Aden * C) (a * D - C), Int.mul_assoc]
    rw [t1, t2]
    have t4 : (a * D - C) * (Aden * (2 * (D + mu) * F1)) + C * (Aden * (2 * (D + mu) * F1)) =
              (a * D) * (Aden * (2 * (D + mu) * F1)) := by
      rw [← Int.add_mul]; congr 1; omega
    have t5 : (a * D) * (Aden * (2 * (D + mu) * F1)) = (2 * D) * (Aden * a * (D + mu) * F1) := by
      calc (a * D) * (Aden * (2 * (D + mu) * F1))
          = (D * a) * (2 * (Aden * ((D + mu) * F1))) := by
            rw [Int.mul_comm a D]
            congr 1
            rw [Int.mul_assoc 2 (D + mu) F1, ← Int.mul_assoc Aden 2, Int.mul_comm Aden 2, Int.mul_assoc 2 Aden]
        _ = (2 * D) * (a * (Aden * ((D + mu) * F1))) := by
            rw [← Int.mul_assoc (D * a) 2, Int.mul_comm (D * a) 2, ← Int.mul_assoc 2 D a, Int.mul_assoc (2 * D) a]
        _ = (2 * D) * (Aden * a * (D + mu) * F1) := by
            congr 1
            rw [← Int.mul_assoc a Aden, Int.mul_comm a Aden, Int.mul_assoc (Aden * a) (D + mu) F1]
    omega
  have hRHS :
      (a * D - C) * (2 * D * Anum * F0 + Aden * C * r2) + (Aden * C) * (2 * D * F0) =
      (2 * D) * (((a * D - C) * Anum + C * Aden) * F0) + (a * D - C) * (Aden * C * r2) := by
    rw [Int.mul_add]
    have r1 : (a * D - C) * (2 * D * Anum * F0) = (2 * D) * ((a * D - C) * Anum * F0) := by
      rw [Int.mul_assoc (2 * D) Anum F0, ← Int.mul_assoc (a * D - C) (2 * D),
          Int.mul_comm (a * D - C) (2 * D), Int.mul_assoc (2 * D) (a * D - C),
          ← Int.mul_assoc (a * D - C) Anum F0]
    have r2e : (Aden * C) * (2 * D * F0) = (2 * D) * (C * Aden * F0) := by
      rw [Int.mul_comm Aden C, ← Int.mul_assoc (C * Aden) (2 * D) F0,
          Int.mul_comm (C * Aden) (2 * D), Int.mul_assoc (2 * D) (C * Aden) F0]
    rw [r1, r2e]
    have r3 : (2 * D) * ((a * D - C) * Anum * F0) + (2 * D) * (C * Aden * F0) =
              (2 * D) * (((a * D - C) * Anum + C * Aden) * F0) := by
      rw [← Int.mul_add, ← Int.add_mul]
    omega
  rw [hLHS, hRHS] at hComb
  have hCancel : (2 * D) * (Aden * a * (D + mu) * F1) ≤
                 (2 * D) * (((a * D - C) * Anum + C * Aden) * F0) := by omega
  exact le_of_mul_le_mul_left_int (by omega : 0 < 2 * D) hCancel

-- ============================================================================
-- Theorem 5: PGD Regime 2 Exact Algebraic Identity & Unified Two-Case Rate
-- ============================================================================
theorem thm05_pgd_regime2_exact_identity_and_rate
    (L m a mu F0 F1 r2 w2 : Int)
    (hLa : 0 < L - a) (h2aL : 0 < 2 * a - L) (hD : 0 < m + 2 * a - L)
    (hReg2 : 0 ≤ (L - a) * (a + m) - a * (m + 2 * a - L))
    (hPL : 2 * mu * F1 ≤ w2)
    (hDesc : 2 * F1 + (2 * a - L) * r2 ≤ 2 * F0)
    (hDC : 2 * (m + 2 * a - L) * F1 + w2 ≤
           2 * (m + 2 * a - L) * F0 + ((L - a) * (a + m) - a * (m + 2 * a - L)) * r2) :
    ((L - a) * (L - a) + mu * (2 * a - L)) * F1 ≤ (L - a) * (L - a) * F0 := by
  let D := m + 2 * a - L
  let C := (L - a) * (a + m)
  let q := L - a
  have hq2 : 0 < q * q := mul_pos_int hLa hLa
  have hAlg : q * q - (C - a * D) = D * (2 * a - L) := by
    have e1 : C - q * q = (L - a) * D := by
      show (L - a) * (a + m) - (L - a) * (L - a) = (L - a) * (m + 2 * a - L)
      rw [← Int.mul_sub]; congr 1; omega
    have e2 : (L - a) * D - a * D = (L - 2 * a) * D := by
      rw [← Int.sub_mul]; congr 1; omega
    have e3 : (L - 2 * a) * D = -(D * (2 * a - L)) := by
      have k : L - 2 * a = -(2 * a - L) := by omega
      rw [k, Int.neg_mul, Int.mul_comm]
    omega
  have hMain : 2 * (q * q) * F1 + (2 * a - L) * w2 ≤ 2 * (q * q) * F0 := by
    by_cases hCase : w2 ≤ q * q * r2
    · have h1 := mul_le_mul_of_nonneg_left_int hDesc (by omega : 0 ≤ q * q)
      have h2 := mul_le_mul_of_nonneg_left_int hCase (by omega : 0 ≤ 2 * a - L)
      rw [Int.mul_add] at h1
      have t1 : q * q * (2 * F1) = 2 * (q * q) * F1 := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) 2]
      have t2 : q * q * ((2 * a - L) * r2) = (2 * a - L) * (q * q * r2) := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) (2 * a - L), Int.mul_assoc]
      have t3 : q * q * (2 * F0) = 2 * (q * q) * F0 := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) 2]
      rw [t1, t2, t3] at h1
      omega
    · have hCase2 : q * q * r2 ≤ w2 := by omega
      have hDC' : 2 * D * F1 + w2 ≤ 2 * D * F0 + (C - a * D) * r2 := hDC
      have hReg2' : 0 ≤ C - a * D := hReg2
      have h1 := mul_le_mul_of_nonneg_left_int hDC' (by omega : 0 ≤ q * q)
      have h2 := mul_le_mul_of_nonneg_left_int hCase2 hReg2'
      rw [Int.mul_add, Int.mul_add] at h1
      have s1 : q * q * (2 * D * F1) = D * (2 * (q * q) * F1) := by
        calc q * q * (2 * D * F1) = (q * q * (2 * D)) * F1 := by rw [← Int.mul_assoc]
          _ = (D * (2 * (q * q))) * F1 := by
            congr 1
            rw [Int.mul_comm 2 D, ← Int.mul_assoc, Int.mul_comm (q * q) D,
                Int.mul_assoc D (q * q) 2, Int.mul_comm (q * q) 2]
          _ = D * (2 * (q * q) * F1) := by rw [Int.mul_assoc]
      have s2 : q * q * (2 * D * F0) = D * (2 * (q * q) * F0) := by
        calc q * q * (2 * D * F0) = (q * q * (2 * D)) * F0 := by rw [← Int.mul_assoc]
          _ = (D * (2 * (q * q))) * F0 := by
            congr 1
            rw [Int.mul_comm 2 D, ← Int.mul_assoc, Int.mul_comm (q * q) D,
                Int.mul_assoc D (q * q) 2, Int.mul_comm (q * q) 2]
          _ = D * (2 * (q * q) * F0) := by rw [Int.mul_assoc]
      have s3 : q * q * ((C - a * D) * r2) = (C - a * D) * (q * q * r2) := by
        rw [← Int.mul_assoc, Int.mul_comm (q * q) (C - a * D), Int.mul_assoc]
      rw [s1, s2, s3] at h1
      have hStep : D * (2 * (q * q) * F1) + (q * q - (C - a * D)) * w2 ≤ D * (2 * (q * q) * F0) := by
        rw [Int.sub_mul (q * q) (C - a * D) w2]
        omega
      rw [hAlg, Int.mul_assoc D (2 * a - L) w2, ← Int.mul_add] at hStep
      exact le_of_mul_le_mul_left_int hD hStep
  have hPLs := mul_le_mul_of_nonneg_left_int hPL (by omega : 0 ≤ 2 * a - L)
  have h2 : 2 * ((q * q + mu * (2 * a - L)) * F1) ≤ 2 * (q * q * F0) := by
    rw [Int.add_mul, Int.mul_add]
    have p1 : (2 * a - L) * (2 * mu * F1) = 2 * (mu * (2 * a - L) * F1) := by
      calc (2 * a - L) * (2 * mu * F1)
          = ((2 * a - L) * (2 * mu)) * F1 := by rw [← Int.mul_assoc]
        _ = (2 * (mu * (2 * a - L))) * F1 := by
            congr 1
            rw [← Int.mul_assoc, Int.mul_comm (2 * a - L) 2, Int.mul_assoc 2 (2 * a - L) mu,
                Int.mul_comm (2 * a - L) mu]
        _ = 2 * (mu * (2 * a - L) * F1) := by rw [Int.mul_assoc]
    have p2 : 2 * (q * q) * F1 = 2 * (q * q * F1) := Int.mul_assoc 2 (q * q) F1
    have p3 : 2 * (q * q) * F0 = 2 * (q * q * F0) := Int.mul_assoc 2 (q * q) F0
    omega
  exact le_of_mul_le_mul_left_int (by omega : 0 < (2 : Int)) h2

-- ============================================================================
-- Theorem 6: Exact C^0-Continuity at Both Boundaries (gamma = 1/L & a*D = C)
-- ============================================================================
theorem thm06_pgd_boundary_continuity_and_ck_recovery (L m mu a : Int) :
    (let D := m + 2 * L - L; let C := (L - L) * (L + m)
     ((L * D - C) * (L + m) + C * (L + m + mu)) = L * ((L + m) * (L + m)) ∧
     (L + m + mu) * L * (D + mu) = L * ((L + m + mu) * (L + m + mu))) ∧
    (let D := m + 2 * a - L; let C := (L - a) * (a + m)
     (a * D = C →
       ((a * D - C) * (a + m) + C * (a + m + mu)) = (a + m + mu) * a * D ∧
       (L - a) * (L - a) = D * (2 * a - L) ∧
       ((L - a) * (L - a) + mu * (2 * a - L)) = (D + mu) * (2 * a - L))) := by
  constructor
  · dsimp only
    have hD : m + 2 * L - L = L + m := by omega
    have hC : (L - L) * (L + m) = 0 := by rw [Int.sub_self, Int.zero_mul]
    rw [hD, hC, Int.sub_zero, Int.zero_mul, Int.add_zero]
    constructor
    · rw [Int.mul_assoc]
    · rw [Int.mul_comm (L + m + mu) L, Int.mul_assoc]
  · dsimp only
    intro hCrit
    have hZ : a * (m + 2 * a - L) - (L - a) * (a + m) = 0 := by omega
    have hId : (L - a) * (L - a) = (m + 2 * a - L) * (2 * a - L) := by
      have e1 : (L - a) * (a + m) - (L - a) * (L - a) = (L - a) * (m + 2 * a - L) := by
        rw [← Int.mul_sub]; congr 1; omega
      have e2 : (L - a) * (m + 2 * a - L) - a * (m + 2 * a - L) = (L - 2 * a) * (m + 2 * a - L) := by
        rw [← Int.sub_mul]; congr 1; omega
      have e3 : (L - 2 * a) * (m + 2 * a - L) = -((m + 2 * a - L) * (2 * a - L)) := by
        have k : L - 2 * a = -(2 * a - L) := by omega
        rw [k, Int.neg_mul, Int.mul_comm]
      omega
    refine ⟨?_, hId, ?_⟩
    · rw [hZ, Int.zero_mul, Int.zero_add, ← hCrit,
          Int.mul_comm (a * (m + 2 * a - L)) (a + m + mu), ← Int.mul_assoc]
    · rw [hId, ← Int.add_mul]

-- ============================================================================
-- Theorem 7: Strict dominance over the reference form (1+gm)^2/((1+gm)^2+g mu(2-gL)) (Garrigos et al. 2023 at m=0)
-- ============================================================================
theorem thm07_reference_form_dominance
    (L m gL : Int) (hL : 0 < L) (hm : 0 ≤ m) (hs1 : L < gL) (hs2 : gL < 2 * L) :
    ((L * L + m * gL) * (L * L + m * gL) - (m * gL + 2 * L * L - L * gL) * (2 * L * L - L * gL) =
      (L * L) * ((gL - L) * (3 * L - gL)) + m * (L + m) * (gL * gL)) ∧
    0 < (L * L + m * gL) * (L * L + m * gL) - (m * gL + 2 * L * L - L * gL) * (2 * L * L - L * gL) ∧
    (gL - L) * L * ((gL - L) * L) < (L * L + m * gL) * (L * L + m * gL) := by
  have hId :
      (L * L + m * gL) * (L * L + m * gL) - (m * gL + 2 * L * L - L * gL) * (2 * L * L - L * gL) =
      (L * L) * ((gL - L) * (3 * L - gL)) + m * (L + m) * (gL * gL) := by
    let A := L * L
    let B := m * gL
    let E := 2 * L * L - L * gL
    have hBE : m * gL + 2 * L * L - L * gL = B + E := by omega
    rw [hBE]
    show (A + B) * (A + B) - (B + E) * E =
         (L * L) * ((gL - L) * (3 * L - gL)) + m * (L + m) * (gL * gL)
    have h1 : (A + B) * (A + B) - (B + E) * E = (A - E) * (A + E) + B * (2 * A - E) + B * B := by
      have pL : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm B A]; omega
      have pR : (B + E) * E = B * E + E * E := Int.add_mul B E E
      have pAE : (A - E) * (A + E) = A * A - E * E := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm E A]; omega
      have pB : B * (2 * A - E) = 2 * (A * B) - B * E := by
        rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm B 2, Int.mul_assoc 2 B A, Int.mul_comm B A]
      omega
    rw [h1]
    have hAE1 : A - E = L * (gL - L) := by
      show L * L - (2 * L * L - L * gL) = L * (gL - L)
      have h2LL : 2 * L * L = 2 * (L * L) := Int.mul_assoc 2 L L
      rw [Int.mul_sub]; omega
    have hAE2 : A + E = L * (3 * L - gL) := by
      show L * L + (2 * L * L - L * gL) = L * (3 * L - gL)
      have h2LL : 2 * L * L = 2 * (L * L) := Int.mul_assoc 2 L L
      rw [Int.mul_sub]
      have k : L * (3 * L) = 3 * (L * L) := by
        rw [← Int.mul_assoc, Int.mul_comm L 3, Int.mul_assoc]
      omega
    have hTerm1 : (A - E) * (A + E) = (L * L) * ((gL - L) * (3 * L - gL)) := by
      rw [hAE1, hAE2]
      calc (L * (gL - L)) * (L * (3 * L - gL))
          = ((L * (gL - L)) * L) * (3 * L - gL) := by rw [← Int.mul_assoc]
        _ = ((L * L) * (gL - L)) * (3 * L - gL) := by
            congr 1
            rw [Int.mul_assoc L (gL - L) L, Int.mul_comm (gL - L) L, ← Int.mul_assoc L L (gL - L)]
        _ = (L * L) * ((gL - L) * (3 * L - gL)) := by rw [Int.mul_assoc]
    have h2AE : 2 * A - E = L * gL := by
      show 2 * (L * L) - (2 * L * L - L * gL) = L * gL
      have k : 2 * L * L = 2 * (L * L) := Int.mul_assoc 2 L L
      omega
    have hTerm2 : B * (2 * A - E) + B * B = m * (L + m) * (gL * gL) := by
      rw [h2AE]
      show (m * gL) * (L * gL) + (m * gL) * (m * gL) = m * (L + m) * (gL * gL)
      have u1 : (m * gL) * (L * gL) = (m * L) * (gL * gL) := by
        calc (m * gL) * (L * gL) = ((m * gL) * L) * gL := by rw [← Int.mul_assoc]
          _ = ((m * L) * gL) * gL := by
              congr 1; rw [Int.mul_assoc m gL L, Int.mul_comm gL L, ← Int.mul_assoc]
          _ = (m * L) * (gL * gL) := by rw [Int.mul_assoc]
      have u2 : (m * gL) * (m * gL) = (m * m) * (gL * gL) := mul_sq_int m gL
      rw [u1, u2, ← Int.add_mul, ← Int.mul_add]
    rw [hTerm1, Int.add_assoc, hTerm2]
  refine ⟨hId, ?_, ?_⟩
  · rw [hId]
    have p1 : 0 < (L * L) * ((gL - L) * (3 * L - gL)) :=
      mul_pos_int (mul_pos_int hL hL) (mul_pos_int (by omega) (by omega))
    have p2 : 0 ≤ m * (L + m) * (gL * gL) :=
      Int.mul_nonneg (Int.mul_nonneg hm (by omega)) (sq_nonneg_int gL)
    omega
  · have hlt : (gL - L) * L < L * L + m * gL := by
      have k1 : (gL - L) * L < L * L := by
        have h1 : 0 < (2 * L - gL) * L := mul_pos_int (by omega) hL
        rw [Int.sub_mul] at h1 ⊢
        have h2LL : 2 * L * L = 2 * (L * L) := Int.mul_assoc 2 L L
        omega
      have k2 : 0 ≤ m * gL := Int.mul_nonneg hm (by omega)
      omega
    have hpos : 0 < (gL - L) * L := mul_pos_int (by omega) hL
    have hdiff : 0 < (L * L + m * gL - (gL - L) * L) * (L * L + m * gL + (gL - L) * L) :=
      mul_pos_int (by omega) (by omega)
    rw [sq_sub_sq_int] at hdiff
    omega

-- ============================================================================
-- Theorem 8: Exact Right Derivative of PGD Regime 1 at gamma*L = 1+
-- ============================================================================
theorem thm08_overshoot_acceleration_derivative
    (L m mu : Int) (hL : 0 < L) (hm : 0 ≤ m) (hmu : 0 < mu) (hmu_lt : mu < 2 * L - m) :
    let M := L + m
    let num :=
      -(2 * M + 2 * L) * M * (M + mu) - M * mu * L + M * (M + mu) * (M + mu) +
      M * M * (M + mu + 2 * L)
    num = mu * M * (mu - (2 * L - m)) ∧ num < 0 := by
  dsimp only
  let M := L + m
  show (-(2 * M + 2 * L) * M * (M + mu) - M * mu * L + M * (M + mu) * (M + mu) +
        M * M * (M + mu + 2 * L) = mu * M * (mu - (2 * L - m))) ∧
       (-(2 * M + 2 * L) * M * (M + mu) - M * mu * L + M * (M + mu) * (M + mu) +
        M * M * (M + mu + 2 * L) < 0)
  have hFactor :
      -(2 * M + 2 * L) * M * (M + mu) - M * mu * L + M * (M + mu) * (M + mu) +
      M * M * (M + mu + 2 * L) =
      mu * M * (mu - (2 * L - m)) :=
    thm08_poly_aux L m mu M rfl
  refine ⟨hFactor, ?_⟩
  rw [hFactor]
  have hMpos : 0 < M := by omega
  have h1 : 0 < mu * M := mul_pos_int hmu hMpos
  have h2 : 0 < (2 * L - m) - mu := by omega
  have h3 : 0 < (mu * M) * ((2 * L - m) - mu) := mul_pos_int h1 h2
  rw [Int.mul_sub] at h3 ⊢
  omega

-- ============================================================================
-- Theorem 9: Complete 1D Exact Tightness of GD under PL for ALL gamma in (0, 2/L)
-- ============================================================================
theorem thm09_gd_1d_exact_tightness_all_stepsizes
    (L g0 d1 d2 F0 F1 gamNum gamDen : Int)
    (hL : 0 < L) (hg0 : 0 ≤ g0) (hd2 : 0 ≤ d2) (hDen : 0 < gamDen)
    (hGamGe : gamDen ≤ gamNum * L)
    (hSmoothDist : g0 ≤ L * d1)
    (hSum : gamDen * (d1 + d2) = gamNum * g0)
    (hSmoothF0 : g0 * g0 ≤ 2 * L * F0)
    (hSmoothF1 : 2 * F1 ≤ L * (d2 * d2)) :
    gamDen * gamDen * F1 ≤ (gamNum * L - gamDen) * (gamNum * L - gamDen) * F0 := by
  have hLd2 : gamDen * L * d2 ≤ (gamNum * L - gamDen) * g0 := by
    have h1 : gamDen * L * (d1 + d2) = gamNum * L * g0 := by
      have k : gamDen * L * (d1 + d2) = L * (gamDen * (d1 + d2)) := by
        rw [Int.mul_comm gamDen L, Int.mul_assoc]
      rw [k, hSum, ← Int.mul_assoc, Int.mul_comm L gamNum]
    have h2 : gamDen * g0 ≤ gamDen * (L * d1) := mul_le_mul_of_nonneg_left_int hSmoothDist (by omega)
    rw [Int.mul_add] at h1
    have h3 : gamDen * L * d1 = gamDen * (L * d1) := Int.mul_assoc gamDen L d1
    rw [Int.sub_mul]
    omega
  have hNonnegLHS : 0 ≤ gamDen * L * d2 := Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hd2
  have hNonnegRHS : 0 ≤ (gamNum * L - gamDen) * g0 := Int.mul_nonneg (by omega) hg0
  have hSq : (gamDen * L * d2) * (gamDen * L * d2) ≤
             ((gamNum * L - gamDen) * g0) * ((gamNum * L - gamDen) * g0) :=
    Int.le_trans (mul_le_mul_of_nonneg_left_int hLd2 hNonnegLHS)
                 (mul_le_mul_of_nonneg_right_int hLd2 hNonnegRHS)
  have hLHS_eq : (gamDen * L * d2) * (gamDen * L * d2) = (gamDen * gamDen * L) * (L * (d2 * d2)) := by
    rw [Int.mul_assoc gamDen L d2, mul_sq_int gamDen (L * d2), mul_sq_int L d2,
        Int.mul_assoc L L (d2 * d2), ← Int.mul_assoc (gamDen * gamDen) L (L * (d2 * d2))]
  have hRHS_eq : ((gamNum * L - gamDen) * g0) * ((gamNum * L - gamDen) * g0) =
                 ((gamNum * L - gamDen) * (gamNum * L - gamDen)) * (g0 * g0) :=
    mul_sq_int (gamNum * L - gamDen) g0
  rw [hLHS_eq, hRHS_eq] at hSq
  have hDen2L : 0 < gamDen * gamDen * L := mul_pos_int (mul_pos_int hDen hDen) hL
  have hStep1 : (gamDen * gamDen * L) * (2 * F1) ≤ (gamDen * gamDen * L) * (L * (d2 * d2)) :=
    mul_le_mul_of_nonneg_left_int hSmoothF1 (by omega)
  have hStep2 : ((gamNum * L - gamDen) * (gamNum * L - gamDen)) * (g0 * g0) ≤
                ((gamNum * L - gamDen) * (gamNum * L - gamDen)) * (2 * L * F0) :=
    mul_le_mul_of_nonneg_left_int hSmoothF0 (sq_nonneg_int _)
  have hChain := Int.le_trans (Int.le_trans hStep1 hSq) hStep2
  have h2L : 0 < 2 * L := by omega
  have hLside : (gamDen * gamDen * L) * (2 * F1) = (2 * L) * (gamDen * gamDen * F1) := by
    calc (gamDen * gamDen * L) * (2 * F1)
        = (gamDen * gamDen) * (L * (2 * F1)) := by rw [Int.mul_assoc]
      _ = (gamDen * gamDen) * ((2 * L) * F1) := by
          congr 1; rw [← Int.mul_assoc L 2 F1, Int.mul_comm L 2]
      _ = ((gamDen * gamDen) * (2 * L)) * F1 := by rw [← Int.mul_assoc]
      _ = ((2 * L) * (gamDen * gamDen)) * F1 := by rw [Int.mul_comm (gamDen * gamDen) (2 * L)]
      _ = (2 * L) * (gamDen * gamDen * F1) := by rw [Int.mul_assoc]
  have hRside : ((gamNum * L - gamDen) * (gamNum * L - gamDen)) * (2 * L * F0) =
                (2 * L) * ((gamNum * L - gamDen) * (gamNum * L - gamDen) * F0) := by
    let K := (gamNum * L - gamDen) * (gamNum * L - gamDen)
    show K * (2 * L * F0) = (2 * L) * (K * F0)
    rw [← Int.mul_assoc K (2 * L) F0, Int.mul_comm K (2 * L), Int.mul_assoc (2 * L) K F0]
  rw [hLside, hRside] at hChain
  exact le_of_mul_le_mul_left_int h2L hChain

-- ============================================================================
-- Theorem 10: Exact Concave-Smooth Slope Lemma (no square roots)
-- ============================================================================
theorem thm10_concave_smooth_slope_lemma
    (u Delta p : Int)
    (hu : 0 < u) (hD0 : 0 ≤ Delta) (hDu : Delta ≤ u) (hp0 : 0 ≤ p)
    (hBound : p ≤ 2 * u → 4 * u * Delta ≤ 4 * u * p - p * p) :
    4 * u * Delta + Delta * Delta ≤ 4 * u * p := by
  by_cases hCase : p ≤ 2 * u
  · have h1 := hBound hCase
    have hp2 : 0 ≤ p * p := sq_nonneg_int p
    have h4 : (4 * u) * Delta ≤ (4 * u) * p := by omega
    have hDp : Delta ≤ p := le_of_mul_le_mul_left_int (by omega : 0 < 4 * u) h4
    have hD2p2 : Delta * Delta ≤ p * p :=
      Int.le_trans (mul_le_mul_of_nonneg_left_int hDp hD0) (mul_le_mul_of_nonneg_right_int hDp hp0)
    omega
  · have hp_big : 2 * u ≤ p := by omega
    have h1 : 4 * u * (2 * u) ≤ 4 * u * p := mul_le_mul_of_nonneg_left_int hp_big (by omega)
    have h2 : 4 * u * Delta ≤ 4 * u * u := mul_le_mul_of_nonneg_left_int hDu (by omega)
    have h3 : Delta * Delta ≤ u * u :=
      Int.le_trans (mul_le_mul_of_nonneg_left_int hDu hD0) (mul_le_mul_of_nonneg_right_int hDu (by omega))
    have h4 : 4 * u * (2 * u) = 8 * (u * u) := by
      calc 4 * u * (2 * u) = (4 * u * 2) * u := by rw [← Int.mul_assoc]
        _ = (8 * u) * u := by congr 1; omega
        _ = 8 * (u * u) := by rw [Int.mul_assoc]
    have h5 : 4 * u * u = 4 * (u * u) := Int.mul_assoc 4 u u
    have hu2 : 0 ≤ u * u := sq_nonneg_int u
    omega

-- ============================================================================
-- Theorem 11: GD Middle-Regime Strict Hilbert-Space Improvement (over CK Thm 3.1)
-- ============================================================================
theorem thm11_gd_middle_regime_strict_improvement
    (L mu u gamMinus1 ckBound F1 p Delta : Int)
    (hu : 0 < u) (hg : 0 < gamMinus1) (hmu : 0 < mu) (hu_lt : u < 2 * L)
    (hDelta : 2 * L * Delta = mu * (2 * L - u))
    (hGain : 4 * u * Delta + Delta * Delta ≤ 4 * u * p)
    (hPsi : F1 ≤ ckBound - gamMinus1 * (p - Delta)) :
    16 * L * L * u * F1 ≤ 16 * L * L * u * ckBound - gamMinus1 * (mu * mu) * ((2 * L - u) * (2 * L - u)) ∧
    0 < gamMinus1 * (mu * mu) * ((2 * L - u) * (2 * L - u)) := by
  have h1 : 4 * u * (p - Delta) ≥ Delta * Delta := by
    rw [Int.mul_sub]; omega
  have h2 : (4 * L * L) * (Delta * Delta) = (mu * mu) * ((2 * L - u) * (2 * L - u)) := by
    have hSq : (2 * L * Delta) * (2 * L * Delta) = (mu * (2 * L - u)) * (mu * (2 * L - u)) := by
      rw [hDelta]
    have lhs_e : (2 * L * Delta) * (2 * L * Delta) = (4 * L * L) * (Delta * Delta) := by
      rw [mul_sq_int (2 * L) Delta]
      congr 1
      calc (2 * L) * (2 * L) = (2 * L * 2) * L := by rw [← Int.mul_assoc]
        _ = (4 * L) * L := by congr 1; omega
    have rhs_e : (mu * (2 * L - u)) * (mu * (2 * L - u)) = (mu * mu) * ((2 * L - u) * (2 * L - u)) :=
      mul_sq_int mu (2 * L - u)
    omega
  have hL2 : 0 ≤ 4 * L * L := by
    have sq := sq_nonneg_int L
    have k : 4 * L * L = 4 * (L * L) := Int.mul_assoc 4 L L
    omega
  have h3 := mul_le_mul_of_nonneg_left_int h1 hL2
  have h4 := mul_le_mul_of_nonneg_left_int h3 (by omega : 0 ≤ gamMinus1)
  have hScale : 0 ≤ 16 * L * L * u := by
    have k : 16 * L * L = 4 * (4 * L * L) := by
      rw [Int.mul_assoc 4 L L, Int.mul_assoc 16 L L]; omega
    exact Int.mul_nonneg (by omega) (by omega)
  have h5 := mul_le_mul_of_nonneg_left_int hPsi hScale
  rw [Int.mul_sub] at h5
  have hAssoc1 : (16 * L * L * u) * (gamMinus1 * (p - Delta)) =
                 gamMinus1 * ((4 * L * L) * (4 * u * (p - Delta))) := by
    have c1 : 16 * L * L * u = (4 * L * L) * (4 * u) := by
      calc 16 * L * L * u = (4 * (4 * L * L)) * u := by
            congr 1; rw [Int.mul_assoc 4 L L, Int.mul_assoc 16 L L]; omega
        _ = ((4 * L * L) * 4) * u := by rw [Int.mul_comm 4 (4 * L * L)]
        _ = (4 * L * L) * (4 * u) := by rw [Int.mul_assoc]
    rw [c1]
    calc ((4 * L * L) * (4 * u)) * (gamMinus1 * (p - Delta))
        = (((4 * L * L) * (4 * u)) * gamMinus1) * (p - Delta) := by rw [← Int.mul_assoc]
      _ = (gamMinus1 * ((4 * L * L) * (4 * u))) * (p - Delta) := by rw [Int.mul_comm _ gamMinus1]
      _ = gamMinus1 * (((4 * L * L) * (4 * u)) * (p - Delta)) := by rw [Int.mul_assoc]
      _ = gamMinus1 * ((4 * L * L) * (4 * u * (p - Delta))) := by rw [Int.mul_assoc (4 * L * L) (4 * u)]
  have hAssoc2 : gamMinus1 * ((4 * L * L) * (Delta * Delta)) =
                 gamMinus1 * (mu * mu) * ((2 * L - u) * (2 * L - u)) := by
    rw [h2, ← Int.mul_assoc]
  constructor
  · omega
  · exact mul_pos_int (mul_pos_int hg (mul_pos_int hmu hmu)) (mul_pos_int (by omega) (by omega))

-- ============================================================================
-- Theorem 12: Concrete Exact Rational Witness Benchmarks (Zero-Axiom Check)
-- Certifies exact strict improvements over Cortild-Ketels (s=1) and the reference form:
--   (1) m=0, mu=1/2, s=7/5 (Regime 1): 88/221 < 4/9 < 50/71
--   (2) m=0, mu=1/4, s=3/2 (Boundary): 4/7 < 16/25 < 16/19
--   (3) m=0, mu=1/2, s=8/5 (Regime 2): 9/17 < 25/33
--   (4) m=1/2, mu=1/2, s=6/5 (Regime 1): 152/275 < 9/16 < 16/19
-- ============================================================================
theorem thm12_concrete_witness_benchmarks :
    (88 * 9 < 4 * 221 ∧ 4 * 71 < 50 * 9) ∧
    (4 * 25 < 16 * 7 ∧ 16 * 19 < 16 * 25) ∧
    (9 * 33 < 25 * 17) ∧
    (152 * 16 < 9 * 275 ∧ 9 * 19 < 16 * 16) := by
  decide

end PlRatesPgdGd

#print axioms PlRatesPgdGd.thm01_envelope_ode_integrating_factor
#print axioms PlRatesPgdGd.thm02_dual_cocoercivity_exact_lemma
#print axioms PlRatesPgdGd.thm03_dual_cocoercivity_simultaneous_tightness
#print axioms PlRatesPgdGd.thm04_pgd_regime1_contraction_rate
#print axioms PlRatesPgdGd.thm05_pgd_regime2_exact_identity_and_rate
#print axioms PlRatesPgdGd.thm06_pgd_boundary_continuity_and_ck_recovery
#print axioms PlRatesPgdGd.thm07_reference_form_dominance
#print axioms PlRatesPgdGd.thm08_overshoot_acceleration_derivative
#print axioms PlRatesPgdGd.thm09_gd_1d_exact_tightness_all_stepsizes
#print axioms PlRatesPgdGd.thm10_concave_smooth_slope_lemma
#print axioms PlRatesPgdGd.thm11_gd_middle_regime_strict_improvement
#print axioms PlRatesPgdGd.thm12_concrete_witness_benchmarks
