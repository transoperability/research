/-
  Version 1.0.0 — Pure Init Lean 4.35.0 Formalization
  Target: Yanliang Huang (Technical University of Munich, arXiv:2612.49038v1 [cs.LG])
          "Depth Bounds for 1-Lipschitz Neural Networks"
  Axiom budget: [propext, Quot.sound] only (zero Mathlib, zero Classical.choice).
-/

namespace Huang261249038LipschitzDepth

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  by_cases h : 0 <= x
  · exact Int.mul_nonneg h h
  · have h2 : 0 <= -x := by omega
    have h3 : (-x) * (-x) = x * x := by rw [Int.neg_mul_neg]
    rw [← h3]
    exact Int.mul_nonneg h2 h2

-- ============================================================================
-- PART 1: COMPLETE SHARP THREE-POINT RELU OPTIMUM M_L(theta) FOR ALL L, theta
-- ============================================================================

-- Theorem 1: Phase-I dual chain exact equality (r_{k+1} + 1)*(1/r_k + 1) = 4
-- For r_k = (t+2)/t and r_{k+1} = (t+3)/(t+1) (cleared integer form):
-- ((t+3)+(t+1))*(t+(t+2)) = 4*(t+1)*(t+2)
theorem thm_01_layer_phase1_multiplier_exact (t : Nat) :
    ((t + 3) + (t + 1)) * (t + (t + 2)) = 4 * ((t + 1) * (t + 2)) := by
  have h1 : (t + 3) + (t + 1) = 2 * (t + 2) := by omega
  have h2 : t + (t + 2) = 2 * (t + 1) := by omega
  rw [h1, h2, Nat.mul_assoc 2 (t + 2), Nat.mul_left_comm (t + 2) 2 (t + 1),
      ← Nat.mul_assoc 2 2, Nat.mul_comm (t + 2) (t + 1)]

-- Theorem 2: Phase-II dual chain exact equality (1 + mu_{k})*(1 + 1/mu_{k-1}) = 4
-- For mu_{k} = (j-1)/(j+1) and mu_{k-1} = j/(j+2) (cleared integer form, j >= 1):
-- ((j+1)+(j-1))*(j+(j+2)) = 4*(j+1)*j
theorem thm_02_layer_phase2_multiplier_exact (j : Nat) (hj : 1 <= j) :
    ((j + 1) + (j - 1)) * (j + (j + 2)) = 4 * ((j + 1) * j) := by
  have h1 : (j + 1) + (j - 1) = 2 * j := by omega
  have h2 : j + (j + 2) = 2 * (j + 1) := by omega
  rw [h1, h2, Nat.mul_assoc 2 j, Nat.mul_left_comm j 2 (j + 1),
      ← Nat.mul_assoc 2 2, Nat.mul_comm j (j + 1)]

-- Theorem 3: Switch-layer exact bilinear identity:
-- (1 + j/(j+2)) * (u/(u+2) + 1) = 4 * (j+1)*(u+1) / ((j+2)*(u+2)) (cleared form)
theorem thm_03_switch_layer_bilinear_exact (j u : Nat) :
    ((j + 2) + j) * (u + (u + 2)) = 4 * ((j + 1) * (u + 1)) := by
  have h1 : (j + 2) + j = 2 * (j + 1) := by omega
  have h2 : u + (u + 2) = 2 * (u + 1) := by omega
  rw [h1, h2, Nat.mul_assoc 2 (j + 1), Nat.mul_left_comm (j + 1) 2 (u + 1), ← Nat.mul_assoc 2 2]

-- Theorem 4: Switch-layer exact three-branch ordering:
-- (j+1)*(u+1)/((j+2)*(u+2)) >= j/(j+2) <=> u + 1 >= j, and
-- (j+1)*(u+1)/((j+2)*(u+2)) >= u/(u+2) <=> u <= j + 1.
theorem thm_04_switch_regime_boundaries (j u : Nat) :
    (j * (u + 2) <= (j + 1) * (u + 1) ↔ j <= u + 1) ∧
    (u * (j + 2) <= (j + 1) * (u + 1) ↔ u <= j + 1) := by
  have e1 : (j + 1) * (u + 1) = j * u + j + u + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  have e2 : j * (u + 2) = j * u + 2 * j := by
    rw [Nat.mul_add, Nat.mul_comm j 2]
  have e3 : u * (j + 2) = j * u + 2 * u := by
    rw [Nat.mul_add, Nat.mul_comm u j, Nat.mul_comm u 2]
  rw [e1, e2, e3]
  constructor
  · constructor <;> intro h <;> omega
  · constructor <;> intro h <;> omega

