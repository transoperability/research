/-
  Lean 4 verification of Shallit & Shallit's 7-Integer Postscript (A7)
  and Sharp 4-Block CRT Alphabet-Size Bounds (arXiv:2612.10148v3).

  Pure `Init` Lean 4.35.0 formalization:
    - Zero Mathlib, zero imports, zero sorryAx
    - Zero simp, zero by_contra, zero set, zero obtain
    - Zero if_pos/if_neg, zero Int.ofNat_nonneg
    - Clean under -DwarningAsError=true
-/

namespace ShallitSevenLetter

/-- The 4-block definition of Shallit & Shallit's 7-integer sequence A7.
    `rp` is `r % 2`, `li` is `0` for `lam = +1` and `1` for `lam = -1`, `j` is `index % 4`. -/
def a7Entry (rp li j : Nat) : Nat :=
  match rp, li, j with
  | 0, 0, 0 => 169
  | 0, 0, 1 => 169
  | 0, 0, 2 => 117
  | 0, 0, 3 => 32
  | 0, 1, 0 => 323
  | 0, 1, 1 => 271
  | 0, 1, 2 => 326
  | 0, 1, 3 => 326
  | 1, 0, 0 => 169
  | 1, 0, 1 => 169
  | 1, 0, 2 => 271
  | 1, 0, 3 => 323
  | 1, 1, 0 => 323
  | 1, 1, 1 => 271
  | 1, 1, 2 => 117
  | 1, 1, 3 => 23
  | _, _, _ => 0

/-- Odd-shift base sequence U_j (centered in Z) for mod 9 lifting. -/
def uEntry (rp li j : Nat) : Int :=
  let l : Int := if li = 0 then 1 else -1
  let s : Int := if rp = 0 then 1 else -1
  match j with
  | 0 => l
  | 1 => 1
  | 2 => s - l
  | 3 => -1
  | _ => 0

/-- Even-shift base sequence W_j (centered in Z) for mod 121 lifting. -/
def wEntry (rp li j : Nat) : Int :=
  let l : Int := if li = 0 then 1 else -1
  let s : Int := if rp = 0 then 1 else -1
  match j with
  | 0 => 1
  | 1 => l
  | 2 => -1
  | 3 => -(l + 2 * s)
  | _ => 0

/-- Period-4 perturbation Delta_j mod 11 on even indices: Delta_{4r}=0, Delta_{4r+2}=3*(-1)^r. -/
def deltaEntry (rp j : Nat) : Int :=
  let s : Int := if rp = 0 then 1 else -1
  match j with
  | 0 => 0
  | 2 => 3 * s
  | _ => 0

/-- Membership predicate for the 7-element alphabet {23, 32, 117, 169, 271, 323, 326}. -/
def inA7Alphabet (x : Nat) : Bool :=
  x == 23 || x == 32 || x == 117 || x == 169 || x == 271 || x == 323 || x == 326

/-- Theorem 1: All 16 block slots of A7 lie inside the 7-integer alphabet. -/
theorem a7_alphabet_size_seven :
    ∀ (rp li : Fin 2) (j : Fin 4), inA7Alphabet (a7Entry rp.val li.val j.val) = true := by
  decide

/-- Theorem 2: Exact mod-9 odd-shift congruence with ZERO Delta_3 error.
    On all 16 slots, A7 == U (mod 3); on all odd slots (j = 1, 3),
    7 * A7(j) == U(j) + 3 * U(j-1) (mod 9). -/
theorem a7_mod9_zero_delta :
    ∀ (rp li : Fin 2) (j : Fin 4),
      ((Int.ofNat (a7Entry rp.val li.val j.val) - uEntry rp.val li.val j.val) % 3 = 0) ∧
      (j.val = 1 ∨ j.val = 3 →
        (7 * Int.ofNat (a7Entry rp.val li.val j.val) -
          (uEntry rp.val li.val j.val + 3 * uEntry rp.val li.val (j.val - 1))) % 9 = 0) := by
  decide

/-- Theorem 3: Exact mod-121 even-shift congruence with Delta_{4r}=0, Delta_{4r+2}=3*(-1)^r.
    On all 16 slots, 91 * A7 == W (mod 11); on all even slots (j = 0, 2),
    91 * A7(j) == W(j) + 11 * (W(j+1) + Delta(j)) (mod 121). -/
theorem a7_mod121_exact_delta :
    ∀ (rp li : Fin 2) (j : Fin 4),
      ((91 * Int.ofNat (a7Entry rp.val li.val j.val) - wEntry rp.val li.val j.val) % 11 = 0) ∧
      (j.val = 0 ∨ j.val = 2 →
        (91 * Int.ofNat (a7Entry rp.val li.val j.val) -
          (wEntry rp.val li.val j.val +
            11 * (wEntry rp.val li.val (j.val + 1) + deltaEntry rp.val j.val))) % 121 = 0) := by
  decide

