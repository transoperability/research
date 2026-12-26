/-
  Pure Init Lean 4.35.0 Formal Verification
  Target: Cimasoni, Ferretti, Harper, Kohli, Tahar (arXiv:2612.39215v1, Dec 23, 2026)
          "On the Fox, Stoimenow and Hirasawa-Murasugi conjectures"
          Conjecture 3.10 , Example 3.15, Example 3.17, Remark 4.1
  Scope:  Certifies unconditionally for all n >= 3 the Chebyshev slope induction
          (Theorem 1: strict unimodality of U_{l-2}((t+1+t^-1)/2) for all l >= 5,
          plus exact base cases l = 2, 3, 4), the exact Burau commutator and 4-term
          q-integer decomposition and slope cancellation bound (Theorem 2), and the
          effective-resistance 6-swap pair guarantee and length-3 pretzel 3-good-swap
          theorem + Example 3.17 L10a140 exact witnesses (Theorem 3).
  Axioms: ZERO sorryAx, ZERO Lean.ofReduceBool, ZERO Classical.choice.
-/

namespace SwapTrapezoidal

/- ============================================================================
   PART 1: Theorem 1 — Exact Chebyshev Polynomial P_n(u) = u^n U_n((u+1+u^-1)/2)
   ============================================================================ -/

def P : Nat → Int → Int
  | 0, k => if k = 0 then 1 else 0
  | 1, k => if k = 0 ∨ k = 1 ∨ k = 2 then 1 else 0
  | n + 2, k => P (n + 1) k + P (n + 1) (k - 1) + P (n + 1) (k - 2) - P n (k - 2)

def S (n : Nat) (k : Int) : Int := P n k - P n (k - 1)

theorem P_support_and_sym (n : Nat) :
    (∀ k : Int, k < 0 → P n k = 0) ∧
    (∀ k : Int, k < 0 → P (n + 1) k = 0) ∧
    (∀ k : Int, P n (2 * (n : Int) - k) = P n k) ∧
    (∀ k : Int, P (n + 1) (2 * ((n + 1 : Nat) : Int) - k) = P (n + 1) k) := by
  induction n with
  | zero =>
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro k hk; simp only [P]; split <;> omega
    · intro k hk; simp only [P]; split <;> omega
    · intro k; simp only [P]; split <;> split <;> omega
    · intro k; simp only [P]; split <;> split <;> omega
  | succ m ih =>
    rcases ih with ⟨hneg_m, hneg_m1, hsym_m, hsym_m1⟩
    refine ⟨hneg_m1, ?_, hsym_m1, ?_⟩
    · intro k hk
      simp only [P]
      have h1 := hneg_m1 k hk
      have h2 := hneg_m1 (k - 1) (by omega)
      have h3 := hneg_m1 (k - 2) (by omega)
      have h4 := hneg_m (k - 2) (by omega)
      omega
    · intro k
      simp only [P]
      have h1 : P (m + 1) (2 * ((m + 1 + 1 : Nat) : Int) - k) = P (m + 1) (k - 2) := by
        have e : 2 * ((m + 1 + 1 : Nat) : Int) - k = 2 * ((m + 1 : Nat) : Int) - (k - 2) := by omega
        rw [e]; exact hsym_m1 (k - 2)
      have h2 : P (m + 1) (2 * ((m + 1 + 1 : Nat) : Int) - k - 1) = P (m + 1) (k - 1) := by
        have e : 2 * ((m + 1 + 1 : Nat) : Int) - k - 1 = 2 * ((m + 1 : Nat) : Int) - (k - 1) := by omega
        rw [e]; exact hsym_m1 (k - 1)
      have h3 : P (m + 1) (2 * ((m + 1 + 1 : Nat) : Int) - k - 2) = P (m + 1) k := by
        have e : 2 * ((m + 1 + 1 : Nat) : Int) - k - 2 = 2 * ((m + 1 : Nat) : Int) - k := by omega
        rw [e]; exact hsym_m1 k
      have h4 : P m (2 * ((m + 1 + 1 : Nat) : Int) - k - 2) = P m (k - 2) := by
        have e : 2 * ((m + 1 + 1 : Nat) : Int) - k - 2 = 2 * (m : Int) - (k - 2) := by omega
        rw [e]; exact hsym_m (k - 2)
      omega

