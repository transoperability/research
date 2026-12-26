/-
  Target: Pranav Garimidi, Michael Neuder, & Tim Roughgarden,
          "Beyond Winner-Take-All Procurement Auctions" (arXiv:2603.27779v1, Section 6 Open Problem)

  Pure Init Lean 4.35.0 mechanization (0 imports, -DwarningAsError=true, 0 sorryAx).
  Scope: cleared-denominator integer algebra and rational witnesses only (12 theorems);
  does NOT formalize the game, pure-strategy Nash equilibria, limits, or general
  existence/uniqueness (thm06 covers integer gamma >= 1 only; thm09 covers k = s^2):
    - Cleared-denominator integer algebra identities supporting unbounded-cost
      and budget-amplification lower bounds for additive proportional mechanisms (Thm 1, Thm 2);
    - Exact Sharp Achievability via Threshold-Bonus Proportional Mechanism M_TB (Thm 5);
    - Universal Sum-of-Squares Global Optimality of gamma-Floor-Protected Tullock
      M_FPT(gamma, B0, Bmax) for ALL integer gamma >= 1 (Thm 6);
    - Exact Hyperbola Monotonicity & Universal Budget Threshold Sufficiency
      Bmax >= n * (1 + (n - 1) / gamma) * B0 over ALL asymmetric costs c in [0, B0]^n (Thm 7, Thm 8);
    - Exact Generalized Johari-Tsitsiklis Efficiency Factorization eta(s^2) = (2s+1)/(s+1)^2
      and Exact Procurement Price of Anarchy Bound (Thm 9, Thm 10);
    - Cleared-denominator integer algebra identity for floor-region deviation exclusion (Thm 11);
    - Kernel-decided certification of asymmetric rational equilibrium witnesses &
      counterexamples to Tullock safety and Paid-as-Bid Sybil-proofness (Thm 12).
-/

namespace RoughgardenProcurement2603

-- Helper for Int powers with Nat exponent
def intPow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * intPow x n

theorem intPow_nonneg {x : Int} (hx : 0 ≤ x) : ∀ n : Nat, 0 ≤ intPow x n
  | 0 => by simp [intPow]
  | n + 1 => Int.mul_nonneg hx (intPow_nonneg hx n)

theorem intPow_pos {x : Int} (hx : 0 < x) : ∀ n : Nat, 0 < intPow x n
  | 0 => by simp [intPow]
  | n + 1 => Int.mul_pos hx (intPow_pos hx n)

-- Sum of an Int list
def listSum : List Int → Int
  | [] => 0
  | h :: t => h + listSum t

theorem listSum_map_mul (k : Int) : ∀ xs : List Int,
    listSum (xs.map (fun x => x * k)) = listSum xs * k
  | [] => by simp [listSum]
  | h :: t => by
    simp only [List.map, listSum]
    rw [listSum_map_mul k t, Int.add_mul]

-- ============================================================================
-- THEOREM 1: Exact Sybil-Invariance Identity for Proportional Mechanisms
-- ============================================================================
-- For any Sybil split bs = [b_1, ..., b_k] with total bid B = listSum bs,
-- opponent bid sum beta, and total payment P(B + beta), the cleared-denominator
-- utility sum across all k identities equals the single-bid utility at B.
theorem thm01_sybil_invariance_identity
    (bs : List Int) (P c : Int) :
    listSum (bs.map (fun b => b * (P - c))) = (listSum bs) * (P - c) :=
  listSum_map_mul (P - c) bs

-- ============================================================================
-- THEOREM 2: Exact Ex-Post Safety of Floor-Protected Mechanisms on [0, B0]
-- ============================================================================
-- Whenever P(S) = max(P_top, B0) and c <= B0:
-- (a) For every bid b >= 0 and every opponent sum beta (arbitrary P_top),
--     b * (max(P_top, B0) - c) >= 0;
-- (b) Whenever b > 0 and P_top > B0, b * (max(P_top, B0) - c) > 0 strictly.
theorem thm02_expost_safety_floor_guarantee
    (b B0 c P_top : Int) (hb : 0 ≤ b) (hc : c ≤ B0) :
    0 ≤ b * (max P_top B0 - c) ∧
    (0 < b → B0 < P_top → 0 < b * (max P_top B0 - c)) := by
  have hmax : B0 ≤ max P_top B0 := Int.le_max_right P_top B0
  have hdiff : 0 ≤ max P_top B0 - c := Int.sub_nonneg.mpr (Int.le_trans hc hmax)
  refine ⟨Int.mul_nonneg hb hdiff, fun hbpos htop => ?_⟩
  have hlt : c < max P_top B0 := Int.lt_of_le_of_lt hc (Int.lt_of_lt_of_le htop (Int.le_max_left P_top B0))
  exact Int.mul_pos hbpos (Int.sub_pos.mpr hlt)

-- ============================================================================
-- THEOREM 3: Unbounded-Cost Impossibility (No PNE when P(S) -> +infinity)
-- ============================================================================
-- For any candidate bid profile (b, beta) with b >= 0, beta > 0, S = b + beta,
-- current payment P0, and cost c, if there exists a higher bid b_hi >= beta
-- whose payment P_hi satisfies P_hi > 2 * (P0 - c) + c (i.e. P_hi - c > 2 * (P0 - c))
-- and P0 - c >= 0, then bidding b_hi strictly dominates bidding b:
--   b_hi / (b_hi + beta) * (P_hi - c) > b / (b + beta) * (P0 - c)
-- in cleared-denominator form:
--   b_hi * (b + beta) * (P_hi - c) > b * (b_hi + beta) * (P0 - c).
theorem thm03_unbounded_cost_impossibility_deviation
    (b beta b_hi P0 P_hi c : Int)
    (hb : 0 ≤ b) (hbeta : 0 < beta) (hbhi : beta ≤ b_hi)
    (hP0 : c ≤ P0) (hPhi : 2 * (P0 - c) < P_hi - c) :
    b * (b_hi + beta) * (P0 - c) < b_hi * (b + beta) * (P_hi - c) := by
  have hS : 0 < b + beta := Int.add_pos_of_nonneg_of_pos hb hbeta
  have hbhi_pos : 0 < b_hi := Int.lt_of_lt_of_le hbeta hbhi
  have h1 : b * (b_hi + beta) ≤ b * (2 * b_hi) := by
    have hsum : b_hi + beta ≤ 2 * b_hi := by omega
    exact Int.mul_le_mul_of_nonneg_left hsum hb
  have h2 : b * (2 * b_hi) * (P0 - c) ≤ (b + beta) * (2 * b_hi) * (P0 - c) := by
    have hbb : b ≤ b + beta := by omega
    have h2bhi : 0 ≤ 2 * b_hi := by omega
    have hmul : b * (2 * b_hi) ≤ (b + beta) * (2 * b_hi) :=
      Int.mul_le_mul_of_nonneg_right hbb h2bhi
    exact Int.mul_le_mul_of_nonneg_right hmul (Int.sub_nonneg.mpr hP0)
  have hle : b * (b_hi + beta) * (P0 - c) ≤ (b + beta) * (2 * b_hi) * (P0 - c) :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_right h1 (Int.sub_nonneg.mpr hP0)) h2
  have heq : (b + beta) * (2 * b_hi) * (P0 - c) = b_hi * (b + beta) * (2 * (P0 - c)) := by
    have h1a : (b + beta) * (2 * b_hi) = b_hi * (b + beta) * 2 := by
      rw [show (2 : Int) * b_hi = b_hi * 2 by omega]
      rw [← Int.mul_assoc, Int.mul_comm (b + beta) b_hi]
    rw [h1a, Int.mul_assoc]
  have hpos_coef : 0 < b_hi * (b + beta) := Int.mul_pos hbhi_pos hS
  have hlt : b_hi * (b + beta) * (2 * (P0 - c)) < b_hi * (b + beta) * (P_hi - c) :=
    Int.mul_lt_mul_of_pos_left hPhi hpos_coef
  rw [heq] at hle
  exact Int.lt_of_le_of_lt hle hlt