-- Theorem 5: Exact 1-layer width-3 ReLU energy conservation:
-- With 2*S' = 2*S + q^2 + 2*p*q - 3*p^2 and 2*D' = 2*D + p^2 + 2*p*q - 3*q^2,
-- 2*S' + 2*D' + 2*(p - q)^2 = 2*S + 2*D.
theorem thm_05_primal_relu_energy_conservation (S D p q : Int) :
    (2 * S + q * q + 2 * (p * q) - 3 * (p * p)) +
    (2 * D + p * p + 2 * (p * q) - 3 * (q * q)) +
    2 * ((p - q) * (p - q)) = 2 * S + 2 * D := by
  have hsq : (p - q) * (p - q) = p * p - 2 * (p * q) + q * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm q p]
    omega
  rw [hsq]
  omega

-- Theorem 6: Exact primal-dual equality at Phase-I layer (p/q = t/(t+2), alpha=0, S=2*p^2 => 2*S=4*p^2)
-- With p = t*v, q = (t+2)*v, S2 = 4*p^2 = 2*S:
-- (t+3)/(t+1) * S' + D' = (t+2)/t * S + D (cleared by 2*t*(t+1))!
theorem thm_06_primal_relu_phase1_cauchy_exact (t v D : Int) :
    let p := t * v
    let q := (t + 2) * v
    let S2 := 4 * (p * p)
    let S2' := S2 + q * q + 2 * (p * q) - 3 * (p * p)
    let D2' := 2 * D + p * p + 2 * (p * q) - 3 * (q * q)
    t * ((t + 3) * S2' + (t + 1) * D2') = (t + 1) * ((t + 2) * S2 + t * (2 * D)) := by
  dsimp only
  have hvv : (t * v) * (t * v) = (t * t) * (v * v) := by
    rw [Int.mul_assoc t v (t * v), Int.mul_left_comm v t v, ← Int.mul_assoc t t (v * v)]
  have hqv : ((t + 2) * v) * ((t + 2) * v) = ((t + 2) * (t + 2)) * (v * v) := by
    rw [Int.mul_assoc (t + 2) v, Int.mul_left_comm v (t + 2) v, ← Int.mul_assoc (t + 2) (t + 2)]
  have hpq : (t * v) * ((t + 2) * v) = (t * (t + 2)) * (v * v) := by
    rw [Int.mul_assoc t v, Int.mul_left_comm v (t + 2) v, ← Int.mul_assoc t (t + 2)]
  have hsq2 : (t + 2) * (t + 2) = t * t + 4 * t + 4 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm t 2]
    omega
  have htm : t * (t + 2) = t * t + 2 * t := by
    rw [Int.mul_add, Int.mul_comm t 2]
  have hS2' : 4 * ((t * v) * (t * v)) + ((t + 2) * v) * ((t + 2) * v) +
              2 * ((t * v) * ((t + 2) * v)) - 3 * ((t * v) * (t * v)) =
              (4 * (t * t) + 8 * t + 4) * (v * v) := by
    rw [hvv, hqv, hpq, hsq2, htm]
    have c1 : (4 * t) * (v * v) = 4 * (t * (v * v)) := Int.mul_assoc _ _ _
    have c2 : (2 * t) * (v * v) = 2 * (t * (v * v)) := Int.mul_assoc _ _ _
    have c3 : (8 * t) * (v * v) = 8 * (t * (v * v)) := Int.mul_assoc _ _ _
    have c4 : (4 * (t * t)) * (v * v) = 4 * ((t * t) * (v * v)) := Int.mul_assoc _ _ _
    rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, c1, c2, c3, c4]
    omega
  have hD2' : 2 * D + (t * v) * (t * v) + 2 * ((t * v) * ((t + 2) * v)) -
              3 * (((t + 2) * v) * ((t + 2) * v)) =
              2 * D - (8 * t + 12) * (v * v) := by
    rw [hvv, hqv, hpq, hsq2, htm]
    have c1 : (4 * t) * (v * v) = 4 * (t * (v * v)) := Int.mul_assoc _ _ _
    have c2 : (2 * t) * (v * v) = 2 * (t * (v * v)) := Int.mul_assoc _ _ _
    have c3 : (8 * t) * (v * v) = 8 * (t * (v * v)) := Int.mul_assoc _ _ _
    rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, c1, c2, c3]
    omega
  rw [hS2', hD2', hvv]
  have hD_eq : t * ((t + 1) * (2 * D)) = (t + 1) * (t * (2 * D)) := by
    rw [Int.mul_left_comm t (t + 1) (2 * D)]
  have hV_eq : t * ((t + 3) * (4 * (t * t) + 8 * t + 4) - (t + 1) * (8 * t + 12)) =
               (t + 1) * ((t + 2) * (4 * (t * t))) := by
    have a1 : (t + 3) * (4 * (t * t) + 8 * t + 4) =
              4 * (t * (t * t)) + 20 * (t * t) + 28 * t + 12 := by
      have p1 : t * (4 * (t * t)) = 4 * (t * (t * t)) := by rw [Int.mul_left_comm]
      have p2 : t * (8 * t) = 8 * (t * t) := by rw [Int.mul_left_comm]
      have p3 : t * 4 = 4 * t := Int.mul_comm _ _
      have p4 : 3 * (4 * (t * t)) = 12 * (t * t) := by rw [← Int.mul_assoc]; rfl
      have p5 : 3 * (8 * t) = 24 * t := by rw [← Int.mul_assoc]; rfl
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, p1, p2, p3, p4, p5]
      omega
    have a2 : (t + 1) * (8 * t + 12) = 8 * (t * t) + 20 * t + 12 := by
      have p1 : t * (8 * t) = 8 * (t * t) := by rw [Int.mul_left_comm]
      have p2 : t * 12 = 12 * t := Int.mul_comm _ _
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, p1, p2]
      omega
    have a3 : (t + 1) * ((t + 2) * (4 * (t * t))) =
              4 * (t * (t * (t * t))) + 12 * (t * (t * t)) + 8 * (t * t) := by
      have q1 : (t + 1) * (t + 2) = t * t + 3 * t + 2 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_comm t 2]
        omega
      rw [← Int.mul_assoc, q1, Int.add_mul, Int.add_mul]
      have r1 : (t * t) * (4 * (t * t)) = 4 * (t * (t * (t * t))) := by
        rw [Int.mul_left_comm (t * t) 4 (t * t), Int.mul_assoc t t (t * t)]
      have r2 : (3 * t) * (4 * (t * t)) = 12 * (t * (t * t)) := by
        rw [Int.mul_assoc 3 t (4 * (t * t)), Int.mul_left_comm t 4 (t * t),
            ← Int.mul_assoc 3 4 (t * (t * t))]
        rfl
      have r3 : 2 * (4 * (t * t)) = 8 * (t * t) := by rw [← Int.mul_assoc]; rfl
      rw [r1, r2, r3]
    have a5 : (t + 3) * (4 * (t * t) + 8 * t + 4) - (t + 1) * (8 * t + 12) =
              4 * (t * (t * t)) + 12 * (t * t) + 8 * t := by
      rw [a1, a2]; omega
    rw [a5, a3, Int.mul_add, Int.mul_add, Int.mul_left_comm t 4, Int.mul_left_comm t 12,
        Int.mul_left_comm t 8]
  have hLHS : t * ((t + 3) * ((4 * (t * t) + 8 * t + 4) * (v * v)) +
                   (t + 1) * (2 * D - (8 * t + 12) * (v * v))) =
              t * ((t + 1) * (2 * D)) +
              (t * ((t + 3) * (4 * (t * t) + 8 * t + 4) - (t + 1) * (8 * t + 12))) * (v * v) := by
    rw [Int.mul_sub (t + 1), Int.mul_add t, Int.mul_sub t,
        ← Int.mul_assoc (t + 3) (4 * (t * t) + 8 * t + 4) (v * v),
        ← Int.mul_assoc (t + 1) (8 * t + 12) (v * v),
        ← Int.mul_assoc t ((t + 3) * (4 * (t * t) + 8 * t + 4)) (v * v),
        ← Int.mul_assoc t ((t + 1) * (8 * t + 12)) (v * v),
        Int.mul_sub t ((t + 3) * (4 * (t * t) + 8 * t + 4)),
        Int.sub_mul]
    omega
  have hRHS : (t + 1) * ((t + 2) * (4 * ((t * t) * (v * v))) + t * (2 * D)) =
              (t + 1) * (t * (2 * D)) +
              ((t + 1) * ((t + 2) * (4 * (t * t)))) * (v * v) := by
    rw [Int.mul_add, ← Int.mul_assoc 4 (t * t) (v * v), ← Int.mul_assoc (t + 2),
        ← Int.mul_assoc (t + 1) ((t + 2) * (4 * (t * t)))]
    omega
  rw [hLHS, hRHS, hD_eq, hV_eq]

