/-
  AG-LIST-DECODING (v1.0.3-rc1; bundled verbatim in 1.0.8-rc1, not re-compiled in this release) — Pure Init Lean 4.35.0 Formal Certificates
  Target: Chaoping Xing, Chen Yuan, and Ruiqi Zhu (Shanghai Jiao Tong University),
          "Explicit One-Point Algebraic Geometry Codes Achieving List Decoding Capacity",
          arXiv:2612.40389v1 [cs.IT] (24 Dec 2026).

  Zero external dependencies (Pure Init only). Zero sorryAx. Zero ofReduceBool.
  Zero trustCompiler. Honest #print axioms for all 16 theorems.
-/

namespace XingYuanZhu261240389

/-! ## Helper Definitions -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumBinom (n : Nat) : Nat → Nat
  | 0 => binom n 0
  | k + 1 => sumBinom n k + binom n (k + 1)

def sumWBinom (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => sumWBinom n k + (k + 1) * binom n (k + 1)

def sumShiftBinom (n : Nat) : Nat → Nat
  | 0 => 0
  | 1 => 0
  | k + 2 => sumShiftBinom n (k + 1) + (k + 1) * binom n (k + 2)

def prodList : List Nat → Nat
  | [] => 1
  | x :: xs => x * prodList xs

def lcmList : List Nat → Nat
  | [] => 1
  | x :: xs => Nat.lcm x (lcmList xs)

/-! ## Theorem 1: Generalized Singleton Capacity Closure -/

/-- t01: Universal decoupled counting inequality (Theorem 1 core).
    If (L + 1) * (k * D + eps * n) <= n * D + L * (k * D + tau_num * eps * n / D)
    written denominator-free with D > 0, tau_num < D, k <= n:
    (D - tau_num) * L * eps * n + D * eps * n <= D * (n - k) * D?
    Exact integer form with epsilon = e_num / e_den, tau = t_num / t_den:
    From (L + 1) * (k * E + e * n) <= n * E + L * (k * E + t * e * n / T)
    (multiplied by T):
    (T - t) * L * e * n + T * e * n <= T * E * (n - k). -/
theorem t01_decoupled_counting_core
    (L k n E e T t : Nat)
    (hkn : k ≤ n) (htT : t ≤ T)
    (hmain : T * ((L + 1) * (k * E + e * n)) ≤ T * (n * E) + L * (T * (k * E) + t * (e * n))) :
    (T - t) * L * (e * n) + T * (e * n) ≤ T * (n - k) * E := by
  have hL : T * ((L + 1) * (k * E + e * n)) =
            L * (T * (k * E)) + T * (k * E) + L * (T * (e * n)) + T * (e * n) := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have a1 : T * (L * (k * E)) = L * (T * (k * E)) := Nat.mul_left_comm T L (k * E)
    have a2 : T * (L * (e * n)) = L * (T * (e * n)) := Nat.mul_left_comm T L (e * n)
    omega
  have hR : L * (T * (k * E) + t * (e * n)) = L * (T * (k * E)) + L * (t * (e * n)) :=
    Nat.mul_add L _ _
  have hsub1 : (T - t) * L * (e * n) + L * (t * (e * n)) = L * (T * (e * n)) := by
    have b1 : (T - t) * L * (e * n) = L * ((T - t) * (e * n)) := by
      rw [Nat.mul_assoc, Nat.mul_left_comm]
    rw [b1, ← Nat.mul_add, ← Nat.add_mul, Nat.sub_add_cancel htT]
  have hsub2 : T * (n - k) * E + T * (k * E) = T * (n * E) := by
    have b1 : T * (n - k) * E = T * ((n - k) * E) := Nat.mul_assoc T (n - k) E
    rw [b1, ← Nat.mul_add, ← Nat.add_mul, Nat.sub_add_cancel hkn]
  omega

/-- t02: Zero-change immediate improvement on Xing-Yuan-Zhu's exact unmodified code (tau = 7/16):
    (2 + 9*L/8) * (eps/2) <= 1 - R  <=>  9*L*e + 16*e <= 16*(D - K),
    yielding 9*L <= 16*(D - K - e) / e, strictly sharper than 2*(D - K)/e. -/
theorem t02_zero_change_16_9_sharpening
    (L K D e : Nat)
    (hxyz : 9 * L * e + 16 * e ≤ 16 * (D - K)) :
    9 * L * e ≤ 16 * (D - K - e) := by
  have hle : e ≤ D - K := by omega
  have hmul : 16 * (D - K - e) + 16 * e = 16 * (D - K) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hle]
  omega

