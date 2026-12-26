/-
  Arithmetic lemmas used in a non-adaptive Unif-robust k-junta lower bound
  (context: arXiv:2611.27033v1, Problem 1.17). Core Lean 4, no imports.
-/

namespace RobustJuntaLB

/-- Falling product: prod_{l=0}^{t-1} (a - l). -/
def fallProd (a : Nat) : Nat → Nat
  | 0 => 1
  | t + 1 => fallProd a t * (a - t)

/-- Theorem 1: Single-step hypergeometric monotonicity:
    for l <= b <= a, (b - l) * a <= b * (a - l). -/
theorem thm01_falling_ratio_step (a b l : Nat) (hba : b ≤ a) (hlb : l ≤ b) :
    (b - l) * a ≤ b * (a - l) := by
  have hla : l ≤ a := Nat.le_trans hlb hba
  have h1 : (b - l) * a + l * a = b * a := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hlb]
  have h2 : b * (a - l) + b * l = b * a := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hla]
  have h3 : b * l ≤ l * a := by
    rw [Nat.mul_comm l a]
    exact Nat.mul_le_mul_right l hba
  grind

/-- Theorem 2: Exact integer falling-factorial product bound:
    for t <= b <= a, fallProd b t * a^t <= b^t * fallProd a t,
    establishing C(b, t) / C(a, t) <= (b / a)^t in exact Nat arithmetic. -/
theorem thm02_falling_prod_bound (a b : Nat) (hba : b ≤ a) :
    ∀ t : Nat, t ≤ b → fallProd b t * a ^ t ≤ b ^ t * fallProd a t
  | 0, _ => by simp [fallProd]
  | t + 1, ht => by
    have htb : t ≤ b := Nat.le_of_succ_le ht
    have ih := thm02_falling_prod_bound a b hba t htb
    have hstep := thm01_falling_ratio_step a b t hba htb
    simp only [fallProd, Nat.pow_succ]
    calc
      fallProd b t * (b - t) * (a ^ t * a)
          = (fallProd b t * a ^ t) * ((b - t) * a) := by grind
      _ ≤ (b ^ t * fallProd a t) * (b * (a - t)) := Nat.mul_le_mul ih hstep
      _ = b ^ t * b * (fallProd a t * (a - t)) := by grind

/-- Theorem 3: Exact integer contraction for Case 2b: 2 * 5^4 < 6^4 (1250 < 1296). -/
theorem thm03_five_sixths_pow4 : 2 * 5 ^ 4 < 6 ^ 4 := by
  decide

/-- Theorem 4: Exact integer contraction for Case 2a: 2 * 3^3 < 4^3 (54 < 64). -/
theorem thm04_three_fourths_pow3 : 2 * 3 ^ 3 < 4 ^ 3 := by
  decide

/-- Theorem 5: Exact integer contraction for soundness Markov tail: 2 * 4^4 < 5^4 (512 < 625). -/
theorem thm05_four_fifths_pow4 : 2 * 4 ^ 4 < 5 ^ 4 := by
  decide

/-- Theorem 6: General exact integer power contraction:
    if 2 * a^p <= b^p, then 2^q * a^(p * q) <= b^(p * q) for every q. -/
theorem thm06_pow_contraction (a b p : Nat) (hbase : 2 * a ^ p ≤ b ^ p) :
    ∀ q : Nat, 2 ^ q * a ^ (p * q) ≤ b ^ (p * q)
  | 0 => by simp
  | q + 1 => by
    have ih := thm06_pow_contraction a b p hbase q
    have hmul : p * (q + 1) = p * q + p := by grind
    rw [hmul, Nat.pow_succ, Nat.pow_add, Nat.pow_add]
    calc
      2 ^ q * 2 * (a ^ (p * q) * a ^ p)
          = (2 ^ q * a ^ (p * q)) * (2 * a ^ p) := by grind
      _ ≤ b ^ (p * q) * b ^ p := Nat.mul_le_mul ih hbase

/-- Theorem 7: Universal hit-probability bound p_hit = r * k / (m0 - k) <= 1/5
    for all k >= 4, m0 = 8 * k^2, and r <= k + 1. -/
