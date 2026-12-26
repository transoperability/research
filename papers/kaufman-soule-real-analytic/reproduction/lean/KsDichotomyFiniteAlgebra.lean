/-
  KsDichotomyFiniteAlgebra.lean — Pure `Init` Lean 4 finite algebra check (0 imports)
  Finite algebraic sign-collapse lemmas supporting Kaufman-Soule (2019, arXiv:1903.06499).

  Zero imports (Pure Init), -DwarningAsError=true, 0 sorryAx, 0 custom axioms.
  Scope: finite algebraic sign-collapse engine only; analytic steps are proved in the paper.
-/

namespace KsDichotomyFiniteAlgebra

/-! ## Helper: Pure Init square non-negativity on Int -/

theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -a := by omega
    have hmul : 0 ≤ (-a) * (-a) := Int.mul_nonneg hneg hneg
    have heq : (-a) * (-a) = a * a := Int.neg_mul_neg a a
    rw [heq] at hmul
    exact hmul

/-! ## Part I: Theorem 1 — Algebraic Cauchy-Binet Sign-Collapse Engine -/

def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

def listProd : List Int → Int
  | [] => 1
  | x :: xs => x * listProd xs

theorem listSum_nonneg : ∀ (xs : List Int), (∀ x ∈ xs, (0 : Int) ≤ x) → (0 : Int) ≤ listSum xs
  | [], _ => Int.le_refl 0
  | x :: xs, h => by
    have hx : (0 : Int) ≤ x := h x (List.Mem.head xs)
    have hxs : (0 : Int) ≤ listSum xs :=
      listSum_nonneg xs (fun y hy => h y (List.Mem.tail x hy))
    exact Int.add_nonneg hx hxs

theorem sum_nonneg_eq_zero :
    ∀ (xs : List Int), (∀ x ∈ xs, (0 : Int) ≤ x) → listSum xs = 0 → ∀ x ∈ xs, x = 0
  | [], _, _, _, hmem => nomatch hmem
  | x :: xs, hnonneg, hsum, y, hmem => by
    have hx : (0 : Int) ≤ x := hnonneg x (List.Mem.head xs)
    have hxs_all : ∀ z ∈ xs, (0 : Int) ≤ z := fun z hz => hnonneg z (List.Mem.tail x hz)
    have hxs : (0 : Int) ≤ listSum xs := listSum_nonneg xs hxs_all
    have hsum' : x + listSum xs = 0 := hsum
    have hx0 : x = 0 := by omega
    have hxs0 : listSum xs = 0 := by omega
    cases hmem with
    | head => exact hx0
    | tail _ hy => exact sum_nonneg_eq_zero xs hxs_all hxs0 y hy

theorem sum_nonpos_eq_zero :
    ∀ (xs : List Int), (∀ x ∈ xs, x ≤ (0 : Int)) → listSum xs = 0 → ∀ x ∈ xs, x = 0
  | [], _, _, _, hmem => nomatch hmem
  | x :: xs, hnonpos, hsum, y, hmem => by
    have hx : x ≤ (0 : Int) := hnonpos x (List.Mem.head xs)
    have hxs_all : ∀ z ∈ xs, z ≤ (0 : Int) := fun z hz => hnonpos z (List.Mem.tail x hz)
    have hneg_all : ∀ z ∈ xs, (0 : Int) ≤ -z := fun z hz => by
      have := hxs_all z hz; omega
    have hneg_sum : listSum (xs.map (fun z => -z)) = -listSum xs := by
      clear hnonpos hsum y hmem hx hxs_all hneg_all
      induction xs with
      | nil => rfl
      | cons a as ih =>
        simp [listSum, ih]
        omega
    have hxs_nonpos : listSum xs ≤ (0 : Int) := by
      have hpos := listSum_nonneg (xs.map (fun z => -z)) (by
        intro z hz
        rcases List.mem_map.mp hz with ⟨w, hw, rfl⟩
        exact hneg_all w hw)
      rw [hneg_sum] at hpos
      omega
    have hsum' : x + listSum xs = 0 := hsum
    have hx0 : x = 0 := by omega
    have hxs0 : listSum xs = 0 := by omega
    cases hmem with
    | head => exact hx0
    | tail _ hy => exact sum_nonpos_eq_zero xs hxs_all hxs0 y hy

