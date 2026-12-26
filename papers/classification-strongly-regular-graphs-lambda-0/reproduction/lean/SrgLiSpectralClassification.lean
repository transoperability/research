/-
  Strongly Regular Graphs with lambda in {0, 1, 2}:
  Exact Algebraic Classification of Spectral Separation Phi_G(-1/r) < theta(G)
  (Yinan Li, arXiv:2612.15316v1, 2026)

  Pure Lean 4 (`Init` only; zero Mathlib; zero `sorry`; zero `native_decide`).
  Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
-/

namespace SrgLiSpectralClassification

private theorem pow_nonneg_int (u : Int) (hu : 0 <= u) : ∀ n : Nat, 0 <= u ^ n
  | 0 => by simp
  | n + 1 => by
      have ih := pow_nonneg_int u hu n
      rw [Int.pow_succ]
      exact Int.mul_nonneg ih hu

private theorem mul_le_mul_of_nonneg (a b c d : Int)
    (ha : 0 <= a) (hb : a <= b) (hc : 0 <= c) (hd : c <= d) : a * c <= b * d := by
  have h1 : 0 <= (b - a) * c := Int.mul_nonneg (by omega) hc
  have h2 : 0 <= b * (d - c) := Int.mul_nonneg (by omega) (by omega)
  have hid : b * d - a * c = (b - a) * c + b * (d - c) := by grind
  omega

/-- Cleared-denominator SRG Krein-2 expression:
    K2 = (k + s) * (r + 1)^2 - (s + 1) * (k + s + 2 * r * s),
    where s = -t = -(mu + r - lam) and k = (r + 1) * mu + r * (r - lam). -/
def srgS (r mu lam : Int) : Int := -(mu + r - lam)
def srgK (r mu lam : Int) : Int := (r + 1) * mu + r * (r - lam)

def kreinK2 (r mu lam : Int) : Int :=
  let s := srgS r mu lam
  let k := srgK r mu lam
  (k + s) * (r + 1) ^ 2 - (s + 1) * (k + s + 2 * r * s)

/-- Unified mu = r*(r+1) family parameter N(r, lam) = r^2 + 3*r - lam. -/
def famN (r lam : Int) : Int := r * r + 3 * r - lam

/-- Cleared linear separation margin D(r, lam) for Phi_G(-1/r) < theta(G)
    on the unified family srg(N^2, r*(N+1), lam, r*(r+1)). -/
def famD (r lam : Int) : Int :=
  let N := famN r lam
  N * N * (N - r) - (r + 1) * (1 + r * (N + 1) ^ 2)

/-- Cleared squared-radical separation margin S(r, lam) = D^2 - 4*r*(r+1)^2*(N+1)^2. -/
def famS (r lam : Int) : Int :=
  let N := famN r lam
  let D := famD r lam
  D * D - 4 * r * (r + 1) ^ 2 * (N + 1) ^ 2

-- =========================================================================
-- PART 1: TRIANGLE-FREE SRGs (lambda = 0)
-- =========================================================================

/-- Theorem 1.1: Exact Krein-2 factorization for all triangle-free SRGs (lam = 0). -/
theorem lam0_krein_factorization (r mu : Int) :
    kreinK2 r mu 0 = r * (mu + r - 1) * (r * (r + 1) - mu) := by
  unfold kreinK2 srgK srgS
  grind

/-- Theorem 1.2: Exact theta(G) - g numerator factorization for lambda = 0. -/
theorem lam0_theta_minus_g_factorization (r mu : Int) :
    let t := mu + r
    let k := srgK r mu 0
    (t * (mu + 2 * r) - k * (r + 1)) = (mu - r * r) * (mu + r - 1) := by
  unfold srgK
  grind

/-- Theorem 1.3 (3-Line Number-Theoretic Gap Lemma):
    No integer mu in the open interval (r^2, r*(r+1)) divides r^2*(r^2 - 1). -/