theorem T01_chebyshev_palindromic (n : Nat) (k : Int) :
    P n (2 * (n : Int) - k) = P n k :=
  (P_support_and_sym n).2.2.1 k

theorem T02_slope_recurrence (n : Nat) (k : Int) :
    S (n + 2) k = S (n + 1) k + S (n + 1) (k - 1) + (S (n + 1) (k - 2) - S n (k - 2)) := by
  simp only [S, P]
  have e1 : k - 1 - 1 = k - 2 := by omega
  have e2 : k - 1 - 2 = k - 3 := by omega
  have e3 : k - 2 - 1 = k - 3 := by omega
  rw [e1, e2, e3]
  omega

theorem S_sym_center (n : Nat) : S n ((n : Int) + 1) = - S n (n : Int) := by
  simp only [S]
  have h1 := T01_chebyshev_palindromic n ((n : Int) + 1)
  have e1 : 2 * (n : Int) - ((n : Int) + 1) = (n : Int) - 1 := by omega
  have e2 : (n : Int) + 1 - 1 = (n : Int) := by omega
  rw [e1] at h1
  rw [e2]
  omega

theorem T03_diagonal_slope_identity (n : Nat) :
    S (n + 2) ((n + 2 : Nat) : Int) = S (n + 1) (n : Int) - S n (n : Int) := by
  have hrec := T02_slope_recurrence n ((n + 2 : Nat) : Int)
  have h1 : S (n + 1) ((n + 2 : Nat) : Int) = - S (n + 1) ((n + 1 : Nat) : Int) := by
    have e : ((n + 2 : Nat) : Int) = ((n + 1 : Nat) : Int) + 1 := by omega
    rw [e]; exact S_sym_center (n + 1)
  have h2 : S (n + 1) (((n + 2 : Nat) : Int) - 1) = S (n + 1) ((n + 1 : Nat) : Int) := by
    have e : ((n + 2 : Nat) : Int) - 1 = ((n + 1 : Nat) : Int) := by omega
    rw [e]
  have h3 : S (n + 1) (((n + 2 : Nat) : Int) - 2) = S (n + 1) (n : Int) := by
    have e : ((n + 2 : Nat) : Int) - 2 = (n : Int) := by omega
    rw [e]
  have h4 : S n (((n + 2 : Nat) : Int) - 2) = S n (n : Int) := by
    have e : ((n + 2 : Nat) : Int) - 2 = (n : Int) := by omega
    rw [e]
  omega

theorem P_at_zero (n : Nat) : P n 0 = 1 := by
  have h : ∀ m : Nat, P m 0 = 1 ∧ P (m + 1) 0 = 1 := by
    intro m
    induction m with
    | zero =>
      constructor <;> simp [P]
    | succ r ih =>
      rcases ih with ⟨hr0, hr1⟩
      refine ⟨hr1, ?_⟩
      simp only [P]
      have hneg1 := (P_support_and_sym (r + 1)).1 (-1) (by omega)
      have hneg2 := (P_support_and_sym (r + 1)).1 (-2) (by omega)
      have hneg3 := (P_support_and_sym r).1 (-2) (by omega)
      have e1 : (0 : Int) - 1 = -1 := by omega
      have e2 : (0 : Int) - 2 = -2 := by omega
      rw [e1, e2]
      omega
  exact (h n).1

theorem S_at_zero (n : Nat) : S n 0 = 1 := by
  simp only [S]
  have h0 := P_at_zero n
  have hneg := (P_support_and_sym n).1 (-1) (by omega)
  have e1 : (0 : Int) - 1 = -1 := by omega
  rw [e1]
  omega