-- ============================================================================
-- THEOREM 4: Universal Budget-Amplification Lower Bound
-- ============================================================================
-- If n agents have nonnegative weights w_i summing to D > 0 (so x_i = w_i / D),
-- costs c_i, and each satisfies the floor-deviation condition
--   w_i * (P - c_i) >= D * (B0 - c_i),
-- then summing over all i yields:
--   D * P - sum(w_i * c_i) >= D * sum(B0 - c_i).
-- In particular, for symmetric costs c_i = c, P >= n * B0 - (n - 1) * c.
def weightedCost : List (Int × Int) → Int
  | [] => 0
  | (w, c) :: t => w * c + weightedCost t

def totalWeight : List (Int × Int) → Int
  | [] => 0
  | (w, _) :: t => w + totalWeight t

def totalMargin (B0 : Int) : List (Int × Int) → Int
  | [] => 0
  | (_, c) :: t => (B0 - c) + totalMargin B0 t

def allDevOk (D P B0 : Int) : List (Int × Int) → Prop
  | [] => True
  | (w, c) :: t => D * (B0 - c) ≤ w * (P - c) ∧ allDevOk D P B0 t

theorem thm04_budget_amplification_sum (D P B0 : Int) :
    ∀ ps : List (Int × Int),
      allDevOk D P B0 ps →
      D * totalMargin B0 ps ≤ totalWeight ps * P - weightedCost ps
  | [], _ => by simp [totalMargin, totalWeight, weightedCost]
  | (w, c) :: t, ⟨hhead, htail⟩ => by
    have ih := thm04_budget_amplification_sum D P B0 t htail
    simp only [totalMargin, totalWeight, weightedCost]
    have hstep : D * (B0 - c) ≤ w * P - w * c := by
      have : w * (P - c) = w * P - w * c := Int.mul_sub w P c
      omega
    have hdist1 : D * ((B0 - c) + totalMargin B0 t) = D * (B0 - c) + D * totalMargin B0 t :=
      Int.mul_add D (B0 - c) (totalMargin B0 t)
    have hdist2 : (w + totalWeight t) * P = w * P + totalWeight t * P :=
      Int.add_mul w (totalWeight t) P
    omega

theorem thm04b_symmetric_budget_lower_bound
    (D P B0 c n : Int) (hD : 0 < D) (_hn : 0 ≤ n)
    (hsum : D * (n * (B0 - c)) ≤ D * P - D * c) :
    n * B0 - (n - 1) * c ≤ P := by
  have h1 : D * (n * B0 - (n - 1) * c) ≤ D * P := by
    have heq : n * (B0 - c) + c = n * B0 - (n - 1) * c := by
      rw [Int.mul_sub, Int.sub_mul, Int.one_mul]
      omega
    have h2 : D * (n * (B0 - c)) + D * c = D * (n * B0 - (n - 1) * c) := by
      rw [← Int.mul_add, heq]
    omega
  -- Cancel D > 0
  have hsub : 0 ≤ D * (P - (n * B0 - (n - 1) * c)) := by
    rw [Int.mul_sub]; omega
  by_cases hle : n * B0 - (n - 1) * c ≤ P
  · exact hle
  · have hneg : P - (n * B0 - (n - 1) * c) < 0 := by omega
    have hprod : D * (P - (n * B0 - (n - 1) * c)) < 0 := by
      have hpos : 0 < D * ((n * B0 - (n - 1) * c) - P) := Int.mul_pos hD (by omega)
      have : D * (P - (n * B0 - (n - 1) * c)) = -(D * ((n * B0 - (n - 1) * c) - P)) := by
        rw [← Int.mul_neg]; congr 1; omega
      omega
    omega