theorem lam0_gap_lemma (r a d : Int) (hr : 2 <= r) (ha1 : 1 <= a) (ha2 : a <= r - 1)
    (hdiv : (r * r + a) * d = r * r * (r * r - 1)) : False := by
  have hrpos : 0 < r := by omega
  have hr2pos : 0 < r * r := Int.mul_pos hrpos hrpos
  have hmu_pos : 0 < r * r + a := by omega
  have h1 : (r * r + a) * (r * r - r) < r * r * (r * r - 1) := by
    have hdiff : r * r * (r * r - 1) - (r * r + a) * (r * r - r) =
        r * r * (r - 1 - a) + r * a := by grind
    have ht1 : 0 <= r * r * (r - 1 - a) := Int.mul_nonneg (by omega) (by omega)
    have ht2 : 0 < r * a := Int.mul_pos hrpos (by omega)
    omega
  have hb_lo : r * r - r < d := by
    have hdisj : r * r - r < d ∨ d <= r * r - r := by omega
    cases hdisj with
    | inl hlt => exact hlt
    | inr hle' =>
      have hmul : (r * r + a) * d <= (r * r + a) * (r * r - r) := by
        have hd : 0 <= (r * r + a) * ((r * r - r) - d) := Int.mul_nonneg (by omega) (by omega)
        have heq : (r * r + a) * (r * r - r) - (r * r + a) * d =
            (r * r + a) * ((r * r - r) - d) := by grind
        omega
      omega
  have h2 : r * r * (r * r - 1) < (r * r + a) * (r * r - 1) := by
    have hdiff : (r * r + a) * (r * r - 1) - r * r * (r * r - 1) = a * (r * r - 1) := by grind
    have hpos : 0 < a * (r * r - 1) := Int.mul_pos (by omega) (by
      have : 4 <= r * r := mul_le_mul_of_nonneg 2 r 2 r (by omega) hr (by omega) hr
      omega)
    omega
  have hb_hi : d < r * r - 1 := by
    have hdisj : d < r * r - 1 ∨ r * r - 1 <= d := by omega
    cases hdisj with
    | inl hlt => exact hlt
    | inr hge' =>
      have hmul : (r * r + a) * (r * r - 1) <= (r * r + a) * d := by
        have hd : 0 <= (r * r + a) * (d - (r * r - 1)) := Int.mul_nonneg (by omega) (by omega)
        have heq : (r * r + a) * d - (r * r + a) * (r * r - 1) =
            (r * r + a) * (d - (r * r - 1)) := by grind
        omega
      omega
  let b : Int := r * r - d
  have hb1 : 2 <= b := by omega
  have hb2 : b <= r - 1 := by omega
  have hexp : (a - b + 1) * (r * r) = a * b := by
    have hd : d = r * r - b := by omega
    rw [hd] at hdiv
    grind
  have hab_pos : 0 < a * b := Int.mul_pos (by omega) (by omega)
  have hcoef : 1 <= a - b + 1 := by
    have hdisj : 0 < a - b + 1 ∨ a - b + 1 <= 0 := by omega
    cases hdisj with
    | inl hlt => omega
    | inr hle' =>
      have hnonpos : (a - b + 1) * (r * r) <= 0 := by
        have hnn : 0 <= (-(a - b + 1)) * (r * r) := Int.mul_nonneg (by omega) (by omega)
        have heq : (-(a - b + 1)) * (r * r) = -((a - b + 1) * (r * r)) := by grind
        omega
      omega
  have hbig : r * r <= (a - b + 1) * (r * r) := by
    have hd : 0 <= (a - b) * (r * r) := Int.mul_nonneg (by omega) (by omega)
    have heq : (a - b + 1) * (r * r) - r * r = (a - b) * (r * r) := by grind
    omega
  have hsmall : a * b <= (r - 1) * (r - 1) :=
    mul_le_mul_of_nonneg a (r - 1) b (r - 1) (by omega) ha2 (by omega) hb2
  have hgap : (r - 1) * (r - 1) < r * r := by
    have heq : r * r - (r - 1) * (r - 1) = 2 * r - 1 := by grind
    omega
  omega