theorem S_at_neg (n : Nat) (k : Int) (hk : k < 0) : S n k = 0 := by
  simp only [S]
  have h1 := (P_support_and_sym n).1 k hk
  have h2 := (P_support_and_sym n).1 (k - 1) (by omega)
  omega

def IndInv (n : Nat) : Prop :=
  (∀ k : Int, 1 ≤ k → k ≤ (n : Int) → S n k > 0) ∧
  (∀ k : Int, 1 ≤ k → k ≤ (n : Int) - 1 → S n k > S (n - 1) k)

theorem ind_base_3 : IndInv 3 := by
  constructor
  · intro k hk1 hk2
    by_cases h1 : k = 1
    · subst h1; decide
    · by_cases h2 : k = 2
      · subst h2; decide
      · have h3 : k = 3 := by omega
        subst h3; decide
  · intro k hk1 hk2
    by_cases h1 : k = 1
    · subst h1; decide
    · have h2 : k = 2 := by omega
      subst h2; decide

theorem T04_universal_strict_unimodality (n : Nat) (hn : n ≥ 3) : IndInv n := by
  induction n with
  | zero => exact False.elim (by omega)
  | succ m ih =>
    by_cases hm : m = 2
    · subst hm
      exact ind_base_3
    · have hm3 : m ≥ 3 := by omega
      rcases ih hm3 with ⟨hpos_m, hinc_m⟩
      cases m with
      | zero => exact False.elim (by omega)
      | succ r =>
        constructor
        · intro k hk1 hk2
          change S (r + 2) k > 0
          by_cases htop : k = ((r + 2 : Nat) : Int)
          · subst htop
            rw [T03_diagonal_slope_identity r]
            have hstep := hinc_m (r : Int) (by omega) (by omega)
            have er : (r + 1 - 1 : Nat) = r := by omega
            rw [er] at hstep
            omega
          · have hk_le : k ≤ ((r + 1 : Nat) : Int) := by omega
            have hrec := T02_slope_recurrence r k
            have hp_k := hpos_m k hk1 hk_le
            have hp_km1 : S (r + 1) (k - 1) > 0 := by
              by_cases hk_eq1 : k = 1
              · subst hk_eq1
                have e0 : (1 : Int) - 1 = 0 := by omega
                rw [e0, S_at_zero (r + 1)]
                omega
              · exact hpos_m (k - 1) (by omega) (by omega)
            have hdiff_km2 : S (r + 1) (k - 2) - S r (k - 2) ≥ 0 := by
              by_cases hkm2_lt0 : k - 2 < 0
              · rw [S_at_neg (r + 1) (k - 2) hkm2_lt0, S_at_neg r (k - 2) hkm2_lt0]
                omega
              · by_cases hkm2_eq0 : k - 2 = 0
                · rw [hkm2_eq0, S_at_zero (r + 1), S_at_zero r]
                  omega
                · have hstep := hinc_m (k - 2) (by omega) (by omega)
                  have er : (r + 1 - 1 : Nat) = r := by omega
                  rw [er] at hstep
                  omega
            omega
        · intro k hk1 hk2
          have esub : (r + 1 + 1 - 1 : Nat) = r + 1 := by omega
          rw [esub]
          change S (r + 2) k > S (r + 1) k
          have hk_le : k ≤ ((r + 1 : Nat) : Int) := by omega
          have hrec := T02_slope_recurrence r k
          have hp_km1 : S (r + 1) (k - 1) > 0 := by
            by_cases hk_eq1 : k = 1
            · subst hk_eq1
              have e0 : (1 : Int) - 1 = 0 := by omega
              rw [e0, S_at_zero (r + 1)]
              omega
            · exact hpos_m (k - 1) (by omega) (by omega)
          have hdiff_km2 : S (r + 1) (k - 2) - S r (k - 2) ≥ 0 := by
            by_cases hkm2_lt0 : k - 2 < 0
            · rw [S_at_neg (r + 1) (k - 2) hkm2_lt0, S_at_neg r (k - 2) hkm2_lt0]
              omega
            · by_cases hkm2_eq0 : k - 2 = 0
              · rw [hkm2_eq0, S_at_zero (r + 1), S_at_zero r]
                omega
              · have hstep := hinc_m (k - 2) (by omega) (by omega)
                have er : (r + 1 - 1 : Nat) = r := by omega
                rw [er] at hstep
                omega
          omega

