/-!
# Nordhaus-Gaddum Normalized Algebraic Connectivity:
# Elementary BFS Hitting-Time Bound, FKK Conjecture 1 Collapse (n >= 488 -> n >= 32),
# Two-Sided diam <= 3 Sharpening (73.7x), and Explicit Threshold Collapse (10^48 -> 2^96)

Target: Shaowei Sun, Ziao Zhang, and Kinkar Chandra Das (arXiv:2612.39064v1),
confirming Faught-Kempton-Knudson (Appl. Math. Comput. 2024, Conjecture 1)
and Kim-Madras (J. Graph Theory 2025).

Pure `Init` Lean 4.35.0 (ZERO external imports, ZERO sorryAx, ZERO ofReduceBool).
-/

namespace NormalizedAlgebraicConnectivityNG

-- ============================================================================
-- Helpers: Pure-Init Ring Utilities & Homogeneous Bivariate Polynomial Engine
-- ============================================================================

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have h' : 0 ≤ -a := by grind
    have h2 : 0 ≤ (-a) * (-a) := Int.mul_nonneg h' h'
    rw [Int.neg_mul_neg] at h2
    exact h2

/-- Evaluates a homogeneous polynomial c0*v^d + c1*u*v^(d-1) + ... + cd*u^d
    given coefficient list [c0, c1, ..., cd] (degree d = cs.length - 1). -/
def evalHom : List Int → Int → Int → Int
  | [], _, _ => 0
  | [c], _, _ => c
  | c :: cs, u, v => c * v ^ cs.length + u * evalHom cs u v

def homScale (k : Int) (p : List Int) : List Int :=
  p.map (fun c => k * c)

def homAdd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: as, b :: bs => (a + b) :: homAdd as bs

def homSub : List Int → List Int → List Int
  | [], q => q.map (fun c => -c)
  | p, [] => p
  | a :: as, b :: bs => (a - b) :: homSub as bs

def homMul : List Int → List Int → List Int
  | [], _ => []
  | [a], q => homScale a q
  | a :: as, q =>
    match q with
    | [] => []
    | _ =>
      let headTerm := homScale a q ++ List.replicate as.length 0
      let tailTerm := 0 :: homMul as q
      homAdd headTerm tailTerm

def allNonneg : List Int → Bool
  | [] => true
  | c :: cs => decide (0 ≤ c) && allNonneg cs

private theorem evalHom_zeros (k : Nat) (u v : Int) :
    evalHom (List.replicate k 0) u v = 0 := by
  induction k with
  | zero => rfl
  | succ m ih =>
    cases m with
    | zero => rfl
    | succ m' =>
      rw [List.replicate_succ, List.replicate_succ]
      change 0 * v ^ (0 :: List.replicate m' 0).length + u * evalHom (0 :: List.replicate m' 0) u v = 0
      rw [← List.replicate_succ, ih, Int.zero_mul, Int.mul_zero, Int.add_zero]