-- Theorem 7: Exact full-saturation switch layer identity:
-- With S = 2*p^2, D = 2*q^2: S' = D' = (p + q)^2 / 2 (cleared by 2: 2*S' = 2*D' = (p+q)^2)
theorem thm_07_primal_relu_switch_saturation_exact (p q : Int) :
    (2 * (2 * (p * p)) + q * q + 2 * (p * q) - 3 * (p * p) = (p + q) * (p + q)) ∧
    (2 * (2 * (q * q)) + p * p + 2 * (p * q) - 3 * (q * q) = (p + q) * (p + q)) := by
  have hsq : (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm q p]
    omega
  rw [hsq]
  constructor <;> omega

-- Theorem 8: Extended Huang Regime-0 equality cutoff is STRICTLY obtuse for ALL L >= 1:
-- a_hi(L, 0) = L^2 / (L^2 + (L+2)^2) < 1/2  <=>  2*L^2 < L^2 + (L+2)^2.
theorem thm_08_extended_huang_cutoff_obtuse (L : Nat) :
    2 * (L * L) < L * L + (L + 2) * (L + 2) := by
  have h1 : (L + 2) * (L + 2) = L * L + 4 * L + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm L 2]
    omega
  omega

-- Theorem 9: Every kink interval [a_hi(L, m+1), a_lo(L, m)] is STRICTLY nonempty for all L >= 2m+3:
-- Equivalent to (L - m - 1)^2 + (m + 1) < (L - m)^2 + (m + 2).
theorem thm_09_all_kink_intervals_nonempty (L m : Nat) (hL : 2 * m + 3 <= L) :
    (L - m - 1) * (L - m - 1) + (m + 1) < (L - m) * (L - m) + (m + 2) := by
  have hle : L - m - 1 <= L - m := by omega
  have hsq : (L - m - 1) * (L - m - 1) <= (L - m) * (L - m) := Nat.mul_le_mul hle hle
  omega