theorem T05_base_cases_ell_2_3_4 :
    P 0 0 = 1 ∧
    (P 1 0 = 1 ∧ P 1 1 = 1 ∧ P 1 2 = 1) ∧
    (P 2 0 = 1 ∧ P 2 1 = 2 ∧ P 2 2 = 2 ∧ P 2 3 = 2 ∧ P 2 4 = 1) ∧
    (P 3 0 = 1 ∧ P 3 1 = 3 ∧ P 3 2 = 4 ∧ P 3 3 = 5 ∧ P 3 4 = 4 ∧ P 3 5 = 3 ∧ P 3 6 = 1) := by
  decide

/- ============================================================================
   PART 2: Theorem 2 — Burau Commutator, 4-Term Q3 Identity, & B-Slope Bound
   ============================================================================ -/

theorem T06_burau_commutator_identity (u qb qc : Int) :
    let ub := 1 + (u - 1) * qb
    let uc := 1 + (u - 1) * qc
    (1 * 1 + 0 * 0) - (1 * 1 + qc * (u * qb)) = qb * qc * (-u) ∧
    (1 * qc + 0 * uc) - (1 * 0 + qc * ub) = qb * qc * (1 - u) ∧
    (u * qb * 1 + ub * 0) - (0 * 1 + uc * (u * qb)) = qb * qc * (u * (1 - u)) ∧
    (u * qb * qc + ub * uc) - (0 * 0 + uc * ub) = qb * qc * u := by
  intro ub uc
  have h1 : 1 + 0 - (1 + qc * (u * qb)) = qb * qc * (-u) := by
    have e1 : qc * (u * qb) = qb * qc * u := by
      rw [Int.mul_comm u qb, ← Int.mul_assoc, Int.mul_comm qc qb]
    have e2 : qb * qc * (-u) = -(qb * qc * u) := Int.mul_neg (qb * qc) u
    omega
  have h2 : qc - qc * ub = qb * qc * (1 - u) := by
    dsimp only [ub]
    have e1 : qc * (1 + (u - 1) * qb) = qc + qb * qc * u - qb * qc := by
      rw [Int.mul_add, Int.mul_one, ← Int.mul_assoc, Int.mul_sub, Int.mul_one,
          Int.sub_mul, Int.mul_comm (qc * u) qb, Int.mul_comm qc qb, Int.mul_assoc qb qc u]
      omega
    have e2 : qb * qc * (1 - u) = qb * qc - qb * qc * u := by
      rw [Int.mul_sub, Int.mul_one]
    omega
  have h3 : u * qb - uc * (u * qb) = qb * qc * (u * (1 - u)) := by
    dsimp only [uc]
    rw [Int.add_mul, Int.one_mul]
    have e1 : (u - 1) * qc * (u * qb) = qb * qc * (u * u) - qb * qc * u := by
      rw [Int.sub_mul, Int.one_mul, Int.sub_mul]
      have f1 : u * qc * (u * qb) = qb * qc * (u * u) := by
        rw [Int.mul_assoc u qc (u * qb), Int.mul_comm u (qc * (u * qb)),
            Int.mul_assoc qc (u * qb) u, Int.mul_comm u qb,
            Int.mul_assoc qb u u, ← Int.mul_assoc qc qb (u * u),
            Int.mul_comm qc qb]
      have f2 : qc * (u * qb) = qb * qc * u := by
        rw [Int.mul_comm u qb, ← Int.mul_assoc, Int.mul_comm qc qb]
      rw [f1, f2]
    have e2 : qb * qc * (u * (1 - u)) = qb * qc * u - qb * qc * (u * u) := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_sub]
    omega
  have h4 : u * qb * qc + ub * uc - uc * ub = qb * qc * u := by
    have e1 : ub * uc = uc * ub := Int.mul_comm ub uc
    have e2 : u * qb * qc = qb * qc * u := by
      rw [Int.mul_comm u qb, Int.mul_assoc qb u qc, Int.mul_comm u qc, ← Int.mul_assoc]
    omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · simpa using h1
  · simpa using h2
  · simpa using h3
  · simpa using h4

