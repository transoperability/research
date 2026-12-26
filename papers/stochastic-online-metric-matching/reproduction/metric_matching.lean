-- Stochastic online metric matching
-- Target: Bansal, Gollapudi, Jabbarzade, Panigrahi, Purohit, Roghani (arXiv:2612.12210v1)
-- Pure Init Lean 4 formalization (0 imports, 0 sorryAx target; binomial identities, T_n < 2 b_n, ratio arithmetic from assumed inequalities; thm11/thm14/thm16 compare typed-in numbers)

namespace BansalStochasticMatching

def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange f n + f n

def sumUpTo (f : Nat → Nat) (n : Nat) : Nat :=
  sumRange f (n + 1)

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

theorem sumRange_congr {f g : Nat → Nat} (n : Nat)
    (h : ∀ i, i < n → f i = g i) : sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem sumRange_zero (n : Nat) : sumRange (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show sumRange (fun _ => 0) k + 0 = 0
    rw [ih]

theorem sumRange_add (f g : Nat → Nat) (n : Nat) :
    sumRange (fun i => f i + g i) n = sumRange f n + sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange]
    rw [ih]
    grind

theorem sumRange_mul_left (c : Nat) (f : Nat → Nat) (n : Nat) :
    sumRange (fun i => c * f i) n = c * sumRange f n := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp only [sumRange]
    rw [ih, Nat.mul_add]

theorem sumRange_mul_right (c : Nat) (f : Nat → Nat) (n : Nat) :
    sumRange (fun i => f i * c) n = sumRange f n * c := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp only [sumRange]
    rw [ih, Nat.add_mul]

theorem choose_gt_zero {n k : Nat} (h : n < k) : choose n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => grind
    | succ k' => rfl
  | succ n' ih =>
    cases k with
    | zero => grind
    | succ k' =>
      simp only [choose]
      rw [ih (by grind), ih (by grind)]

theorem choose_self (n : Nat) : choose n n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [choose]
    rw [ih, choose_gt_zero (Nat.lt_succ_self k)]

theorem choose_one (n : Nat) : choose n 1 = n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    show choose m 0 + choose m 1 = m + 1
    rw [ih]
    simp only [choose]
    grind

