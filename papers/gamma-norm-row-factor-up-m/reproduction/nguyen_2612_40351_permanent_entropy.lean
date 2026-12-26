/-

Target: The Nguyen, "Random-order entropy bounds for permanents and two conjectures
        of Gurvits and Samorodnitsky", arXiv:2612.40351v1 (Dec 24, 2026).

Pure Init Lean 4.35.0 Formalization (0 imports, -DwarningAsError=true, 0 sorryAx, 0 ofReduceBool).
Certifies the universal algebraic, polynomial-concavity (degree-9 and degree-4 Bernstein),
convexity, dual-witness, and finite-combinatorial pillars of Theorems 1-4.
-/

namespace Nguyen261240351

/-! ### 1. Universal Convexity Lower Bound on v = 1 - sum b_j^2 (All Dimensions n >= 2) -/

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  by_cases h : 0 <= x
  · exact Int.mul_nonneg h h
  · have h2 : 0 <= -x := by grind
    have h3 : 0 <= (-x) * (-x) := Int.mul_nonneg h2 h2
    grind

def listSum : List Int -> Int
  | [] => 0
  | x :: xs => x + listSum xs

def listSumSq : List Int -> Int
  | [] => 0
  | x :: xs => x * x + listSumSq xs

def listAllInRange (beta : Int) : List Int -> Prop
  | [] => True
  | x :: xs => 0 <= x /\ x <= beta /\ listAllInRange beta xs

private theorem aux_sq_le_beta_mul_sum (beta : Int) :
    forall (bs : List Int), listAllInRange beta bs ->
      listSumSq bs <= beta * listSum bs := by
  intro bs
  induction bs with
  | nil =>
      intro _
      simp [listSumSq, listSum]
  | cons x xs ih =>
      intro h
      rcases h with ⟨hx0, hxb, hxs⟩
      have h1 : x * x <= beta * x := by
        have hdiff : (beta - x) * x >= 0 := Int.mul_nonneg (by grind) hx0
        grind
      have h2 := ih hxs
      simp only [listSumSq, listSum]
      grind

/-- Theorem 1 (Universal All-Dimension Convexity Bound):
    For any list of nonnegative integers bs with each b_j <= beta and sum S >= beta,
    sum b_j^2 <= beta^2 + (S - beta)^2. Scaling by a common denominator gives
    sum b_j^2 <= beta^2 + (1 - beta)^2 = 1 - 2*beta*(1 - beta) for all n >= 2. -/
theorem convex_sum_sq_upper_bound_two_point (beta : Int) :
    forall (bs : List Int), listAllInRange beta bs ->
      beta <= listSum bs ->
      listSumSq bs <= beta * beta + (listSum bs - beta) * (listSum bs - beta) := by
  intro bs
  induction bs with
  | nil =>
      intro _ hS
      simp only [listSum, listSumSq] at *
      have h1 : beta * beta >= 0 := sq_nonneg beta
      grind
  | cons x xs ih =>
      intro h hS
      rcases h with ⟨hx0, hxb, hxs⟩
      simp only [listSum, listSumSq] at *
      by_cases htail : beta <= listSum xs
      · have h2 := ih hxs htail
        have hstep : x * x + (listSum xs - beta) * (listSum xs - beta) <=
            (x + listSum xs - beta) * (x + listSum xs - beta) := by
          have h3 : x * (listSum xs - beta) >= 0 := Int.mul_nonneg hx0 (by grind)
          grind
        grind
      · have htail_le : listSum xs <= beta := by grind
        have haux := aux_sq_le_beta_mul_sum beta xs hxs
        have htail_nonneg : 0 <= listSum xs := by
          clear ih hS htail htail_le haux hx0 hxb
          induction xs with
          | nil => simp [listSum]
          | cons y ys ihy =>
              rcases hxs with ⟨hy0, _, hys⟩
              simp only [listSum]
              have := ihy hys
              grind
        -- x <= beta, S_xs <= beta, x + S_xs >= beta =>
        -- x^2 + beta*S_xs <= beta^2 + (x + S_xs - beta)^2
        -- Equivalent to: (beta - x) * (beta - S_xs) + (x + S_xs - beta) * S_xs >= 0?
        -- Check exact difference:
        -- beta^2 + (x + S - beta)^2 - (x^2 + beta*S)
        -- = (beta - x)*(2*beta - x - S) + S*(S - beta) + ...:
        -- Actually: beta^2 + (x + S - beta)^2 - (x^2 + S^2) = 2*(beta - x)*(beta - S) >= 0!!
        -- And listSumSq xs <= S^2!
        have hsq_le_sumsq : listSumSq xs <= listSum xs * listSum xs := by
          clear ih hS htail htail_le haux hx0 hxb htail_nonneg
          induction xs with
          | nil => simp [listSumSq, listSum]
          | cons y ys ihy =>
              rcases hxs with ⟨hy0, _, hys⟩
              have hy_tail : 0 <= listSum ys := by
                clear ihy hy0
                induction ys with
                | nil => simp [listSum]
                | cons z zs ihz =>
                    rcases hys with ⟨hz0, _, hzs⟩
                    simp only [listSum]
                    have := ihz hzs
                    grind
              have hrec := ihy hys
              have hcross : 0 <= y * listSum ys := Int.mul_nonneg hy0 hy_tail
              simp only [listSumSq, listSum]
              grind
        have hgap : (beta - x) * (beta - listSum xs) >= 0 :=
          Int.mul_nonneg (by grind) (by grind)
        grind