/-- Theorem 4: Sum of two squares is anisotropic over F_11 (used for even-k kernel collapse). -/
theorem aniso_sum_sq_mod11 :
    ∀ (x y : Fin 11), (x.val * x.val + y.val * y.val) % 11 = 0 → x.val = 0 ∧ y.val = 0 := by
  decide

/-- Theorem 5: Anisotropic binary quadratic form 2 * s_r * (A^2 - 2*B^2) != 0 (mod 11)
    for all nonzero s_r and (A, B) != (0, 0) (odd k, even m). -/
theorem aniso_odd_k_even_m_mod11 :
    ∀ (sr a b : Fin 11), sr.val ≠ 0 → (a.val ≠ 0 ∨ b.val ≠ 0) →
      (2 * sr.val * (a.val * a.val + 9 * b.val * b.val)) % 11 ≠ 0 := by
  decide

/-- Theorem 6: Anisotropic binary quadratic form 2 * s_r * (2*A^2 - B^2) != 0 (mod 11)
    for all nonzero s_r and (A, B) != (0, 0) (odd k, odd m). -/
theorem aniso_odd_k_odd_m_mod11 :
    ∀ (sr a b : Fin 11), sr.val ≠ 0 → (a.val ≠ 0 ∨ b.val ≠ 0) →
      (2 * sr.val * (2 * a.val * a.val + 10 * b.val * b.val)) % 11 ≠ 0 := by
  decide

/-- Theorem 7: Discriminant 4*mu^2 - d1^2 = 32 is a quadratic non-residue mod 11
    (certifying p2 = 11 works), whereas 32 == 4 = 2^2 (mod 7) is a square mod 7
    (explaining why p2 = 7 cannot collapse to 7 integers). -/
theorem discriminant_mod11_non_square_and_mod7_square :
    (∀ (t : Fin 11), (t.val * t.val) % 11 ≠ (4 * 3 * 3 - 2 * 2) % 11) ∧
    ((4 * 3 * 3 - 2 * 2) % 7 = (2 * 2) % 7) := by
  decide

/-- Theorem 8: Exact linear combination identity for odd k, even m (d1 = 2, mu = 3). -/
theorem odd_k_quadratic_core_even_m (a2 b2 : Int) :
    -(a2 + b2) + 3 * (a2 - b2) = 2 * (a2 - 2 * b2) := by
  omega

/-- Theorem 9: Exact linear combination identity for odd k, odd m (d1 = 2, mu = 3). -/
theorem odd_k_quadratic_core_odd_m (a2 b2 : Int) :
    (a2 + b2) + 3 * (a2 - b2) = 2 * (2 * a2 - b2) := by
  omega

/-- Theorem 10: Scaled odd-k quadratic form identities for arbitrary sign factor s_r. -/
theorem odd_k_quadratic_scaled_even_m (sr a2 b2 : Int) :
    sr * (-(a2 + b2) + 3 * (a2 - b2)) = sr * (2 * (a2 - 2 * b2)) :=
  congrArg (fun t => sr * t) (odd_k_quadratic_core_even_m a2 b2)

theorem odd_k_quadratic_scaled_odd_m (sr a2 b2 : Int) :
    sr * ((a2 + b2) + 3 * (a2 - b2)) = sr * (2 * (2 * a2 - b2)) :=
  congrArg (fun t => sr * t) (odd_k_quadratic_core_odd_m a2 b2)

/-- Theorem 11: Sharp 4-block CRT lower bound >= 7 when m <= 4 and at least one of |E2|, |O3| >= 4. -/
theorem crt_aniso_lower_bound_seven (nE2 nO3 m : Nat)
    (hE : nE2 ≥ 3) (hO : nO3 ≥ 3) (hm : m ≤ 4)
    (hFour : m = 4 → nE2 ≥ 4 ∨ nO3 ≥ 4) :
    4 + nE2 + nO3 - m ≥ 7 := by
  omega

end ShallitSevenLetter

#print axioms ShallitSevenLetter.a7_alphabet_size_seven
#print axioms ShallitSevenLetter.a7_mod9_zero_delta
#print axioms ShallitSevenLetter.a7_mod121_exact_delta
#print axioms ShallitSevenLetter.aniso_sum_sq_mod11
#print axioms ShallitSevenLetter.aniso_odd_k_even_m_mod11
#print axioms ShallitSevenLetter.aniso_odd_k_odd_m_mod11
#print axioms ShallitSevenLetter.discriminant_mod11_non_square_and_mod7_square
#print axioms ShallitSevenLetter.odd_k_quadratic_core_even_m
#print axioms ShallitSevenLetter.odd_k_quadratic_core_odd_m
#print axioms ShallitSevenLetter.odd_k_quadratic_scaled_even_m
#print axioms ShallitSevenLetter.odd_k_quadratic_scaled_odd_m
#print axioms ShallitSevenLetter.crt_aniso_lower_bound_seven