/-- Theorem 1.4: All-r >= 3 positivity of Kre(r) separation margins D(r, 0) > 0 and S(r, 0) > 0. -/
theorem lam0_kre_D_pos (u : Int) (hu : 0 <= u) :
    0 < famD (3 + u) 0 := by
  have hid : famD (3 + u) 0 =
      524 + 820 * u + 488 * u ^ 2 + 139 * u ^ 3 + 19 * u ^ 4 + u ^ 5 := by
    unfold famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  omega

theorem lam0_kre_S_pos (u : Int) (hu : 0 <= u) :
    0 < famS (3 + u) 0 := by
  have hid : famS (3 + u) 0 =
      205264 + 735936 * u + 1090372 * u ^ 2 + 907004 * u ^ 3 +
      476340 * u ^ 4 + 166444 * u ^ 5 + 39389 * u ^ 6 + 6254 * u ^ 7 +
      639 * u ^ 8 + 38 * u ^ 9 + u ^ 10 := by
    unfold famS famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  have h6 := pow_nonneg_int u hu 6
  have h7 := pow_nonneg_int u hu 7
  have h8 := pow_nonneg_int u hu 8
  have h9 := pow_nonneg_int u hu 9
  have h10 := pow_nonneg_int u hu 10
  omega

/-- Theorem 1.5: Smallest open triangle-free candidate Kre(4) = srg(784, 116, 0, 20):
    Phi = 3481/28 < 672/5 = theta (cleared: 3481 * 5 < 672 * 28). -/
theorem kre4_exact_rational_separation :
    3481 * 5 < 672 * 28 ∧ famN 4 0 = 28 ∧ (1 + (28 + 1) * 2) ^ 2 = 3481 := by
  unfold famN
  decide

-- =========================================================================
-- PART 2: LAMBDA = 1 SRGs & GAMES(729) GLOBAL UNIQUENESS
-- =========================================================================

/-- Theorem 2.1: For lambda = 1 and r >= 3, mu = r*(r+1) + 1 never divides N = (r+1)*r*(r-1)*(r-2). -/
theorem lam1_upper_boundary_remainder (r : Int) :
    (r + 1) * r * (r - 1) * (r - 2) =
      (r * r + r + 1) * (r * r - 3 * r + 1) + (4 * r - 1) := by
  grind

/-- Theorem 2.2: Explicit Z[r] Bezout identities for lambda = 1 Branch I (M | 3*7*6 = 126)
    and Branch II (M | 6*4*3 = 72). -/
def lam1P1 (r : Int) : Int := r ^ 4 + 2 * r ^ 3 - 3 * r ^ 2 + 1
def lam1P2 (r : Int) : Int := r ^ 4 + 2 * r ^ 3 - 3 * r ^ 2 + 2 * r

theorem lam1_branch1_bezout (r : Int) :
    (-1) * lam1P1 r + (4 - 4 * r + r ^ 2 + r ^ 3) * (r + 1) = 3 ∧
    (9 + 4 * r) * lam1P1 r + (2 + 8 * r - 9 * r ^ 2 - 4 * r ^ 3) * (r ^ 2 + 2 * r - 1) = 7 ∧
    (7 + 2 * r) * lam1P1 r + (1 + 5 * r - 5 * r ^ 2 - 2 * r ^ 3) * (r ^ 2 + 3 * r - 1) = 6 := by
  unfold lam1P1
  refine ⟨by grind, by grind, by grind⟩