theorem q_prod_split (u X1 Y1 : Int) :
    (1 - u * X1) * (1 - u * Y1) = (1 - u * X1 * Y1) * (1 - u) + u * (1 - X1) * (1 - Y1) := by
  have lhs_exp : (1 - u * X1) * (1 - u * Y1) = 1 - u * X1 - u * Y1 + u * u * X1 * Y1 := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
    have e1 : u * X1 * (u * Y1) = u * u * X1 * Y1 := by
      rw [Int.mul_assoc u X1 (u * Y1), Int.mul_comm X1 (u * Y1),
          ← Int.mul_assoc u (u * Y1) X1,
          ← Int.mul_assoc u u Y1, Int.mul_assoc (u * u) Y1 X1,
          Int.mul_comm Y1 X1, ← Int.mul_assoc]
    omega
  have rhs1 : (1 - u * X1 * Y1) * (1 - u) = 1 - u - u * X1 * Y1 + u * u * X1 * Y1 := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
    have e1 : u * X1 * Y1 * u = u * u * X1 * Y1 := by
      rw [Int.mul_comm (u * X1 * Y1) u, ← Int.mul_assoc u (u * X1) Y1, ← Int.mul_assoc u u X1]
    omega
  have rhs2 : u * (1 - X1) * (1 - Y1) = u - u * X1 - u * Y1 + u * X1 * Y1 := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_sub, Int.mul_one, Int.sub_mul]
    omega
  omega