theorem signed_sum_collapse (σ : Int) (hσ : σ = 1 ∨ σ = -1)
    (xs : List Int) (hsgn : ∀ x ∈ xs, (0 : Int) ≤ σ * x) (hsum : listSum xs = 0) :
    ∀ x ∈ xs, x = 0 := by
  cases hσ with
  | inl h1 =>
    apply sum_nonneg_eq_zero xs
    · intro x hx
      have := hsgn x hx
      rw [h1, Int.one_mul] at this
      exact this
    · exact hsum
  | inr hm1 =>
    apply sum_nonpos_eq_zero xs
    · intro x hx
      have := hsgn x hx
      rw [hm1] at this
      omega
    · exact hsum

theorem cb_term_vanish_forces_edge_zero (minor edgeProd : Int)
    (hmin : minor ≠ 0) (hprod : minor * edgeProd = 0) : edgeProd = 0 := by
  cases Int.mul_eq_zero.mp hprod with
  | inl hm => exact False.elim (hmin hm)
  | inr he => exact he

theorem prod_eq_zero_exists_factor :
    ∀ (es : List Int), listProd es = 0 → ∃ e ∈ es, e = 0
  | [], h => by simp [listProd] at h
  | e :: es, h => by
    simp [listProd] at h
    cases Int.mul_eq_zero.mp h with
    | inl he => exact ⟨e, List.Mem.head es, he⟩
    | inr hes =>
      rcases prod_eq_zero_exists_factor es hes with ⟨z, hz, hz0⟩
      exact ⟨z, List.Mem.tail e hz, hz0⟩

theorem thm1_sign_collapse_contradiction (σ d_a : Int) (hσ : σ = 1 ∨ σ = -1)
    (cbTerms : List Int)
    (hsgn : ∀ t ∈ cbTerms, (0 : Int) ≤ σ * t)
    (hftc : listSum cbTerms = 0)
    (hcollapse : (∀ t ∈ cbTerms, t = 0) → d_a = 0)
    (hnondeg : d_a ≠ 0) : False :=
  hnondeg (hcollapse (signed_sum_collapse σ hσ cbTerms hsgn hftc))

/-! ## Part II: Theorem 2 — Exact Bivariate Integer Positivity Identity & Witnesses -/

def nr (x y : Int) : Int := (x - 2) * (x - 2) - (y - 2) * (y - 2) - 1
def ni (x y : Int) : Int := 2 * (x - 2) * (y - 2)
def dr (x y : Int) : Int := (x + 1) * (x + 1) - y * y
def di (x y : Int) : Int := 2 * (x + 1) * y
def D (x y : Int) : Int := (x + 1) * (x + 1) + y * y
def Nu (x y : Int) : Int := nr x y * dr x y + ni x y * di x y
def Nv (x y : Int) : Int := ni x y * dr x y - nr x y * di x y

def R_rem (x y : Int) : Int :=
  35 +
  72 * y +
  150 * y ^ 2 +
  8 * y ^ 3 +
  99 * y ^ 4 +
  456 * x +
  408 * (x * y ^ 2) +
  554 * x ^ 2 +
  8 * (x ^ 2 * y) +
  198 * (x ^ 2 * y ^ 2) +
  408 * x ^ 3 +
  99 * x ^ 4

theorem pow_nonneg {a : Int} (ha : 0 ≤ a) : ∀ (n : Nat), 0 ≤ a ^ n
  | 0 => by simp
  | n + 1 => by
    rw [Int.pow_succ]
    exact Int.mul_nonneg (pow_nonneg ha n) ha