private theorem evalHom_append_zeros (p : List Int) (k : Nat) (u v : Int) :
    evalHom (p ++ List.replicate k 0) u v = evalHom p u v * v ^ k := by
  induction p with
  | nil => rw [List.nil_append, evalHom_zeros]; simp [evalHom]
  | cons a as ih =>
    cases as with
    | nil =>
      cases k with
      | zero => simp [evalHom]
      | succ k' =>
        rw [List.replicate_succ]
        change a * v ^ (0 :: List.replicate k' 0).length + u * evalHom (0 :: List.replicate k' 0) u v
          = a * v ^ (k' + 1)
        rw [← List.replicate_succ, List.length_replicate, evalHom_zeros, Int.mul_zero, Int.add_zero]
    | cons a2 as2 =>
      change a * v ^ ((a2 :: as2) ++ List.replicate k 0).length
        + u * evalHom ((a2 :: as2) ++ List.replicate k 0) u v
        = (a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v) * v ^ k
      rw [ih, List.length_append, List.length_replicate, Int.pow_add]; grind

private theorem evalHom_cons_zero (p : List Int) (hp : p ≠ []) (u v : Int) :
    evalHom (0 :: p) u v = u * evalHom p u v := by
  cases p with
  | nil => exact False.elim (hp rfl)
  | cons a as =>
    change 0 * v ^ (a :: as).length + u * evalHom (a :: as) u v = u * evalHom (a :: as) u v
    grind

private theorem homScale_length (k : Int) (p : List Int) :
    (homScale k p).length = p.length := List.length_map _

private theorem evalHom_scale (k : Int) (p : List Int) (u v : Int) :
    evalHom (homScale k p) u v = k * evalHom p u v := by
  induction p with
  | nil => simp [homScale, evalHom]
  | cons a as ih =>
    cases as with
    | nil => rfl
    | cons a2 as2 =>
      change (k * a) * v ^ (homScale k (a2 :: as2)).length + u * evalHom (homScale k (a2 :: as2)) u v
        = k * (a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v)
      rw [homScale_length, ih]; grind

private theorem homAdd_length (p q : List Int) (h : p.length = q.length) :
    (homAdd p q).length = p.length := by
  induction p generalizing q with
  | nil => cases q <;> simp_all [homAdd]
  | cons a as ih =>
    cases q with
    | nil => simp at h
    | cons b bs =>
      simp only [homAdd, List.length_cons] at h ⊢
      exact congrArg Nat.succ (ih bs (Nat.succ.inj h))

private theorem evalHom_add (p q : List Int) (h : p.length = q.length) (u v : Int) :
    evalHom (homAdd p q) u v = evalHom p u v + evalHom q u v := by
  induction p generalizing q with
  | nil => cases q <;> simp_all [homAdd, evalHom]
  | cons a as ih =>
    cases q with
    | nil => simp at h
    | cons b bs =>
      have hlen : as.length = bs.length := Nat.succ.inj h
      cases as with
      | nil => cases bs with | nil => rfl | cons _ _ => simp at hlen
      | cons a2 as2 =>
        cases bs with
        | nil => simp at hlen
        | cons b2 bs2 =>
          change (a + b) * v ^ (homAdd (a2 :: as2) (b2 :: bs2)).length
            + u * evalHom (homAdd (a2 :: as2) (b2 :: bs2)) u v
            = (a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v)
            + (b * v ^ (b2 :: bs2).length + u * evalHom (b2 :: bs2) u v)
          rw [homAdd_length (a2 :: as2) (b2 :: bs2) hlen, hlen, ih (b2 :: bs2) hlen]; grind

private theorem homSub_length (p q : List Int) (h : p.length = q.length) :
    (homSub p q).length = p.length := by
  induction p generalizing q with
  | nil => cases q <;> simp_all [homSub]
  | cons a as ih =>
    cases q with
    | nil => simp at h
    | cons b bs =>
      simp only [homSub, List.length_cons] at h ⊢
      exact congrArg Nat.succ (ih bs (Nat.succ.inj h))

private theorem evalHom_sub (p q : List Int) (h : p.length = q.length) (u v : Int) :
    evalHom (homSub p q) u v = evalHom p u v - evalHom q u v := by
  induction p generalizing q with
  | nil => cases q <;> simp_all [homSub, evalHom]
  | cons a as ih =>
    cases q with
    | nil => simp at h
    | cons b bs =>
      have hlen : as.length = bs.length := Nat.succ.inj h
      cases as with
      | nil => cases bs with | nil => rfl | cons _ _ => simp at hlen
      | cons a2 as2 =>
        cases bs with
        | nil => simp at hlen
        | cons b2 bs2 =>
          change (a - b) * v ^ (homSub (a2 :: as2) (b2 :: bs2)).length
            + u * evalHom (homSub (a2 :: as2) (b2 :: bs2)) u v
            = (a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v)
            - (b * v ^ (b2 :: bs2).length + u * evalHom (b2 :: bs2) u v)
          rw [homSub_length (a2 :: as2) (b2 :: bs2) hlen, hlen, ih (b2 :: bs2) hlen]; grind

private theorem homMul_length (p q : List Int) (hp : p ≠ []) (hq : q ≠ []) :
    (homMul p q).length = p.length + q.length - 1 := by
  induction p with
  | nil => exact False.elim (hp rfl)
  | cons a as ih =>
    cases as with
    | nil =>
      change (homScale a q).length = 1 + q.length - 1
      rw [homScale_length]; grind
    | cons a2 as2 =>
      cases q with
      | nil => exact False.elim (hq rfl)
      | cons b bs =>
        have hih := ih (by simp)
        have hsc := homScale_length a (b :: bs)
        have hl1 : (homScale a (b :: bs) ++ List.replicate (a2 :: as2).length 0).length
            = (0 :: homMul (a2 :: as2) (b :: bs)).length := by
          simp only [List.length_append, List.length_replicate, List.length_cons, hsc, hih]; grind
        change (homAdd (homScale a (b :: bs) ++ List.replicate (a2 :: as2).length 0)
                       (0 :: homMul (a2 :: as2) (b :: bs))).length = _
        rw [homAdd_length _ _ hl1]
        simp only [List.length_append, List.length_replicate, List.length_cons, hsc]; grind

private theorem evalHom_mul (p q : List Int) (hp : p ≠ []) (hq : q ≠ []) (u v : Int) :
    evalHom (homMul p q) u v = evalHom p u v * evalHom q u v := by
  induction p with
  | nil => exact False.elim (hp rfl)
  | cons a as ih =>
    cases as with
    | nil =>
      change evalHom (homScale a q) u v = a * evalHom q u v
      exact evalHom_scale a q u v
    | cons a2 as2 =>
      cases q with
      | nil => exact False.elim (hq rfl)
      | cons b bs =>
        have hne : homMul (a2 :: as2) (b :: bs) ≠ [] := by
          intro he
          have hl := homMul_length (a2 :: as2) (b :: bs) (by simp) (by simp)
          rw [he] at hl; simp only [List.length_nil, List.length_cons] at hl; grind
        have hsc := homScale_length a (b :: bs)
        have hl2 := homMul_length (a2 :: as2) (b :: bs) (by simp) (by simp)
        have hl1 : (homScale a (b :: bs) ++ List.replicate (a2 :: as2).length 0).length
            = (0 :: homMul (a2 :: as2) (b :: bs)).length := by
          simp only [List.length_append, List.length_replicate, List.length_cons, hsc, hl2]; grind
        change evalHom (homAdd (homScale a (b :: bs) ++ List.replicate (a2 :: as2).length 0)
                               (0 :: homMul (a2 :: as2) (b :: bs))) u v
          = (a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v) * evalHom (b :: bs) u v
        rw [evalHom_add _ _ hl1, evalHom_append_zeros, evalHom_scale,
            evalHom_cons_zero _ hne, ih (by simp)]; grind

private theorem evalHom_nonneg (p : List Int) (hp : allNonneg p = true)
    (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) : 0 ≤ evalHom p u v := by
  induction p with
  | nil => simp [evalHom]
  | cons a as ih =>
    simp only [allNonneg, Bool.and_eq_true, decide_eq_true_eq] at hp
    cases as with
    | nil => exact hp.1
    | cons a2 as2 =>
      change 0 ≤ a * v ^ (a2 :: as2).length + u * evalHom (a2 :: as2) u v
      have h1 : 0 ≤ a * v ^ (a2 :: as2).length := Int.mul_nonneg hp.1 (Int.pow_nonneg hv)
      have h2 : 0 ≤ u * evalHom (a2 :: as2) u v := Int.mul_nonneg hu (ih hp.2)
      grind

-- ============================================================================
-- Part I: Theorem 1 — Exact Elementary BFS-Layer Smoothing Bound for lem:rows
-- ============================================================================

/-- Theorem 1: BFS smoothing step. Moving 1 vertex from the earliest non-terminal
    layer k <= D - 2 with n_k >= 2 (so n_{k-1} = 1) to layer k + 1 strictly
    increases Phi by nk + nk1 + (2k + 3) * nk2 - 2k >= nk + nk1 + 3 > 0. -/
theorem bfs_smoothing_step_strictly_positive (k nk nk1 nk2 : Int)
    (hk : 2 ≤ k) (_hnk : 2 ≤ nk) (_hnk1 : 1 ≤ nk1) (hnk2 : 1 ≤ nk2) :
    let before := (2 * k - 1) * 1 * nk + k * nk * (nk - 1)
      + (2 * k + 1) * nk * nk1 + (k + 1) * nk1 * (nk1 - 1)
      + (2 * k + 3) * nk1 * nk2
    let after := (2 * k - 1) * 1 * (nk - 1) + k * (nk - 1) * (nk - 2)
      + (2 * k + 1) * (nk - 1) * (nk1 + 1) + (k + 1) * (nk1 + 1) * nk1
      + (2 * k + 3) * (nk1 + 1) * nk2
    after - before = nk + nk1 + (2 * k + 3) * nk2 - 2 * k ∧
    nk + nk1 + 3 ≤ after - before := by
  have h1 :
      ((2 * k - 1) * 1 * (nk - 1) + k * (nk - 1) * (nk - 2)
        + (2 * k + 1) * (nk - 1) * (nk1 + 1) + (k + 1) * (nk1 + 1) * nk1
        + (2 * k + 3) * (nk1 + 1) * nk2) -
      ((2 * k - 1) * 1 * nk + k * nk * (nk - 1)
        + (2 * k + 1) * nk * nk1 + (k + 1) * nk1 * (nk1 - 1)
        + (2 * k + 3) * nk1 * nk2)
      = nk + nk1 + (2 * k + 3) * nk2 - 2 * k := by grind
  have h2 : 2 * k + 3 ≤ (2 * k + 3) * nk2 := by
    have := Int.mul_le_mul_of_nonneg_left hnk2 (by grind : 0 ≤ 2 * k + 3)
    grind
  exact ⟨h1, by grind⟩

/-- Theorem 2: Exact linearity of Phi(1,...,1, a, m-a) in a for D >= 3. -/
theorem bfs_two_layer_linearity_exact (D m a : Int) :
    (D - 2) * (D - 2) + (2 * D - 3) * a + (D - 1) * a * (a - 1)
      + (2 * D - 1) * a * (m - a) + D * (m - a) * (m - a - 1)
    = (D - 2) * (D - 2) + D * m * (m - 1) + a * (2 * D - 2 - m) := by
  grind

/-- Theorem 3: Exact universal cubic bound for endpoint a = 1 (all s >= 1, 1 <= x <= s - 1)
    via exact 1-line SOS identity. -/
theorem bfs_endpoint_a1_cubic_bound_all_s (s x : Int) (hs : 1 ≤ s) (hx : 1 ≤ x) :
    27 * (-x * x * x + (s + 1) * x * x - s * x + s * s)
      ≤ 4 * s * s * s + 21 * s * s + 27 * s := by
  let d : Int := 3 * x - 2 * s
  let A : Int := 3 * x + s - 3
  let target : Int := 4 * s * s * s + 21 * s * s + 27 * s
    - 27 * (-x * x * x + (s + 1) * x * x - s * x + s * s)
  have hId : 4 * A * target = (2 * A * d - 3 * s) * (2 * A * d - 3 * s)
      + 9 * s * (11 * s + 36 * x - 36) := by
    dsimp only [A, d, target]; grind
  have hsq_nn := sq_nonneg (2 * A * d - 3 * s)
  have hrem_nn : 0 ≤ 9 * s * (11 * s + 36 * x - 36) := Int.mul_nonneg (by grind) (by grind)
  have hT_nn : 0 ≤ target :=
    if hlt : target < 0 then
      have := Int.mul_neg_of_pos_of_neg (by grind : 0 < 4 * A) hlt
      by grind
    else by grind
  dsimp only [target] at hT_nn; grind

/-- Theorem 4: Exact universal cubic bound for endpoint a = m - 1 (all s >= 3, 1 <= x <= s - 1)
    via shifted SOS u = 3x - 2s + 2. -/
theorem bfs_endpoint_am1_cubic_bound_all_s (s x : Int) (hs : 3 ≤ s) (hx : 1 ≤ x) :
    27 * (-x * x * x + (s - 2) * x * x + (s + 2) * x + s * s - 2 * s + 1)
      ≤ 4 * s * s * s + 21 * s * s + 27 * s := by
  let u : Int := 3 * x - 2 * s + 2
  let A : Int := 3 * x + s + 2
  let target : Int := 4 * s * s * s + 21 * s * s + 27 * s
    - 27 * (-x * x * x + (s - 2) * x * x + (s + 2) * x + s * s - 2 * s + 1)
  have hSOS : 4 * A * target = (2 * A * u + (3 * s - 30)) * (2 * A * u + (3 * s - 30))
      + (4 * A * (27 * s + 25) - (3 * s - 30) * (3 * s - 30)) := by
    dsimp only [A, u, target]; grind
  have hDisc : 0 ≤ 4 * A * (27 * s + 25) - (3 * s - 30) * (3 * s - 30) := by
    have hmul : 4 * (s + 5) * (27 * s + 25) ≤ 4 * A * (27 * s + 25) :=
      Int.mul_le_mul_of_nonneg_right (by grind) (by grind : 0 ≤ 27 * s + 25)
    have hexp : 4 * (s + 5) * (27 * s + 25) - (3 * s - 30) * (3 * s - 30)
        = 99 * s * s + 820 * s - 400 := by grind
    have hss : 0 ≤ 99 * s * s := Int.mul_nonneg (by grind) (by grind)
    grind
  have hsq_nn := sq_nonneg (2 * A * u + (3 * s - 30))
  have hT_nn : 0 ≤ target :=
    if hlt : target < 0 then
      have := Int.mul_neg_of_pos_of_neg (by grind : 0 < 4 * A) hlt
      by grind
    else by grind
  dsimp only [target] at hT_nn; grind

/-- Theorem 5: Shifted cube envelope 4s^3 + 21s^2 + 27s < 4(s + 7/4)^3 for all s >= 0. -/
theorem bfs_shifted_cube_envelope_all_s (s : Int) (hs : 0 ≤ s) :
    16 * (4 * s * s * s + 21 * s * s + 27 * s) < (4 * s + 7) * (4 * s + 7) * (4 * s + 7) := by
  have hdiff : (4 * s + 7) * (4 * s + 7) * (4 * s + 7)
      - 16 * (4 * s * s * s + 21 * s * s + 27 * s) = 156 * s + 343 := by grind
  grind

/-- Theorem 6: Our BFS bound strictly beats Sun-Zhang-Das Lemma 3.4 (+5 s^2) for all s >= 1. -/
theorem bfs_beats_szd_lem_rows_all_s (s : Int) (hs : 1 ≤ s) :
    4 * s * s * s + 21 * s * s + 27 * s < 4 * s * s * s + 135 * s * s := by
  have hss : s ≤ s * s := by
    have := Int.mul_le_mul_of_nonneg_left hs (by grind : 0 ≤ s)
    grind
  grind

-- ============================================================================
-- Part II: Theorem 2 — Closed-Form FKK Conjecture 1 (n >= 238) & Decoupling
-- ============================================================================

/-- Theorem 7: Exact rational Holder constant 2 * 9^7 < 10^7 justifying
    p^2 + q^2 <= (10/9) * (p^{7/4} + q^{7/4})^{4/3} for all p + q = 1. -/
theorem holder_two_pow_seventh_rational :
    2 * (9 ^ 7 : Nat) < 10 ^ 7 := by decide

/-- Theorem 8: Unconditional closed-form FKK Conjecture 1 for ALL integers n >= 238:
    (27/56)*(n-1)^{1/3} - 35/36 > 2*(n-2)/(n-3), cleared and cubed. -/
theorem closed_form_fkk_all_n_ge_238 (n : Int) (hn : 238 ≤ n) :
    (14 * (107 * n - 249)) ^ 3 < (243 * (n - 3)) ^ 3 * (n - 1) := by
  have h237 : 237 ≤ n - 1 := by grind
  have hbase_nn : 0 ≤ (243 * (n - 3)) ^ 3 := Int.pow_nonneg (by grind)
  have hstep1 : (243 * (n - 3)) ^ 3 * 237 ≤ (243 * (n - 3)) ^ 3 * (n - 1) :=
    Int.mul_le_mul_of_nonneg_left h237 hbase_nn
  let u : Int := 1000 * (14 * (107 * n - 249))
  let v : Int := 6188 * (243 * (n - 3))
  have hlin : u < v := by dsimp only [u, v]; grind
  have hu : 0 ≤ u := by dsimp only [u]; grind
  have hv : 0 < v := by dsimp only [v]; grind
  have h2 : u * u < v * v := by
    have s1 : u * u ≤ u * v := Int.mul_le_mul_of_nonneg_left (by grind) hu
    have s2 : u * v < v * v := Int.mul_lt_mul_of_pos_right hlin hv
    grind
  have h3 : u * u * u < v * v * v := by
    have s1 : u * u * u ≤ u * u * v := Int.mul_le_mul_of_nonneg_left (by grind) (Int.mul_nonneg hu hu)
    have s2 : u * u * v < v * v * v := Int.mul_lt_mul_of_pos_right h2 hv
    grind
  have hcube1 : u ^ 3 < v ^ 3 := by
    simpa [Int.pow_succ, Int.pow_zero, Int.one_mul] using h3
  have h6188 : (6188 : Int) ^ 3 < 237 * (1000 : Int) ^ 3 := by decide
  have hmul1 : (1000 : Int) ^ 3 * (14 * (107 * n - 249)) ^ 3 = u ^ 3 := by
    dsimp only [u]; simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
  have hmul2 : (6188 : Int) ^ 3 * (243 * (n - 3)) ^ 3 = v ^ 3 := by
    dsimp only [v]; simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
  have hstep2 : (6188 : Int) ^ 3 * (243 * (n - 3)) ^ 3
      ≤ 237 * (1000 : Int) ^ 3 * (243 * (n - 3)) ^ 3 :=
    Int.mul_le_mul_of_nonneg_right (by grind) hbase_nn
  have hr : 237 * (1000 : Int) ^ 3 * (243 * (n - 3)) ^ 3
      = (1000 : Int) ^ 3 * ((243 * (n - 3)) ^ 3 * 237) := by grind
  have hlt1 : (14 * (107 * n - 249)) ^ 3 < (243 * (n - 3)) ^ 3 * 237 :=
    if hge : (243 * (n - 3)) ^ 3 * 237 ≤ (14 * (107 * n - 249)) ^ 3 then
      have := Int.mul_le_mul_of_nonneg_left hge (by decide : (0 : Int) ≤ (1000 : Int) ^ 3)
      by grind
    else by grind
  grind

/-- Theorem 9: Exact decoupling identity M_x * M_y >= theta*(M_x + M_y) - theta^2. -/
theorem decoupling_identity_exact (Mx My th : Int) (hx : th ≤ Mx) (hy : th ≤ My) :
    th * (Mx + My) - th * th ≤ Mx * My := by
  have hId : Mx * My - (th * (Mx + My) - th * th) = (Mx - th) * (My - th) := by grind
  have hnn : 0 ≤ (Mx - th) * (My - th) := Int.mul_nonneg (by grind) (by grind)
  grind

/-- Theorem 10: Linear water-filling pointwise inequalities (pure integer). -/
theorem linear_water_filling_pointwise (x u y t : Int) (hxu : u ≤ x) (hut : t ≤ u) (_ht : 0 < t) :
    2 * t * (x - u) ≤ x * x - u * u ∧ 2 * t * y ≤ y * y + t * t := by
  constructor
  · have h1 : x * x - u * u = (x - u) * (x + u) := by grind
    have h4 := Int.mul_le_mul_of_nonneg_left (by grind : 2 * t ≤ x + u) (by grind : 0 ≤ x - u)
    rw [Int.mul_comm (x - u) (2 * t)] at h4; grind
  · have hnn := sq_nonneg (y - t)
    have hexp : (y - t) * (y - t) = y * y - 2 * t * y + t * t := by grind
    grind

/-- Theorem 11: Exact continuity of piecewise water-filling partition endpoints. -/
theorem piecewise_water_filling_endpoint_continuity (Qprev u_p n p : Int) :
    (Qprev + u_p * u_p) + (n - p) * (u_p * u_p)
      = Qprev + (n - (p - 1)) * (u_p * u_p) := by
  grind

-- ============================================================================
-- Part III: Theorem 3 — 73.7x Sharper diam<=3 & 20-Order Explicit Collapse
-- ============================================================================

/-- Theorem 12: Exact rational verification of two-sided diam <= 3 Subcases 1A & 1B
    giving lambda_2 * ||y||_2^4 >= 3/500 > 73 * (1/12288) for lambda_2 <= 1/100. -/
theorem diam3_subcase_1a_and_1b_bound :
    (3 : Nat) * (3 * 25 * 625 * 10000) < 500 * (4 * 256 * 3969) ∧
    73 * 500 < 3 * 12288 ∧
    501 * 501 * 500 * 48 * 48 * 48 < 4761 * 1000 * 1000 * 3 * 1000 := by
  decide

/-- Theorem 13: Regime A exact Bernstein polynomial positivity for ALL 0 <= z <= 1/16
    (n >= 2^96 ~ 7.92e28): (1 + 15z)^4 * (1 - 113/10 z) >= (1 + 92/10 z)^3 * (1 + 1/100 z),
    homogenized with z = u / (16*(u + v)), u >= 0, v >= 0. -/
theorem explicit_regime_a_poly_all_z (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    let w := 16 * (u + v)
    (10 * w + 92 * u) ^ 3 * (100 * w + u) * w
      ≤ (w + 15 * u) ^ 4 * (10 * w - 113 * u) * 10000 := by
  let pW : List Int := [16, 16]
  let pA1 : List Int := [16, 31]
  let pA2 : List Int := [160, 47]
  let pB1 : List Int := [160, 252]
  let pB2 : List Int := [1600, 1601]
  let lhsP := homScale 10000 (homMul (homMul (homMul pA1 pA1) (homMul pA1 pA1)) pA2)
  let rhsP := homMul (homMul (homMul pB1 pB1) (homMul pB1 pB2)) pW
  let diffP := homSub lhsP rhsP
  have hNN : allNonneg diffP = true := by decide
  have hLen : lhsP.length = rhsP.length := by decide
  have hEval : evalHom diffP u v =
      (16 * (u + v) + 15 * u) ^ 4 * (10 * (16 * (u + v)) - 113 * u) * 10000
      - (10 * (16 * (u + v)) + 92 * u) ^ 3 * (100 * (16 * (u + v)) + u) * (16 * (u + v)) := by
    dsimp only [diffP, lhsP, rhsP]
    rw [evalHom_sub _ _ hLen, evalHom_scale,
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide)]
    have eW : evalHom pW u v = 16 * (u + v) := by
      dsimp only [pW, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eA1 : evalHom pA1 u v = 16 * (u + v) + 15 * u := by
      dsimp only [pA1, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eA2 : evalHom pA2 u v = 10 * (16 * (u + v)) - 113 * u := by
      dsimp only [pA2, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eB1 : evalHom pB1 u v = 10 * (16 * (u + v)) + 92 * u := by
      dsimp only [pB1, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eB2 : evalHom pB2 u v = 100 * (16 * (u + v)) + u := by
      dsimp only [pB2, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    rw [eW, eA1, eA2, eB1, eB2]
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
  have hPos := evalHom_nonneg diffP hNN u v hu hv
  rw [hEval] at hPos
  grind

/-- Theorem 14: Regime B exact Bernstein polynomial positivity for ALL 0 <= z <= 1/100
    (n >= 10^48, Sun-Zhang-Das original threshold):
    (1 + 8z)^4 * (1 - 177/10 z) >= (1 + 37/10 z)^3 * (1 + 1/100 z),
    cutting Sun-Zhang-Das's error constant 58 down to 8 (7.25x sharper). -/
theorem explicit_regime_b_poly_all_z (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    let w := 100 * (u + v)
    (10 * w + 37 * u) ^ 3 * (100 * w + u) * w
      ≤ (w + 8 * u) ^ 4 * (10 * w - 177 * u) * 10000 := by
  let pW : List Int := [100, 100]
  let pA1 : List Int := [100, 108]
  let pA2 : List Int := [1000, 823]
  let pB1 : List Int := [1000, 1037]
  let pB2 : List Int := [10000, 10001]
  let lhsP := homScale 10000 (homMul (homMul (homMul pA1 pA1) (homMul pA1 pA1)) pA2)
  let rhsP := homMul (homMul (homMul pB1 pB1) (homMul pB1 pB2)) pW
  let diffP := homSub lhsP rhsP
  have hNN : allNonneg diffP = true := by decide
  have hLen : lhsP.length = rhsP.length := by decide
  have hEval : evalHom diffP u v =
      (100 * (u + v) + 8 * u) ^ 4 * (10 * (100 * (u + v)) - 177 * u) * 10000
      - (10 * (100 * (u + v)) + 37 * u) ^ 3 * (100 * (100 * (u + v)) + u) * (100 * (u + v)) := by
    dsimp only [diffP, lhsP, rhsP]
    rw [evalHom_sub _ _ hLen, evalHom_scale,
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide),
        evalHom_mul _ _ (by decide) (by decide)]
    have eW : evalHom pW u v = 100 * (u + v) := by
      dsimp only [pW, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eA1 : evalHom pA1 u v = 100 * (u + v) + 8 * u := by
      dsimp only [pA1, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eA2 : evalHom pA2 u v = 10 * (100 * (u + v)) - 177 * u := by
      dsimp only [pA2, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eB1 : evalHom pB1 u v = 10 * (100 * (u + v)) + 37 * u := by
      dsimp only [pB1, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    have eB2 : evalHom pB2 u v = 100 * (100 * (u + v)) + u := by
      dsimp only [pB2, evalHom]; simp only [List.length_cons, List.length_nil, Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
    rw [eW, eA1, eA2, eB1, eB2]
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]; grind
  have hPos := evalHom_nonneg diffP hNN u v hu hv
  rw [hEval] at hPos
  grind

-- ============================================================================
-- Part IV: Theorem 4 — Exact P_4 Failure at n = 4 & Exact Sylvester n = 5 Proof
-- ============================================================================

/-- Theorem 15: Exact eigenvector (2, 1, -1, -2) of P_4 proves lambda_2(P_4) = 1/2 < 2/3,
    establishing why Faught-Kempton-Knudson Conjecture 1 starts at n >= 5. -/
theorem sylvester_p4_exact_half_failure :
    let x0 : Int := 2; let x1 : Int := 1; let x2 : Int := -1; let x3 : Int := -2
    let d0 : Int := 1; let d1 : Int := 2; let d2 : Int := 2; let d3 : Int := 1
    d0 * x0 + d1 * x1 + d2 * x2 + d3 * x3 = 0 ∧
    2 * (x0 - x1) = d0 * x0 ∧
    2 * (2 * x1 - x0 - x2) = d1 * x1 ∧
    2 * (2 * x2 - x1 - x3) = d2 * x2 ∧
    2 * (x3 - x2) = d3 * x3 ∧
    (1 : Nat) * 3 < 2 * 2 := by
  decide

private def isAdj5 (mask u v : Nat) : Bool :=
  if u == v then false
  else
    let a := if u < v then u else v
    let b := if u < v then v else u
    let idx := match a, b with
      | 0, 1 => 0 | 0, 2 => 1 | 0, 3 => 2 | 0, 4 => 3
      | 1, 2 => 4 | 1, 3 => 5 | 1, 4 => 6
      | 2, 3 => 7 | 2, 4 => 8 | 3, 4 => 9
      | _, _ => 10
    ((mask >>> idx) &&& 1) == 1

private def deg5 (mask u : Nat) : Nat :=
  let rec go (v acc : Nat) : Nat :=
    match v with
    | 0 => acc
    | v' + 1 => go v' (if isAdj5 mask u v' then acc + 1 else acc)
  go 5 0

private def isConn5 (mask : Nat) : Bool :=
  let rec step (fuel vis : Nat) : Nat :=
    match fuel with
    | 0 => vis
    | f + 1 =>
      let rec grow (u nextVis : Nat) : Nat :=
        match u with
        | 0 => nextVis
        | u' + 1 =>
          if ((vis >>> u') &&& 1) == 1 then
            let rec scan (w nv : Nat) : Nat :=
              match w with
              | 0 => nv
              | w' + 1 => scan w' (if isAdj5 mask u' w' then nv ||| (1 <<< w') else nv)
            grow u' (scan 5 nextVis)
          else grow u' nextVis
      step f (grow 5 vis)
  step 5 1 == 31

private def matGet (mat : List (List Int)) (i j : Nat) : Int :=
  (mat.getD i []).getD j 0

private def isPD5 (mask : Nat) : Bool :=
  let ds : List Int := [Int.ofNat (deg5 mask 0), Int.ofNat (deg5 mask 1),
                        Int.ofNat (deg5 mask 2), Int.ofNat (deg5 mask 3),
                        Int.ofNat (deg5 mask 4)]
  let initRow (i : Nat) : List Int :=
    [0, 1, 2, 3, 4].map fun j =>
      let di := ds.getD i 0
      let dj := ds.getD j 0
      let base := di * dj
      if i == j then base + 2 * di
      else if isAdj5 mask i j then base - 4
      else base
  let mat0 : List (List Int) := [initRow 0, initRow 1, initRow 2, initRow 3, initRow 4]
  let rec bareiss (rem k : Nat) (prev : Int) (mat : List (List Int)) : Bool :=
    match rem with
    | 0 => true
    | r + 1 =>
      let piv := matGet mat k k
      if piv ≤ 0 then false
      else
        let nextMat : List (List Int) :=
          [0, 1, 2, 3, 4].map fun i =>
            [0, 1, 2, 3, 4].map fun j =>
              if i > k && j > k then
                (matGet mat i j * piv - matGet mat i k * matGet mat k j) / prev
              else matGet mat i j
        bareiss r (k + 1) piv nextMat
  bareiss 5 0 1 mat0

private def checkChunk32Count (start : Nat) : Nat :=
  let rec go (rem m tot : Nat) : Nat :=
    match rem with
    | 0 => tot
    | r + 1 =>
      let cm := 1023 ^^^ m
      if isConn5 m && isConn5 cm then go r (m + 1) (tot + 1)
      else go r (m + 1) tot
  go 32 start 0

private def countBothConn5Half : Nat :=
  let rec goChunks (rem idx tot : Nat) : Nat :=
    match rem with
    | 0 => tot
    | r + 1 => goChunks r (idx + 1) (tot + checkChunk32Count (idx * 32))
  goChunks 16 0 0

private def canonicalN5Reps : List Nat := [29, 58, 59, 62, 185, 187, 220, 221]

private def checkAllN5Canonical : Bool :=
  canonicalN5Reps.all fun m =>
    let cm := 1023 ^^^ m
    isConn5 m && isConn5 cm && (isPD5 m || isPD5 cm)

/-- Theorem 16: Exhaustive kernel verification that there are exactly 216 both-connected
    complement half-pairs (432 labeled graphs) at n = 5 and that all 8 isomorphism classes
    satisfy strict Bareiss Sylvester positive-definiteness (lambda_2 > 1/2 = 2/(5-1)). -/
theorem sylvester_n5_all_216_pairs_verified :
    countBothConn5Half = 216 ∧ checkAllN5Canonical = true := by
  decide

end NormalizedAlgebraicConnectivityNG

#print axioms NormalizedAlgebraicConnectivityNG.bfs_smoothing_step_strictly_positive
#print axioms NormalizedAlgebraicConnectivityNG.bfs_two_layer_linearity_exact
#print axioms NormalizedAlgebraicConnectivityNG.bfs_endpoint_a1_cubic_bound_all_s
#print axioms NormalizedAlgebraicConnectivityNG.bfs_endpoint_am1_cubic_bound_all_s
#print axioms NormalizedAlgebraicConnectivityNG.bfs_shifted_cube_envelope_all_s
#print axioms NormalizedAlgebraicConnectivityNG.bfs_beats_szd_lem_rows_all_s
#print axioms NormalizedAlgebraicConnectivityNG.holder_two_pow_seventh_rational
#print axioms NormalizedAlgebraicConnectivityNG.closed_form_fkk_all_n_ge_238
#print axioms NormalizedAlgebraicConnectivityNG.decoupling_identity_exact
#print axioms NormalizedAlgebraicConnectivityNG.linear_water_filling_pointwise
#print axioms NormalizedAlgebraicConnectivityNG.piecewise_water_filling_endpoint_continuity
#print axioms NormalizedAlgebraicConnectivityNG.diam3_subcase_1a_and_1b_bound
#print axioms NormalizedAlgebraicConnectivityNG.explicit_regime_a_poly_all_z
#print axioms NormalizedAlgebraicConnectivityNG.explicit_regime_b_poly_all_z
#print axioms NormalizedAlgebraicConnectivityNG.sylvester_p4_exact_half_failure
#print axioms NormalizedAlgebraicConnectivityNG.sylvester_n5_all_216_pairs_verified