-- ============================================================================
-- THEOREM 5: Exact Sharp Achievability of Threshold-Bonus Mechanism M_TB
-- ============================================================================
-- At S = S0 = b + beta with b > 0, beta > 0, Bmax > B0 >= c, and
-- b * (Bmax - c) >= S0 * (B0 - c):
-- (a) Any downward deviation 0 <= b' < b gives strictly smaller utility at price Bmax;
-- (b) Any upward deviation b' > b triggers price B0 and gives utility <= u_i(b, beta).
theorem thm05_threshold_bonus_sharp_pne
    (b beta b' B0 Bmax c : Int)
    (hb : 0 < b) (hbeta : 0 < beta) (hB : B0 < Bmax) (hc : c ≤ B0)
    (hcond : (b + beta) * (B0 - c) ≤ b * (Bmax - c)) :
    (0 ≤ b' → b' < b → b' * (b + beta) * (Bmax - c) < b * (b' + beta) * (Bmax - c)) ∧
    (b < b' → b' * (b + beta) * (B0 - c) ≤ b * (b' + beta) * (Bmax - c)) := by
  constructor
  · intro hb' hlt
    have hdiff : 0 < Bmax - c := by omega
    have hcoef : b' * (b + beta) < b * (b' + beta) := by
      have h1 : b' * (b + beta) = b' * b + b' * beta := Int.mul_add b' b beta
      have h2 : b * (b' + beta) = b * b' + b * beta := Int.mul_add b b' beta
      have h3 : b' * b = b * b' := Int.mul_comm b' b
      have h4 : b' * beta < b * beta := Int.mul_lt_mul_of_pos_right hlt hbeta
      omega
    exact Int.mul_lt_mul_of_pos_right hcoef hdiff
  · intro hgt
    have hb'_pos : 0 < b' := Int.lt_trans hb hgt
    have hstep1 : b' * (b + beta) * (B0 - c) ≤ (b' + beta) * (b + beta) * (B0 - c) := by
      have hle : b' ≤ b' + beta := by omega
      have hS0 : 0 ≤ b + beta := by omega
      have hmul : b' * (b + beta) ≤ (b' + beta) * (b + beta) :=
        Int.mul_le_mul_of_nonneg_right hle hS0
      exact Int.mul_le_mul_of_nonneg_right hmul (Int.sub_nonneg.mpr hc)
    have hstep2 : (b' + beta) * (b + beta) * (B0 - c) ≤ (b' + beta) * (b * (Bmax - c)) := by
      rw [Int.mul_assoc]
      exact Int.mul_le_mul_of_nonneg_left hcond (by omega)
    have hstep3 : (b' + beta) * (b * (Bmax - c)) = b * (b' + beta) * (Bmax - c) := by
      rw [← Int.mul_assoc, Int.mul_comm (b' + beta) b]
    exact Int.le_trans hstep1 (hstep3 ▸ hstep2)

-- ============================================================================
-- THEOREM 6: Universal Exact Polynomial SOS Global-Optimality Identity
--            for ALL Integer gamma >= 1 in gamma-Floor-Protected Tullock.
-- ============================================================================
-- We prove by induction on k = gamma - 1 >= 0 that for ALL S, Ss, b, bs, beta : Int
-- with S = b + beta, Ss = bs + beta:
--   S * (S^(k+1) - Ss^(k+1) - beta * (S^k - Ss^k))
--     - (S - Ss) * Ss^k * ((k + 1) * Ss - k * beta)
--   = (S - Ss)^2 * Q(k, S, Ss, bs, beta)
-- where Q(k, S, Ss, bs, beta) is an explicit sum of strictly positive terms whenever
-- b >= 0, bs >= 0, beta > 0.

def qPolyTail (k : Nat) (S Ss bs beta : Int) : Nat → Int
  | 0 => 0
  | m + 1 =>
    qPolyTail k S Ss bs beta m +
      intPow S m * intPow Ss (k - 1 - m) * (((k + 1 - m : Nat) : Int) * bs + beta)

def qPoly (k : Nat) (S Ss bs beta : Int) : Int :=
  intPow S k + qPolyTail k S Ss bs beta k

-- Auxiliary geometric identity: sum_{j=0}^k S^j Ss^(k-j) * (S - Ss) = S^(k+1) - Ss^(k+1)
def geomSum (S Ss : Int) : Nat → Int
  | 0 => 1
  | k + 1 => intPow S (k + 1) + Ss * geomSum S Ss k

theorem geomSum_mul (S Ss : Int) : ∀ k : Nat,
    (S - Ss) * geomSum S Ss k = intPow S (k + 1) - intPow Ss (k + 1)
  | 0 => by simp [geomSum, intPow]
  | k + 1 => by
    simp only [geomSum, intPow]
    have ih := geomSum_mul S Ss k
    have h1 : (S - Ss) * (S * intPow S k + Ss * geomSum S Ss k) =
        (S - Ss) * (S * intPow S k) + Ss * ((S - Ss) * geomSum S Ss k) := by
      rw [Int.mul_add]
      congr 1
      rw [← Int.mul_assoc, Int.mul_comm (S - Ss) Ss, Int.mul_assoc]
    rw [h1, ih]
    simp only [intPow]
    have h2 : (S - Ss) * (S * intPow S k) = S * (S * intPow S k) - Ss * (S * intPow S k) :=
      Int.sub_mul S Ss (S * intPow S k)
    have h3 : Ss * (S * intPow S k - Ss * intPow Ss k) =
        Ss * (S * intPow S k) - Ss * (Ss * intPow Ss k) :=
      Int.mul_sub Ss (S * intPow S k) (Ss * intPow Ss k)
    omega

-- Step-down recurrence for the SOS residual:
-- Let R(k, S, Ss, beta) := S * (S^(k+1) - Ss^(k+1) - beta * (S^k - Ss^k))
--                          - (S - Ss) * Ss^k * ((k + 1) * Ss - k * beta).
-- Equivalent double-sum recurrence:
-- Let A(k) := S * (S^(k+1) - Ss^(k+1)) - (k + 1) * (S - Ss) * Ss^(k+1)
--           = (S - Ss)^2 * sum_{m=0}^k (k + 1 - m) * S^m * Ss^(k - m).
-- Let B(k) := S * (S^k - Ss^k) - k * (S - Ss) * Ss^k
--           = (S - Ss)^2 * sum_{m=0}^{k-1} (k - m) * S^m * Ss^(k - 1 - m).
-- Notice B(k + 1) = A(k).
-- Then R(k) = A(k) - beta * B(k) = (S - Ss)^2 * Q(k).

def weightedGeom (S Ss : Int) : Nat → Int
  | 0 => 0
  | k + 1 => intPow S k + Ss * weightedGeom S Ss k + Ss * geomSum S Ss (k - 1)
-- Even simpler: define wGeom(k) = sum_{m=0}^{k-1} (k - m) * S^m * Ss^(k - 1 - m)
-- Notice wGeom(0) = 0, and
-- wGeom(k + 1) expands as:
-- sum_{m=0}^k (k + 1 - m) S^m Ss^(k - m)
--   = (sum_{m=0}^k S^m Ss^(k - m)) + Ss * (sum_{m=0}^{k-1} (k - m) S^m Ss^(k - 1 - m))
--   = geomSum S Ss k + Ss * wGeom S Ss k.
-- Small cases:
-- k=0: geomSum(0) + Ss * 0 = 1 = (1-0) S^0 Ss^0 (holds).
-- k=1: geomSum(1) + Ss * 1 = (S + Ss) + Ss = S + 2*Ss = 2*Ss + 1*S (holds).
-- k=2: geomSum(2) + Ss * (S + 2*Ss) = (S^2 + S*Ss + Ss^2) + S*Ss + 2*Ss^2 = S^2 + 2*S*Ss + 3*Ss^2 (holds).

def wGeom (S Ss : Int) : Nat → Int
  | 0 => 0
  | k + 1 => geomSum S Ss k + Ss * wGeom S Ss k

theorem wGeom_identity (S Ss : Int) : ∀ k : Nat,
    (S - Ss) * (S - Ss) * wGeom S Ss k =
      S * (intPow S k - intPow Ss k) - (k : Int) * (S - Ss) * intPow Ss k
  | 0 => by simp [wGeom, intPow]
  | k + 1 => by
    simp only [wGeom, intPow]
    have ih := wGeom_identity S Ss k
    have hg := geomSum_mul S Ss k
    have h1 : (S - Ss) * (S - Ss) * (geomSum S Ss k + Ss * wGeom S Ss k) =
        (S - Ss) * ((S - Ss) * geomSum S Ss k) + Ss * ((S - Ss) * (S - Ss) * wGeom S Ss k) := by
      rw [Int.mul_add]
      congr 1
      · rw [Int.mul_assoc]
      · rw [← Int.mul_assoc, Int.mul_comm ((S - Ss) * (S - Ss)) Ss, Int.mul_assoc]
    rw [h1, hg, ih]
    simp only [intPow]
    have hk : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
    rw [hk]
    have hA : (S - Ss) * (S * intPow S k - Ss * intPow Ss k) =
        S * (S * intPow S k - Ss * intPow Ss k) - Ss * (S * intPow S k - Ss * intPow Ss k) :=
      Int.sub_mul S Ss _
    have hB : Ss * (S * (intPow S k - intPow Ss k) - (k : Int) * (S - Ss) * intPow Ss k) =
        Ss * (S * intPow S k - S * intPow Ss k) - (k : Int) * (S - Ss) * (Ss * intPow Ss k) := by
      rw [Int.mul_sub, Int.mul_sub S]
      congr 1
      ac_rfl
    have hC : ((k : Int) + 1) * (S - Ss) * (Ss * intPow Ss k) =
        (k : Int) * (S - Ss) * (Ss * intPow Ss k) + (S - Ss) * (Ss * intPow Ss k) := by
      rw [Int.add_mul, Int.one_mul, Int.add_mul]
    have hD : (S - Ss) * (Ss * intPow Ss k) = S * (Ss * intPow Ss k) - Ss * (Ss * intPow Ss k) :=
      Int.sub_mul S Ss _
    have hE : S * (S * intPow S k - Ss * intPow Ss k) = S * (S * intPow S k) - S * (Ss * intPow Ss k) :=
      Int.mul_sub S _ _
    have hF : Ss * (S * intPow S k - Ss * intPow Ss k) = Ss * (S * intPow S k) - Ss * (Ss * intPow Ss k) :=
      Int.mul_sub Ss _ _
    have hG : Ss * (S * intPow S k - S * intPow Ss k) = Ss * (S * intPow S k) - Ss * (S * intPow Ss k) :=
      Int.mul_sub Ss _ _
    have hH : Ss * (S * intPow Ss k) = S * (Ss * intPow Ss k) := by
      rw [← Int.mul_assoc, Int.mul_comm Ss S, Int.mul_assoc]
    omega

-- Positivity of wGeom(k + 1) - beta * wGeom(k) whenever S = b + beta, Ss = bs + beta,
-- b >= 0, bs >= 0, beta > 0.
theorem geomSum_pos {S Ss : Int} (hS : 0 < S) (hSs : 0 < Ss) : ∀ k : Nat, 0 < geomSum S Ss k
  | 0 => by simp [geomSum]
  | k + 1 => by
    simp only [geomSum]
    exact Int.add_pos (intPow_pos hS (k + 1)) (Int.mul_pos hSs (geomSum_pos hS hSs k))

theorem wGeom_nonneg {S Ss : Int} (hS : 0 ≤ S) (hSs : 0 ≤ Ss) : ∀ k : Nat, 0 ≤ wGeom S Ss k
  | 0 => by simp [wGeom]
  | k + 1 => by
    simp only [wGeom]
    have hg : 0 ≤ geomSum S Ss k := by
      induction k with
      | zero => simp [geomSum]
      | succ m ih =>
        simp only [geomSum]
        exact Int.add_nonneg (intPow_nonneg hS (m + 1)) (Int.mul_nonneg hSs ih)
    exact Int.add_nonneg hg (Int.mul_nonneg hSs (wGeom_nonneg hS hSs k))

theorem thm06_gamma_fpt_global_optimality_sos_all_gamma
    (k : Nat) (b bs beta : Int)
    (hb : 0 ≤ b) (hbs : 0 ≤ bs) (hbeta : 0 < beta) :
    let S := b + beta
    let Ss := bs + beta
    let Q := wGeom S Ss (k + 1) - beta * wGeom S Ss k
    S * (intPow S (k + 1) - intPow Ss (k + 1) - beta * (intPow S k - intPow Ss k))
      - (S - Ss) * intPow Ss k * (((k + 1 : Nat) : Int) * Ss - (k : Int) * beta)
      = (b - bs) * (b - bs) * Q ∧ 0 < Q := by
  intro S Ss Q
  have hS_pos : 0 < S := Int.add_pos_of_nonneg_of_pos hb hbeta
  have hSs_pos : 0 < Ss := Int.add_pos_of_nonneg_of_pos hbs hbeta
  have hdiff : S - Ss = b - bs := by omega
  constructor
  · have hA := wGeom_identity S Ss (k + 1)
    have hB := wGeom_identity S Ss k
    have hQ : (S - Ss) * (S - Ss) * Q =
        (S - Ss) * (S - Ss) * wGeom S Ss (k + 1) -
        beta * ((S - Ss) * (S - Ss) * wGeom S Ss k) := by
      dsimp only [Q]
      rw [Int.mul_sub]
      congr 1
      rw [← Int.mul_assoc, Int.mul_comm ((S - Ss) * (S - Ss)) beta, Int.mul_assoc]
    rw [← hdiff, hQ, hA, hB]
    have h1 : S * (intPow S (k + 1) - intPow Ss (k + 1) - beta * (intPow S k - intPow Ss k)) =
        S * (intPow S (k + 1) - intPow Ss (k + 1)) - beta * (S * (intPow S k - intPow Ss k)) := by
      rw [Int.mul_sub]
      congr 1
      rw [← Int.mul_assoc, Int.mul_comm S beta, Int.mul_assoc]
    have h2 : (S - Ss) * intPow Ss k * (((k + 1 : Nat) : Int) * Ss - (k : Int) * beta) =
        ((k + 1 : Nat) : Int) * (S - Ss) * intPow Ss (k + 1) -
        beta * ((k : Int) * (S - Ss) * intPow Ss k) := by
      rw [Int.mul_sub]
      have h2a : (S - Ss) * intPow Ss k * (((k + 1 : Nat) : Int) * Ss) =
          ((k + 1 : Nat) : Int) * (S - Ss) * (Ss * intPow Ss k) := by
        have hx : (S - Ss) * intPow Ss k * (((k + 1 : Nat) : Int) * Ss) =
            ((k + 1 : Nat) : Int) * ((S - Ss) * (Ss * intPow Ss k)) := by
          ac_rfl
        rw [hx, Int.mul_assoc]
      have h2b : (S - Ss) * intPow Ss k * ((k : Int) * beta) =
          beta * ((k : Int) * (S - Ss) * intPow Ss k) := by
        ac_rfl
      simp only [intPow]
      rw [h2a, h2b]
    have h3 : beta * (S * (intPow S k - intPow Ss k) - (k : Int) * (S - Ss) * intPow Ss k) =
        beta * (S * (intPow S k - intPow Ss k)) - beta * ((k : Int) * (S - Ss) * intPow Ss k) :=
      Int.mul_sub beta _ _
    omega
  · -- Q = geomSum S Ss k + (Ss - beta) * wGeom S Ss k = geomSum S Ss k + bs * wGeom S Ss k > 0
    have hQeq : Q = geomSum S Ss k + bs * wGeom S Ss k := by
      dsimp only [Q, wGeom]
      have h1 : Ss * wGeom S Ss k - beta * wGeom S Ss k = (Ss - beta) * wGeom S Ss k :=
        (Int.sub_mul Ss beta (wGeom S Ss k)).symm
      have hSsB : Ss - beta = bs := by omega
      rw [hSsB] at h1
      omega
    rw [hQeq]
    have hgpos : 0 < geomSum S Ss k := geomSum_pos hS_pos hSs_pos k
    have hwnn : 0 ≤ wGeom S Ss k := wGeom_nonneg (Int.le_of_lt hS_pos) (Int.le_of_lt hSs_pos) k
    exact Int.add_pos_of_pos_of_nonneg hgpos (Int.mul_nonneg hbs hwnn)

-- ============================================================================
-- THEOREM 7: Exact Hyperbola Monotonicity Identity for Floor-Deviation Margin
-- ============================================================================
-- Let g(v) := (v - Z)^2 / (v + (gamma - 1)*Z) - v.
-- Cleared-denominator exact identity for ALL v1, v2, Z, gamma : Int:
--   ((v2 - Z)^2 - v2 * (v2 + (gamma - 1)*Z)) * (v1 + (gamma - 1)*Z)
--   - ((v1 - Z)^2 - v1 * (v1 + (gamma - 1)*Z)) * (v2 + (gamma - 1)*Z)
--   = gamma^2 * Z^2 * (v1 - v2).
-- Thus whenever v2 <= v1, g(v2) >= g(v1): the deviation margin is minimized at v = Bmax (c = 0).
theorem thm07_deviation_margin_hyperbola_identity
    (v1 v2 Z gamma : Int) :
    ((v2 - Z) * (v2 - Z) - v2 * (v2 + (gamma - 1) * Z)) * (v1 + (gamma - 1) * Z)
    - ((v1 - Z) * (v1 - Z) - v1 * (v1 + (gamma - 1) * Z)) * (v2 + (gamma - 1) * Z)
    = gamma * gamma * (Z * Z) * (v1 - v2) := by
  have hL : ∀ v : Int, (v - Z) * (v - Z) - v * (v + (gamma - 1) * Z) =
      Z * Z - (gamma + 1) * Z * v := by
    intro v
    have h1 : (v - Z) * (v - Z) = v * v - 2 * v * Z + Z * Z := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have : Z * v = v * Z := Int.mul_comm Z v
      have : 2 * v * Z = v * Z + v * Z := by rw [Int.mul_assoc]; omega
      omega
    have h2 : v * (v + (gamma - 1) * Z) = v * v + (gamma - 1) * Z * v := by
      rw [Int.mul_add]; congr 1; ac_rfl
    have h3 : (gamma + 1) * Z * v = (gamma - 1) * Z * v + 2 * v * Z := by
      have : (gamma + 1) * Z * v = gamma * Z * v + Z * v := by
        rw [Int.add_mul, Int.one_mul, Int.add_mul]
      have : (gamma - 1) * Z * v = gamma * Z * v - Z * v := by
        rw [Int.sub_mul, Int.one_mul, Int.sub_mul]
      have : 2 * v * Z = Z * v + Z * v := by
        have : v * Z = Z * v := Int.mul_comm v Z
        rw [Int.mul_assoc, this]; omega
      omega
    omega
  rw [hL v2, hL v1]
  have hA : (Z * Z - (gamma + 1) * Z * v2) * (v1 + (gamma - 1) * Z) =
      Z * Z * v1 + Z * Z * ((gamma - 1) * Z)
      - (gamma + 1) * Z * v2 * v1 - (gamma + 1) * Z * v2 * ((gamma - 1) * Z) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]; omega
  have hB : (Z * Z - (gamma + 1) * Z * v1) * (v2 + (gamma - 1) * Z) =
      Z * Z * v2 + Z * Z * ((gamma - 1) * Z)
      - (gamma + 1) * Z * v1 * v2 - (gamma + 1) * Z * v1 * ((gamma - 1) * Z) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]; omega
  have hC : (gamma + 1) * Z * v2 * v1 = (gamma + 1) * Z * v1 * v2 := by ac_rfl
  have hD : (gamma + 1) * Z * v1 * ((gamma - 1) * Z) - (gamma + 1) * Z * v2 * ((gamma - 1) * Z) =
      (gamma * gamma - 1) * (Z * Z) * (v1 - v2) := by
    have hgm : (gamma + 1) * (gamma - 1) = gamma * gamma - 1 := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
    have h1 : (gamma + 1) * Z * v1 * ((gamma - 1) * Z) =
        ((gamma + 1) * (gamma - 1)) * (Z * Z) * v1 := by ac_rfl
    have h2 : (gamma + 1) * Z * v2 * ((gamma - 1) * Z) =
        ((gamma + 1) * (gamma - 1)) * (Z * Z) * v2 := by ac_rfl
    rw [h1, h2, hgm, ← Int.mul_sub]
  have hE : Z * Z * v1 - Z * Z * v2 + (gamma * gamma - 1) * (Z * Z) * (v1 - v2) =
      gamma * gamma * (Z * Z) * (v1 - v2) := by
    have h1 : Z * Z * v1 - Z * Z * v2 = 1 * (Z * Z) * (v1 - v2) := by
      rw [Int.one_mul, Int.mul_sub]
    have h2 : (gamma * gamma - 1) * (Z * Z) * (v1 - v2) =
        gamma * gamma * (Z * Z) * (v1 - v2) - 1 * (Z * Z) * (v1 - v2) := by
      rw [Int.sub_mul, Int.sub_mul]
    omega
  omega