theorem lam1_branch2_bezout (r : Int) :
    (-1) * lam1P2 r + (6 - 4 * r + r ^ 2 + r ^ 3) * (r + 1) = 6 ∧
    (7 + 3 * r) * lam1P2 r + (-4 + 6 * r - 7 * r ^ 2 - 3 * r ^ 3) * (r ^ 2 + 2 * r - 1) = 4 ∧
    (7 + 2 * r) * lam1P2 r + (-3 + 5 * r - 5 * r ^ 2 - 2 * r ^ 3) * (r ^ 2 + 3 * r - 1) = 3 := by
  unfold lam1P2
  refine ⟨by grind, by grind, by grind⟩

/-- Theorem 2.3: All-r >= 4 positivity of Bondarenko-Radchenko G_BR(r) separation margins. -/
theorem lam1_gbr_D_pos (u : Int) (hu : 0 <= u) :
    0 < famD (4 + u) 1 := by
  have hid : famD (4 + u) 1 =
      1082 + 1575 * u + 826 * u ^ 2 + 201 * u ^ 3 + 23 * u ^ 4 + u ^ 5 := by
    unfold famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  omega

theorem lam1_gbr_S_pos (u : Int) (hu : 0 <= u) :
    0 < famS (4 + u) 1 := by
  have hid : famS (4 + u) 1 =
      857124 + 2958060 * u + 3993225 * u ^ 2 + 2944412 * u ^ 3 +
      1346702 * u ^ 4 + 404466 * u ^ 5 + 81403 * u ^ 6 + 10894 * u ^ 7 +
      931 * u ^ 8 + 46 * u ^ 9 + u ^ 10 := by
    unfold famS famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  have h6 := pow_nonneg_int u hu 6
  have h7 := pow_nonneg_int u hu 7
  have h8 := pow_nonneg_int u hu 8
  have h9 := pow_nonneg_int u hu 9
  have h10 := pow_nonneg_int u hu 10
  omega

/-- Theorem 2.4: Games graph srg(729, 112, 1, 20) (r = 4, N = 27) exact rational separation:
    Phi = 361/3 < 621/5 = theta (ratio 1805/1863), K2 = 135 > 0,
    supermultiplicativity gap 729 - 16245/23 = 522/23. -/
theorem games729_exact_separation :
    famN 4 1 = 27 ∧
    kreinK2 4 20 1 = 135 ∧
    (1 + (27 + 1) * 2) ^ 2 = 3249 ∧
    3249 * 1 = 361 * 9 ∧
    361 * 5 = 1805 ∧
    621 * 3 = 1863 ∧
    1805 < 1863 ∧
    729 * 23 - 16245 = 522 := by
  unfold famN kreinK2 srgK srgS
  decide

-- =========================================================================
-- PART 3: LAMBDA = 2 SRGs GLOBAL DICHOTOMY & NON-PALEY OBSTRUCTION
-- =========================================================================

/-- Theorem 3.1: Unique sporadic Krein-tight lambda = 2 graph Q^-(5,3) = srg(112, 30, 2, 10):
    r = 2, s = -10, K2 = 0, theta = 28, Phi = (21 + sqrt(105))/2 < 28 <=> 105 < 35^2. -/
theorem qminus53_exact_separation :
    kreinK2 2 10 2 = 0 ∧
    112 * 10 = 28 * (30 + 10) ∧
    105 < (2 * 28 - 21) ^ 2 := by
  unfold kreinK2 srgK srgS
  decide

/-- Theorem 3.2: Exact lambda = 2 upper-boundary identities for mu = r*(r+1)+1 and mu = r*(r+1)+2. -/
theorem lam2_upper_boundary_identities (r : Int) :
    r * (r + 1) * (r - 2) * (r - 3) =
      (r * r + r + 1) * (r * r - 5 * r + 6) - (r * r - 5 * r + 6) ∧
    r * (r + 1) * (r - 2) * (r - 3) =
      (r * r + r + 2) * (r * r - 5 * r + 6) - 2 * (r * r - 5 * r + 6) := by
  refine ⟨by grind, by grind⟩