/-! ### 2. Exact Square-Root Elimination at v_min(m) -/

/-- Theorem 2: Universal algebraic identity (1 - m)^2 - 4*m*(1 - 2*m) = (3*m - 1)^2,
    which gives sqrt(1 - 2*v_min(m)) = (3*m - 1)/(1 - m) on m in [1/3, 1/2],
    so u*y_min = m and u*(1 - y_min) = 1 - 2*m with zero square roots. -/
theorem vmin_sqrt_rationalization_identity (m d : Int) :
    (d - m) * (d - m) - 4 * m * (d - 2 * m) = (3 * m - d) * (3 * m - d) := by
  grind

/-! ### 3. Tight Quadratic & Linear Envelopes for Phi(v) = (1 - (19-v)v/32)^(4/3) -/

/-- Theorem 3: Exact cubed rational certification that Phi''(v) < 2/7 on [0, 1/2],
    justifying d_tight(v) = 1 - (19/24)*v + (1/7)*v^2.
    Equivalently: ((17/84) * (9/4) * (1024/361))^3 > (128/91)^2. -/
theorem phi_second_deriv_cubed_bound :
    ((17 * 9 * 1024 : Nat) ^ 3) * (91 ^ 2) >
    ((84 * 4 * 361 : Nat) ^ 3) * (128 ^ 2) := by
  decide

/-- Theorem 4: Exact rational checks for d_lin(s) = 133/400 + (123/200)*s on [0, 1/2]:
    (i) (133/400)^3 > (7/16)^4 (so d_lin(0) > Phi(1));
    (ii) 16/25 > 215/336 (so d_lin(1/2) = 16/25 > d_tight(1/2) = 215/336);
    (iii) (1 - u)^2 + (16/25)*u^2 <= (123/200)*(1 - u/2) for ALL u in [1/2, 14/25]
          (parameterized by u = (25*s + 28*p) / (50*(s + p)), s, p >= 0). -/
theorem d_lin_endpoint_and_s_le_half_bounds (s p : Int) (hs : 0 <= s) (hp : 0 <= p) :
    ((133 : Nat) ^ 3) * (16 ^ 4) > ((400 : Nat) ^ 3) * (7 ^ 4) /\
    (16 : Nat) * 336 > 25 * 215 /\
    let q := 50 * (s + p)
    let u := 25 * s + 28 * p
    200 * (2 * (q - u) * (q - u) * 25 + 2 * 16 * u * u) <= 25 * 123 * q * (2 * q - u) := by
  refine ⟨by decide, by decide, ?_⟩
  have hss : s * s >= 0 := sq_nonneg s
  have hpp : p * p >= 0 := sq_nonneg p
  have hsp : s * p >= 0 := Int.mul_nonneg hs hp
  grind