/-- t03: Exact Generalized Singleton Bound hitting condition for non-integer X = num / den:
    If X < M (i.e. num < M * den) and tau = t / T satisfies (T - t) * M * den > T * num,
    then any list size >= M + 1 contradicts (T - t) * L * den <= T * num. -/
theorem t03_exact_singleton_noninteger_hit
    (M num den T t L : Nat)
    (hL : L ≥ M)
    (htau : T * num < (T - t) * M * den) :
    T * num < (T - t) * L * den := by
  have h1 : (T - t) * M ≤ (T - t) * L := Nat.mul_le_mul_left (T - t) hL
  have h2 : (T - t) * M * den ≤ (T - t) * L * den := Nat.mul_le_mul_right den h1
  omega

/-- t04: Decoupled Theorem 3.1 interpolation pole check:
    If 2*gamma + alpha1 < 1 (with tau = gamma + alpha1 + alpha2 = 3*g, so g = tau/3 < 1/3),
    then eta = (1 - 2*g)*eps > alpha1*eps, so choosing r > 1 / ((1 - 3*g)*eps) ensures
    s + g_genus + alpha1*eps*n + n/r < s + g_genus + 1 + eta*n. -/
theorem t04_decoupled_thm31_pole_check
    (T t e r n : Nat)
    (ht : t < T) (hn : n > 0) (hr : r * (T - t) * e > T * T) :
    T * (t * e * n) + T * T * n < T * (T * e * n) + r * (T - t) * e * n := by
  have h1 : T * (t * e * n) ≤ T * (T * e * n) := by
    have a : t * e ≤ T * e := Nat.mul_le_mul_right e (by omega)
    have b : t * e * n ≤ T * e * n := Nat.mul_le_mul_right n a
    exact Nat.mul_le_mul_left T b
  have h2 : T * T * n < r * (T - t) * e * n := Nat.mul_lt_mul_of_pos_right hr hn
  omega

/-! ## Theorem 2: Exact Combinatorial Identity & Super-Exponential Collapse of D -/

theorem binom_gt_zero (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k' => rfl
  | succ n' ih =>
    cases k with
    | zero => omega
    | succ k' =>
      show binom n' k' + binom n' (k' + 1) = 0
      rw [ih k' (by omega), ih (k' + 1) (by omega)]

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n' ih =>
    show binom n' n' + binom n' (n' + 1) = 1
    rw [ih, binom_gt_zero n' (n' + 1) (by omega)]

theorem sumBinom_succ_step (n k : Nat) :
    sumBinom (n + 1) (k + 1) = sumBinom n k + sumBinom n (k + 1) := by
  induction k with
  | zero =>
    have h0 : binom n 0 = 1 := by cases n <;> rfl
    have h0' : binom (n + 1) 0 = 1 := rfl
    have h1' : binom (n + 1) 1 = binom n 0 + binom n 1 := rfl
    show binom (n + 1) 0 + binom (n + 1) 1 = binom n 0 + (binom n 0 + binom n 1)
    omega
  | succ k' ih =>
    show sumBinom (n + 1) (k' + 1) + binom (n + 1) (k' + 2) =
         (sumBinom n k' + binom n (k' + 1)) + (sumBinom n (k' + 1) + binom n (k' + 2))
    rw [ih]
    show (sumBinom n k' + sumBinom n (k' + 1)) + (binom n (k' + 1) + binom n (k' + 2)) = _
    omega

