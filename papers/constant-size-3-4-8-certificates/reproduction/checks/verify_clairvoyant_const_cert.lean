/-
  Lean 4 checks for the constant-piece certificate notes on arXiv:2611.06223v1
  Paper: Balkanski, Dutting, Fusco, Lattanzi, Norouzi-Fard, Svensson, Zadimoghaddam,
         "Consistent Submodular Maximization with Full Foresight" (arXiv:2611.06223v1, Nov 2026)

  Core library only (no Mathlib). 19 theorems, no sorry.
  Scope. This file checks scalar certificates and the chain arithmetic under stated
  hypotheses. It does NOT define coverage profiles, H, the selector or certificates.
    Pillar I       pillar1_* : scalar edge-safety inequality and the two-edge dichotomy;
    Section 3      concave_quad_le_zero_of_left / _of_disc_le : two concave-quadratic lemmas;
    Pillars II-III pillar2_*, pillar3_step*_* : nonnegativity of 8 specific integer
                   polynomials on the nonnegative orthant (Bernstein-type certificates);
    No-go          pillar3_nogo_ceiling : a scalar statement that ASSUMES the selector fact
                   (40 d <= 7 M or 4 q_den <= 3 q_num) as hypothesis hsel;
    Chain          main_relay_chain_bound_4, main_constant_piece_certificate_8 : bookkeeping
                   over the structure CertifiedRelayChain, whose fields (shortcut, growth,
                   no-go) are HYPOTHESES and whose directSafe is an arbitrary Prop;
    Witnesses      witness_A_two_relay, witness_B_scalar_threshold, witness_C_coverage_numbers :
                   integer arithmetic by decide.
  The bridge (polynomials => relay facts => CertifiedRelayChain fields) is prose in the notes.
-/

namespace ClairvoyantConstCert

/-! ## Section 0: Elementary Integer Helpers -/

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-! ## Section 1: Structurally recursive multivariate polynomial engine over `Int` -/

abbrev Monom := List Nat

def monomEval (env : Nat → Int) : Monom → Int
  | [] => 1
  | i :: is => env i * monomEval env is

def monomInsert (x : Nat) : Monom → Monom
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: monomInsert x ys

theorem monomEval_insert (env : Nat → Int) (x : Nat) (m : Monom) :
    monomEval env (monomInsert x m) = env x * monomEval env m := by
  induction m with
  | nil => simp [monomInsert, monomEval]
  | cons y ys ih =>
    unfold monomInsert
    split
    · rfl
    · simp only [monomEval]
      rw [ih, Int.mul_left_comm]

def monomMul : Monom → Monom → Monom
  | [], ys => ys
  | x :: xs, ys => monomInsert x (monomMul xs ys)

theorem monomEval_mul (env : Nat → Int) (m1 m2 : Monom) :
    monomEval env (monomMul m1 m2) = monomEval env m1 * monomEval env m2 := by
  induction m1 with
  | nil => simp [monomMul, monomEval]
  | cons x xs ih =>
    simp only [monomMul, monomEval]
    rw [monomEval_insert, ih, Int.mul_assoc]

def monomCmp : Monom → Monom → Ordering
  | [], [] => .eq
  | [], _ :: _ => .lt
  | _ :: _, [] => .gt
  | x :: xs, y :: ys =>
    if x < y then .lt
    else if y < x then .gt
    else monomCmp xs ys

theorem monomCmp_eq_iff (m1 m2 : Monom) : monomCmp m1 m2 = .eq → m1 = m2 := by
  induction m1 generalizing m2 with
  | nil =>
    cases m2 with
    | nil => intro _; rfl
    | cons _ _ => intro h; cases h
  | cons x xs ih =>
    cases m2 with
    | nil => intro h; cases h
    | cons y ys =>
      unfold monomCmp
      split
      · intro h; cases h
      · split
        · intro h; cases h
        · intro h
          have hxy : x = y := by omega
          rw [hxy, ih ys h]

abbrev NF := List (Monom × Int)

def nfEval (env : Nat → Int) : NF → Int
  | [] => 0
  | (m, c) :: ts => c * monomEval env m + nfEval env ts