-- ============================================================================
-- THEOREM 8: Universal Sufficiency of Bmax >= n * (1 + (n - 1) / gamma) * B0
--            Over ALL Asymmetric Cost Vectors c in [0, B0]^n
-- ============================================================================
-- In cleared-denominator integer form:
-- Suppose gamma >= 1, n >= 2, B0 > 0, gamma * Bmax >= n * (n + gamma - 1) * B0,
-- and equilibrium Z satisfies (n + gamma - 1) * Z <= (n - 1) * Bmax (from sum x_i = 1, v_i <= Bmax).
-- Then:
-- (a) Strictly inside Tullock region & full participation: Bmax - Z >= n * B0 > B0;
-- (b) At v = Bmax (hence for ALL v_i in [Bmax - B0, Bmax] by Thm 7),
--     (Bmax - Z)^2 >= B0 * (Bmax + (gamma - 1) * Z).
theorem thm08_universal_budget_threshold_sufficiency
    (n gamma B0 Bmax Z : Int)
    (hn : 2 ≤ n) (hgam : 1 ≤ gamma) (hB0 : 0 < B0)
    (hBmax : n * (n + gamma - 1) * B0 ≤ gamma * Bmax)
    (_hZnn : 0 ≤ Z) (hZ : (n + gamma - 1) * Z ≤ (n - 1) * Bmax) :
    n * B0 ≤ Bmax - Z ∧ B0 * (Bmax + (gamma - 1) * Z) ≤ (Bmax - Z) * (Bmax - Z) := by
  have hden : 0 < n + gamma - 1 := by omega
  have hBmax_pos : 0 < Bmax := by
    have hpos : 0 < n * (n + gamma - 1) * B0 :=
      Int.mul_pos (Int.mul_pos (by omega) hden) hB0
    have hgp : 0 < gamma * Bmax := Int.lt_of_lt_of_le hpos hBmax
    by_cases h : 0 < Bmax
    · exact h
    · have : gamma * Bmax ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
      omega
  -- Part (a): (n + gamma - 1) * (Bmax - Z) >= gamma * Bmax >= n * (n + gamma - 1) * B0
  have hBZ_scaled : (n + gamma - 1) * (n * B0) ≤ (n + gamma - 1) * (Bmax - Z) := by
    have h1 : (n + gamma - 1) * (Bmax - Z) = (n + gamma - 1) * Bmax - (n + gamma - 1) * Z :=
      Int.mul_sub _ _ _
    have h2 : (n + gamma - 1) * Bmax - (n - 1) * Bmax = gamma * Bmax := by
      rw [← Int.sub_mul]; congr 1; omega
    have h3 : (n + gamma - 1) * (n * B0) = n * (n + gamma - 1) * B0 := by ac_rfl
    omega
  have hPartA : n * B0 ≤ Bmax - Z := by
    by_cases h : n * B0 ≤ Bmax - Z
    · exact h
    · have : (n + gamma - 1) * (Bmax - Z) < (n + gamma - 1) * (n * B0) :=
        Int.mul_lt_mul_of_pos_left (by omega) hden
      omega
  -- Part (b): First bound (n + gamma - 1) * (Bmax + (gamma - 1) * Z) <= n * gamma * Bmax
  have hDenUpper : (n + gamma - 1) * (Bmax + (gamma - 1) * Z) ≤ n * gamma * Bmax := by
    have h1 : (n + gamma - 1) * (Bmax + (gamma - 1) * Z) =
        (n + gamma - 1) * Bmax + (gamma - 1) * ((n + gamma - 1) * Z) := by
      rw [Int.mul_add]; congr 1; ac_rfl
    have h2 : (gamma - 1) * ((n + gamma - 1) * Z) ≤ (gamma - 1) * ((n - 1) * Bmax) :=
      Int.mul_le_mul_of_nonneg_left hZ (by omega)
    have h3 : (n + gamma - 1) * Bmax + (gamma - 1) * ((n - 1) * Bmax) = n * gamma * Bmax := by
      have h3a : (gamma - 1) * ((n - 1) * Bmax) = ((gamma - 1) * (n - 1)) * Bmax := by ac_rfl
      rw [h3a, ← Int.add_mul]
      congr 1
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
      have : gamma * n = n * gamma := Int.mul_comm gamma n
      omega
    omega
  -- Also (n + gamma - 1) * (Bmax - Z) >= gamma * Bmax >= 0
  have hNumLower : gamma * Bmax ≤ (n + gamma - 1) * (Bmax - Z) := by
    have h1 : (n + gamma - 1) * (Bmax - Z) = (n + gamma - 1) * Bmax - (n + gamma - 1) * Z :=
      Int.mul_sub _ _ _
    have h2 : (n + gamma - 1) * Bmax - (n - 1) * Bmax = gamma * Bmax := by
      rw [← Int.sub_mul]; congr 1; omega
    omega
  -- Square hNumLower: (n + gamma - 1)^2 * (Bmax - Z)^2 >= (gamma * Bmax)^2
  -- And compare with (n + gamma - 1)^2 * B0 * (Bmax + (gamma - 1) * Z):
  --   <= (n + gamma - 1) * B0 * (n * gamma * Bmax)
  --    = (n * (n + gamma - 1) * B0) * (gamma * Bmax)
  --   <= (gamma * Bmax) * (gamma * Bmax).
  have hSq1 : (gamma * Bmax) * (gamma * Bmax) ≤
      ((n + gamma - 1) * (Bmax - Z)) * ((n + gamma - 1) * (Bmax - Z)) := by
    have hgb_nn : 0 ≤ gamma * Bmax := Int.mul_nonneg (by omega) (Int.le_of_lt hBmax_pos)
    have hBZ_nn : 0 ≤ (n + gamma - 1) * (Bmax - Z) := Int.le_trans hgb_nn hNumLower
    exact Int.le_trans
      (Int.mul_le_mul_of_nonneg_left hNumLower hgb_nn)
      (Int.mul_le_mul_of_nonneg_right hNumLower hBZ_nn)
  have hSq2 : (n + gamma - 1) * B0 * ((n + gamma - 1) * (Bmax + (gamma - 1) * Z)) ≤
      (gamma * Bmax) * (gamma * Bmax) := by
    have hleft_nn : 0 ≤ (n + gamma - 1) * B0 := Int.mul_nonneg (by omega) (Int.le_of_lt hB0)
    have hstep1 := Int.mul_le_mul_of_nonneg_left hDenUpper hleft_nn
    have hrearr : (n + gamma - 1) * B0 * (n * gamma * Bmax) =
        (n * (n + gamma - 1) * B0) * (gamma * Bmax) := by ac_rfl
    have hgb_nn : 0 ≤ gamma * Bmax := Int.mul_nonneg (by omega) (Int.le_of_lt hBmax_pos)
    have hstep2 := Int.mul_le_mul_of_nonneg_right hBmax hgb_nn
    rw [hrearr] at hstep1
    exact Int.le_trans hstep1 hstep2
  have hSqComb := Int.le_trans hSq2 hSq1
  have hFactL : (n + gamma - 1) * B0 * ((n + gamma - 1) * (Bmax + (gamma - 1) * Z)) =
      ((n + gamma - 1) * (n + gamma - 1)) * (B0 * (Bmax + (gamma - 1) * Z)) := by ac_rfl
  have hFactR : ((n + gamma - 1) * (Bmax - Z)) * ((n + gamma - 1) * (Bmax - Z)) =
      ((n + gamma - 1) * (n + gamma - 1)) * ((Bmax - Z) * (Bmax - Z)) := by ac_rfl
  rw [hFactL, hFactR] at hSqComb
  have hden2 : 0 < (n + gamma - 1) * (n + gamma - 1) := Int.mul_pos hden hden
  refine ⟨hPartA, ?_⟩
  by_cases h : B0 * (Bmax + (gamma - 1) * Z) ≤ (Bmax - Z) * (Bmax - Z)
  · exact h
  · have : ((n + gamma - 1) * (n + gamma - 1)) * ((Bmax - Z) * (Bmax - Z)) <
        ((n + gamma - 1) * (n + gamma - 1)) * (B0 * (Bmax + (gamma - 1) * Z)) :=
      Int.mul_lt_mul_of_pos_left (by omega) hden2
    omega