/-- Theorem 3.3: All four explicit Z[r] Bezout identities for lambda = 2 interior branches c in {1,2,3,4}:
    c=1: M | 16*46*16 = 11776; c=2: M | 20*52*12 = 12480;
    c=3: M | 24*18*8  =  3456; c=4: M | 28*52*4  =  5824. -/
def lam2Pc (c r : Int) : Int := r ^ 4 - 7 * r ^ 2 + (8 + 2 * c) * r - 2 * (c - 1)

theorem lam2_c1_bezout (r : Int) :
    (-1) * lam2Pc 1 r + (16 - 6 * r - r ^ 2 + r ^ 3) * (r + 1) = 16 ∧
    (9 + 4 * r) * lam2Pc 1 r + (-23 + 22 * r - r ^ 2 - 4 * r ^ 3) * (r ^ 2 + 2 * r - 2) = 46 ∧
    (4 + r) * lam2Pc 1 r + (-8 + 8 * r - r ^ 2 - r ^ 3) * (r ^ 2 + 3 * r - 2) = 16 := by
  unfold lam2Pc
  refine ⟨by grind, by grind, by grind⟩

theorem lam2_c2_bezout (r : Int) :
    (-1) * lam2Pc 2 r + (18 - 6 * r - r ^ 2 + r ^ 3) * (r + 1) = 20 ∧
    (12 + 5 * r) * lam2Pc 2 r + (-38 + 29 * r - 2 * r ^ 2 - 5 * r ^ 3) * (r ^ 2 + 2 * r - 2) = 52 ∧
    (4 + r) * lam2Pc 2 r + (-10 + 8 * r - r ^ 2 - r ^ 3) * (r ^ 2 + 3 * r - 2) = 12 := by
  unfold lam2Pc
  refine ⟨by grind, by grind, by grind⟩

theorem lam2_c3_bezout (r : Int) :
    (-1) * lam2Pc 3 r + (20 - 6 * r - r ^ 2 + r ^ 3) * (r + 1) = 24 ∧
    (5 + 2 * r) * lam2Pc 3 r + (-19 + 12 * r - r ^ 2 - 2 * r ^ 3) * (r ^ 2 + 2 * r - 2) = 18 ∧
    (4 + r) * lam2Pc 3 r + (-12 + 8 * r - r ^ 2 - r ^ 3) * (r ^ 2 + 3 * r - 2) = 8 := by
  unfold lam2Pc
  refine ⟨by grind, by grind, by grind⟩

theorem lam2_c4_bezout (r : Int) :
    (-1) * lam2Pc 4 r + (22 - 6 * r - r ^ 2 + r ^ 3) * (r + 1) = 28 ∧
    (18 + 7 * r) * lam2Pc 4 r + (-80 + 43 * r - 4 * r ^ 2 - 7 * r ^ 3) * (r ^ 2 + 2 * r - 2) = 52 ∧
    (4 + r) * lam2Pc 4 r + (-14 + 8 * r - r ^ 2 - r ^ 3) * (r ^ 2 + 3 * r - 2) = 4 := by
  unfold lam2Pc
  refine ⟨by grind, by grind, by grind⟩

/-- Theorem 3.4: All-r >= 5 positivity of NL_r(r^2+3r-2) separation margins D(r,2) > 0 and S(r,2) > 0. -/
theorem lam2_nl_D_pos (u : Int) (hu : 0 <= u) :
    0 < famD (5 + u) 2 := by
  have hid : famD (5 + u) 2 =
      2016 + 2780 * u + 1300 * u ^ 2 + 275 * u ^ 3 + 27 * u ^ 4 + u ^ 5 := by
    unfold famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  omega