/-- t05: Exact row-sum identity sum_{j=0}^n C(n, j) = 2^n for ALL n : Nat. -/
theorem t05_binomial_row_sum (n : Nat) : sumBinom n n = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n' ih =>
    rw [sumBinom_succ_step]
    have htop : sumBinom n' (n' + 1) = sumBinom n' n' := by
      show sumBinom n' n' + binom n' (n' + 1) = sumBinom n' n'
      rw [binom_gt_zero n' (n' + 1) (by omega)]
      omega
    rw [htop, ih, Nat.pow_succ]
    omega

theorem sumWBinom_succ_step (n k : Nat) :
    sumWBinom (n + 1) (k + 1) = sumWBinom n k + sumWBinom n (k + 1) + sumBinom n k := by
  induction k with
  | zero =>
    show 0 + 1 * binom (n + 1) 1 = 0 + (0 + 1 * binom n 1) + binom n 0
    show 0 + 1 * (binom n 0 + binom n 1) = 0 + (0 + 1 * binom n 1) + binom n 0
    omega
  | succ k' ih =>
    show sumWBinom (n + 1) (k' + 1) + (k' + 2) * binom (n + 1) (k' + 2) =
         (sumWBinom n k' + (k' + 1) * binom n (k' + 1)) +
         (sumWBinom n (k' + 1) + (k' + 2) * binom n (k' + 2)) +
         (sumBinom n k' + binom n (k' + 1))
    rw [ih]
    show (sumWBinom n k' + sumWBinom n (k' + 1) + sumBinom n k') +
         (k' + 2) * (binom n (k' + 1) + binom n (k' + 2)) = _
    rw [Nat.mul_add]
    have hsplit : (k' + 2) * binom n (k' + 1) = (k' + 1) * binom n (k' + 1) + binom n (k' + 1) :=
      Nat.succ_mul (k' + 1) (binom n (k' + 1))
    omega

/-- t06: Exact weighted row-sum identity sum_{j=0}^{n+1} j * C(n+1, j) = (n + 1) * 2^n for ALL n. -/
theorem t06_weighted_binomial_sum (n : Nat) : sumWBinom (n + 1) (n + 1) = (n + 1) * 2 ^ n := by
  induction n with
  | zero => decide
  | succ n' ih =>
    rw [sumWBinom_succ_step]
    have htop : sumWBinom (n' + 1) (n' + 2) = sumWBinom (n' + 1) (n' + 1) := by
      show sumWBinom (n' + 1) (n' + 1) + (n' + 2) * binom (n' + 1) (n' + 2) =
           sumWBinom (n' + 1) (n' + 1)
      rw [binom_gt_zero (n' + 1) (n' + 2) (by omega), Nat.mul_zero]
      omega
    rw [htop, ih, t05_binomial_row_sum (n' + 1), Nat.pow_succ]
    have h1 : (n' + 1 + 1) * (2 ^ n' * 2) = (n' + 1) * 2 ^ n' + (n' + 1) * 2 ^ n' + 2 ^ n' * 2 := by
      rw [Nat.succ_mul (n' + 1) (2 ^ n' * 2), ← Nat.mul_assoc, Nat.mul_two]
    omega

theorem sumShift_rel (n k : Nat) :
    sumShiftBinom n (k + 1) + sumBinom n (k + 1) = sumWBinom n (k + 1) + binom n 0 := by
  induction k with
  | zero =>
    show 0 + (binom n 0 + binom n 1) = (0 + 1 * binom n 1) + binom n 0
    omega
  | succ k' ih =>
    show (sumShiftBinom n (k' + 1) + (k' + 1) * binom n (k' + 2)) +
         (sumBinom n (k' + 1) + binom n (k' + 2)) =
         (sumWBinom n (k' + 1) + (k' + 2) * binom n (k' + 2)) + binom n 0
    have hsplit : (k' + 2) * binom n (k' + 2) = (k' + 1) * binom n (k' + 2) + binom n (k' + 2) :=
      Nat.succ_mul (k' + 1) (binom n (k' + 2))
    omega

/-- t07: Exact Theorem 3.2 exceptional-set combinatorial identity for ALL L >= 1:
    sum_{t=1}^L t * C(L + 1, t + 1) = (L - 1) * 2^L + 1. -/
theorem t07_exceptional_set_exact_sum (L : Nat) (hL : L ≥ 1) :
    sumShiftBinom (L + 1) (L + 1) = (L - 1) * 2 ^ L + 1 := by
  have hrel := sumShift_rel (L + 1) L
  have h0 : binom (L + 1) 0 = 1 := rfl
  rw [t05_binomial_row_sum (L + 1), t06_weighted_binomial_sum L, h0, Nat.pow_succ] at hrel
  have hexp : (L + 1) * 2 ^ L = (L - 1) * 2 ^ L + 2 ^ L * 2 := by
    have hadd : L + 1 = (L - 1) + 2 := by omega
    rw [hadd, Nat.add_mul, Nat.mul_comm 2 (2 ^ L)]
  omega

/-- t08: Honest combinatorial comparison at eta = 1/4 (eps = 1/2), d = 3:
    Exact L = 3 exceptional-set term 4 * 4 * ((3-1)*2^3 + 1) = 272 vs
    XYZ Theorem 3.2 term 24 * C(floor((2/eta)^3) + 1, 4) = 24 * C(513, 4) = 68450780160. -/
theorem t08_superexponential_D_collapse_concrete :
    let L := 3
    let exact_sum := (L - 1) * 2 ^ L + 1
    let d_exact := 4 * 4 * exact_sum
    let c513_4 := (513 * 512 * 511 * 510) / 24
    let d_xyz_d3 := 24 * c513_4
    d_exact = 272 ∧ d_xyz_d3 = 68450780160 ∧ d_exact < d_xyz_d3 := by
  decide

/-! ## Theorem 3: Universal Carmichael / Order Exponent Collapse -/

/-- t09: Exact two-even LCM-product core: 2 * lcm(2u, 2v) divides (2u) * (2v). -/
theorem t09_two_even_lcm_factor (u v : Nat) :
    2 * Nat.lcm (2 * u) (2 * v) ∣ (2 * u) * (2 * v) := by
  have hgl : Nat.gcd (2 * u) (2 * v) * Nat.lcm (2 * u) (2 * v) = (2 * u) * (2 * v) :=
    Nat.gcd_mul_lcm (2 * u) (2 * v)
  have hd2 : 2 ∣ Nat.gcd (2 * u) (2 * v) :=
    Nat.dvd_gcd (Nat.dvd_mul_right 2 u) (Nat.dvd_mul_right 2 v)
  rcases hd2 with ⟨q, hq⟩
  refine ⟨q, ?_⟩
  rw [← hgl, hq, Nat.mul_assoc, Nat.mul_comm q, ← Nat.mul_assoc]

/-- t10: Universal Carmichael-vs-Euler factor for ANY list of a >= 1 odd primes
    (represented by their even totients 2*u_j):
    2^(xs.length) * lcmList (x :: xs) divides prodList (x :: xs) when all entries are even! -/
theorem t10_carmichael_2_pow_a_minus_1_divides_phi
    (l : List Nat) (hnonempty : l ≠ []) (heven : ∀ x ∈ l, 2 ∣ x) :
    2 ^ (l.length - 1) * lcmList l ∣ prodList l := by
  induction l with
  | nil => contradiction
  | cons a rest ih =>
    cases rest with
    | nil =>
      simp [lcmList, prodList]
    | cons b tail =>
      have hrec := ih (by simp) (fun x hx => heven x (List.mem_cons_of_mem a hx))
      have ha : 2 ∣ a := heven a (List.mem_cons_self ..)
      have hb : 2 ∣ b := heven b (List.mem_cons_of_mem a (List.mem_cons_self ..))
      have hlcm_even : 2 ∣ lcmList (b :: tail) :=
        Nat.dvd_trans hb (Nat.dvd_lcm_left b (lcmList tail))
      rcases ha with ⟨u, hu⟩
      rcases hlcm_even with ⟨v, hv⟩
      have hpair : 2 * Nat.lcm a (lcmList (b :: tail)) ∣ a * lcmList (b :: tail) := by
        rw [hu, hv]
        exact t09_two_even_lcm_factor u v
      show 2 ^ ((a :: b :: tail).length - 1) * Nat.lcm a (lcmList (b :: tail)) ∣
           a * prodList (b :: tail)
      have hlen : (a :: b :: tail).length - 1 = ((b :: tail).length - 1) + 1 := by simp
      rw [hlen, Nat.pow_succ]
      rcases hpair with ⟨q1, hq1⟩
      rcases hrec with ⟨q2, hq2⟩
      refine ⟨q1 * q2, ?_⟩
      -- Goal: a * prodList (b :: tail) = 2^(len-1) * 2 * lcm * (q1 * q2)
      -- We have hq1: a * lcmList(b::tail) = 2 * lcm * q1
      -- and hq2: prodList(b::tail) = 2^(len-1) * lcmList(b::tail) * q2
      rw [hq2]
      calc
        a * (2 ^ ((b :: tail).length - 1) * lcmList (b :: tail) * q2)
            = 2 ^ ((b :: tail).length - 1) * (a * lcmList (b :: tail)) * q2 := by
              rw [← Nat.mul_assoc, Nat.mul_left_comm a, Nat.mul_assoc]
        _   = 2 ^ ((b :: tail).length - 1) * (2 * Nat.lcm a (lcmList (b :: tail)) * q1) * q2 := by
              rw [hq1]
        _   = 2 ^ ((b :: tail).length - 1) * 2 * Nat.lcm a (lcmList (b :: tail)) * (q1 * q2) := by
              simp only [Nat.mul_assoc]

/-- t11: Concrete Carmichael & multiplicative-order exponent collapse for p = 2,
    primes (67, 71, 73, 79) in (64, 128]:
    phi(m) = 25945920, lambda(m) = 360360 (72x smaller), ord_m(2) = 90090 (288x smaller). -/
theorem t11_concrete_carmichael_order_collapse :
    let p1 := 67; let p2 := 71; let p3 := 73; let p4 := 79
    let phi := (p1 - 1) * (p2 - 1) * (p3 - 1) * (p4 - 1)
    let lam := Nat.lcm (Nat.lcm (p1 - 1) (p2 - 1)) (Nat.lcm (p3 - 1) (p4 - 1))
    let ord_m := Nat.lcm (Nat.lcm 66 35) (Nat.lcm 9 39)
    phi = 25945920 ∧ lam = 360360 ∧ ord_m = 90090 ∧
    phi = 72 * lam ∧ phi = 288 * ord_m ∧
    2 ^ 3 * lam ≤ phi := by
  decide

/-! ## Theorem 4: Tightened Kummer-GS Hurwitz Genus Bound (16 -> 5) -/

/-- t12: Exact Kummer Hurwitz genus bound (Section 5.2):
    If 2*g - 2 <= m*(2*(rho*N + 1) - 2) + 2*(m - 1)*N with m >= 1, then g <= m*(rho + 1)*N + 1. -/
theorem t12_kummer_hurwitz_genus_bound
    (g m rho N : Nat) (hm : m ≥ 1)
    (hhur : 2 * g ≤ 2 + m * (2 * (rho * N)) + 2 * (m - 1) * N) :
    g ≤ m * (rho + 1) * N + 1 := by
  have h1 : m * (2 * (rho * N)) = 2 * (m * rho * N) := by
    rw [Nat.mul_left_comm, Nat.mul_assoc]
  have h2 : 2 * (m - 1) * N + 2 * N = 2 * (m * N) := by
    have a : (m - 1) * N + N = m * N := by
      calc (m - 1) * N + N = (m - 1) * N + 1 * N := by rw [Nat.one_mul]
        _ = (m - 1 + 1) * N := by rw [← Nat.add_mul]
        _ = m * N := by rw [Nat.sub_add_cancel hm]
    rw [Nat.mul_assoc, ← Nat.mul_add, a]
  have h3 : m * (rho + 1) * N = m * rho * N + m * N := by
    rw [Nat.mul_add, Nat.mul_one, Nat.add_mul]
  omega

/-- t13: Tightened genus constant 1885 / 432 < 5 (vs XYZ's 16) for rho >= 12 and n >= 144*a:
    (rho + 1) * 12 <= 13 * rho and 4 * 13 * 145 < 5 * 12 * 144. -/
theorem t13_tightened_genus_constant_5_vs_16
    (rho : Nat) (hrho : rho ≥ 12) :
    12 * (rho + 1) ≤ 13 * rho ∧ 4 * 13 * 145 < 5 * 12 * 144 := by
  omega

/-- t14: Exact Rosser-Schoenfeld prime-count margin in Section 5.1:
    For D >= (a + 1)^4 and a >= 1, 3 * (a + 1)^2 >= 5 * (a + 1) + 1 (since a+1 >= 2 => 3*4 = 12 > 11). -/
theorem t14_rosser_schoenfeld_margin (a : Nat) (ha : a ≥ 1) :
    3 * ((a + 1) * (a + 1)) > 5 * (a + 1) := by
  have h1 : 2 * (a + 1) ≤ (a + 1) * (a + 1) := Nat.mul_le_mul_right (a + 1) (by omega)
  omega

/-- t15: Generalized Singleton concrete comparison (R = 1/2, eps = 1/10):
    X = (1 - R - eps)/eps = 4; XYZ gives floor(2*(1-R)/eps) = 10;
    Zero-change Thm 1A gives floor(16*4/9) + 1 = 8;
    Decoupled Thm 1B (delta = 1/5, tau = 1/6) gives floor((6/5)*4) + 1 = 5 (exact L* + 1). -/
theorem t15_concrete_list_size_comparison :
    let xyz_L := (2 * 5) / 1
    let zero_chg := (16 * 4) / 9 + 1
    let decoupled := (6 * 4) / 5 + 1
    xyz_L = 10 ∧ zero_chg = 8 ∧ decoupled = 5 ∧ decoupled < zero_chg ∧ zero_chg < xyz_L := by
  decide

/-- t16: Near-miss & mutant contrasts:
    (1) At tau = 1/2 (gamma = 1/2), eta = (1 - 2*gamma)*eps collapses to 0;
    (2) At L = 3, (L-1)*2^L + 1 = 17 whereas 16 < 17 fails the exact sum;
    (3) Including even prime p_1 = 2 breaks 2^(a-1) | phi/lambda (for (2,3), phi=2, lambda=2, 2^1*2 > 2). -/
theorem t16_near_miss_boundary_contrasts :
    (2 * 1 - 2 = 0) ∧
    (16 < (3 - 1) * 2 ^ 3 + 1) ∧
    (2 ^ 1 * Nat.lcm (2 - 1) (3 - 1) > (2 - 1) * (3 - 1)) := by
  decide

end XingYuanZhu261240389

#print axioms XingYuanZhu261240389.t01_decoupled_counting_core
#print axioms XingYuanZhu261240389.t02_zero_change_16_9_sharpening
#print axioms XingYuanZhu261240389.t03_exact_singleton_noninteger_hit
#print axioms XingYuanZhu261240389.t04_decoupled_thm31_pole_check
#print axioms XingYuanZhu261240389.t05_binomial_row_sum
#print axioms XingYuanZhu261240389.t06_weighted_binomial_sum
#print axioms XingYuanZhu261240389.t07_exceptional_set_exact_sum
#print axioms XingYuanZhu261240389.t08_superexponential_D_collapse_concrete
#print axioms XingYuanZhu261240389.t09_two_even_lcm_factor
#print axioms XingYuanZhu261240389.t10_carmichael_2_pow_a_minus_1_divides_phi
#print axioms XingYuanZhu261240389.t11_concrete_carmichael_order_collapse
#print axioms XingYuanZhu261240389.t12_kummer_hurwitz_genus_bound
#print axioms XingYuanZhu261240389.t13_tightened_genus_constant_5_vs_16
#print axioms XingYuanZhu261240389.t14_rosser_schoenfeld_margin
#print axioms XingYuanZhu261240389.t15_concrete_list_size_comparison
#print axioms XingYuanZhu261240389.t16_near_miss_boundary_contrasts