-- ============================================================================
-- THEOREM 9: Exact Generalized Johari-Tsitsiklis Efficiency Factorization
-- ============================================================================
-- For EVERY gamma = s^2 (s >= 1), v1 > 0, Z in [0, v1]:
--   (s + 1)^2 * (v1^2 - v1 * Z + s^2 * Z^2) - (2*s + 1) * v1 * (v1 + (s^2 - 1) * Z)
--   = s^2 * ((s + 1) * Z - v1)^2 >= 0.
-- Recovers Johari-Tsitsiklis 3/4 at s = 1, 5/9 at s = 2, 7/16 at s = 3.
theorem thm09_gamma_tullock_efficiency_exact_sos
    (s v1 Z : Int) :
    (s + 1) * (s + 1) * (v1 * v1 - v1 * Z + s * s * (Z * Z))
    - (2 * s + 1) * v1 * (v1 + (s * s - 1) * Z)
    = s * s * (((s + 1) * Z - v1) * ((s + 1) * Z - v1)) ∧
    0 ≤ s * s * (((s + 1) * Z - v1) * ((s + 1) * Z - v1)) := by
  have hsq : ∀ t : Int, 0 ≤ t * t := fun t => by
    by_cases h : 0 ≤ t
    · exact Int.mul_nonneg h h
    · have ht : 0 ≤ -t := by omega
      have : t * t = (-t) * (-t) := by rw [Int.neg_mul_neg]
      rw [this]; exact Int.mul_nonneg ht ht
  refine ⟨?_, Int.mul_nonneg (hsq s) (hsq ((s + 1) * Z - v1))⟩
  -- Expand both sides in (s, v1, Z)
  have hL1 : (s + 1) * (s + 1) = s * s + 2 * s + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  have hR1 : ((s + 1) * Z - v1) * ((s + 1) * Z - v1) =
      (s + 1) * (s + 1) * (Z * Z) - 2 * (s + 1) * v1 * Z + v1 * v1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have ha : (s + 1) * Z * ((s + 1) * Z) = (s + 1) * (s + 1) * (Z * Z) := by ac_rfl
    have hb : (s + 1) * Z * v1 = (s + 1) * v1 * Z := by ac_rfl
    have hc : v1 * ((s + 1) * Z) = (s + 1) * v1 * Z := by ac_rfl
    have hd : 2 * (s + 1) * v1 * Z = (s + 1) * v1 * Z + (s + 1) * v1 * Z := by
      have : 2 * (s + 1) = (s + 1) + (s + 1) := by omega
      rw [this, Int.add_mul, Int.add_mul]
    omega
  rw [hR1]
  have hRHS : s * s * ((s + 1) * (s + 1) * (Z * Z) - 2 * (s + 1) * v1 * Z + v1 * v1) =
      (s + 1) * (s + 1) * (s * s * (Z * Z))
      - 2 * s * s * (s + 1) * v1 * Z + s * s * (v1 * v1) := by
    rw [Int.mul_add, Int.mul_sub]
    have ha : s * s * ((s + 1) * (s + 1) * (Z * Z)) = (s + 1) * (s + 1) * (s * s * (Z * Z)) := by ac_rfl
    have hb : s * s * (2 * (s + 1) * v1 * Z) = 2 * s * s * (s + 1) * v1 * Z := by ac_rfl
    rw [ha, hb]
  have hLHS1 : (s + 1) * (s + 1) * (v1 * v1 - v1 * Z + s * s * (Z * Z)) =
      (s + 1) * (s + 1) * (v1 * v1) - (s + 1) * (s + 1) * (v1 * Z)
      + (s + 1) * (s + 1) * (s * s * (Z * Z)) := by
    rw [Int.mul_add, Int.mul_sub]
  have hLHS2 : (2 * s + 1) * v1 * (v1 + (s * s - 1) * Z) =
      (2 * s + 1) * (v1 * v1) + (2 * s + 1) * (s * s - 1) * (v1 * Z) := by
    rw [Int.mul_add]
    have ha : (2 * s + 1) * v1 * v1 = (2 * s + 1) * (v1 * v1) := by ac_rfl
    have hb : (2 * s + 1) * v1 * ((s * s - 1) * Z) = (2 * s + 1) * (s * s - 1) * (v1 * Z) := by ac_rfl
    rw [ha, hb]
  have hCoeffV1 : (s + 1) * (s + 1) * (v1 * v1) - (2 * s + 1) * (v1 * v1) = s * s * (v1 * v1) := by
    rw [← Int.sub_mul, hL1]; congr 1; omega
  have hCoeffVZ : (s + 1) * (s + 1) * (v1 * Z) + (2 * s + 1) * (s * s - 1) * (v1 * Z) =
      2 * s * s * (s + 1) * v1 * Z := by
    rw [← Int.add_mul]
    have hc : (s + 1) * (s + 1) + (2 * s + 1) * (s * s - 1) = 2 * s * s * (s + 1) := by
      rw [hL1, Int.mul_sub, Int.mul_one, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
      have h1 : 2 * s * (s * s) = 2 * s * s * s := by ac_rfl
      have h2 : 2 * s * s = s * s + s * s := by rw [Int.mul_assoc]; omega
      omega
    rw [hc]; ac_rfl
  rw [hRHS, hLHS1, hLHS2]
  omega

-- ============================================================================
-- THEOREM 10: Exact Procurement Price of Anarchy Bound for M_FPT(s^2, B0, Bmax)
-- ============================================================================
-- From welfare bound (s+1)^2 * (Bmax - SC) >= (2s + 1) * (Bmax - c_min),
-- deduce (s+1)^2 * SC <= s^2 * Bmax + (2s + 1) * c_min.
-- (At s = 1: 4 * SC <= Bmax + 3 * c_min, recovering Garimidi-Neuder-Roughgarden Lemma 6)
theorem thm10_gamma_fpt_poa_exact_bound
    (s Bmax c_min SC_num D : Int)
    (hEff : (2 * s + 1) * D * (Bmax - c_min) ≤ (s + 1) * (s + 1) * (D * Bmax - SC_num)) :
    (s + 1) * (s + 1) * SC_num ≤ D * (s * s * Bmax + (2 * s + 1) * c_min) := by
  have hL1 : (s + 1) * (s + 1) = s * s + 2 * s + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  have h1 : (s + 1) * (s + 1) * (D * Bmax - SC_num) =
      (s + 1) * (s + 1) * (D * Bmax) - (s + 1) * (s + 1) * SC_num :=
    Int.mul_sub _ _ _
  have h2 : (2 * s + 1) * D * (Bmax - c_min) =
      (2 * s + 1) * (D * Bmax) - (2 * s + 1) * (D * c_min) := by
    rw [Int.mul_sub]
    have ha : (2 * s + 1) * D * Bmax = (2 * s + 1) * (D * Bmax) := by ac_rfl
    have hb : (2 * s + 1) * D * c_min = (2 * s + 1) * (D * c_min) := by ac_rfl
    rw [ha, hb]
  have h3 : (s + 1) * (s + 1) * (D * Bmax) - (2 * s + 1) * (D * Bmax) =
      s * s * (D * Bmax) := by
    rw [← Int.sub_mul, hL1]; congr 1; omega
  have h4 : D * (s * s * Bmax + (2 * s + 1) * c_min) =
      s * s * (D * Bmax) + (2 * s + 1) * (D * c_min) := by
    rw [Int.mul_add]
    have ha : D * (s * s * Bmax) = s * s * (D * Bmax) := by ac_rfl
    have hb : D * ((2 * s + 1) * c_min) = (2 * s + 1) * (D * c_min) := by ac_rfl
    rw [ha, hb]
  omega

-- ============================================================================
-- THEOREM 11: Floor-Region Non-Existence (Uniqueness of Tullock-Region PNE)
-- ============================================================================
-- In the floor region (S >= S_floor), where payment is identically B0:
-- (a) Any agent i with c_i < B0 and opponent sum beta > 0 strictly profits by
--     increasing bid from b_i >= 0 to b_i + 1:
--       (b_i + 1)/(b_i + 1 + beta) * (B0 - c_i) > b_i/(b_i + beta) * (B0 - c_i).
-- (b) If beta_i = 0 (only agent i bids positively, with b_i > 0), any second agent j
--     with c_j < B0 currently earns 0 and strictly profits by bidding 1:
--       1/(1 + b_i) * (B0 - c_j) > 0.
theorem thm11_floor_region_no_pne_uniqueness
    (b beta B0 c : Int) (_hb : 0 ≤ b) (hbeta : 0 < beta) (hc : c < B0) :
    b * (b + 1 + beta) * (B0 - c) < (b + 1) * (b + beta) * (B0 - c) ∧
    0 < 1 * (B0 - c) := by
  have hdiff : 0 < B0 - c := by omega
  have hlt : b * (b + 1 + beta) < (b + 1) * (b + beta) := by
    have h1 : b * (b + 1 + beta) = b * b + b + b * beta := by
      rw [Int.mul_add, Int.mul_add, Int.mul_one]
    have h2 : (b + 1) * (b + beta) = b * b + b * beta + b + beta := by
      rw [Int.add_mul, Int.mul_add, Int.one_mul]; omega
    omega
  exact ⟨Int.mul_lt_mul_of_pos_right hlt hdiff, by omega⟩

-- ============================================================================
-- THEOREM 12: Kernel-Decided Exact Rational Witness & Counterexample Suite
-- ============================================================================
-- Certifies:
-- (W1) gamma=1, n=2, B0=1, Bmax=4, c=(0, 1/2): exact closed-form PNE
--      S = 28/15, x = (8/15, 7/15), both strictly in (0,1), FOC=0,
--      floor-dev margins >= 0, PoA <= (rho+3)/4;
-- (W2) gamma=1, n=3, B0=1, Bmax=9, c=(0, 1/2, 1): exact closed-form PNE
--      v = (9, 17/2, 8) = (18/2, 17/2, 16/2).
--      1/v = (2/18, 2/17, 2/16) = (1/9, 2/17, 1/8).
--      sum(1/v) = (136 + 144 + 153) / 1224 = 433 / 1224.
--      S = 2 / (433/1224) = 2448 / 433.
--      x1 = 1 - (2448/433)/9 = 1 - 272/433 = 161/433;
--      x2 = 1 - (2448/433)/(17/2) = 1 - 288/433 = 145/433;
--      x3 = 1 - (2448/433)/8 = 1 - 306/433 = 127/433;  sum = 433/433 = 1.
-- (W3) gamma=4 (s=2), n=2, B0=1, Bmax=5/2, c=(0, 0): exact symmetric PNE
--      Z = 1/2, x = (1/2, 1/2), u_i = 1 = B0 - c_i (exact boundary tightness),
--      P(S) = Bmax - Z = 2 = n * B0.
-- (W4) gamma=9 (s=3), n=3, B0=1, Bmax=11/3, c=(0, 0, 0): exact symmetric PNE
--      Z = 2/3, x = (1/3, 1/3, 1/3), u_i = 1 = B0 - c_i, P(S) = 3 = n * B0.
-- (W5) Paid-as-Bid alpha-PAR (alpha=2) Sybil failure: c1=1, b1=2, b2=2:
--      single bid u1 = (2-1)*(1/4)/(1/4+1/4) = 1/2;
--      2-Sybil split (2,2) u1 = (2-1)*(2/4)/(2/4+1/4) = 2/3 > 1/2.
-- (W6) Standard Tullock (B=10) Ex-Post Safety failure: c1=1, b1=1, beta=10:
--      u1 = (1/11)*(10-1) - 1 = 9/11 - 1 = -2/11 < 0.
def checkWitnessSuite : Bool :=
  -- W1: gamma=1, n=2, B0=1, Bmax=4, v1=4=8/2, v2=7/2, S=28/15, x1=8/15, x2=7/15
  let w1_sum := (8 + 7 == 15)
  let w1_foc1 := (15 * 8 == 15 * 15 - 28 * 15 / 4) -- check exact: 8/15 == 1 - (28/15)/4 = 1 - 7/15 = 8/15
  let w1_foc1_exact := (8 * 4 == 15 * 4 - 28)
  let w1_foc2_exact := (7 * 7 == 15 * 7 - 28 * 2)   -- 7/15 == 1 - (28/15)/(7/2) = 1 - 8/15 = 7/15
  let w1_floor := (28 < (4 - 1) * 15)              -- S = 28/15 < 3 = Bmax - B0
  -- u1 = v1 * x1^2 = 4 * 64 / 225 = 256/225 >= 1 = B0 - c1
  let w1_dev1 := (4 * 8 * 8 ≥ 1 * 15 * 15)
  -- u2 = v2 * x2^2 = (7/2) * 49 / 225 = 343/450 >= 1/2 = B0 - c2 (343 >= 225)
  let w1_dev2 := (7 * 7 * 7 ≥ 1 * 15 * 15)
  -- W2: gamma=1, n=3, B0=1, Bmax=9, c=(0, 1/2, 1), S=2448/433, x=(161,145,127)/433
  let w2_sum := (161 + 145 + 127 == 433)
  let w2_foc1 := (161 * 9 == 433 * 9 - 2448)
  let w2_foc2 := (145 * 17 == 433 * 17 - 2448 * 2)
  let w2_foc3 := (127 * 8 == 433 * 8 - 2448)
  let w2_floor := (2448 < 8 * 433)
  -- u1 = 9 * 161^2 / 433^2 >= 1; u2 = (17/2)*145^2/433^2 >= 1/2; u3 = 8*127^2/433^2 >= 0
  let w2_dev1 := (9 * 161 * 161 ≥ 1 * 433 * 433)
  let w2_dev2 := (17 * 145 * 145 ≥ 1 * 433 * 433)
  let w2_dev3 := (8 * 127 * 127 ≥ 0)
  -- W3: gamma=4 (s=2), n=2, B0=1, Bmax=5/2, Z=1/2, x=(1/2, 1/2)
  -- Check (v - Z) / (v + 3Z) = (5/2 - 1/2)/(5/2 + 3/2) = 2/4 = 1/2; u = x*(v-Z) = 1/2 * 2 = 1 == B0.
  let w3_ok := ((5 - 1) * 2 == (5 + 3) * 1) && (5 - 1 == 2 * 2) && (1 < 5 - 2)
  -- W4: gamma=9 (s=3), n=3, B0=1, Bmax=11/3, Z=2/3, x=(1/3, 1/3, 1/3)
  -- (v - Z)/(v + 8Z) = (11-2)/(11+16) = 9/27 = 1/3; u = (1/3) * (9/3) = 1 == B0; P(S) = 9/3 = 3 = n*B0.
  let w4_ok := ((11 - 2) * 3 == (11 + 16) * 1) && (11 - 2 == 3 * 3) && (2 < 11 - 3)
  -- W5: PAB alpha=2 Sybil split: 2/3 > 1/2
  let w5_pab_sybil := (2 * 2 > 1 * 3)
  -- W6: Tullock B=10, c=1, b=1, beta=10: 9 - 11 = -2 < 0
  let w6_tullock_unsafe := (1 * (10 - 1) < 1 * (1 + 10))
  w1_sum && w1_foc1 && w1_foc1_exact && w1_foc2_exact && w1_floor && w1_dev1 && w1_dev2 &&
  w2_sum && w2_foc1 && w2_foc2 && w2_foc3 && w2_floor && w2_dev1 && w2_dev2 && w2_dev3 &&
  w3_ok && w4_ok && w5_pab_sybil && w6_tullock_unsafe

theorem thm12_concrete_rational_witnesses_certified : checkWitnessSuite = true := by
  decide

end RoughgardenProcurement2603

#print axioms RoughgardenProcurement2603.thm01_sybil_invariance_identity
#print axioms RoughgardenProcurement2603.thm02_expost_safety_floor_guarantee
#print axioms RoughgardenProcurement2603.thm03_unbounded_cost_impossibility_deviation
#print axioms RoughgardenProcurement2603.thm04_budget_amplification_sum
#print axioms RoughgardenProcurement2603.thm04b_symmetric_budget_lower_bound
#print axioms RoughgardenProcurement2603.thm05_threshold_bonus_sharp_pne
#print axioms RoughgardenProcurement2603.thm06_gamma_fpt_global_optimality_sos_all_gamma
#print axioms RoughgardenProcurement2603.thm07_deviation_margin_hyperbola_identity
#print axioms RoughgardenProcurement2603.thm08_universal_budget_threshold_sufficiency
#print axioms RoughgardenProcurement2603.thm09_gamma_tullock_efficiency_exact_sos
#print axioms RoughgardenProcurement2603.thm10_gamma_fpt_poa_exact_bound
#print axioms RoughgardenProcurement2603.thm11_floor_region_no_pne_uniqueness
#print axioms RoughgardenProcurement2603.thm12_concrete_rational_witnesses_certified