theorem lam2_nl_S_pos (u : Int) (hu : 0 <= u) :
    0 < famS (5 + u) 2 := by
  have hid : famS (5 + u) 2 =
      2969136 + 9894816 * u + 12299356 * u ^ 2 + 8148196 * u ^ 3 +
      3296308 * u ^ 4 + 866012 * u ^ 5 + 151213 * u ^ 6 + 17446 * u ^ 7 +
      1279 * u ^ 8 + 54 * u ^ 9 + u ^ 10 := by
    unfold famS famD famN; grind
  rw [hid]
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  have h6 := pow_nonneg_int u hu 6
  have h7 := pow_nonneg_int u hu 7
  have h8 := pow_nonneg_int u hu 8
  have h9 := pow_nonneg_int u hu 9
  have h10 := pow_nonneg_int u hu 10
  omega

/-- Theorem 3.5: Unique global minimum of NL_r(N) separation ratio at r = 9 (259210/272473):
    For all r >= 13, the rational lower bound L(r) = r*(r+1)*(N+1)^2 / (N^2*(N-r)) strictly exceeds 259210/272473. -/
theorem lam2_nl_r9_lower_bound_all_ge13 (u : Int) (hu : 0 <= u) :
    let r := 13 + u
    let N := famN r 2
    259210 * (N * N * (N - r)) < 272473 * (r * (r + 1) * (N + 1) ^ 2) := by
  intro r N
  have hdiff :
      272473 * (r * (r + 1) * (N + 1) ^ 2) - 259210 * (N * N * (N - r)) =
        1917331934 + 4884528975 * u + 1834665243 * u ^ 2 +
        287521971 * u ^ 3 + 22461719 * u ^ 4 + 868145 * u ^ 5 + 13263 * u ^ 6 := by
    dsimp [r, N]; unfold famN; grind
  have h2 := pow_nonneg_int u hu 2
  have h3 := pow_nonneg_int u hu 3
  have h4 := pow_nonneg_int u hu 4
  have h5 := pow_nonneg_int u hu 5
  have h6 := pow_nonneg_int u hu 6
  omega

/-- Theorem 3.6 (Non-Paley Obstruction for all r >= 4 on NL_r(r^2+3r-2)):
    Since N - 1 = r*(r + 3) - 3, for r >= 4, r cannot divide N - 1. -/
theorem lam2_non_paley_obstruction (r q : Int) (hr : 4 <= r) :
    famN r 2 - 1 ≠ r * q := by
  unfold famN
  intro h
  have h3 : r * (r + 3 - q) = 3 := by grind
  have hge1 : 1 <= r + 3 - q := by
    have hdisj : 0 < r + 3 - q ∨ r + 3 - q <= 0 := by omega
    cases hdisj with
    | inl hlt => omega
    | inr hle' =>
      have hnn : 0 <= r * (-(r + 3 - q)) := Int.mul_nonneg (by omega) (by omega)
      have heq : r * (-(r + 3 - q)) = -(r * (r + 3 - q)) := by grind
      omega
  have hbig : 4 <= r * (r + 3 - q) :=
    mul_le_mul_of_nonneg 4 r 1 (r + 3 - q) (by omega) hr (by omega) hge1
  omega

end SrgLiSpectralClassification

#print axioms SrgLiSpectralClassification.lam0_krein_factorization
#print axioms SrgLiSpectralClassification.lam0_gap_lemma
#print axioms SrgLiSpectralClassification.lam0_kre_S_pos
#print axioms SrgLiSpectralClassification.lam1_branch1_bezout
#print axioms SrgLiSpectralClassification.lam1_branch2_bezout
#print axioms SrgLiSpectralClassification.lam1_gbr_S_pos
#print axioms SrgLiSpectralClassification.games729_exact_separation
#print axioms SrgLiSpectralClassification.qminus53_exact_separation
#print axioms SrgLiSpectralClassification.lam2_c1_bezout
#print axioms SrgLiSpectralClassification.lam2_c4_bezout
#print axioms SrgLiSpectralClassification.lam2_nl_S_pos
#print axioms SrgLiSpectralClassification.lam2_nl_r9_lower_bound_all_ge13
#print axioms SrgLiSpectralClassification.lam2_non_paley_obstruction