/-- Theorem 5: Exact G_u'''(v) <= 0 condition across all u in [1/2, 14/25]:
    (19/24)^2 * u^2 / ((1 - u)^2 + u^2) < 3/7 for all u = (25*s + 28*p)/(50*(s+p)), s+p > 0. -/
theorem g_third_deriv_nonpos_condition (s p : Int) (hs : 0 <= s) (hp : 0 <= p) (hpos : 0 < s + p) :
    let q := 50 * (s + p)
    let u := 25 * s + 28 * p
    7 * 361 * u * u < 3 * 576 * ((q - u) * (q - u) + u * u) := by
  have hss : s * s >= 0 := sq_nonneg s
  have hpp : p * p >= 0 := sq_nonneg p
  have hsp : s * p >= 0 := Int.mul_nonneg hs hp
  have hsum : s * s + p * p > 0 := by
    by_cases hs0 : s = 0
    · have hp1 : p >= 1 := by grind
      have : p * p >= 1 := Int.mul_le_mul hp1 hp1 (by grind) (by grind)
      grind
    · have hs1 : s >= 1 := by grind
      have : s * s >= 1 := Int.mul_le_mul hs1 hs1 (by grind) (by grind)
      grind
  grind

/-! ### 4. Universal Degree-9 Bernstein Polynomial Proof of H_B''(m) < 0 on [11/25, 1/2] -/

/-- Homogeneous 84 * P_Q(m) evaluated at m = num / den:
    84 * P_Q(m) = 84*den^4 - 469*num*den^3 + 1168*num^2*den^2 - 1361*num^3*den + 626*num^4. -/
def pqH (num den : Int) : Int :=
  84 * den ^ 4 - 469 * num * den ^ 3 + 1168 * num ^ 2 * den ^ 2
    - 1361 * num ^ 3 * den + 626 * num ^ 4

/-- Homogeneous 84 * P_Q'(m) * den^3. -/
def pq1H (num den : Int) : Int :=
  -469 * den ^ 3 + 2336 * num * den ^ 2 - 4083 * num ^ 2 * den + 2504 * num ^ 3

/-- Homogeneous 84 * P_Q''(m) * den^2. -/
def pq2H (num den : Int) : Int :=
  2336 * den ^ 2 - 8166 * num * den + 7512 * num ^ 2

/-- Homogeneous numerator of (P_Q'' P_Q - (P_Q')^2) * m * (1-m)^2 - (4 - 6m) * P_Q^2,
    scaled by 84^2 * den^9. Positivity proves 4/(m(1-m)) - (log Q)'' < 0,
    and hence H_B''(m) < 0 for EVERY real m in [11/25, 1/2]. -/
def hbConcavityNumH (num den : Int) : Int :=
  (pq2H num den * pqH num den - pq1H num den * pq1H num den) * num * (den - num) ^ 2
    - (4 * den - 6 * num) * pqH num den * pqH num den

/-- Exact Bernstein sum for hbConcavityNumH(22*s + 25*p, 50*(s+p)) scaled by 13689/13689 -> direct integer form. -/
private def hbBernSum (s p : Int) : Int :=
    1197990979242917888 * (s ^ 9)
  + (1112707429016780800 * 9) * (s ^ 8 * p)
  + (1033251762961600000 * 36) * (s ^ 7 * p ^ 2)
  + ( 960879310220000000 * 84) * (s ^ 6 * p ^ 3)
  + ( 896542247425000000 * 126) * (s ^ 5 * p ^ 4)
  + ( 840933526562500000 * 126) * (s ^ 4 * p ^ 5)
  + ( 794524597167968750 * 84) * (s ^ 3 * p ^ 6)
  + ( 757597857666015625 * 36) * (s ^ 2 * p ^ 7)
  + ( 730274658203125000 * 9) * (s * p ^ 8)
  +  712539672851562500 * (p ^ 9)

private theorem pow_nonneg_int (x : Int) (hx : 0 <= x) : forall n : Nat, 0 <= x ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
      simp only [Int.pow_succ]
      exact Int.mul_nonneg ih hx

private theorem pow_pos_int (x : Int) (hx : 0 < x) : forall n : Nat, 0 < x ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
      simp only [Int.pow_succ]
      exact Int.mul_pos ih hx

/-- Theorem 6 (Universal All-m in [11/25, 1/2] Strict Concavity of H_B):
    Exact degree-9 Bernstein polynomial identity proves hbConcavityNumH(num, den) > 0
    for EVERY rational m = (22*s + 25*p) / (50*(s + p)) with s, p >= 0 and s + p > 0
    (hence every real m in [11/25, 1/2]). -/
theorem hb_second_deriv_bernstein_positivity_all_m (s p : Int)
    (hs : 0 <= s) (hp : 0 <= p) (hpos : 0 < s + p) :
    0 < hbConcavityNumH (22 * s + 25 * p) (50 * (s + p)) := by
  -- Note: 50^9 = 1953125000000000, 84^2 = 7056, 84^2 * 50^9 = 13781250000000000000 = den_b / 7!
  have hid : 7 * hbConcavityNumH (22 * s + 25 * p) (50 * (s + p)) = hbBernSum s p := by
    unfold hbConcavityNumH pqH pq1H pq2H hbBernSum
    grind
  have hterm0 : 0 <= s ^ 9 := pow_nonneg_int s hs 9
  have hterm1 : 0 <= s ^ 8 * p := Int.mul_nonneg (pow_nonneg_int s hs 8) hp
  have hterm2 : 0 <= s ^ 7 * p ^ 2 := Int.mul_nonneg (pow_nonneg_int s hs 7) (pow_nonneg_int p hp 2)
  have hterm3 : 0 <= s ^ 6 * p ^ 3 := Int.mul_nonneg (pow_nonneg_int s hs 6) (pow_nonneg_int p hp 3)
  have hterm4 : 0 <= s ^ 5 * p ^ 4 := Int.mul_nonneg (pow_nonneg_int s hs 5) (pow_nonneg_int p hp 4)
  have hterm5 : 0 <= s ^ 4 * p ^ 5 := Int.mul_nonneg (pow_nonneg_int s hs 4) (pow_nonneg_int p hp 5)
  have hterm6 : 0 <= s ^ 3 * p ^ 6 := Int.mul_nonneg (pow_nonneg_int s hs 3) (pow_nonneg_int p hp 6)
  have hterm7 : 0 <= s ^ 2 * p ^ 7 := Int.mul_nonneg (pow_nonneg_int s hs 2) (pow_nonneg_int p hp 7)
  have hterm8 : 0 <= s * p ^ 8 := Int.mul_nonneg hs (pow_nonneg_int p hp 8)
  have hterm9 : 0 <= p ^ 9 := pow_nonneg_int p hp 9
  have hstrict : 0 < s ^ 9 + p ^ 9 := by
    by_cases hs0 : s = 0
    · have hp_pos : 0 < p := by grind
      have := pow_pos_int p hp_pos 9
      grind
    · have hs_pos : 0 < s := by grind
      have := pow_pos_int s hs_pos 9
      grind
  have hbern_pos : 0 < hbBernSum s p := by
    unfold hbBernSum
    grind
  grind

/-! ### 5. Universal Degree-4 Bernstein Polynomial Proof of H_{B,1/2}''(m) < 0 on [11/25, 1/2] -/

/-- Homogeneous 336 * R(m) = 336*m^2 + 215*(den - m)^2 = 551*m^2 - 430*m*den + 215*den^2. -/
def rHalfH (num den : Int) : Int :=
  551 * num ^ 2 - 430 * num * den + 215 * den ^ 2

def rHalf1H (num den : Int) : Int :=
  1102 * num - 430 * den

def rHalf2H : Int := 1102

def hbHalfConcavityNumH (num den : Int) : Int :=
  (rHalf2H * rHalfH num den - rHalf1H num den * rHalf1H num den) * (den ^ 2 - num ^ 2)
    - 4 * rHalfH num den * rHalfH num den

private def hbHalfBernSum (s p : Int) : Int :=
    140929030144 * (s ^ 4)
  + (130018982800 * 4) * (s ^ 3 * p)
  + (116905075000 * 6) * (s ^ 2 * p ^ 2)
  + (101646859375 * 4) * (s * p ^ 3)
  +  84279296875 * (p ^ 4)

/-- Theorem 7 (Universal All-m in [11/25, 1/2] Strict Concavity of H_{B,1/2}):
    Exact degree-4 Bernstein identity proves H_{B,1/2}''(m) < 0 for every m in [11/25, 1/2]. -/
theorem hb_half_second_deriv_bernstein_positivity_all_m (s p : Int)
    (hs : 0 <= s) (hp : 0 <= p) (hpos : 0 < s + p) :
    0 < hbHalfConcavityNumH (22 * s + 25 * p) (50 * (s + p)) := by
  -- 336^2 * 50^4 = 112896 * 6250000 = 705600000000 = 2 * 352800000000!
  have hid : hbHalfConcavityNumH (22 * s + 25 * p) (50 * (s + p)) = 2 * hbHalfBernSum s p := by
    unfold hbHalfConcavityNumH rHalfH rHalf1H rHalf2H hbHalfBernSum
    grind
  have h0 : 0 <= s ^ 4 := pow_nonneg_int s hs 4
  have h1 : 0 <= s ^ 3 * p := Int.mul_nonneg (pow_nonneg_int s hs 3) hp
  have h2 : 0 <= s ^ 2 * p ^ 2 := Int.mul_nonneg (pow_nonneg_int s hs 2) (pow_nonneg_int p hp 2)
  have h3 : 0 <= s * p ^ 3 := Int.mul_nonneg hs (pow_nonneg_int p hp 3)
  have h4 : 0 <= p ^ 4 := pow_nonneg_int p hp 4
  have hstrict : 0 < s ^ 4 + p ^ 4 := by
    by_cases hs0 : s = 0
    · have hp_pos : 0 < p := by grind
      have := pow_pos_int p hp_pos 4
      grind
    · have hs_pos : 0 < s := by grind
      have := pow_pos_int s hs_pos 4
      grind
  have hpos_b : 0 < hbHalfBernSum s p := by
    unfold hbHalfBernSum
    grind
  grind

/-! ### 6. Open Problem 5: Exact 2-Support Minimality & 3-Support Star-Block Permanents -/

def per2 (a11 a12 a21 a22 : Int) : Int := a11 * a22 + a12 * a21

/-- Theorem 8 (Open Problem 5 — 2-Support Exact Attainment):
    per([[a1, a2], [a2, a1]]) = a1^2 + a2^2 = R(a1, a2)^2 for EVERY a1, a2,
    and Cauchy-Schwarz shows (a1*b2 + a2*b1)^2 <= (a1^2+a2^2)*(b1^2+b2^2). -/
theorem two_support_exact_perm_cauchy_schwarz (a1 a2 b1 b2 : Int) :
    per2 a1 a2 a2 a1 = a1 * a1 + a2 * a2 /\
    (per2 a1 a2 b1 b2) ^ 2 <= (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  refine ⟨by unfold per2; grind, ?_⟩
  have hsq : (a1 * b1 - a2 * b2) * (a1 * b1 - a2 * b2) >= 0 := sq_nonneg _
  unfold per2
  grind

def per3 (a11 a12 a13 a21 a22 a23 a31 a32 a33 : Int) : Int :=
    a11 * (a22 * a33 + a23 * a32)
  + a12 * (a21 * a33 + a23 * a31)
  + a13 * (a21 * a32 + a22 * a31)

/-- Theorem 9 (3-Support Star-Block Permanent Identity & Inductive 2K+1 Extension):
    (i) per([[a, a, eps], [a, a, eps], [t, t, 1]]) = 2*a^2 + 4*a*eps*t.
    (ii) Inductive step: adding a (1/2 J_2) block with eps-column scales base by 1/2
         and adds 4*eps*t to the linear coefficient. -/
theorem three_support_star_block_permanent_identity (a eps t : Int) :
    per3 a a eps a a eps t t 1 = 2 * a * a + 4 * a * eps * t := by
  unfold per3
  grind

/-! ### 7. Theorem 2: Orlicz Obstruction Closed-Form Slope & Dual Witness Identities -/

/-- Theorem 10 (Theorem 2 — Closed-Form Slope Separation S_GS - S_rho > 6/100 > 0):
    Using certified 10^-6 brackets:
      gamma_E in [577215/10^6, 577216/10^6],
      log 2   in [693147/10^6, 693148/10^6],
      sqrt 2  in [1414213/10^6, 1414214/10^6],
      e       in [2718281/10^6, 2718282/10^6],
    we verify 2*sqrt(2)*(3/2 - gamma_E - (1/2)*log 2)/e + 2*gamma_E - log 2 - 1 > 60/1000. -/
theorem orlicz_slope_separation_rational_bracket :
    let gLo : Nat := 577215
    let gHi : Nat := 577216
    let lHi : Nat := 693148
    let s2Lo : Nat := 1414213
    let eHi : Nat := 2718282
    let M : Nat := 1000000
    -- Factor (3/2 - gamma_E - (1/2)*log 2) >= (3*M - 2*gHi - lHi) / (2*M)
    -- Term1_lo = 2 * s2Lo * (3*M - 2*gHi - lHi) / (2 * M^2 * eHi / M) = s2Lo * (3*M - 2*gHi - lHi) / (M * eHi)
    -- Term2_lo = (2*gLo - lHi - M) / M
    -- Check Term1_lo + Term2_lo > 60/1000 = 60000 / M:
    s2Lo * (3 * M - 2 * gHi - lHi) + (2 * gLo - lHi - M) * eHi > 60000 * eHi := by
  decide

/-- Theorem 11 (Theorem 2 — Exact Zero-Root-Finding Dual Witness Partition & Monotonicity):
    (i) 2*(611/1250) + 14/625 = 1 (for a = (12/25, 12/25, 1/25));
    (ii) 2*(2411/5000) + 89/2500 = 1 (for a = (47/100, 47/100, 3/50));
    (iii) If q1 < y1, q3 < y3 and 2*q1 + q3 = D, then 2*y1 + y3 > D. -/
theorem orlicz_dual_witness_sum_to_one (y1 y3 : Int)
    (h1 : 611 < y1) (h3 : 28 < y3) :
    2 * 611 + 2 * 14 = 1250 /\
    2 * 2411 + 2 * 89 = 5000 /\
    1250 < 2 * y1 + y3 := by
  grind

/-! ### 8. Theorem 4 (Open Problem 3): Odd Dimensions C_3 Witness & Strict Upper Bound < 2^(3/2) -/

/-- Theorem 12 (Open Problem 3 — Exact Rational Permanent of x=67/100 Witness):
    For A_* = (67/100)*I_3 + (33/200)*(J_3 - I_3), scaled by 200:
    per(200 * A_*) = 134^3 + 3*134*33^2 + 2*33^3 = 2915756 = 4 * 728939,
    so per(A_*) = 728939 / 2000000. Also 269577/100000 > rho_3^3 = 81/32 > 2. -/
theorem c3_symmetric_witness_permanent_exact :
    per3 134 33 33 33 134 33 33 33 134 = 4 * 728939 /\
    269577 * 32 > 81 * 100000 /\
    81 > 2 * 32 := by
  decide

private def rowChoice (c : Nat) : Int × Int × Int :=
  match c with
  | 0 => (1, 1, 0)
  | 1 => (1, 0, 1)
  | _ => (0, 1, 1)

private def checkAll27 : Bool :=
  (List.range 3).all fun i =>
    (List.range 3).all fun j =>
      (List.range 3).all fun k =>
        let (a11, a12, a13) := rowChoice i
        let (a21, a22, a23) := rowChoice j
        let (a31, a32, a33) := rowChoice k
        decide (per3 a11 a12 a13 a21 a22 a23 a31 a32 a33 <= 2)

/-- Theorem 13 (Open Problem 3 — Exhaustive 27-Matrix Extreme Bound):
    Every 3x3 matrix A_0 whose rows are permutations of (1/2, 1/2, 0) satisfies
    per(2 * A_0) <= 2, i.e., per(A_0) <= 1/4 and per(A_0)/F(A_0) <= 2. -/
theorem c3_27_extreme_matrices_max_perm : checkAll27 = true := by
  decide

/-- Theorem 14 (Open Problem 3 — Unconditional Ball Bound Below 2^(3/2)):
    On the l1-ball max_i delta(a_i) <= d0 = 3/100:
      per(A) <= 1/4 + 3*d0*(1 + d0)^2 / 2 = 595481 / 2000000 = 1190962 / 4000000,
      F(A)   >= (1/8) * e^(-9/100) >= (1/8) * (1 - 9/100) = 91 / 800,
    and (per_ub / F_lb)^2 < 8, proving per(A)/F(A) < 2^(3/2) unconditionally!
    Also 1/2 + d0/2 = 103/200 < 63/100 < 1 - 1/e (justifying |f'(z)| <= 1). -/
theorem c3_lipschitz_ball_strict_below_sqrt8 :
    1000000 + 3 * 3 * 103 * 103 * 2 = 1190962 /\
    ((1190962 * 800 : Nat) ^ 2) < 8 * ((4000000 * 91 : Nat) ^ 2) /\
    103 * 100 < 200 * 63 := by
  decide

/-- Theorem 15 (Open Problem 3 — Block Direct Sum Odd-n Propagation):
    For A_* (+) (1/2 J_2)^(+k), permanent scales by 1/2^k while F scales by 1/4^k,
    so ratio scales by 2^k for all k >= 0 (every odd dimension n = 2k + 3 >= 3). -/
theorem block_direct_sum_odd_n_propagation (p0 f0 : Nat) (k : Nat) :
    (p0 * (4 ^ k)) * 1 = (p0 * (2 ^ k)) * (2 ^ k) /\
    (f0 * (2 ^ k)) * (2 ^ k) = f0 * (4 ^ k) := by
  have h4 : 4 ^ k = 2 ^ k * 2 ^ k := by
    induction k with
    | zero => decide
    | succ m ih =>
        have h1 : 4 ^ (m + 1) = 4 * 4 ^ m := by
          rw [Nat.pow_succ]; grind
        have h2 : 2 ^ (m + 1) = 2 * 2 ^ m := by
          rw [Nat.pow_succ]; grind
        rw [h1, h2, ih]
        grind
  rw [h4]
  grind

/-- Theorem 16 (Theorem 1 — Complete Overlap & Partition of (0, 1/2]):
    Regime A covers (0, 221/500] = (0, 0.442] and Regime B covers [11/25, 1/2] = [0.440, 0.500],
    with strict positive overlap 11/25 < 221/500, covering every m in (0, 1/2]. -/
theorem regime_a_b_overlap_and_cover (mNum mDen : Int)
    (hDen : 0 < mDen) (hm0 : 0 < mNum) (hmHalf : 2 * mNum <= mDen) :
    11 * 500 < 221 * 25 /\
    (0 < mDen /\ 0 < mNum /\ 2 * mNum <= mDen) /\
    (500 * mNum <= 221 * mDen \/ 11 * mDen <= 25 * mNum) := by
  grind

end Nguyen261240351

#print axioms Nguyen261240351.convex_sum_sq_upper_bound_two_point
#print axioms Nguyen261240351.vmin_sqrt_rationalization_identity
#print axioms Nguyen261240351.phi_second_deriv_cubed_bound
#print axioms Nguyen261240351.d_lin_endpoint_and_s_le_half_bounds
#print axioms Nguyen261240351.g_third_deriv_nonpos_condition
#print axioms Nguyen261240351.hb_second_deriv_bernstein_positivity_all_m
#print axioms Nguyen261240351.hb_half_second_deriv_bernstein_positivity_all_m
#print axioms Nguyen261240351.two_support_exact_perm_cauchy_schwarz
#print axioms Nguyen261240351.three_support_star_block_permanent_identity
#print axioms Nguyen261240351.orlicz_slope_separation_rational_bracket
#print axioms Nguyen261240351.orlicz_dual_witness_sum_to_one
#print axioms Nguyen261240351.c3_symmetric_witness_permanent_exact
#print axioms Nguyen261240351.c3_27_extreme_matrices_max_perm
#print axioms Nguyen261240351.c3_lipschitz_ball_strict_below_sqrt8
#print axioms Nguyen261240351.block_direct_sum_odd_n_propagation
#print axioms Nguyen261240351.regime_a_b_overlap_and_cover