def nfInsert (m : Monom) (c : Int) : NF → NF
  | [] => if c == 0 then [] else [(m, c)]
  | (m', c') :: ts =>
    match monomCmp m m' with
    | .lt => if c == 0 then (m', c') :: ts else (m, c) :: (m', c') :: ts
    | .eq =>
      let s := c + c'
      if s == 0 then ts else (m', s) :: ts
    | .gt => (m', c') :: nfInsert m c ts

theorem nfEval_insert (env : Nat → Int) (m : Monom) (c : Int) (nf : NF) :
    nfEval env (nfInsert m c nf) = c * monomEval env m + nfEval env nf := by
  induction nf with
  | nil =>
    unfold nfInsert
    cases hc : (c == 0)
    · simp [nfEval]
    · have h0 : c = 0 := beq_iff_eq.mp hc
      subst h0
      simp [nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m', c'⟩
    unfold nfInsert
    cases hcmp : monomCmp m m'
    · cases hc : (c == 0)
      · simp [nfEval]
      · have h0 : c = 0 := beq_iff_eq.mp hc
        subst h0
        simp [nfEval]
    · have hmeq : m = m' := monomCmp_eq_iff m m' hcmp
      subst hmeq
      simp only []
      by_cases h0 : c + c' = 0
      · have hs : (c + c' == 0) = true := beq_iff_eq.mpr h0
        simp only [hs, ↓reduceIte, nfEval]
        rw [← Int.add_assoc, ← Int.add_mul, h0, Int.zero_mul, Int.zero_add]
      · have hs : (c + c' == 0) = false := beq_false_of_ne h0
        simp only [hs, Bool.false_eq_true, ↓reduceIte, nfEval]
        rw [Int.add_mul, Int.add_assoc]
    · simp only [nfEval]
      rw [ih]
      exact Int.add_left_comm (c' * monomEval env m') (c * monomEval env m) (nfEval env tl)

def nfAdd : NF → NF → NF
  | [], ys => ys
  | (m, c) :: xs, ys => nfInsert m c (nfAdd xs ys)

theorem nfEval_add (env : Nat → Int) (xs ys : NF) :
    nfEval env (nfAdd xs ys) = nfEval env xs + nfEval env ys := by
  induction xs with
  | nil => simp [nfAdd, nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m, c⟩
    simp only [nfAdd, nfEval]
    rw [nfEval_insert, ih, Int.add_assoc]

def nfNeg : NF → NF
  | [] => []
  | (m, c) :: xs => (m, -c) :: nfNeg xs

theorem nfEval_neg (env : Nat → Int) (xs : NF) :
    nfEval env (nfNeg xs) = -(nfEval env xs) := by
  induction xs with
  | nil => simp [nfNeg, nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m, c⟩
    simp only [nfNeg, nfEval]
    rw [ih, Int.neg_mul, Int.neg_add]

def nfMulTerm (m : Monom) (c : Int) : NF → NF
  | [] => []
  | (m', c') :: xs => nfInsert (monomMul m m') (c * c') (nfMulTerm m c xs)

theorem nfEval_mulTerm (env : Nat → Int) (m : Monom) (c : Int) (xs : NF) :
    nfEval env (nfMulTerm m c xs) = c * monomEval env m * nfEval env xs := by
  induction xs with
  | nil => simp [nfMulTerm, nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m', c'⟩
    simp only [nfMulTerm, nfEval]
    rw [nfEval_insert, ih, monomEval_mul, Int.mul_add]
    have hterm : c * c' * (monomEval env m * monomEval env m') =
                 c * monomEval env m * (c' * monomEval env m') := by
      rw [Int.mul_assoc, Int.mul_assoc, Int.mul_left_comm c' (monomEval env m) (monomEval env m')]
    rw [hterm]

def nfMul : NF → NF → NF
  | [], _ => []
  | (m, c) :: xs, ys => nfAdd (nfMulTerm m c ys) (nfMul xs ys)

theorem nfEval_mul (env : Nat → Int) (xs ys : NF) :
    nfEval env (nfMul xs ys) = nfEval env xs * nfEval env ys := by
  induction xs with
  | nil => simp [nfMul, nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m, c⟩
    simp only [nfMul, nfEval]
    rw [nfEval_add, nfEval_mulTerm, ih, Int.add_mul]

inductive MPoly where
  | c : Int → MPoly
  | v : Nat → MPoly
  | add : MPoly → MPoly → MPoly
  | sub : MPoly → MPoly → MPoly
  | neg : MPoly → MPoly
  | mul : MPoly → MPoly → MPoly

def MPoly.eval (env : Nat → Int) : MPoly → Int
  | .c k => k
  | .v i => env i
  | .add a b => a.eval env + b.eval env
  | .sub a b => a.eval env - b.eval env
  | .neg a => -(a.eval env)
  | .mul a b => a.eval env * b.eval env

def MPoly.norm : MPoly → NF
  | .c k => if k == 0 then [] else [([], k)]
  | .v i => [([i], 1)]
  | .add a b => nfAdd a.norm b.norm
  | .sub a b => nfAdd a.norm (nfNeg b.norm)
  | .neg a => nfNeg a.norm
  | .mul a b => nfMul a.norm b.norm

theorem MPoly.eval_norm (env : Nat → Int) (p : MPoly) :
    nfEval env p.norm = p.eval env := by
  induction p with
  | c k =>
    unfold MPoly.norm MPoly.eval
    cases hk : (k == 0)
    · simp [nfEval, monomEval]
    · have h0 : k = 0 := beq_iff_eq.mp hk
      subst h0
      simp [nfEval]
  | v i => simp [MPoly.norm, MPoly.eval, nfEval, monomEval]
  | add a b iha ihb => simp only [MPoly.norm, MPoly.eval]; rw [nfEval_add, iha, ihb]
  | sub a b iha ihb =>
    simp only [MPoly.norm, MPoly.eval]
    rw [nfEval_add, nfEval_neg, iha, ihb]
    exact Int.sub_eq_add_neg.symm
  | neg a iha => simp only [MPoly.norm, MPoly.eval]; rw [nfEval_neg, iha]
  | mul a b iha ihb => simp only [MPoly.norm, MPoly.eval]; rw [nfEval_mul, iha, ihb]

def nfAllNonneg : NF → Bool
  | [] => true
  | (_, c) :: ts => decide (0 ≤ c) && nfAllNonneg ts

theorem monomEval_nonneg (env : Nat → Int) (henv : ∀ i, 0 ≤ env i) (m : Monom) :
    0 ≤ monomEval env m := by
  induction m with
  | nil => simp [monomEval]
  | cons i is ih =>
    simp only [monomEval]
    exact Int.mul_nonneg (henv i) ih

theorem nfEval_nonneg (env : Nat → Int) (henv : ∀ i, 0 ≤ env i) (nf : NF)
    (h : nfAllNonneg nf = true) : 0 ≤ nfEval env nf := by
  induction nf with
  | nil => simp [nfEval]
  | cons hd tl ih =>
    rcases hd with ⟨m, c⟩
    simp only [nfAllNonneg, Bool.and_eq_true, decide_eq_true_eq] at h
    simp only [nfEval]
    exact Int.add_nonneg (Int.mul_nonneg h.1 (monomEval_nonneg env henv m)) (ih h.2)

theorem MPoly.nonneg_of_norm (p : MPoly) (env : Nat → Int)
    (henv : ∀ i, 0 ≤ env i) (h : nfAllNonneg p.norm = true) : 0 ≤ p.eval env := by
  rw [← MPoly.eval_norm env p]
  exact nfEval_nonneg env henv p.norm h

/-! ## Section 2: Pillar I — Exact Quadratic Edge Safety & Coverage Inclusion-Exclusion -/

/-- Scaled integer form of quadratic edge safety on [e_0, e_x]:
    With common scale `M > 0`, `g_0 = M`, `g_x = M - d`, `4*M*d = M^2 - u^2`,
    and overlap `o` satisfying `4*M*o ≤ (M + u)^2`:
    For EVERY `z` with `0 ≤ z ≤ M`, `H_0((1 - z/M) e_0 + (z/M) e_x) ≥ 3/4`. -/
theorem pillar1_edge_safety_of_overlap_le (M u d o z : Int)
    (hM : 0 < M)
    (hd : 4 * M * d = M * M - u * u)
    (ho : 4 * M * o ≤ (M + u) * (M + u))
    (hz0 : 0 ≤ z) (hzM : z ≤ M) :
    3 * M * M * M ≤ 4 * (M * M * M - d * z * M - o * z * (M - z)) := by
  have hzm : 0 ≤ z * (M - z) := Int.mul_nonneg hz0 (by omega)
  have hbound : (4 * M * o) * (z * (M - z)) ≤ ((M + u) * (M + u)) * (z * (M - z)) :=
    Int.mul_le_mul_of_nonneg_right ho hzm
  have hsq : 0 ≤ (M * M - (M + u) * z) * (M * M - (M + u) * z) := sq_nonneg _
  have hid :
      M * (4 * (M * M * M - d * z * M - o * z * (M - z)) - 3 * M * M * M)
      = (M * M - (M + u) * z) * (M * M - (M + u) * z)
        + (((M + u) * (M + u)) * (z * (M - z)) - (4 * M * o) * (z * (M - z)))
        - (4 * M * d - (M * M - u * u)) * z * M := by grind
  have hzero : (4 * M * d - (M * M - u * u)) * z * M = 0 := by
    have : 4 * M * d - (M * M - u * u) = 0 := by omega
    rw [this, Int.zero_mul, Int.zero_mul]
  have hpos : 0 ≤ M * (4 * (M * M * M - d * z * M - o * z * (M - z)) - 3 * M * M * M) := by
    rw [hid, hzero]
    omega
  by_cases hbad : 4 * (M * M * M - d * z * M - o * z * (M - z)) - 3 * M * M * M < 0
  · have := Int.mul_neg_of_pos_of_neg hM hbad
    omega
  · omega

/-- Contrapositive: if [e_0, e_x] is unsafe at some z in [0, M], then 4*M*o > (M + u)^2. -/
theorem pillar1_edge_unsafe_implies_overlap_gt (M u d o z : Int)
    (hM : 0 < M)
    (hd : 4 * M * d = M * M - u * u)
    (hz0 : 0 ≤ z) (hzM : z ≤ M)
    (hunsafe : 4 * (M * M * M - d * z * M - o * z * (M - z)) < 3 * M * M * M) :
    (M + u) * (M + u) < 4 * M * o := by
  by_cases hle : 4 * M * o ≤ (M + u) * (M + u)
  · have hsafe := pillar1_edge_safety_of_overlap_le M u d o z hM hd hle hz0 hzM
    omega
  · omega

/-- Pillar I Coverage Triangle Dichotomy:
    If `o0s ≤ oas + (M - o0a)`, `oas ≤ M - d - delta - w`, and
    `4*M*w ≥ 5*M^2 - u^2 - 2*M*u - 2*M*v`,
    then BOTH `[e_0, e_a]` and `[e_0, e_s]` CANNOT be simultaneously unsafe! -/
theorem pillar1_triangle_dichotomy (M u v d delta w o0a oas o0s : Int)
    (hM : 0 < M)
    (hds : 4 * M * (d + delta) = M * M - v * v)
    (htri : o0s ≤ oas + (M - o0a))
    (hoas : oas ≤ M - d - delta - w)
    (hw : 5 * M * M - u * u - 2 * M * u - 2 * M * v ≤ 4 * M * w)
    (h_bad_a : (M + u) * (M + u) < 4 * M * o0a)
    (h_bad_s : (M + v) * (M + v) < 4 * M * o0s) : False := by
  have hsum : o0a + o0s ≤ 2 * M - d - delta - w := by omega
  have hmul : 4 * M * (o0a + o0s) ≤ 4 * M * (2 * M - d - delta - w) :=
    Int.mul_le_mul_of_nonneg_left hsum (by omega)
  have hid :
      4 * M * (2 * M - d - delta - w)
      + (4 * M * (d + delta) - (M * M - v * v))
      + (4 * M * w - (5 * M * M - u * u - 2 * M * u - 2 * M * v))
      = (M + u) * (M + u) + (M + v) * (M + v) := by grind
  have h1 : 4 * M * (o0a + o0s) = 4 * M * o0a + 4 * M * o0s := Int.mul_add (4 * M) o0a o0s
  omega

/-! ## Section 3: Universal Concave Quadratic Contradiction Lemmas -/

/-- If `a < 0`, `a * N^2 + b * N * D + c * D^2 ≤ 0`, `2 * a * N + b * D ≥ 0`, `D > 0`,
    and `q * D ≤ N`, then `a * q^2 + b * q + c ≤ 0`. -/
theorem concave_quad_le_zero_of_left (a b c N D q : Int)
    (ha : a < 0) (hD : 0 < D)
    (hPN : a * N * N + b * N * D + c * D * D ≤ 0)
    (hPpN : 0 ≤ 2 * a * N + b * D)
    (hq : q * D ≤ N) :
    a * q * q + b * q + c ≤ 0 := by
  have hdiff : 0 ≤ N - q * D := by omega
  have ht2 : 0 ≤ (2 * a * N + b * D) * (N - q * D) := Int.mul_nonneg hPpN hdiff
  have hsq : 0 ≤ (N - q * D) * (N - q * D) := sq_nonneg _
  have ht3 : a * ((N - q * D) * (N - q * D)) ≤ 0 :=
    Int.mul_nonpos_of_nonpos_of_nonneg (by omega) hsq
  have hid :
      D * D * (a * q * q + b * q + c)
      = (a * N * N + b * N * D + c * D * D)
        - (2 * a * N + b * D) * (N - q * D)
        + a * ((N - q * D) * (N - q * D)) := by grind
  have hle : D * D * (a * q * q + b * q + c) ≤ 0 := by rw [hid]; omega
  have hD2 : 0 < D * D := Int.mul_pos hD hD
  by_cases hpos : 0 < a * q * q + b * q + c
  · have := Int.mul_pos hD2 hpos
    omega
  · omega

/-- If `a < 0` and `b^2 - 4 * a * c ≤ 0`, then `a * q^2 + b * q + c ≤ 0` for ALL `q`. -/
theorem concave_quad_le_zero_of_disc_le (a b c q : Int)
    (ha : a < 0) (hdisc : b * b - 4 * a * c ≤ 0) :
    a * q * q + b * q + c ≤ 0 := by
  have hsq : 0 ≤ (2 * a * q + b) * (2 * a * q + b) := sq_nonneg _
  have hid : 4 * (-a) * (a * q * q + b * q + c) = (b * b - 4 * a * c) - (2 * a * q + b) * (2 * a * q + b) := by grind
  have hle : 4 * (-a) * (a * q * q + b * q + c) ≤ 0 := by rw [hid]; omega
  have h4a : 0 < 4 * (-a) := by omega
  by_cases hpos : 0 < a * q * q + b * q + c
  · have := Int.mul_pos h4a hpos
    omega
  · omega

/-! ## Section 4: Pillar II — Exact 1-Hop Shortcut Polynomial Certificates (`Va ≤ 1/10`) -/

-- Minimal-degree auto-homogenized MPoly definitions:
--   0=S, 1=T, 2=Z (K1 = S+T+Z, M1 = 10*K1), 3=Y, 4=Y1 (K2 = Y+Y1, M2 = y_den*K2)
--   s = S / M1, t = T / M1, Va = (S+T) / M1, u = (M1 - 2*S) / M1
--   y = (yl_n*K2 + (yh_n - yl_n)*Y) / M2, v = u * y
--   Keep degree minimal:
--     * d, Va, A, B, lam, u^2 have denominator 4*M1^2 (degree 2 in K1, degree 0 in K2!)
--     * RHS has denominator 4*M1^2*M2 (degree 2 in K1, degree 1 in K2!)
--     * N = 3*RHS - lam - 3*d has denominator 4*M1^2*M2 (degree 2 in K1, degree 1 in K2!)
--     * delta = (u^2 - v^2)/4 has denominator 4*M1^2*M2^2 (degree 2 in K1, degree 2 in K2!)
--     * D = delta + RHS has denominator 4*M1^2*M2^2 (degree 2 in K1, degree 2 in K2!)
--     * aq = -(2A - lam + delta) has denominator 4*M1^2*M2^2 (degree 2 in K1, degree 2 in K2!)
--     * bq, cq have denominator 4*M1^2 (degree 2 in K1, degree 0 in K2!)
--   Therefore:
--     * -P(q_req)*D^2 (scaled by (4*M1^2)^3 * M2^4):
--         -(aq_22 * N_21^2 + bq_20 * M2 * N_21 * D_22 + cq_20 * D_22^2)
--       has EXACT minimal degree (6, 4)!!
--     * Pp(q_req)*D (scaled by (4*M1^2)^2 * M2^3):
--         2 * aq_22 * N_21 + bq_20 * M2 * D_22
--       has EXACT minimal degree (4, 3)!!
--     * (2*Pp(q_req)*D - disc): disc = bq^2 - 4*aq*cq has scale (4*M1^2)^2 * M2^2, so
--       multiplying disc by M2 matches the scale (4*M1^2)^2 * M2^3 of Pp. With every term on that scale:
--         Pp_43   = 2 * aq_22 * N_21 + bq_20 * M2 * D_22
--         disc_43 = M2 * (bq_20 * bq_20 * M2^2 - 4 * aq_22 * cq_20)
--       and `2 * Pp_43 - disc_43` has degree (4, 3).

def pK1 : MPoly := .add (.add (.v 0) (.v 1)) (.v 2)
def pK2 : MPoly := .add (.v 3) (.v 4)

def pillar2MinDeg (yl_n yh_n y_den : Int) : MPoly × MPoly × MPoly :=
  let M1 : MPoly := .mul (.c 10) pK1
  let M2 : MPoly := .mul (.c y_den) pK2
  let M1_2 : MPoly := .mul M1 M1
  let M2_2 : MPoly := .mul M2 M2
  let u_10 : MPoly := .sub M1 (.mul (.c 2) (.v 0))
  let y_01 : MPoly := .add (.mul (.c yl_n) pK2) (.mul (.c (yh_n - yl_n)) (.v 3))
  -- Denominator 4*M1^2 (deg 2 in K1, 0 in K2):
  let one_20 : MPoly := .mul (.c 4) M1_2
  let d_20 : MPoly := .mul (.mul (.c 4) (.v 0)) (.sub M1 (.v 0))
  let Va_20 : MPoly := .mul (.mul (.c 4) (.add (.v 0) (.v 1))) M1
  let u2_20 : MPoly := .mul u_10 u_10
  let A_20 : MPoly := .sub one_20 d_20
  let B_20 : MPoly := .mul (.c 4) u2_20
  let lam_20 : MPoly := .add Va_20 d_20
  let twoA_mlam_20 : MPoly := .sub (.mul (.c 2) A_20) lam_20
  let bq_20 : MPoly := .sub (.sub (.add (.mul (.c 3) twoA_mlam_20) (.mul (.c 3) B_20)) lam_20) (.mul (.c 3) d_20)
  let cq_20 : MPoly := .mul (.c (-9)) B_20
  -- Denominator 4*M1^2*M2 (deg 2 in K1, 1 in K2):
  let RHS_21 : MPoly :=
    .sub (.mul (.sub (.sub (.mul (.c 5) M1_2) u2_20) (.mul (.mul (.c 2) u_10) M1)) M2)
         (.mul (.mul (.c 2) (.mul u_10 y_01)) M1)
  let N_21 : MPoly := .sub (.sub (.mul (.c 3) RHS_21) (.mul lam_20 M2)) (.mul (.mul (.c 3) d_20) M2)
  -- Denominator 4*M1^2*M2^2 (deg 2 in K1, 2 in K2):
  let del_22 : MPoly := .sub (.mul u2_20 M2_2) (.mul (.mul u_10 u_10) (.mul y_01 y_01))
  let D_22 : MPoly := .add del_22 (.mul RHS_21 M2)
  let aq_22 : MPoly := .neg (.add (.mul twoA_mlam_20 M2_2) del_22)
  -- Target 1: -P(q_req)*D^2 scaled by (4*M1^2)^3 * M2^4 (deg 6 in K1, 4 in K2):
  let negP_64 : MPoly :=
    .neg (.add (.add (.mul aq_22 (.mul N_21 N_21))
                     (.mul (.mul bq_20 M2) (.mul N_21 D_22)))
               (.mul cq_20 (.mul D_22 D_22)))
  -- Target 2: Pp(q_req)*D scaled by (4*M1^2)^2 * M2^3 (deg 4 in K1, 3 in K2):
  let Pp_43 : MPoly := .add (.mul (.mul (.c 2) aq_22) N_21) (.mul (.mul bq_20 M2) D_22)
  -- Target 3: 2*Pp(q_req)*D - disc scaled by (4*M1^2)^2 * M2^3 (deg 4 in K1, 3 in K2):
  let disc_42 : MPoly := .sub (.mul (.mul bq_20 bq_20) M2_2) (.mul (.mul (.c 4) aq_22) cq_20)
  let twoPpSubDisc_43 : MPoly := .sub (.mul (.c 2) Pp_43) (.mul M2 disc_42)
  (negP_64, Pp_43, twoPpSubDisc_43)

def env5 (S T Z Y Y1 : Int) : Nat → Int
  | 0 => S | 1 => T | 2 => Z | 3 => Y | 4 => Y1 | _ => 0

theorem env5_nonneg (S T Z Y Y1 : Int)
    (hS : 0 ≤ S) (hT : 0 ≤ T) (hZ : 0 ≤ Z) (hY : 0 ≤ Y) (hY1 : 0 ≤ Y1) :
    ∀ i, 0 ≤ env5 S T Z Y Y1 i := by
  intro i
  cases i with
  | zero => exact hS
  | succ i => cases i with
    | zero => exact hT
    | succ i => cases i with
      | zero => exact hZ
      | succ i => cases i with
        | zero => exact hY
        | succ i => cases i with
          | zero => exact hY1
          | succ _ => exact Int.le_refl 0

set_option maxRecDepth 16000 in
set_option maxHeartbeats 1600000 in
/-- Certificate II-1a: `-P(q_req)*D^2 ≥ 0` universally on `s,t ≥ 0, s+t ≤ 1/10, y ∈ [0, 2/3]`. -/
theorem pillar2_P_nonpos_lo (S T Z Y Y1 : Int)
    (hS : 0 ≤ S) (hT : 0 ≤ T) (hZ : 0 ≤ Z) (hY : 0 ≤ Y) (hY1 : 0 ≤ Y1) :
    0 ≤ (pillar2MinDeg 0 2 3).1.eval (env5 S T Z Y Y1) :=
  MPoly.nonneg_of_norm _ _ (env5_nonneg S T Z Y Y1 hS hT hZ hY hY1) rfl

set_option maxRecDepth 16000 in
set_option maxHeartbeats 1600000 in
/-- Certificate II-1b: `-P(q_req)*D^2 ≥ 0` universally on `s,t ≥ 0, s+t ≤ 1/10, y ∈ [2/3, 1]`. -/
theorem pillar2_P_nonpos_hi (S T Z Y Y1 : Int)
    (hS : 0 ≤ S) (hT : 0 ≤ T) (hZ : 0 ≤ Z) (hY : 0 ≤ Y) (hY1 : 0 ≤ Y1) :
    0 ≤ (pillar2MinDeg 2 3 3).1.eval (env5 S T Z Y Y1) :=
  MPoly.nonneg_of_norm _ _ (env5_nonneg S T Z Y Y1 hS hT hZ hY hY1) rfl

set_option maxRecDepth 16000 in
set_option maxHeartbeats 1600000 in
/-- Certificate II-2a: `P'(q_req)*D ≥ 0` universally on `s,t ≥ 0, s+t ≤ 1/10, y ∈ [1/4, 1]`. -/
theorem pillar2_Pp_nonneg_hi (S T Z Y Y1 : Int)
    (hS : 0 ≤ S) (hT : 0 ≤ T) (hZ : 0 ≤ Z) (hY : 0 ≤ Y) (hY1 : 0 ≤ Y1) :
    0 ≤ (pillar2MinDeg 1 4 4).2.1.eval (env5 S T Z Y Y1) :=
  MPoly.nonneg_of_norm _ _ (env5_nonneg S T Z Y Y1 hS hT hZ hY hY1) rfl

set_option maxRecDepth 16000 in
set_option maxHeartbeats 1600000 in
/-- Certificate II-2b: `2*P'(q_req)*D - disc ≥ 0` universally on `s,t ≥ 0, s+t ≤ 1/10, y ∈ [0, 1/4]`. -/
theorem pillar2_two_Pp_ge_disc_lo (S T Z Y Y1 : Int)
    (hS : 0 ≤ S) (hT : 0 ≤ T) (hZ : 0 ≤ Z) (hY : 0 ≤ Y) (hY1 : 0 ≤ Y1) :
    0 ≤ (pillar2MinDeg 0 1 4).2.2.eval (env5 S T Z Y Y1) :=
  MPoly.nonneg_of_norm _ _ (env5_nonneg S T Z Y Y1 hS hT hZ hY hY1) rfl

/-! ## Section 5: Pillar III — Relay Step 1, Step 2, and No-Go Ceiling Certificates -/

def pK3 : MPoly := .add (.add (.v 0) (.v 1)) (.v 2)

def pillar3Setup (va_k va_x tgt_k : Int) : MPoly × MPoly :=
  let M3 : MPoly := .mul (.c 100) pK3
  let d_n : MPoly := .mul (.c 25) (.v 0)
  let del_n : MPoly := .mul (.c 25) (.v 1)
  let Va_n : MPoly := .add (.mul (.c va_k) pK3) (.mul (.c va_x) (.v 0))
  let tgt_n : MPoly := .mul (.c tgt_k) pK3
  let A_n : MPoly := .sub M3 d_n
  let B_n : MPoly := .sub M3 (.mul (.c 4) d_n)
  let lam_n : MPoly := .add Va_n d_n
  let req_w : MPoly := .add (.add (.sub tgt_n Va_n) d_n) del_n
  let N_n : MPoly := .sub (.sub (.mul (.c 3) req_w) lam_n) (.mul (.c 3) d_n)
  let D_n : MPoly := .add del_n req_w
  let twoA_mlam : MPoly := .sub (.mul (.c 2) A_n) lam_n
  let aq_n : MPoly := .neg (.add twoA_mlam del_n)
  let bq_n : MPoly := .sub (.sub (.add (.mul (.c 3) twoA_mlam) (.mul (.c 3) B_n)) lam_n) (.mul (.c 3) d_n)
  let cq_n : MPoly := .mul (.c (-9)) B_n
  let negP : MPoly := .neg (.add (.add (.mul (.mul aq_n N_n) N_n) (.mul (.mul bq_n N_n) D_n)) (.mul (.mul cq_n D_n) D_n))
  let Pp : MPoly := .add (.mul (.mul (.c 2) aq_n) N_n) (.mul bq_n D_n)
  (negP, Pp)

def env3 (X W U : Int) : Nat → Int
  | 0 => X | 1 => W | 2 => U | _ => 0

theorem env3_nonneg (X W U : Int) (hX : 0 ≤ X) (hW : 0 ≤ W) (hU : 0 ≤ U) :
    ∀ i, 0 ≤ env3 X W U i := by
  intro i
  cases i with
  | zero => exact hX
  | succ i => cases i with
    | zero => exact hW
    | succ i => cases i with
      | zero => exact hU
      | succ _ => exact Int.le_refl 0

/-- Certificate III-1a: Step 1 (`Va = 1/10 -> 17/100 + d_s`), `-P(q_req)*D^2 ≥ 0` on all `d+delta ≤ 1/4`. -/
theorem pillar3_step1_P_nonpos (X W U : Int) (hX : 0 ≤ X) (hW : 0 ≤ W) (hU : 0 ≤ U) :
    0 ≤ (pillar3Setup 10 0 17).1.eval (env3 X W U) :=
  MPoly.nonneg_of_norm _ _ (env3_nonneg X W U hX hW hU) rfl

/-- Certificate III-1b: Step 1, `P'(q_req)*D ≥ 0` on all `d+delta ≤ 1/4`. -/
theorem pillar3_step1_Pp_nonneg (X W U : Int) (hX : 0 ≤ X) (hW : 0 ≤ W) (hU : 0 ≤ U) :
    0 ≤ (pillar3Setup 10 0 17).2.eval (env3 X W U) :=
  MPoly.nonneg_of_norm _ _ (env3_nonneg X W U hX hW hU) rfl

/-- Certificate III-2a: Step 2 (`Va = 17/100 + d -> 3/10 + d_s`), `-P(q_req)*D^2 ≥ 0` on all `d+delta ≤ 1/4`. -/
theorem pillar3_step2_P_nonpos (X W U : Int) (hX : 0 ≤ X) (hW : 0 ≤ W) (hU : 0 ≤ U) :
    0 ≤ (pillar3Setup 17 25 30).1.eval (env3 X W U) :=
  MPoly.nonneg_of_norm _ _ (env3_nonneg X W U hX hW hU) rfl

/-- Certificate III-2b: Step 2, `P'(q_req)*D ≥ 0` on all `d+delta ≤ 1/4`. -/
theorem pillar3_step2_Pp_nonneg (X W U : Int) (hX : 0 ≤ X) (hW : 0 ≤ W) (hU : 0 ≤ U) :
    0 ≤ (pillar3Setup 17 25 30).2.eval (env3 X W U) :=
  MPoly.nonneg_of_norm _ _ (env3_nonneg X W U hX hW hU) rfl

/-- Certificate III-3 (No-Go Ceiling at `Va ≥ 3/10 + d`):
    NO strict relay can depart from any carrier with `10*Va ≥ 3*M + 10*d` and `0 ≤ 4*d < M`. -/
theorem pillar3_nogo_ceiling (M Va d delta w q_num q_den : Int)
    (hM : 0 < M) (hd0 : 0 ≤ d) (hdM : 4 * d < M) (hdel0 : 0 ≤ delta)
    (hVa : 3 * M + 10 * d ≤ 10 * Va)
    (hqd : 0 < q_den) (hql : q_den < q_num) (hqu : q_num < 3 * q_den)
    (hsel : 40 * d ≤ 7 * M ∨ 4 * q_den ≤ 3 * q_num)
    (hw_lb : q_num * delta + (Va + 4 * d) * q_den ≤ (3 * q_den - q_num) * w)
    (hras : d + delta + w ≤ M)
    (hPpos :
      let A := M - d
      let B := M - 4 * d
      let lam := Va + d
      let aq := -(2 * A - lam + delta)
      let bq := 3 * (2 * A - lam) + 3 * B - lam - 3 * d
      let cq := -9 * B
      0 < aq * q_num * q_num + bq * q_num * q_den + cq * q_den * q_den) : False := by
  by_cases hcut : 200 * d ≤ 41 * M
  · let M10 := 10 * M
    let d10 := 10 * d
    let Va0 := 3 * M + 10 * d
    let A0 := M10 - d10
    let B0 := M10 - 4 * d10
    let lam0 := Va0 + d10
    let aq0 := -(2 * A0 - lam0)
    let bq0 := 3 * (2 * A0 - lam0) + 3 * B0 - lam0 - 3 * d10
    let cq0 := -9 * B0
    have hdiff_id :
        (aq0 * q_num * q_num + bq0 * q_num * q_den + cq0 * q_den * q_den)
        - 10 * ((-(2 * (M - d) - (Va + d) + delta)) * q_num * q_num
                + (3 * (2 * (M - d) - (Va + d)) + 3 * (M - 4 * d) - (Va + d) - 3 * d) * q_num * q_den
                + (-9 * (M - 4 * d)) * q_den * q_den)
        = (10 * Va - (3 * M + 10 * d)) * q_num * (4 * q_den - q_num)
          + 10 * delta * q_num * q_num := by grind
    have ht1 : 0 ≤ (10 * Va - (3 * M + 10 * d)) * q_num * (4 * q_den - q_num) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    have ht2 : 0 ≤ 10 * delta * q_num * q_num :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    have hP0pos : 0 < aq0 * q_num * q_num + bq0 * q_num * q_den + cq0 * q_den * q_den := by omega
    have hdisc_id :
        bq0 * bq0 - 4 * aq0 * cq0 = 4 * (6625 * d * d - 1590 * M * d - 9 * M * M) := by grind
    have h6625 : 6625 * d - 1590 * M ≤ 0 := by omega
    have hd_prod : d * (6625 * d - 1590 * M) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hd0 h6625
    have hM2 : 0 < M * M := Int.mul_pos hM hM
    have h9M : 0 < 9 * M * M := by
      have : 9 * M * M = 9 * (M * M) := Int.mul_assoc 9 M M
      omega
    have hdisc_neg : bq0 * bq0 - 4 * aq0 * cq0 ≤ 0 := by
      have : 6625 * d * d - 1590 * M * d = d * (6625 * d - 1590 * M) := by grind
      omega
    have haq0 : aq0 < 0 := by omega
    have hdisc_sc : (bq0 * q_den) * (bq0 * q_den) - 4 * aq0 * (cq0 * q_den * q_den) ≤ 0 := by
      have hfac : (bq0 * q_den) * (bq0 * q_den) - 4 * aq0 * (cq0 * q_den * q_den)
                  = (bq0 * bq0 - 4 * aq0 * cq0) * (q_den * q_den) := by grind
      rw [hfac]
      exact Int.mul_nonpos_of_nonpos_of_nonneg hdisc_neg (sq_nonneg q_den)
    have hle := concave_quad_le_zero_of_disc_le aq0 (bq0 * q_den) (cq0 * q_den * q_den) q_num haq0 hdisc_sc
    have hrew : aq0 * q_num * q_num + bq0 * q_den * q_num + cq0 * q_den * q_den
                = aq0 * q_num * q_num + bq0 * q_num * q_den + cq0 * q_den * q_den := by grind
    omega
  · have hq43 : 4 * q_den ≤ 3 * q_num := by
      cases hsel with
      | inl h => omega
      | inr h => exact h
    have h3m : 0 < 3 * q_den - q_num := by omega
    have hqd_pos : 0 ≤ q_num * delta := Int.mul_nonneg (by omega) hdel0
    have hVa4d : 0 ≤ (Va + 4 * d) * q_den := Int.mul_nonneg (by omega) (by omega)
    have hw_nonneg : 0 ≤ w := by
      by_cases hwn : w < 0
      · have := Int.mul_neg_of_pos_of_neg h3m hwn
        omega
      · omega
    have h5w : 3 * (Va + 4 * d) * q_den ≤ 5 * q_den * w := by
      have h1 : 3 * (3 * q_den - q_num) ≤ 5 * q_den := by omega
      have h2 := Int.mul_le_mul_of_nonneg_right h1 hw_nonneg
      have h3 : 3 * ((3 * q_den - q_num) * w) = 3 * (3 * q_den - q_num) * w := by grind
      have h4 : 3 * (Va + 4 * d) * q_den = 3 * ((Va + 4 * d) * q_den) := Int.mul_assoc 3 _ q_den
      omega
    have h3Va : 3 * (Va + 4 * d) ≤ 5 * w := by
      by_cases hbad : 5 * w < 3 * (Va + 4 * d)
      · have := Int.mul_lt_mul_of_pos_right hbad hqd
        have hrew : 5 * w * q_den = 5 * q_den * w := by grind
        omega
      · omega
    omega

/-! ## Section 6: Inductive Relay-Chain Collapse Theorem (Arbitrary Length `r → ≤ 4` Access, `≤ 8` Total) -/

structure CertifiedRelayChain (r : Nat) where
  V : Nat → Int
  d : Nat → Int
  directSafe : Nat → Prop
  directSafe_zero : directSafe 0
  V_zero : V 0 = 0
  V_mono : ∀ i, i < r → V i ≤ V (i + 1)
  step_shortcut : ∀ i, i < r → V i ≤ 10 → directSafe i ∨ directSafe (i + 1)
  step1_growth  : ∀ i, i < r → 10 ≤ V i → 17 + d (i + 1) ≤ V (i + 1)
  step2_growth  : ∀ i, i < r → 17 + d i ≤ V i → 30 + d (i + 1) ≤ V (i + 1)
  step3_nogo    : ∀ i, i < r → 30 + d i ≤ V i → False

def accessPieces (j r : Nat) : Nat :=
  (if j == 0 then 0 else 1) + (r - j)

def lastLight (V : Nat → Int) : Nat → Nat
  | 0 => 0
  | n + 1 => if decide (V (n + 1) ≤ 10) then n + 1 else lastLight V n

theorem lastLight_le (V : Nat → Int) (n : Nat) : lastLight V n ≤ n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    unfold lastLight
    split
    · exact Nat.le_refl _
    · exact Nat.le_succ_of_le ih

theorem lastLight_light (V : Nat → Int) (h0 : V 0 ≤ 10) (n : Nat) :
    V (lastLight V n) ≤ 10 := by
  induction n with
  | zero => exact h0
  | succ n ih =>
    unfold lastLight
    split
    · rename_i h; exact of_decide_eq_true h
    · exact ih

theorem lastLight_heavy_after (V : Nat → Int) (n : Nat) :
    ∀ k, lastLight V n < k → k ≤ n → 10 < V k := by
  induction n with
  | zero => intro k hk hle; omega
  | succ n ih =>
    intro k hk hle
    unfold lastLight at hk
    split at hk
    · omega
    · rename_i hnot
      have hgt : 10 < V (n + 1) := by
        have hf : ¬ (V (n + 1) ≤ 10) := of_decide_eq_false (Bool.eq_false_iff.mpr hnot)
        omega
      by_cases hkn : k = n + 1
      · subst hkn; exact hgt
      · exact ih k hk (by omega)

/-- Chain bookkeeping (access path `≤ 4`): for a relay chain of any length `r` whose shortcut,
    growth and no-go facts are given as the hypotheses of `CertifiedRelayChain`, some index `j ≤ r`
    with `directSafe j` has `accessPieces j r ≤ 4`. -/
theorem main_relay_chain_bound_4 (r : Nat) (C : CertifiedRelayChain r) :
    ∃ j : Nat, j ≤ r ∧ C.directSafe j ∧ accessPieces j r ≤ 4 := by
  let L := lastLight C.V r
  have hL_le : L ≤ r := lastLight_le C.V r
  have hL_light : C.V L ≤ 10 := lastLight_light C.V (by rw [C.V_zero]; omega) r
  have hr_le : r ≤ L + 3 := by
    by_cases hbig : L + 4 ≤ r
    · have h1 : 10 < C.V (L + 1) := lastLight_heavy_after C.V r (L + 1) (by omega) (by omega)
      have h2 : 17 + C.d (L + 2) ≤ C.V (L + 2) := C.step1_growth (L + 1) (by omega) (by omega)
      have h3 : 30 + C.d (L + 3) ≤ C.V (L + 3) := C.step2_growth (L + 2) (by omega) h2
      exact False.elim (C.step3_nogo (L + 3) (by omega) h3)
    · omega
  by_cases hL0 : L = 0
  · refine ⟨0, Nat.zero_le r, C.directSafe_zero, ?_⟩
    simp only [accessPieces, beq_self_eq_true, ↓reduceIte, Nat.zero_add, Nat.sub_zero]
    omega
  · by_cases hL_lt : L < r
    · cases C.step_shortcut L hL_lt hL_light with
      | inl hsafeL =>
        refine ⟨L, hL_le, hsafeL, ?_⟩
        unfold accessPieces
        split <;> omega
      | inr hsafeL1 =>
        refine ⟨L + 1, by omega, hsafeL1, ?_⟩
        unfold accessPieces
        split <;> omega
    · have hLr : L = r := by omega
      have hrm1_lt : r - 1 < r := by omega
      have hV_prev : C.V (r - 1) ≤ 10 := by
        have hm := C.V_mono (r - 1) hrm1_lt
        have hrew : r - 1 + 1 = r := by omega
        rw [hrew] at hm
        rw [hLr] at hL_light
        omega
      cases C.step_shortcut (r - 1) hrm1_lt hV_prev with
      | inl hsafePrev =>
        refine ⟨r - 1, by omega, hsafePrev, ?_⟩
        unfold accessPieces
        split <;> omega
      | inr hsafeR =>
        have hrew : r - 1 + 1 = r := by omega
        rw [hrew] at hsafeR
        refine ⟨r, Nat.le_refl r, hsafeR, ?_⟩
        unfold accessPieces
        split <;> omega

/-- Chain bookkeeping (piece count): under the same hypotheses, the access path plus one
    anchor-entry piece, two exit pieces and an optional plateau piece has at most 7 pieces
    (8 with the plateau). This is arithmetic only; it does not construct a certificate. -/
theorem main_constant_piece_certificate_8 (r : Nat) (C : CertifiedRelayChain r)
    (hasPlateau : Bool) :
    ∃ j : Nat, j ≤ r ∧ C.directSafe j ∧
      (if hasPlateau then 1 else 0) + accessPieces j r + 1 + 2 ≤ (if hasPlateau then 8 else 7) := by
  rcases main_relay_chain_bound_4 r C with ⟨j, hjle, hsafe, hacc⟩
  refine ⟨j, hjle, hsafe, ?_⟩
  cases hasPlateau <;> simp <;> omega

/-! ## Section 7: Witness arithmetic -/

/-- Witness A (5-atom denominator-40 strict canonical profile, m = 2): relay arithmetic, and
    on [e_0, e_2] the vertex z = 17/27 (2 r02 * 17 = (M - g2 + r02) * 27) with H_0 = 791/1080 < 3/4. -/
theorem witness_A_two_relay :
    let a0 : Int := 3; let b1 : Int := 23; let b01 : Int := 10
    let c02 : Int := 27; let c12 : Int := 6; let M : Int := 40
    let g0 := a0 + b01 + c02
    let g1 := b1 + b01 + c12
    let g2 := c02 + c12
    let lam1 := a0; let lam2 := a0 + b1 + b01
    let r01 := b01 + c02; let r02 := c02; let r12 := c12
    g0 = M ∧ 3 * M < 4 * g2 ∧ g2 ≤ g1 ∧ g1 < M ∧
    lam1 < 3 * g1 ∧ lam2 < 3 * g2 ∧ r01 ≤ g1 ∧ r02 ≤ g2 ∧ r12 ≤ g2 ∧
    let del01 := g0 - g1; let w01 := g1 - r01; let v01 := lam1 + g1 - g0
    (4 * w01 - v01 = 2 * (del01 + w01)) ∧
    (2 * v01 < 4 * M - 3 * M) ∧
    (M - 2 * (g0 - g2) - r02 < 0) ∧
    let d1 := M - g1; let D1 := 3 * d1; let B1 := 4 * g1 - 3 * M
    let del12 := g1 - g2; let w12 := g2 - r12; let v12 := lam2 + g2 - g1
    (11 * (4 * w12 - v12 - D1) = 25 * (del12 + w12)) ∧
    (25 * v12 < 50 * g1 - 33 * B1) ∧
    (2 * r02 * 17 = (M - g2 + r02) * 27) ∧
    (1080 * (M * 27 * 27 - (M - g2) * 17 * 27 - r02 * 17 * 10) = 791 * (M * 27 * 27)) ∧
    (4 * (M * 27 * 27 - (M - g2) * 17 * 27 - r02 * 17 * 10) < 3 * M * 27 * 27) := by
  decide

/-- Witness B: a scalar point at `Va = 11/100` where the sufficient Pillar II inequality fails
    (`w < RHS`). It is not a profile and says nothing about shortcuts. -/
theorem witness_B_scalar_threshold :
    let M : Int := 40000
    let Va : Int := 4400
    let d : Int := 3916
    let delta : Int := 2363
    let A : Int := M - d
    let B : Int := M - 4 * d
    let lam : Int := Va + d
    let RHS : Int := 16116
    let qn : Int := 153; let qd : Int := 100
    (d * M = Va * (M - Va)) ∧
    (4 * M * d = M * M - 31200 * 31200) ∧
    (4 * M * (d + delta) = M * M - 24400 * 24400) ∧
    (4 * M * RHS = 5 * M * M - 31200 * 31200 - 2 * M * 31200 - 2 * M * 24400) ∧
    let w_num : Int := qn * delta + (lam + 3 * d) * qd
    let w_den : Int := 3 * qd - qn
    ((lam * w_den + w_num) * qn < (2 * A * qn - 3 * B * qd) * w_den) ∧
    (w_num ≤ (A - delta) * w_den) ∧
    (w_num < RHS * w_den) := by
  decide

/-- Witness C: numbers of a 6-atom 4-set coverage function with a safe 3-hop path and unsafe
    non-adjacent edges. It is not a canonical profile, so it says nothing about the selector. -/
theorem witness_C_coverage_numbers :
    let M : Int := 4
    let g0 : Int := 4; let g1 : Int := 3; let g2 : Int := 3; let g3 : Int := 3
    let o01 : Int := 1; let o12 : Int := 0; let o23 : Int := 0
    let o02 : Int := 2; let o03 : Int := 2; let o13 : Int := 2
    ((M - g1 + o01) * (M - g1 + o01) ≤ M * o01) ∧ o12 = 0 ∧ o23 = 0 ∧
    (4 * (g0 * 16 - (g0 - g2) * 12 - o02 * 3) < 3 * M * 16) ∧
    (4 * (g0 * 16 - (g0 - g3) * 12 - o03 * 3) < 3 * M * 16) ∧
    (4 * (g1 * 4 - (g1 - g3) * 2 - o13 * 1) < 3 * M * 4) := by
  decide

end ClairvoyantConstCert

#print axioms ClairvoyantConstCert.pillar1_edge_safety_of_overlap_le
#print axioms ClairvoyantConstCert.pillar1_edge_unsafe_implies_overlap_gt
#print axioms ClairvoyantConstCert.pillar1_triangle_dichotomy
#print axioms ClairvoyantConstCert.concave_quad_le_zero_of_left
#print axioms ClairvoyantConstCert.concave_quad_le_zero_of_disc_le
#print axioms ClairvoyantConstCert.pillar2_P_nonpos_lo
#print axioms ClairvoyantConstCert.pillar2_P_nonpos_hi
#print axioms ClairvoyantConstCert.pillar2_Pp_nonneg_hi
#print axioms ClairvoyantConstCert.pillar2_two_Pp_ge_disc_lo
#print axioms ClairvoyantConstCert.pillar3_step1_P_nonpos
#print axioms ClairvoyantConstCert.pillar3_step1_Pp_nonneg
#print axioms ClairvoyantConstCert.pillar3_step2_P_nonpos
#print axioms ClairvoyantConstCert.pillar3_step2_Pp_nonneg
#print axioms ClairvoyantConstCert.pillar3_nogo_ceiling
#print axioms ClairvoyantConstCert.main_relay_chain_bound_4
#print axioms ClairvoyantConstCert.main_constant_piece_certificate_8
#print axioms ClairvoyantConstCert.witness_A_two_relay
#print axioms ClairvoyantConstCert.witness_B_scalar_threshold
#print axioms ClairvoyantConstCert.witness_C_coverage_numbers