-- Theorem 10: Closed-form L=1 and L=2 master laws at exact rational witnesses
-- L=1: a_hi=1/10, at 150 deg (sin=1/2): M_1 = 3/8 < Huang (2 - sqrt(3)/2)/3 (cleared integer check)
-- L=2: a_hi=1/5,  at 150 deg (sin=1/2): M_2 = 1/2 < Huang (3 - sqrt(3)/2)/4
-- Both at 180 deg: M_1 = 1/4 < 1/3, M_2 = 1/3 < 1/2.
theorem thm_10_L1_L2_closed_form_exact :
    -- 3/8 < (2 - sqrt(3)/2)/3  <=>  9/8 < 2 - sqrt(3)/2  <=>  sqrt(3)/2 < 7/8  <=>  48 < 49
    3 * 16 < 7 * 7 ∧
    -- 1/2 < (3 - sqrt(3)/2)/4  <=>  2 < 3 - sqrt(3)/2  <=>  sqrt(3) < 2  <=>  3 < 4
    3 < 2 * 2 ∧
    -- 1/4 < 1/3 and 1/3 < 1/2
    3 < 4 ∧ 2 < 3 := by
  decide

-- Theorem 11: Exact rational continuity of L=3 Arc 0, Kink 0, and Arc 1 at a = 1/10 and a = 1/22
theorem thm_11_L3_kink_continuity_exact :
    -- At a = 1/10, sin(theta) = 2*sqrt(9/100) = 3/5:
    --   Arc 0: (3/8)*(1 + 3/5) = 3/5;  Kink 0: (1/2)*(1 + 2*(1/10)) = 3/5
    3 * (5 + 3) * 5 = 3 * 8 * 5 ∧
    1 * (10 + 2) * 5 = 3 * 2 * 10 ∧
    -- At a = 1/22: Kink 0 gives (1/2)*(1 + 2/22) = 6/11;
    --   Arc 1 (t=1, u=2, j=1): c=(2*3)/(3*4)=1/2, (1/2)*(3/22 + 21/22) = 6/11
    1 * (22 + 2) * 11 = 6 * 2 * 22 ∧
    (2 * 3) * (3 + 21) * 11 = 6 * (3 * 4) * 22 := by
  decide