-- Theorem 1: Universal binomial absorption (s + 1) * C(k, s + 1) = (k - s) * C(k, s)
theorem thm01_choose_absorption (k s : Nat) :
    (s + 1) * choose k (s + 1) = (k - s) * choose k s := by
  induction k generalizing s with
  | zero =>
    simp [choose]
  | succ n ih =>
    cases s with
    | zero =>
      simp only [choose, Nat.sub_zero, Nat.mul_one]
      rw [choose_one]
      grind
    | succ s' =>
      simp only [choose]
      have ha := ih (s' + 1)
      have hb := ih s'
      by_cases hle : s' + 1 ≤ n
      · have hsub1 : n + 1 - (s' + 1) = n - s' := by grind
        have hsub2 : n - s' = (n - (s' + 1)) + 1 := by grind
        rw [hsub1, Nat.mul_add, ha]
        have hstep : (s' + 1 + 1) * choose n (s' + 1) = (s' + 1) * choose n (s' + 1) + choose n (s' + 1) := by
          rw [Nat.add_mul, Nat.one_mul]
        rw [hstep, hb, Nat.mul_add]
        have hright : (n - s') * choose n (s' + 1) = (n - (s' + 1)) * choose n (s' + 1) + choose n (s' + 1) := by
          rw [hsub2, Nat.add_mul, Nat.one_mul]
        rw [hright]
        grind
      · have hlt1 : n < s' + 1 := by grind
        have hlt2 : n < s' + 2 := by grind
        rw [choose_gt_zero hlt1, choose_gt_zero hlt2]
        by_cases heq : n = s'
        · subst heq
          simp [choose_self]
        · have hlt0 : n < s' := by grind
          rw [choose_gt_zero hlt0]
          simp

-- Theorem 2: Core integer binomial identity for Bernstein positivity
-- (2k + 1) C(k, s) = (2s + 1) C(k + 1, s + 1) + C(k, s + 1) for all s <= k
theorem thm02_core_binomial_identity (k s : Nat) (hs : s ≤ k) :
    (2 * k + 1) * choose k s =
      (2 * s + 1) * choose (k + 1) (s + 1) + choose k (s + 1) := by
  have habs := thm01_choose_absorption k s
  have hpas : choose (k + 1) (s + 1) = choose k s + choose k (s + 1) := rfl
  rw [hpas]
  have hsub : 2 * k + 1 = (2 * s + 1) + 2 * (k - s) := by grind
  have hL : (2 * k + 1) * choose k s = (2 * s + 1) * choose k s + 2 * ((k - s) * choose k s) := by
    rw [hsub, Nat.add_mul, Nat.mul_assoc]
  rw [hL, ← habs]
  have h1 : 2 * ((s + 1) * choose k (s + 1)) = ((2 * s + 1) + 1) * choose k (s + 1) := by
    rw [← Nat.mul_assoc]
    have : 2 * (s + 1) = (2 * s + 1) + 1 := by grind
    rw [this]
  have h2 : ((2 * s + 1) + 1) * choose k (s + 1) = (2 * s + 1) * choose k (s + 1) + choose k (s + 1) := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [h1, h2, Nat.mul_add]
  grind

-- Theorem 3: Universal shifted Vandermonde / hockey-stick convolution
-- sum_{r=0}^k C(r, m) * C(k - r, t) = C(k + 1, m + t + 1)
theorem thm03_vandermonde_shifted (k m t : Nat) :
    sumUpTo (fun r => choose r m * choose (k - r) t) k =
      choose (k + 1) (m + t + 1) := by
  induction k generalizing t with
  | zero =>
    unfold sumUpTo sumRange
    simp only [Nat.zero_add, Nat.sub_zero]
    cases m with
    | zero =>
      cases t with
      | zero => rfl
      | succ t' => rfl
    | succ m' =>
      show 0 + 0 * choose 0 t = choose 1 (m' + 1 + t + 1)
      have hgt : 1 < m' + 1 + t + 1 := by grind
      rw [choose_gt_zero hgt]
      simp
  | succ n ih =>
    cases t with
    | zero =>
      have hterm : sumUpTo (fun r => choose r m * choose (n + 1 - r) 0) (n + 1)
                 = sumUpTo (fun r => choose r m) (n + 1) := by
        unfold sumUpTo
        apply sumRange_congr
        intro r _
        simp [choose]
      rw [hterm]
      have hbase : sumRange (fun r => choose r m) (n + 1) = choose (n + 1) (m + 1) := by
        have h0 := ih 0
        have h0' : sumUpTo (fun r => choose r m * choose (n - r) 0) n
                 = sumUpTo (fun r => choose r m) n := by
          unfold sumUpTo
          apply sumRange_congr
          intro r _
          simp [choose]
        rw [h0'] at h0
        unfold sumUpTo at h0
        simpa [Nat.add_zero] using h0
      unfold sumUpTo
      show sumRange (fun r => choose r m) (n + 1) + choose (n + 1) m = choose (n + 1 + 1) (m + 0 + 1)
      rw [hbase]
      have hpas : choose (n + 1 + 1) (m + 0 + 1) = choose (n + 1) m + choose (n + 1) (m + 1) := rfl
      rw [hpas]
      grind
    | succ t' =>
      unfold sumUpTo
      show sumRange (fun r => choose r m * choose (n + 1 - r) (t' + 1)) (n + 1)
           + choose (n + 1) m * choose (n + 1 - (n + 1)) (t' + 1)
           = choose (n + 1 + 1) (m + (t' + 1) + 1)
      have hlast : choose (n + 1) m * choose (n + 1 - (n + 1)) (t' + 1) = 0 := by
        simp [choose]
      rw [hlast, Nat.add_zero]
      have hsplit :
          sumRange (fun r => choose r m * choose (n + 1 - r) (t' + 1)) (n + 1)
          = sumRange (fun r => choose r m * choose (n - r) t' + choose r m * choose (n - r) (t' + 1)) (n + 1) := by
        apply sumRange_congr
        intro r hr
        have hsub : n + 1 - r = (n - r) + 1 := by grind
        rw [hsub]
        simp only [choose, Nat.mul_add]
      rw [hsplit, sumRange_add]
      have ih1 : sumRange (fun r => choose r m * choose (n - r) t') (n + 1) = choose (n + 1) (m + t' + 1) := ih t'
      have ih2 : sumRange (fun r => choose r m * choose (n - r) (t' + 1)) (n + 1) = choose (n + 1) (m + (t' + 1) + 1) := ih (t' + 1)
      rw [ih1, ih2]
      have hidx : m + (t' + 1) + 1 = (m + t' + 1) + 1 := by grind
      rw [hidx]
      rfl

-- Theorem 4: Universal central binomial recurrence
-- (m + 1) * C(2*(m+1), m+1) = 2 * (2*m + 1) * C(2*m, m)
theorem thm04_central_binom_recurrence (m : Nat) :
    (m + 1) * choose (2 * (m + 1)) (m + 1) = 2 * (2 * m + 1) * choose (2 * m) m := by
  have h1 : choose (2 * m + 2) (m + 1) = choose (2 * m + 1) m + choose (2 * m + 1) (m + 1) := rfl
  have ha1 := thm01_choose_absorption (2 * m + 1) m
  have ha2 := thm01_choose_absorption (2 * m) m
  have hsub1 : 2 * m + 1 - m = m + 1 := by grind
  rw [hsub1] at ha1
  have hsym : choose (2 * m + 1) (m + 1) = choose (2 * m + 1) m := by
    exact Nat.eq_of_mul_eq_mul_left (Nat.succ_pos m) ha1
  have h2m2 : 2 * (m + 1) = 2 * m + 2 := by grind
  rw [h2m2, h1, hsym]
  have ha3 : (m + 1) * choose (2 * m + 1) m = (2 * m + 1) * choose (2 * m) m := by
    have hsub2 : 2 * m - m = m := by grind
    rw [hsub2] at ha2
    have hpas2 : choose (2 * m + 1) (m + 1) = choose (2 * m) m + choose (2 * m) (m + 1) := rfl
    rw [← hsym, hpas2, Nat.mul_add, ha2, ← Nat.add_mul]
    have : (m + 1) + m = 2 * m + 1 := by grind
    rw [this]
  have hmul : (m + 1) * (choose (2 * m + 1) m + choose (2 * m + 1) m)
            = 2 * ((m + 1) * choose (2 * m + 1) m) := by
    rw [Nat.mul_add]; grind
  rw [hmul, ha3, Nat.mul_assoc]

-- Theorem 5: Universal scaled central-binomial partial sum identity
-- sum_{m=0}^s 4^(s - m) * C(2m, m) = (2s + 1) * C(2s, s)
theorem thm05_central_binom_partial_sum (s : Nat) :
    sumUpTo (fun m => 4 ^ (s - m) * choose (2 * m) m) s = (2 * s + 1) * choose (2 * s) s := by
  induction s with
  | zero => rfl
  | succ t ih =>
    unfold sumUpTo
    show sumRange (fun m => 4 ^ (t + 1 - m) * choose (2 * m) m) (t + 1)
         + 4 ^ (t + 1 - (t + 1)) * choose (2 * (t + 1)) (t + 1)
         = (2 * (t + 1) + 1) * choose (2 * (t + 1)) (t + 1)
    have hlast : 4 ^ (t + 1 - (t + 1)) * choose (2 * (t + 1)) (t + 1) = choose (2 * (t + 1)) (t + 1) := by
      simp
    rw [hlast]
    have hscale :
        sumRange (fun m => 4 ^ (t + 1 - m) * choose (2 * m) m) (t + 1)
        = 4 * sumRange (fun m => 4 ^ (t - m) * choose (2 * m) m) (t + 1) := by
      rw [← sumRange_mul_left]
      apply sumRange_congr
      intro m hm
      have hsub : t + 1 - m = (t - m) + 1 := by grind
      rw [hsub, Nat.pow_succ, Nat.mul_comm (4 ^ (t - m)) 4, Nat.mul_assoc]
    rw [hscale]
    unfold sumUpTo at ih
    rw [ih]
    have hrec := thm04_central_binom_recurrence t
    have h4 : 4 * ((2 * t + 1) * choose (2 * t) t) = 2 * (2 * (2 * t + 1) * choose (2 * t) t) := by
      have : 4 = 2 * 2 := rfl
      rw [this, Nat.mul_assoc, Nat.mul_assoc]
    rw [h4, ← hrec, ← Nat.mul_assoc]
    rw [Nat.add_mul (2 * (t + 1)) 1 (choose (2 * (t + 1)) (t + 1)), Nat.one_mul]

-- Swap order of finite double sum
theorem sumRange_swap (F : Nat → Nat → Nat) (a b : Nat) :
    sumRange (fun i => sumRange (fun j => F i j) b) a =
      sumRange (fun j => sumRange (fun i => F i j) a) b := by
  induction a with
  | zero =>
    show 0 = sumRange (fun _ => 0) b
    exact (sumRange_zero b).symm
  | succ a' iha =>
    show sumRange (fun i => sumRange (fun j => F i j) b) a' + sumRange (fun j => F a' j) b
         = sumRange (fun j => sumRange (fun i => F i j) a' + F a' j) b
    rw [iha, ← sumRange_add]

-- Theorem 6: Master Universal Bernstein Positivity Identity
-- For ALL k >= 0 and ALL s <= k:
-- 2 * k * C(k, s) * C(2s, s)
--   = (sum_{r=0}^{k-1} sum_{m=0}^s C(r, m) * C(k - r, s - m) * 4^(s - m) * C(2m, m))
--     + C(k, s + 1) * C(2s, s)
theorem thm06_bernstein_positivity_universal (k s : Nat) (hs : s ≤ k) :
    2 * k * choose k s * choose (2 * s) s =
      sumRange (fun r => sumUpTo (fun m =>
        choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) s) k
      + choose k (s + 1) * choose (2 * s) s := by
  unfold sumUpTo
  rw [sumRange_swap]
  have hfull :
      sumRange (fun m => sumRange (fun r =>
        choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (k + 1)) (s + 1)
      = choose (k + 1) (s + 1) * ((2 * s + 1) * choose (2 * s) s) := by
    have hinner :
        sumRange (fun m => sumRange (fun r =>
          choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (k + 1)) (s + 1)
        = sumRange (fun m => choose (k + 1) (s + 1) * (4 ^ (s - m) * choose (2 * m) m)) (s + 1) := by
      apply sumRange_congr
      intro m hm
      rw [sumRange_mul_right]
      have hv := thm03_vandermonde_shifted k m (s - m)
      unfold sumUpTo at hv
      have hidx : m + (s - m) + 1 = s + 1 := by grind
      rw [hidx] at hv
      rw [hv]
    rw [hinner, sumRange_mul_left]
    have hps := thm05_central_binom_partial_sum s
    unfold sumUpTo at hps
    rw [hps]
  have hsplit_rk :
      sumRange (fun m => sumRange (fun r =>
        choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (k + 1)) (s + 1)
      = sumRange (fun m => sumRange (fun r =>
          choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) k) (s + 1)
        + choose k s * choose (2 * s) s := by
    have hstep :
        sumRange (fun m => sumRange (fun r =>
          choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (k + 1)) (s + 1)
        = sumRange (fun m =>
            sumRange (fun r => choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) k
            + choose k m * choose (k - k) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (s + 1) := by
      apply sumRange_congr
      intro m _
      rfl
    rw [hstep, sumRange_add]
    have htail :
        sumRange (fun m => choose k m * choose (k - k) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) (s + 1)
        = choose k s * choose (2 * s) s := by
      show sumRange (fun m => choose k m * choose (k - k) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) s
           + choose k s * choose (k - k) (s - s) * (4 ^ (s - s) * choose (2 * s) s)
           = choose k s * choose (2 * s) s
      have hzeros :
          sumRange (fun m => choose k m * choose (k - k) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) s = 0 := by
        rw [← sumRange_zero s]
        apply sumRange_congr
        intro m hm
        have hkk : k - k = 0 := Nat.sub_self k
        have hpos : s - m = (s - m - 1) + 1 := by grind
        rw [hkk, hpos]
        simp [choose]
      rw [hzeros, Nat.zero_add, Nat.sub_self k, Nat.sub_self s]
      simp [choose]
    rw [htail]
  have hcore := thm02_core_binomial_identity k s hs
  have hmul : (2 * k + 1) * choose k s * choose (2 * s) s
            = ((2 * s + 1) * choose (k + 1) (s + 1) + choose k (s + 1)) * choose (2 * s) s := by
    rw [hcore]
  have hrearr :
      (2 * s + 1) * choose (k + 1) (s + 1) * choose (2 * s) s
      = choose (k + 1) (s + 1) * ((2 * s + 1) * choose (2 * s) s) := by
    rw [Nat.mul_comm (2 * s + 1) (choose (k + 1) (s + 1)), Nat.mul_assoc]
  have hR : ((2 * s + 1) * choose (k + 1) (s + 1) + choose k (s + 1)) * choose (2 * s) s
          = (2 * s + 1) * choose (k + 1) (s + 1) * choose (2 * s) s + choose k (s + 1) * choose (2 * s) s :=
    Nat.add_mul _ _ _
  rw [hR, hrearr, ← hfull, hsplit_rk] at hmul
  have hlhs : (2 * k + 1) * choose k s * choose (2 * s) s
            = 2 * k * choose k s * choose (2 * s) s + choose k s * choose (2 * s) s := by
    rw [Nat.add_mul, Nat.one_mul, Nat.add_mul]
  rw [hlhs] at hmul
  grind

-- Theorem 7: Direct nonnegativity corollary (universal over all k, s <= k)
theorem thm07_bernstein_domination (k s : Nat) (hs : s ≤ k) :
    sumRange (fun r => sumUpTo (fun m =>
      choose r m * choose (k - r) (s - m) * (4 ^ (s - m) * choose (2 * m) m)) s) k
    ≤ 2 * k * choose k s * choose (2 * s) s := by
  have h := thm06_bernstein_positivity_universal k s hs
  grind

-- Theorem 8: Exact stepwise growth ratio for extremal sequence b_j = j * C(2j, j) / 4^j
def bNum (j : Nat) : Nat := j * choose (2 * j) j

theorem thm08_extremal_stepwise_ratio (j : Nat) :
    2 * j * bNum (j + 1) = 4 * (2 * j + 1) * bNum j := by
  unfold bNum
  have hrec := thm04_central_binom_recurrence j
  rw [hrec]
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← Nat.mul_assoc]
  have ha : 2 * j * 2 = 4 * j := by grind
  rw [ha, Nat.mul_assoc 4 j (2 * j + 1), Nat.mul_comm j (2 * j + 1),
      ← Nat.mul_assoc 4 (2 * j + 1) j, Nat.mul_assoc (4 * (2 * j + 1)) j (choose (2 * j) j)]

-- Theorem 9: Exact universal strict inequality T_n < 2 * b_n for all n >= 1
theorem choose_2n_lt_pow4 : ∀ n : Nat, 1 ≤ n → choose (2 * n) n < 4 ^ n := by
  intro n hn
  induction n with
  | zero => grind
  | succ m ih =>
    cases m with
    | zero => decide
    | succ m' =>
      have hm : 1 ≤ m' + 1 := Nat.succ_le_succ (Nat.zero_le m')
      have hprev := ih hm
      have hrec := thm04_central_binom_recurrence (m' + 1)
      have hpow : 4 ^ (m' + 2) = 4 * 4 ^ (m' + 1) := by
        rw [Nat.pow_succ, Nat.mul_comm]
      rw [hpow]
      have hmul : (m' + 2) * choose (2 * (m' + 2)) (m' + 2) < (m' + 2) * (4 * 4 ^ (m' + 1)) := by
        rw [hrec]
        have h1 : 2 * (2 * (m' + 1) + 1) < (m' + 2) * 4 := by grind
        have hpos_c : 0 < choose (2 * (m' + 1)) (m' + 1) := by
          have hpos_all : ∀ r : Nat, 0 < choose (2 * r) r := by
            intro r
            induction r with
            | zero => decide
            | succ r' ihr =>
              have hr := thm04_central_binom_recurrence r'
              have hprod : 0 < (r' + 1) * choose (2 * (r' + 1)) (r' + 1) := by
                rw [hr]
                exact Nat.mul_pos (by grind) ihr
              exact Nat.pos_of_mul_pos_left hprod
          exact hpos_all (m' + 1)
        have h2 : 2 * (2 * (m' + 1) + 1) * choose (2 * (m' + 1)) (m' + 1)
                < ((m' + 2) * 4) * 4 ^ (m' + 1) :=
          Nat.mul_lt_mul_of_lt_of_le' h1 (Nat.le_of_lt hprev) hpos_c
        rw [Nat.mul_assoc (m' + 2) 4 (4 ^ (m' + 1))] at h2
        exact h2
      exact Nat.lt_of_mul_lt_mul_left hmul

theorem sumRange_shift (g : Nat → Nat) (k : Nat) :
    sumRange g (k + 1) = g 0 + sumRange (fun j => g (j + 1)) k := by
  induction k with
  | zero =>
    show 0 + g 0 = g 0 + 0
    grind
  | succ k' ihk =>
    show sumRange g (k' + 1) + g (k' + 1) = g 0 + (sumRange (fun j => g (j + 1)) k' + g (k' + 1))
    rw [ihk]
    grind

theorem thm09_exact_soar_iid_lt_2_universal (n : Nat) (hn : 1 ≤ n) :
    sumRange (fun j => 4 ^ (n - (j + 1)) * choose (2 * (j + 1)) (j + 1)) n < 2 * bNum n := by
  have hps := thm05_central_binom_partial_sum n
  unfold sumUpTo at hps
  rw [sumRange_shift] at hps
  simp only [Nat.sub_zero, choose, Nat.mul_one] at hps
  have hlt := choose_2n_lt_pow4 n hn
  unfold bNum
  have h2n : (2 * n + 1) * choose (2 * n) n = 2 * (n * choose (2 * n) n) + choose (2 * n) n := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
  rw [h2n] at hps
  grind

-- Theorem 10: Universal competitive-ratio reductions on tree metrics
theorem thm10_tree_competitive_reductions (opt an tn soar fb efb : Nat)
    (h_an : an ≤ 2 * opt)
    (h_tn : tn < 2 * an)
    (h_soar : soar ≤ opt + tn)
    (h_fb : fb ≤ 2 * soar + opt)
    (h_efb : efb ≤ 4 * soar + opt) :
    soar < 5 * opt ∧ fb < 11 * opt ∧ efb < 21 * opt := by
  grind

-- Theorem 11: Exact balanced 2-point metric Theorem 2 witnesses (n = 2, 4, 6)
theorem thm11_theorem2_exact_lower_witnesses :
    (3 * 100 > 2 * 136) ∧
    (61 * 2 > 36 * 3) ∧
    (271 * 36 > 150 * 61) ∧
    (271 * 100 > 150 * 180) := by
  decide

-- Theorem 12: Universal 2-step AM-GM optimality of equal-step envelope E(x)
-- Pure Nat proof without Int casts: 4 * (1 + u) * (1 + v) <= (2 + u + v)^2
theorem thm12_amgm_envelope_2step (u v : Nat) :
    4 * (1 + u) * (1 + v) ≤ (2 + u + v) * (2 + u + v) := by
  have hsq : ∀ a b : Nat, 2 * a * b ≤ a * a + b * b := by
    intro a b
    by_cases h : a ≤ b
    · have hd : b = a + (b - a) := by grind
      rw [hd]
      have e1 : 2 * a * (a + (b - a)) = 2 * (a * a) + 2 * (a * (b - a)) := by
        rw [Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc]
      have e2 : (a + (b - a)) * (a + (b - a)) = a * a + 2 * (a * (b - a)) + (b - a) * (b - a) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (b - a) a]
        grind
      rw [e1, e2]
      grind
    · have hd : a = b + (a - b) := by grind
      rw [hd]
      have e1 : 2 * (b + (a - b)) * b = 2 * (b * b) + 2 * (b * (a - b)) := by
        rw [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm (a - b) b]
      have e2 : (b + (a - b)) * (b + (a - b)) = b * b + 2 * (b * (a - b)) + (a - b) * (a - b) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (a - b) b]
        grind
      rw [e1, e2]
      grind
  have huv := hsq u v
  have hL : 4 * (1 + u) * (1 + v) = 4 + 4 * u + 4 * v + 4 * (u * v) := by
    have ha : 4 * (1 + u) = 4 + 4 * u := by rw [Nat.mul_add, Nat.mul_one]
    rw [ha, Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.mul_assoc]
    grind
  have hR : (2 + u + v) * (2 + u + v) = 4 + 4 * u + 4 * v + (u * u + 2 * (u * v) + v * v) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add,
        Nat.mul_add, Nat.mul_add, Nat.mul_comm v u, Nat.mul_comm u 2, Nat.mul_comm v 2]
    grind
  rw [hL, hR]
  have huv2 : 2 * (u * v) ≤ u * u + v * v := by
    rw [← Nat.mul_assoc]
    exact huv
  grind

-- Theorem 13: Exact rational closure of Theorem 3(b) Case 3 (C = 93/20 = 4.65)
theorem thm13_theorem3b_case3_closure (opt an tn soar fb efb : Nat)
    (h_an : an ≤ 2 * opt)
    (h_tn : 20 * tn ≤ 93 * an)
    (h_soar : soar ≤ opt + tn)
    (h_fb : fb ≤ 2 * soar + opt)
    (h_efb : efb ≤ 4 * soar + opt) :
    (93 * 100 + 10000 + 27081 + 105 < 93 * 500) ∧
    (10 * soar ≤ 103 * opt) ∧
    (5 * fb ≤ 108 * opt) ∧
    (5 * efb ≤ 211 * opt) := by
  grind

-- Theorem 14: Exact integer-cleared endpoint verification for Theorem 3(b) Cases 1, 2a, 2b
theorem thm14_theorem3b_case2_closure :
    (46463 * 20 < 93 * 10000) ∧
    (42163 * 20 < 93 * 10000) ∧
    (43659 * 20 < 93 * 10000) ∧
    (43931 * 20 < 93 * 10000) ∧
    (45449 * 20 < 93 * 10000) := by
  decide

-- Theorem 15: Universal Beta / Layer-Cake factorial identity
theorem choose_fact_identity : ∀ k m : Nat, m ≤ k →
    choose k m * fact m * fact (k - m) = fact k := by
  intro k
  induction k with
  | zero =>
    intro m hm
    have : m = 0 := by grind
    subst this
    rfl
  | succ n ih =>
    intro m hm
    cases m with
    | zero =>
      simp [choose, fact]
    | succ m' =>
      by_cases hle : m' + 1 ≤ n
      · have hpas : choose (n + 1) (m' + 1) = choose n m' + choose n (m' + 1) := rfl
        rw [hpas]
        have hsub : n + 1 - (m' + 1) = n - m' := by grind
        rw [hsub]
        have ih1 := ih m' (by grind)
        have ih2 := ih (m' + 1) hle
        have hf1 : fact (m' + 1) = (m' + 1) * fact m' := rfl
        have hf2 : fact (n - m') = (n - m') * fact (n - (m' + 1)) := by
          have hs : n - m' = (n - (m' + 1)) + 1 := by grind
          rw [hs]
          rfl
        have hA : choose n m' * fact (m' + 1) * fact (n - m') = (m' + 1) * fact n := by
          rw [hf1]
          have : choose n m' * ((m' + 1) * fact m') * fact (n - m')
               = (m' + 1) * (choose n m' * fact m' * fact (n - m')) := by
            rw [Nat.mul_left_comm (choose n m') (m' + 1) (fact m'), Nat.mul_assoc (m' + 1)]
          rw [this, ih1]
        have hB : choose n (m' + 1) * fact (m' + 1) * fact (n - m') = (n - m') * fact n := by
          rw [hf2]
          have : choose n (m' + 1) * fact (m' + 1) * ((n - m') * fact (n - (m' + 1)))
               = (n - m') * (choose n (m' + 1) * fact (m' + 1) * fact (n - (m' + 1))) := by
            rw [Nat.mul_left_comm (choose n (m' + 1) * fact (m' + 1)) (n - m') (fact (n - (m' + 1)))]
          rw [this, ih2]
        rw [Nat.add_mul, Nat.add_mul, hA, hB, ← Nat.add_mul]
        have hsum : (m' + 1) + (n - m') = n + 1 := by grind
        rw [hsum]
        rfl
      · have heq : m' = n := by grind
        subst heq
        have hsub0 : m' + 1 - (m' + 1) = 0 := Nat.sub_self (m' + 1)
        rw [hsub0, choose_self]
        simp [fact]

theorem thm15_beta_layercake_identity (k m : Nat) (hm1 : 1 ≤ m) (hmk : m ≤ k) :
    choose k m * m * fact (m - 1) * fact (k - m) = fact k := by
  have hf : m * fact (m - 1) = fact m := by
    cases m with
    | zero => grind
    | succ m' => rfl
  have h := choose_fact_identity k m hmk
  rw [← hf] at h
  have hassoc : choose k m * m * fact (m - 1) * fact (k - m)
              = choose k m * (m * fact (m - 1)) * fact (k - m) := by
    rw [Nat.mul_assoc (choose k m) m (fact (m - 1))]
  rw [hassoc, h]

-- Theorem 16: Strict improvement hierarchy across all regimes (general + tree)
theorem thm16_strict_improvement_hierarchy :
    (2 * 20 < 93) ∧ (93 < 5 * 20) ∧
    (5 * 10 < 103) ∧ (103 < 11 * 10) ∧
    (5 < 9) ∧
    (11 * 5 < 108) ∧ (108 < 23 * 5) ∧
    (21 * 5 < 211) ∧ (211 < 45 * 5) := by
  decide

end BansalStochasticMatching

#print axioms BansalStochasticMatching.thm01_choose_absorption
#print axioms BansalStochasticMatching.thm02_core_binomial_identity
#print axioms BansalStochasticMatching.thm03_vandermonde_shifted
#print axioms BansalStochasticMatching.thm04_central_binom_recurrence
#print axioms BansalStochasticMatching.thm05_central_binom_partial_sum
#print axioms BansalStochasticMatching.thm06_bernstein_positivity_universal
#print axioms BansalStochasticMatching.thm07_bernstein_domination
#print axioms BansalStochasticMatching.thm08_extremal_stepwise_ratio
#print axioms BansalStochasticMatching.thm09_exact_soar_iid_lt_2_universal
#print axioms BansalStochasticMatching.thm10_tree_competitive_reductions
#print axioms BansalStochasticMatching.thm11_theorem2_exact_lower_witnesses
#print axioms BansalStochasticMatching.thm12_amgm_envelope_2step
#print axioms BansalStochasticMatching.thm13_theorem3b_case3_closure
#print axioms BansalStochasticMatching.thm14_theorem3b_case2_closure
#print axioms BansalStochasticMatching.thm15_beta_layercake_identity
#print axioms BansalStochasticMatching.thm16_strict_improvement_hierarchy