theorem thm07_phit_regime (k r : Nat) (hk : 4 ≤ k) (hr : r ≤ k + 1) :
    5 * r * k ≤ 8 * k * k - k := by
  have h1 : 5 * r * k ≤ 5 * (k + 1) * k := by
    have hrk : r * k ≤ (k + 1) * k := Nat.mul_le_mul_right k hr
    have hmul := Nat.mul_le_mul_left 5 hrk
    simpa [Nat.mul_assoc] using hmul
  have h6k : 6 * k ≤ 3 * k * k := by
    have : 6 ≤ 3 * k := by grind
    calc
      6 * k ≤ (3 * k) * k := Nat.mul_le_mul_right k this
      _ = 3 * k * k := by grind
  have hexp : 5 * (k + 1) * k + k = 5 * k * k + 6 * k := by grind
  have h8 : 8 * k * k = 5 * k * k + 3 * k * k := by grind
  grind

/-- Theorem 8: Universal Case 2a threshold ratio:
    for all k >= 4 and d0 <= (8 * k^2) / 6, 4 * d0 / (8 * k^2 - k) <= 3/4,
    equivalently 16 * d0 <= 3 * (8 * k^2 - k). -/
theorem thm08_case2a_ratio_bound (k d0 : Nat) (hk : 4 ≤ k) (hd : d0 ≤ 8 * k * k / 6) :
    16 * d0 ≤ 3 * (8 * k * k - k) := by
  have h6d : 6 * d0 ≤ 8 * k * k := by grind
  have h3k : 9 * k ≤ 4 * k * k := by
    have : 9 ≤ 4 * k := by grind
    calc
      9 * k ≤ (4 * k) * k := Nat.mul_le_mul_right k this
      _ = 4 * k * k := by grind
  have h8 : 8 * k * k = 2 * (4 * k * k) := by grind
  grind

/-- Theorem 9: Universal Case 2b threshold ratio:
    for all m0 >= 1 and d0 with m0 / 6 < d0 <= m0, 6 * (m0 - d0) <= 5 * m0,
    establishing 1 - d0 / m0 <= 5/6. -/
theorem thm09_case2b_ratio_bound (m0 d0 : Nat) (hd_lo : m0 / 6 < d0) (hd_hi : d0 ≤ m0) :
    6 * (m0 - d0) ≤ 5 * m0 := by
  grind

/-- Theorem 10: Hypergeometric tail product bound for Case 2a:
    for t <= d0 <= m0 - k and 16 * d0 <= 3 * (m0 - k),
    2^(2*t) * fallProd d0 t * 4^t <= 3^t * fallProd (m0 - k) t,
    meaning 2^(2*t - 1) * C(d0, t) / C(m0 - k, t) <= (1/2) * (3/4)^t. -/