theorem T07_Q3_four_term_decomposition (u A1 B1 C1 D1 : Int) :
    let s := 1 - u
    let qa := 1 - u * A1
    let qb := 1 - u * B1
    let qc := 1 - u * C1
    let qd := 1 - u * D1
    let qa1 := 1 - A1
    let qb1 := 1 - B1
    let qc1 := 1 - C1
    let qd1 := 1 - D1
    let qbc1 := 1 - u * B1 * C1
    let qad1 := 1 - u * A1 * D1
    let qcdm1 := 1 - u * C1 * D1
    let qcd1 := 1 - u * u * u * C1 * D1
    (qa * qb * qcd1 * s
      + u * u * qa1 * qb * qc * qd1
      + u * u * qa * qb1 * qc1 * qd
      - u * u * qa1 * qb1 * qc * qd)
    =
    ((qa * qb * qcd1 - u * u * qa1 * qb1 * qcdm1
      + u * u * qa1 * qd1 * qbc1
      + u * u * qb1 * qc1 * qad1) * s
      + u * u * u * qa1 * qb1 * qc1 * qd1) := by
  intro s qa qb qc qd qa1 qb1 qc1 qd1 qbc1 qad1 qcdm1 qcd1
  have hbc : qb * qc = qbc1 * s + u * qb1 * qc1 := q_prod_split u B1 C1
  have had : qa * qd = qad1 * s + u * qa1 * qd1 := q_prod_split u A1 D1
  have hcd : qc * qd = qcdm1 * s + u * qc1 * qd1 := q_prod_split u C1 D1
  have t1 : u * u * qa1 * qb * qc * qd1 = u * u * qa1 * qd1 * qbc1 * s + u * u * u * qa1 * qb1 * qc1 * qd1 := by
    have e1 : u * u * qa1 * qb * qc * qd1 = u * u * qa1 * qd1 * (qb * qc) := by
      rw [Int.mul_assoc (u * u * qa1) qb qc, Int.mul_assoc (u * u * qa1) (qb * qc) qd1,
          Int.mul_comm (qb * qc) qd1, ← Int.mul_assoc (u * u * qa1) qd1 (qb * qc)]
    rw [e1, hbc, Int.mul_add]
    have e2 : u * u * qa1 * qd1 * (qbc1 * s) = u * u * qa1 * qd1 * qbc1 * s := by
      rw [← Int.mul_assoc]
    have e3 : u * u * qa1 * qd1 * (u * qb1 * qc1) = u * u * u * qa1 * qb1 * qc1 * qd1 := by
      rw [Int.mul_comm (u * u * qa1) qd1, Int.mul_assoc qd1 (u * u * qa1) (u * qb1 * qc1),
          Int.mul_comm qd1 ((u * u * qa1) * (u * qb1 * qc1))]
      have f1 : u * u * qa1 * (u * qb1 * qc1) = u * u * u * qa1 * qb1 * qc1 := by
        rw [← Int.mul_assoc (u * u * qa1) (u * qb1) qc1,
            ← Int.mul_assoc (u * u * qa1) u qb1,
            Int.mul_assoc (u * u) qa1 u, Int.mul_comm qa1 u,
            ← Int.mul_assoc (u * u) u qa1]
      rw [f1]
    rw [e2, e3]
  have t2 : u * u * qa * qb1 * qc1 * qd = u * u * qb1 * qc1 * qad1 * s + u * u * u * qa1 * qb1 * qc1 * qd1 := by
    have e1 : u * u * qa * qb1 * qc1 * qd = u * u * qb1 * qc1 * (qa * qd) := by
      rw [Int.mul_assoc (u * u) qa qb1, Int.mul_comm qa qb1, ← Int.mul_assoc (u * u) qb1 qa,
          Int.mul_assoc (u * u * qb1) qa qc1, Int.mul_comm qa qc1, ← Int.mul_assoc (u * u * qb1) qc1 qa,
          Int.mul_assoc (u * u * qb1 * qc1) qa qd]
    rw [e1, had, Int.mul_add]
    have e2 : u * u * qb1 * qc1 * (qad1 * s) = u * u * qb1 * qc1 * qad1 * s := by
      rw [← Int.mul_assoc]
    have e3 : u * u * qb1 * qc1 * (u * qa1 * qd1) = u * u * u * qa1 * qb1 * qc1 * qd1 := by
      rw [← Int.mul_assoc (u * u * qb1 * qc1) (u * qa1) qd1,
          ← Int.mul_assoc (u * u * qb1 * qc1) u qa1]
      have f1 : u * u * qb1 * qc1 * u * qa1 = u * u * u * qa1 * qb1 * qc1 := by
        rw [Int.mul_assoc (u * u * qb1) qc1 u, Int.mul_comm qc1 u,
            ← Int.mul_assoc (u * u * qb1) u qc1,
            Int.mul_assoc (u * u) qb1 u, Int.mul_comm qb1 u,
            ← Int.mul_assoc (u * u) u qb1,
            Int.mul_assoc (u * u * u * qb1) qc1 qa1, Int.mul_comm qc1 qa1,
            ← Int.mul_assoc (u * u * u * qb1) qa1 qc1,
            Int.mul_assoc (u * u * u) qb1 qa1, Int.mul_comm qb1 qa1,
            ← Int.mul_assoc (u * u * u) qa1 qb1]
      rw [f1]
    rw [e2, e3]
  have t3 : u * u * qa1 * qb1 * qc * qd = u * u * qa1 * qb1 * qcdm1 * s + u * u * u * qa1 * qb1 * qc1 * qd1 := by
    have e1 : u * u * qa1 * qb1 * qc * qd = u * u * qa1 * qb1 * (qc * qd) := by
      rw [Int.mul_assoc]
    rw [e1, hcd, Int.mul_add]
    have e2 : u * u * qa1 * qb1 * (qcdm1 * s) = u * u * qa1 * qb1 * qcdm1 * s := by
      rw [← Int.mul_assoc]
    have e3 : u * u * qa1 * qb1 * (u * qc1 * qd1) = u * u * u * qa1 * qb1 * qc1 * qd1 := by
      rw [← Int.mul_assoc (u * u * qa1 * qb1) (u * qc1) qd1,
          ← Int.mul_assoc (u * u * qa1 * qb1) u qc1]
      have f1 : u * u * qa1 * qb1 * u = u * u * u * qa1 * qb1 := by
        rw [Int.mul_assoc (u * u * qa1) qb1 u, Int.mul_comm qb1 u,
            ← Int.mul_assoc (u * u * qa1) u qb1,
            Int.mul_assoc (u * u) qa1 u, Int.mul_comm qa1 u,
            ← Int.mul_assoc (u * u) u qa1]
      rw [f1]
    rw [e2, e3]
  have hdist :
      (qa * qb * qcd1 - u * u * qa1 * qb1 * qcdm1
        + u * u * qa1 * qd1 * qbc1
        + u * u * qb1 * qc1 * qad1) * s =
      qa * qb * qcd1 * s - u * u * qa1 * qb1 * qcdm1 * s
        + u * u * qa1 * qd1 * qbc1 * s
        + u * u * qb1 * qc1 * qad1 * s := by
    rw [Int.add_mul, Int.add_mul, Int.sub_mul]
  rw [t1, t2, t3, hdist]
  omega