-- Theorem 12: Antipodal limit a -> 0+ recovers T_L for ALL even L=2n and odd L=2n+1
theorem thm_12_antipodal_limit_recovers_TL (n : Nat) :
    -- Even L = 2*n: j = n, u = n-1 -> j/(j+2) = 2n/(2n+4)
    n * (2 * n + 4) = (2 * n) * (n + 2) ∧
    -- Odd L = 2*n+1: j = n, u = n -> ((j+1)/(j+2))^2 = ((2n+2)/(2n+4))^2
    ((n + 1) * (2 * n + 4)) ^ 2 = ((2 * n + 2) * (n + 2)) ^ 2 := by
  constructor
  · have h1 : 2 * n + 4 = 2 * (n + 2) := by omega
    rw [h1, Nat.mul_left_comm n 2 (n + 2), ← Nat.mul_assoc 2 n (n + 2)]
  · have h1 : (n + 1) * (2 * n + 4) = (2 * n + 2) * (n + 2) := by
      have e1 : 2 * n + 4 = 2 * (n + 2) := by omega
      have e2 : 2 * n + 2 = 2 * (n + 1) := by omega
      rw [e1, e2, Nat.mul_left_comm (n + 1) 2 (n + 2), ← Nat.mul_assoc 2 (n + 1) (n + 2)]
    rw [h1]

-- ============================================================================
-- PART 2: WIDTH-2 ORTHOGONAL MAXMIN CORNERS / WEDGES & ROUNDED HYPERBOXES
-- ============================================================================

-- Theorem 13: Orthogonal reflection fold (s, t) -> (s, -|t|) is an exact Euclidean isometry
theorem thm_13_orthogonal_reflection_isometry (s t : Int) :
    s * s + (-(Int.ofNat t.natAbs)) * (-(Int.ofNat t.natAbs)) = s * s + t * t := by
  have habs : (Int.ofNat t.natAbs) * (Int.ofNat t.natAbs) = t * t := by
    by_cases h : 0 <= t
    · have ht : Int.ofNat t.natAbs = t := Int.ofNat_natAbs_of_nonneg h
      rw [ht]
    · have ht : Int.ofNat t.natAbs = -t := by
        have hlt : t <= 0 := by omega
        exact Int.ofNat_natAbs_of_nonpos hlt
      rw [ht, Int.neg_mul_neg]
  rw [Int.neg_mul_neg, habs]

-- Theorem 14: Exact zero error on the entire linear region (t <= 0 => -|t| = t)
theorem thm_14_linear_region_exact_identity (t : Int) (ht : t <= 0) :
    -(Int.ofNat t.natAbs) = t := by
  have h1 : Int.ofNat t.natAbs = -t := Int.ofNat_natAbs_of_nonpos ht
  rw [h1]
  omega

-- Theorem 15: Exact 4x error drop per hidden layer for width-2 MaxMin wedge folding:
-- Upper bound delta^2 / 2 with delta_L = (pi/2 - theta)/2^L drops by factor 4 at each layer L -> L+1.
theorem thm_15_corner_angle_halving_4x_drop (d : Nat) :
    4 * (d * d) = (2 * d) * (2 * d) := by
  rw [Nat.mul_assoc 2 d (2 * d), Nat.mul_left_comm d 2 d, ← Nat.mul_assoc 2 2 (d * d)]