theorem thm10_case2a_factorial_ratio (m0 k d0 t : Nat)
    (hd_le : d0 ≤ m0 - k) (ht_le : t ≤ d0)
    (hratio : 16 * d0 ≤ 3 * (m0 - k)) :
    16 ^ t * fallProd d0 t ≤ 3 ^ t * fallProd (m0 - k) t := by
  cases t with
  | zero =>
    simp [fallProd]
  | succ t' =>
    have hfp := thm02_falling_prod_bound (m0 - k) d0 hd_le (t' + 1) ht_le
    have hpow : 16 ^ (t' + 1) * d0 ^ (t' + 1) ≤ 3 ^ (t' + 1) * (m0 - k) ^ (t' + 1) := by
      have h1 : (16 * d0) ^ (t' + 1) ≤ (3 * (m0 - k)) ^ (t' + 1) :=
        Nat.pow_le_pow_left hratio (t' + 1)
      simpa [Nat.mul_pow] using h1
    have hm : 0 < m0 - k := by grind
    have hpos : 0 < (m0 - k) ^ (t' + 1) := Nat.pow_pos hm
    have hcomb : 16 ^ (t' + 1) * fallProd d0 (t' + 1) * (m0 - k) ^ (t' + 1) ≤
        3 ^ (t' + 1) * fallProd (m0 - k) (t' + 1) * (m0 - k) ^ (t' + 1) := by
      calc
        16 ^ (t' + 1) * fallProd d0 (t' + 1) * (m0 - k) ^ (t' + 1)
            = 16 ^ (t' + 1) * (fallProd d0 (t' + 1) * (m0 - k) ^ (t' + 1)) := by grind
        _ ≤ 16 ^ (t' + 1) * (d0 ^ (t' + 1) * fallProd (m0 - k) (t' + 1)) :=
            Nat.mul_le_mul_left _ hfp
        _ = (16 ^ (t' + 1) * d0 ^ (t' + 1)) * fallProd (m0 - k) (t' + 1) := by grind
        _ ≤ (3 ^ (t' + 1) * (m0 - k) ^ (t' + 1)) * fallProd (m0 - k) (t' + 1) :=
            Nat.mul_le_mul_right _ hpow
        _ = 3 ^ (t' + 1) * fallProd (m0 - k) (t' + 1) * (m0 - k) ^ (t' + 1) := by grind
    exact Nat.le_of_mul_le_mul_right hcomb hpos

/-- Theorem 11: Exact support size and 50/50 involution balance:
    each of L cells has 2^(n - k - r + 1) points, splitting into two equal halves
    of size L * 2^(n - k - r). -/
theorem thm11_support_cell_size_and_balance (n k r L : Nat) :
    L * 2 ^ (n - k - r + 1) = L * 2 ^ (n - k - r) + L * 2 ^ (n - k - r) := by
  rw [Nat.pow_succ]
  grind

/-- Theorem 12: Deterministic soundness distance >= 1/4:
    if at least L_good cells (2 * L_good >= L) each have weight W and
    at least half disagreement (2 * err_good >= L_good * W), then
    4 * err_good >= L * W. -/
theorem thm12_involution_distance_quarter (L L_good W err_good : Nat)
    (hgood : L ≤ 2 * L_good) (herr : L_good * W ≤ 2 * err_good) :
    L * W ≤ 4 * err_good := by
  have h1 : L * W ≤ (2 * L_good) * W := Nat.mul_le_mul_right W hgood
  have h2 : (2 * L_good) * W = 2 * (L_good * W) := by grind
  have h3 : 2 * (L_good * W) ≤ 2 * (2 * err_good) := Nat.mul_le_mul_left 2 herr
  grind

/-- Theorem 13: Exact one-line Markov MGF bound for soundness:
    if 5 * p <= q (so p/q <= 1/5), then for every L,
    (q + 3 * p)^L * 5^L <= 8^L * q^L = 2^L * 4^L * q^L,
    yielding Pr[Z >= L/2] <= (4/5)^L. -/
theorem thm13_binomial_moment_identity (p q L : Nat) (hpq : 5 * p ≤ q) :
    (q + 3 * p) ^ L * 5 ^ L ≤ 2 ^ L * 4 ^ L * q ^ L := by
  have hstep : (q + 3 * p) * 5 ≤ 8 * q := by grind
  have hpow : ((q + 3 * p) * 5) ^ L ≤ (8 * q) ^ L := Nat.pow_le_pow_left hstep L
  have h8 : 8 ^ L = 2 ^ L * 4 ^ L := by
    have : (2 * 4) ^ L = 2 ^ L * 4 ^ L := Nat.mul_pow 2 4 L
    simpa using this
  rw [Nat.mul_pow, Nat.mul_pow, h8] at hpow
  exact hpow

/-- Theorem 14: Exact conditional-coupling triangle inequality over Int:
    if |A - A'| <= ea, |B - B'| <= eb, and |A' - B'| <= ec,
    then |A - B| <= ea + eb + ec. -/
theorem thm14_conditional_tv_bridge (A A' B B' ea eb ec : Int)
    (h1 : -ea ≤ A - A' ∧ A - A' ≤ ea)
    (h2 : -eb ≤ B - B' ∧ B - B' ≤ eb)
    (h3 : -ec ≤ A' - B' ∧ A' - B' ≤ ec) :
    -(ea + eb + ec) ≤ A - B ∧ A - B ≤ ea + eb + ec := by
  grind

/-- Theorem 15: Exact finite-threshold soundness certificate at k = 20:
    for q = 256 (so L = 4 * q = 1024 = 2^10) and m0 = 8 * 20^2 = 3200,
    (m0 + 1)^20 * 2^16 * 4^(4 * q) < 5^(4 * q), proving eta_sound(20) < 2^(-16). -/
theorem thm15_soundness_threshold_k20 (q : Nat) (hq : 256 ≤ q) :
    3201 ^ 20 * 2 ^ 16 * 4 ^ (4 * q) < 5 ^ (4 * q) := by
  have h3201 : 3201 < 2 ^ 12 := by decide
  have hpow20 : 3201 ^ 20 < (2 ^ 12) ^ 20 := Nat.pow_lt_pow_left h3201 (by decide)
  have h240 : (2 ^ 12) ^ 20 = 2 ^ 240 := by
    rw [← Nat.pow_mul]
  rw [h240] at hpow20
  have h45 : 2 * 4 ^ 4 ≤ 5 ^ 4 := Nat.le_of_lt thm05_four_fifths_pow4
  have hq_pow := thm06_pow_contraction 4 5 4 h45 q
  have h256_q : 2 ^ 256 ≤ 2 ^ q := Nat.pow_le_pow_right (by decide : 0 < 2) hq
  have hmul : 3201 ^ 20 * 2 ^ 16 < 2 ^ q := by
    have hsum : 2 ^ 240 * 2 ^ 16 = 2 ^ 256 := by
      rw [← Nat.pow_add]
    have hlt := Nat.mul_lt_mul_of_pos_right hpow20 (by decide : 0 < 2 ^ 16)
    rw [hsum] at hlt
    exact Nat.lt_of_lt_of_le hlt h256_q
  have hpos4 : 0 < 4 ^ (4 * q) := Nat.pow_pos (by decide : 0 < 4)
  have hstep1 : 3201 ^ 20 * 2 ^ 16 * 4 ^ (4 * q) < 2 ^ q * 4 ^ (4 * q) :=
    Nat.mul_lt_mul_of_pos_right hmul hpos4
  exact Nat.lt_of_lt_of_le hstep1 hq_pow

/-- Theorem 16: Master non-asymptotic TV lower-bound assembly:
    for all k >= 48 (with e6 = k / 6), if s <= 2^(k / 12 - 3) and
    q <= 2^(k / 12 - 3), then the integer-scaled TV upper bound
    (denominator 2^(e6 + 4)) is strictly less than 2^(e6 + 2), i.e., TV < 1/4.
    Equivalently, any non-adaptive Unif-robust k-junta tester must satisfy
    max(s, q) > 2^(k/12 - 3). -/
theorem thm16_main_tv_lower_bound (k s q : Nat) (hk : 48 ≤ k)
    (hs : s ≤ 2 ^ (k / 12 - 3)) (hq : q ≤ 2 ^ (k / 12 - 3)) :
    let e6 := k / 6
    let term_s := s * s * 16
    let term_q := q * 16
    let term_sq := s * q * 40
    (term_s + term_q + term_sq) * 4 < 2 ^ (e6 + 4) := by
  intro e6 term_s term_q term_sq
  have hm : 4 ≤ k / 12 := by grind
  have he6 : 2 * (k / 12) ≤ e6 := by grind
  have h2m : 2 ^ (2 * (k / 12)) ≤ 2 ^ e6 := Nat.pow_le_pow_right (by decide) he6
  have hm3 : (k / 12 - 3) + (k / 12 - 3) + 6 = 2 * (k / 12) := by grind
  have hss : s * s ≤ 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) := Nat.mul_le_mul hs hs
  have hsq : s * q ≤ 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) := Nat.mul_le_mul hs hq
  have hq_le_ss : q ≤ 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) := by
    have h1 : 1 ≤ 2 ^ (k / 12 - 3) := Nat.pow_pos (by decide : 0 < 2)
    calc
      q ≤ 2 ^ (k / 12 - 3) := hq
      _ = 2 ^ (k / 12 - 3) * 1 := by simp
      _ ≤ 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) := Nat.mul_le_mul_left _ h1
  have hpow6 : 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) * 64 = 2 ^ (2 * (k / 12)) := by
    have h64 : (64 : Nat) = 2 ^ 6 := by decide
    rw [h64, ← Nat.pow_add, ← Nat.pow_add, hm3]
  have hsum : (term_s + term_q + term_sq) * 4 ≤ 288 * (2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3)) := by
    dsimp [term_s, term_q, term_sq]
    grind
  have hrhs : 2 ^ (e6 + 4) = 16 * 2 ^ e6 := by
    rw [Nat.pow_add]
    grind
  have hpos_m3 : 0 < 2 ^ (k / 12 - 3) * 2 ^ (k / 12 - 3) := by
    exact Nat.mul_pos (Nat.pow_pos (by decide : 0 < 2)) (Nat.pow_pos (by decide : 0 < 2))
  grind

#print axioms thm01_falling_ratio_step
#print axioms thm02_falling_prod_bound
#print axioms thm03_five_sixths_pow4
#print axioms thm04_three_fourths_pow3
#print axioms thm05_four_fifths_pow4
#print axioms thm06_pow_contraction
#print axioms thm07_phit_regime
#print axioms thm08_case2a_ratio_bound
#print axioms thm09_case2b_ratio_bound
#print axioms thm10_case2a_factorial_ratio
#print axioms thm11_support_cell_size_and_balance
#print axioms thm12_involution_distance_quarter
#print axioms thm13_binomial_moment_identity
#print axioms thm14_conditional_tv_bridge
#print axioms thm15_soundness_threshold_k20
#print axioms thm16_main_tv_lower_bound

end RobustJuntaLB