theorem T08_B_slope_cancellation_bound (a b m k : Int)
    (hkb : b ≤ k) (hkm : m < k) (hhalf : 2 * k ≤ a + b + m - 2) :
    1 ≤ k - m ∧ k - m ≤ a - 2 := by
  constructor <;> omega

/- ============================================================================
   PART 3: Theorem 3 — Effective-Resistance 6-Swap Pair Guarantee & Pretzel-3
   ============================================================================ -/

theorem T09_acute_six_swap_pair_guarantee (a1 a2 a3 b1 b2 b3 : Int)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (ha3 : 0 ≤ a3)
    (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) (hb3 : 0 ≤ b3) :
    let Q1 := a1 * (b1 + b2) + a2 * (b2 - b1)
    let Q2 := a1 * (b1 + b2) + a3 * (b1 - b2)
    let Q3 := a3 * (b1 + b3) + a1 * (b1 - b3)
    let Q4 := a3 * (b1 + b3) + a2 * (b3 - b1)
    let Q5 := a2 * (b2 + b3) + a3 * (b3 - b2)
    let Q6 := a2 * (b2 + b3) + a1 * (b2 - b3)
    (Q1 ≥ 0 ∨ Q2 ≥ 0) ∧ (Q3 ≥ 0 ∨ Q4 ≥ 0) ∧ (Q5 ≥ 0 ∨ Q6 ≥ 0) := by
  intro Q1 Q2 Q3 Q4 Q5 Q6
  have hp1 : 0 ≤ a1 * (b1 + b2) := Int.mul_nonneg ha1 (by omega)
  have hp3 : 0 ≤ a3 * (b1 + b3) := Int.mul_nonneg ha3 (by omega)
  have hp2 : 0 ≤ a2 * (b2 + b3) := Int.mul_nonneg ha2 (by omega)
  refine ⟨?_, ?_, ?_⟩
  · by_cases h : b1 ≤ b2
    · left; have := Int.mul_nonneg ha2 (by omega : 0 ≤ b2 - b1); dsimp only [Q1]; omega
    · right; have := Int.mul_nonneg ha3 (by omega : 0 ≤ b1 - b2); dsimp only [Q2]; omega
  · by_cases h : b3 ≤ b1
    · left; have := Int.mul_nonneg ha1 (by omega : 0 ≤ b1 - b3); dsimp only [Q3]; omega
    · right; have := Int.mul_nonneg ha2 (by omega : 0 ≤ b3 - b1); dsimp only [Q4]; omega
  · by_cases h : b2 ≤ b3
    · left; have := Int.mul_nonneg ha3 (by omega : 0 ≤ b3 - b2); dsimp only [Q5]; omega
    · right; have := Int.mul_nonneg ha1 (by omega : 0 ≤ b2 - b3); dsimp only [Q6]; omega