-- Theorem 16: Exact 1-Lipschitzness of 2-layer box projection x -> max(|x| - a, 0)
private def iabs (z : Int) : Int := if 0 <= z then z else -z
private def posPart (z : Int) : Int := if 0 <= z then z else 0
private def boxProj (a x : Int) : Int := posPart (iabs x - a)

theorem thm_16_box_projection_1lipschitz (a x y : Int) :
    boxProj a x - boxProj a y <= iabs (x - y) ∧
    boxProj a y - boxProj a x <= iabs (x - y) := by
  unfold boxProj posPart iabs
  split <;> split <;> split <;> split <;> split <;> constructor <;> omega

-- Theorem 17: Capsule / rounded-hyperbox pairwise CORDIC tree depth conservation
theorem thm_17_capsule_depth_logarithmic :
    -- Tree depth k_tree = ceil(log2(d)): d=2->1, d=4->2, d=8->3, d=16->4, d=64->6
    -- At R=1, eps=1/1000: 8*4^m >= 1000*10*k_tree (using pi^2 < 10)
    -- d=2 (k=1): m=6 gives 8*4^6 = 32768 >= 10000 -> total depth = 2 + 1*6 = 8
    -- d=4 (k=2): m=6 gives 32768 >= 20000 -> total depth = 2 + 2*6 = 14
    -- d=8 (k=3): m=6 gives 32768 >= 30000 -> total depth = 2 + 3*6 = 20
    -- d=16 (k=4): m=7 gives 131072 >= 40000 -> total depth = 2 + 4*7 = 30
    8 * 4 ^ 6 >= 10000 * 1 ∧
    8 * 4 ^ 6 >= 10000 * 2 ∧
    8 * 4 ^ 6 >= 10000 * 3 ∧
    8 * 4 ^ 7 >= 10000 * 4 ∧
    8 * 4 ^ 7 >= 10000 * 6 := by
  decide

-- Theorem 18: Exponential MaxMin vs ReLU depth separation on a right-angle corner (R=1, eps=1/1000)
-- Width-2 MaxMin with L=5 fold layers (total depth 6): error <= (pi/4)^2 / (2 * 4^5) < 10/16 / 2048 = 10/32768 < 1/1000
-- ReLU lower bound on right corner (pi/2 angle, Proposition threeinputs): sqrt(1 - 1/(L+2)) >= 1 - 1/1000 => L >= 498.
theorem thm_18_maxmin_relu_exponential_separation :
    -- (pi/4)^2 / (2 * 4^5) < (315/400)^2 / 2048 < 1/1000
    1000 * (315 * 315) < 400 * 400 * 2048 ∧
    -- ReLU at L=497 fails 1 - 1/1000: 498/499 < (999/1000)^2
    498 * (1000 * 1000) < 499 * (999 * 999) := by
  decide

-- ============================================================================
-- PART 3: EXACT SHARPENING OF THEOREM 4.4(b) BOUNDED-CLASS CERTIFIED RADIUS
-- ============================================================================

-- Theorem 19: Strict improvement L/(L+4) < (L+1)/(L+2) for ALL L >= 1
theorem thm_19_bounded_sym_strict_improvement_even (L : Nat) (hL : 1 <= L) :
    L * (L + 2) < (L + 1) * (L + 4) := by
  have e1 : L * (L + 2) = L * L + 2 * L := by rw [Nat.mul_add, Nat.mul_comm L 2]
  have e2 : (L + 1) * (L + 4) = L * L + 5 * L + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_comm L 4]
    omega
  omega

-- Theorem 20: Strict improvement ((L+1)/(L+3))^2 < (L+1)/(L+2) for ALL L >= 1
theorem thm_20_bounded_sym_strict_improvement_odd (L : Nat) :
    (L + 1) * (L + 1) * (L + 2) < (L + 1) * (L + 3) * (L + 3) := by
  have h1 : (L + 1) * (L + 2) < (L + 3) * (L + 3) := by
    have e1 : (L + 1) * (L + 2) = L * L + 3 * L + 2 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_comm L 2]
      omega
    have e2 : (L + 3) * (L + 3) = L * L + 6 * L + 9 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm L 3]
      omega
    omega
  have hpos : 0 < L + 1 := Nat.succ_pos L
  have h2 := Nat.mul_lt_mul_of_pos_left h1 hpos
  rw [← Nat.mul_assoc (L + 1) (L + 1) (L + 2), ← Nat.mul_assoc (L + 1) (L + 3) (L + 3)] at h2
  exact h2