theorem ks_norm_identity (x y : Int) :
    Nu x y * Nu x y + Nv x y * Nv x y = (nr x y * nr x y + ni x y * ni x y) * (D x y * D x y) := by
  dsimp [Nu, Nv, nr, ni, dr, di, D]
  grind

theorem ks_positivity_decomp (x y : Int) :
    100 * (D x y * D x y) - (nr x y * nr x y + ni x y * ni x y) =
    16 * ((x - y) * (x - y)) + R_rem x y := by
  dsimp [D, nr, ni, R_rem]
  grind

theorem ks_R_rem_ge_35 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    35 ≤ R_rem x y := by
  dsimp [R_rem]
  have hx2 : 0 ≤ x ^ 2 := pow_nonneg hx 2
  have hx3 : 0 ≤ x ^ 3 := pow_nonneg hx 3
  have hx4 : 0 ≤ x ^ 4 := pow_nonneg hx 4
  have hy2 : 0 ≤ y ^ 2 := pow_nonneg hy 2
  have hy3 : 0 ≤ y ^ 3 := pow_nonneg hy 3
  have hy4 : 0 ≤ y ^ 4 := pow_nonneg hy 4
  have hx2y : 0 ≤ x ^ 2 * y := Int.mul_nonneg hx2 hy
  have hxy2 : 0 ≤ x * y ^ 2 := Int.mul_nonneg hx hy2
  have hx2y2 : 0 ≤ x ^ 2 * y ^ 2 := Int.mul_nonneg hx2 hy2
  omega

theorem ks_global_positivity (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 < 100 * (D x y * D x y) - (nr x y * nr x y + ni x y * ni x y) := by
  rw [ks_positivity_decomp x y]
  have hsq : 0 ≤ (x - y) * (x - y) := sq_nonneg (x - y)
  have hR : 35 ≤ R_rem x y := ks_R_rem_ge_35 x y hx hy
  omega

theorem ks_D_pos (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 < D x y := by
  dsimp [D]
  have hx1 : 1 ≤ x + 1 := by omega
  have hsq1 : 1 ≤ (x + 1) * (x + 1) := by
    have h0 : 0 ≤ x * x := Int.mul_nonneg hx hx
    have hexp : (x + 1) * (x + 1) = x * x + 2 * x + 1 := by grind
    omega
  have hy2 : 0 ≤ y * y := Int.mul_nonneg hy hy
  omega

theorem ks_steady_states :
    nr 1 2 = 0 ∧ ni 1 2 = 0 ∧ Nu 1 2 = 0 ∧ Nv 1 2 = 0 ∧ D 1 2 = 8 ∧
    nr 3 2 = 0 ∧ ni 3 2 = 0 ∧ Nu 3 2 = 0 ∧ Nv 3 2 = 0 ∧ D 3 2 = 20 ∧
    (1 : Int) + 2 + 7 = 10 ∧ (3 : Int) + 2 + 5 = 10 := by
  decide

theorem ks_hooping_det_nonneg (ux vx : Int) : 0 ≤ ux * ux + vx * vx :=
  Int.add_nonneg (sq_nonneg ux) (sq_nonneg vx)

/-! ## Part III: Theorem 3 — Strictly Positive Polynomial Witness -/

def polyK1 (x y : Int) : Int := 4 + (x - 2) * (x - 2) + (y - 1) * (y - 1)

theorem ks_thm3_witness :
    polyK1 1 1 = 5 ∧ polyK1 3 1 = 5 ∧
    (1 : Int) + 1 + 3 = 5 ∧ (3 : Int) + 1 + 1 = 5 ∧
    (-2 : Int) * (1 - 2) = 2 ∧ (-2 : Int) * (3 - 2) = -2 := by
  decide

#print axioms thm1_sign_collapse_contradiction
#print axioms ks_global_positivity
#print axioms ks_D_pos
#print axioms ks_steady_states
#print axioms ks_thm3_witness

end KsDichotomyFiniteAlgebra