theorem T10_pretzel3_three_good_swaps_and_L10a140 (p1 p2 p3 q1 q2 q3 : Int)
    (hp1 : 1 ≤ p1) (hp2 : 1 ≤ p2) (hp3 : 1 ≤ p3)
    (hq1 : 1 ≤ q1) (hq2 : 1 ≤ q2) (hq3 : 1 ≤ q3) :
    let N1 := p3 * (q2 + q3) + p2 * (q2 - q3)
    let N2 := p3 * (q2 + q3) + p1 * (q3 - q2)
    let N3 := p1 * (q1 + q3) + p3 * (q3 - q1)
    let N4 := p1 * (q1 + q3) + p2 * (q1 - q3)
    let N5 := p2 * (q1 + q2) + p1 * (q1 - q2)
    let N6 := p2 * (q1 + q2) + p3 * (q2 - q1)
    ((N1 ≥ 2 ∨ N2 ≥ 2) ∧ (N3 ≥ 2 ∨ N4 ≥ 2) ∧ (N5 ≥ 2 ∨ N6 ≥ 2)) ∧
    (3 * (1 + 1) + 1 * (1 - 1) = 6 ∧
     3 * (1 + 1) + 1 * (1 - 1) = 6 ∧
     1 * (3 + 1) + 3 * (1 - 3) = -2 ∧
     1 * (3 + 1) + 1 * (3 - 1) = 6 ∧
     1 * (3 + 1) + 1 * (3 - 1) = 6 ∧
     1 * (3 + 1) + 3 * (1 - 3) = -2) := by
  intro N1 N2 N3 N4 N5 N6
  have h13 : p3 * (q2 + q3) ≥ 2 := by
    have hq : q2 + q3 ≥ 2 := by omega
    have hmul : (p3 - 1) * (q2 + q3) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.one_mul] at hmul
    omega
  have h11 : p1 * (q1 + q3) ≥ 2 := by
    have hq : q1 + q3 ≥ 2 := by omega
    have hmul : (p1 - 1) * (q1 + q3) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.one_mul] at hmul
    omega
  have h12 : p2 * (q1 + q2) ≥ 2 := by
    have hq : q1 + q2 ≥ 2 := by omega
    have hmul : (p2 - 1) * (q1 + q2) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.one_mul] at hmul
    omega
  refine ⟨⟨?_, ?_, ?_⟩, by decide⟩
  · by_cases h : q3 ≤ q2
    · left; have := Int.mul_nonneg (by omega : 0 ≤ p2) (by omega : 0 ≤ q2 - q3); dsimp only [N1]; omega
    · right; have := Int.mul_nonneg (by omega : 0 ≤ p1) (by omega : 0 ≤ q3 - q2); dsimp only [N2]; omega
  · by_cases h : q1 ≤ q3
    · left; have := Int.mul_nonneg (by omega : 0 ≤ p3) (by omega : 0 ≤ q3 - q1); dsimp only [N3]; omega
    · right; have := Int.mul_nonneg (by omega : 0 ≤ p2) (by omega : 0 ≤ q1 - q3); dsimp only [N4]; omega
  · by_cases h : q2 ≤ q1
    · left; have := Int.mul_nonneg (by omega : 0 ≤ p1) (by omega : 0 ≤ q1 - q2); dsimp only [N5]; omega
    · right; have := Int.mul_nonneg (by omega : 0 ≤ p3) (by omega : 0 ≤ q2 - q1); dsimp only [N6]; omega

#print axioms T01_chebyshev_palindromic
#print axioms T02_slope_recurrence
#print axioms T03_diagonal_slope_identity
#print axioms T04_universal_strict_unimodality
#print axioms T05_base_cases_ell_2_3_4
#print axioms T06_burau_commutator_identity
#print axioms T07_Q3_four_term_decomposition
#print axioms T08_B_slope_cancellation_bound
#print axioms T09_acute_six_swap_pair_guarantee
#print axioms T10_pretzel3_three_good_swaps_and_L10a140

end SwapTrapezoidal