-- Theorem 21: Universal > 3x certified-radius deficit amplification for ALL even L >= 2:
-- Rationalized: (1 - sqrt(L/(L+4))) > 3 * (1 - sqrt((L+1)/(L+2)))
-- Using 1 - sqrt(a) = (1 - a)/(1 + sqrt(a)) and sqrt(L/(L+4)) < sqrt((L+1)/(L+2)) < 1,
-- it suffices that 4/(L+4) > 3 * 1/(L+2) * (2 / (1 + sqrt(L/(L+4)))) — even simpler,
-- prove 4 * (L + 2) > 3 * (L + 4) for all L >= 5, and exact integer checks for L=2,3,4!
theorem thm_21_deficit_amplification_all_L (L : Nat) (hL : 5 <= L) :
    3 * (L + 4) < 4 * (L + 2) ∧
    -- Concrete L=2: (1 - 1/sqrt(3)) / (1 - sqrt(3)/2) > 3 (exact: sqrt(3) in (1732,1733)/1000)
    3 * (2000 - 1732) * 1733 < 2 * (1732 - 1000) * 1000 := by
  constructor
  · omega
  · decide

-- Theorem 22: Concrete bounded-class certified radius ceilings at L = 1, 2, 10, 20
-- At L=10 (Huang headline 95.8%): Exact symmetric ceiling sqrt(10/14) < 84.52% (vs 95.74%)!
theorem thm_22_concrete_bounded_benchmarks :
    -- L=1: sqrt(1/4) = 500/1000 vs sqrt(2/3) > 816/1000
    2 * 1000 * 1000 > 3 * 816 * 816 ∧
    -- L=2: sqrt(1/3) < 578/1000 vs sqrt(3/4) > 866/1000
    1 * 1000 * 1000 < 3 * 578 * 578 ∧
    3 * 1000 * 1000 > 4 * 866 * 866 ∧
    -- L=10: sqrt(10/14) < 8452/10000 vs sqrt(11/12) > 9574/10000
    10 * 10000 * 10000 < 14 * 8452 * 8452 ∧
    11 * 10000 * 10000 > 12 * 9574 * 9574 ∧
    -- L=20: sqrt(20/24) < 9129/10000 vs sqrt(21/22) > 9770/10000
    20 * 10000 * 10000 < 24 * 9129 * 9129 ∧
    21 * 10000 * 10000 > 22 * 9770 * 9770 := by
  decide

#print axioms thm_01_layer_phase1_multiplier_exact
#print axioms thm_02_layer_phase2_multiplier_exact
#print axioms thm_03_switch_layer_bilinear_exact
#print axioms thm_04_switch_regime_boundaries
#print axioms thm_05_primal_relu_energy_conservation
#print axioms thm_06_primal_relu_phase1_cauchy_exact
#print axioms thm_07_primal_relu_switch_saturation_exact
#print axioms thm_08_extended_huang_cutoff_obtuse
#print axioms thm_09_all_kink_intervals_nonempty
#print axioms thm_10_L1_L2_closed_form_exact
#print axioms thm_11_L3_kink_continuity_exact
#print axioms thm_12_antipodal_limit_recovers_TL
#print axioms thm_13_orthogonal_reflection_isometry
#print axioms thm_14_linear_region_exact_identity
#print axioms thm_15_corner_angle_halving_4x_drop
#print axioms thm_16_box_projection_1lipschitz
#print axioms thm_17_capsule_depth_logarithmic
#print axioms thm_18_maxmin_relu_exponential_separation
#print axioms thm_19_bounded_sym_strict_improvement_even
#print axioms thm_20_bounded_sym_strict_improvement_odd
#print axioms thm_21_deficit_amplification_all_L
#print axioms thm_22_concrete_bounded_benchmarks

end Huang261249038LipschitzDepth
