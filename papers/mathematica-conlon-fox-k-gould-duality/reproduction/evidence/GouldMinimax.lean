/-
  Olympus #5 — Conlon-Fox-Sudakov-Suk All-k Closed-Form Gould-Sum Formula,
  Universal All-(N, k) Minimax Duality, H_3 Minimal Obstruction, Fano Threshold,
  and Conlon-Fox Thm 3.1 Coloring in Pure Init-Only Lean 4

  Zero Mathlib, zero sorryAx, zero native_decide, local verification compliant.
-/

namespace GouldMinimax

-- ============================================================
-- PART 1: Structural Popcount and Gould's Sequence Sum M(k)
-- ============================================================

/-- Fuel-bounded structural popcount helper (zero well-founded recursors). -/
def popcountAux : Nat -> Nat -> Nat
  | 0, _ => 0
  | _ + 1, 0 => 0
  | fuel + 1, k => (k % 2) + popcountAux fuel (k / 2)

/-- Binary weight (Hamming weight) of `n`. -/
def popcount (n : Nat) : Nat := popcountAux n n

theorem popcount_zero : popcount 0 = 0 := rfl

theorem popcountAux_ge :
    forall fuel1 fuel2 k : Nat, k <= fuel1 -> k <= fuel2 -> popcountAux fuel1 k = popcountAux fuel2 k
  | 0, fuel2, k, hk1, _ => by
    have hk0 : k = 0 := by omega
    subst hk0
    cases fuel2 <;> rfl
  | fuel1 + 1, 0, k, _, hk2 => by
    have hk0 : k = 0 := by omega
    subst hk0
    rfl
  | fuel1 + 1, fuel2 + 1, 0, _, _ => rfl
  | fuel1 + 1, fuel2 + 1, m + 1, hk1, hk2 => by
    simp only [popcountAux]
    have hdiv : (m + 1) / 2 <= fuel1 := by omega
    have hdiv2 : (m + 1) / 2 <= fuel2 := by omega
    rw [popcountAux_ge fuel1 fuel2 ((m + 1) / 2) hdiv hdiv2]

theorem popcount_double (k : Nat) : popcount (2 * k) = popcount k := by
  cases k with
  | zero => rfl
  | succ m =>
    have h1 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
    change popcountAux (2 * (m + 1)) (2 * (m + 1)) = popcountAux (m + 1) (m + 1)
    rw [h1]
    simp only [popcountAux]
    have hmod : (2 * m + 1 + 1) % 2 = 0 := by omega
    have hdiv : (2 * m + 1 + 1) / 2 = m + 1 := by omega
    rw [hmod, hdiv, Nat.zero_add]
    exact popcountAux_ge (2 * m + 1) (m + 1) (m + 1) (by omega) (Nat.le_refl _)

theorem popcount_double_add1 (k : Nat) : popcount (2 * k + 1) = popcount k + 1 := by
  cases k with
  | zero => rfl
  | succ m =>
    have h1 : 2 * (m + 1) + 1 = (2 * m + 2) + 1 := by omega
    have hstep : popcountAux ((2 * m + 2) + 1) ((2 * m + 2) + 1) =
        ((2 * m + 2 + 1) % 2) + popcountAux (2 * m + 2) ((2 * m + 2 + 1) / 2) := rfl
    have hmod : (2 * m + 2 + 1) % 2 = 1 := by omega
    have hdiv : (2 * m + 2 + 1) / 2 = m + 1 := by omega
    have htail := popcountAux_ge (2 * m + 2) (m + 1) (m + 1) (by omega) (Nat.le_refl _)
    change popcountAux (2 * (m + 1) + 1) (2 * (m + 1) + 1) = popcountAux (m + 1) (m + 1) + 1
    rw [h1, hstep, hmod, hdiv, htail]
    omega

/-- Gould partial sums: `gouldSum k = sum_{j=0}^{k-1} 2^(popcount j)`. -/
def gouldSum : Nat -> Nat
  | 0 => 0
  | k + 1 => gouldSum k + 2 ^ popcount k

theorem gouldSum_zero : gouldSum 0 = 0 := rfl

theorem gouldSum_one : gouldSum 1 = 1 := rfl

theorem gouldSum_succ (k : Nat) : gouldSum (k + 1) = gouldSum k + 2 ^ popcount k := rfl

theorem gouldSum_mono {a b : Nat} (h : a <= b) : gouldSum a <= gouldSum b := by
  induction b with
  | zero =>
    have ha : a = 0 := by omega
    subst ha
    exact Nat.le_refl _
  | succ m ih =>
    by_cases heq : a = m + 1
    · subst heq
      exact Nat.le_refl _
    · have hle : a <= m := by omega
      have h1 := ih hle
      have h2 : gouldSum m <= gouldSum (m + 1) := by
        rw [gouldSum_succ]
        exact Nat.le_add_right _ _
      exact Nat.le_trans h1 h2

theorem gouldSum_double (k : Nat) : gouldSum (2 * k) = 3 * gouldSum k := by
  induction k with
  | zero => rfl
  | succ m ih =>
    have h2 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
    rw [h2, gouldSum_succ, gouldSum_succ, gouldSum_succ]
    rw [ih, popcount_double m, popcount_double_add1 m]
    rw [Nat.pow_succ]
    omega

theorem gouldSum_double_add1 (k : Nat) :
    gouldSum (2 * k + 1) = 3 * gouldSum k + 2 ^ popcount k := by
  rw [gouldSum_succ, gouldSum_double, popcount_double]

theorem gouldSum_pow2 (d : Nat) : gouldSum (2 ^ d) = 3 ^ d := by
  induction d with
  | zero => rfl
  | succ m ih =>
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ m) 2, gouldSum_double, ih, Nat.pow_succ, Nat.mul_comm (3 ^ m) 3]

theorem popcount_pow2_add (d r : Nat) (hr : r < 2 ^ d) :
    popcount (2 ^ d + r) = popcount r + 1 := by
  induction d generalizing r with
  | zero =>
    have hr0 : r = 0 := by omega
    subst hr0
    rfl
  | succ m ih =>
    have hpow : 2 ^ (m + 1) = 2 * 2 ^ m := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hpow] at hr ⊢
    by_cases heven : r % 2 = 0
    · have hq : r / 2 < 2 ^ m := by omega
      have h1 : 2 * 2 ^ m + r = 2 * (2 ^ m + r / 2) := by omega
      have h2 : r = 2 * (r / 2) := by omega
      rw [h1, popcount_double, ih (r / 2) hq]
      have hr_eq : popcount r = popcount (r / 2) := by
        calc
          popcount r = popcount (2 * (r / 2)) := by rw [← h2]
          _ = popcount (r / 2) := popcount_double (r / 2)
      rw [hr_eq]
    · have hq : r / 2 < 2 ^ m := by omega
      have h1 : 2 * 2 ^ m + r = 2 * (2 ^ m + r / 2) + 1 := by omega
      have h2 : r = 2 * (r / 2) + 1 := by omega
      rw [h1, popcount_double_add1, ih (r / 2) hq]
      have hr_eq : popcount r = popcount (r / 2) + 1 := by
        calc
          popcount r = popcount (2 * (r / 2) + 1) := by rw [← h2]
          _ = popcount (r / 2) + 1 := popcount_double_add1 (r / 2)
      rw [hr_eq]

theorem gouldSum_add_pow2 (d r : Nat) (hr : r <= 2 ^ d) :
    gouldSum (2 ^ d + r) = 3 ^ d + 2 * gouldSum r := by
  induction r with
  | zero =>
    rw [Nat.add_zero, gouldSum_zero, Nat.mul_zero, Nat.add_zero, gouldSum_pow2]
  | succ m ih =>
    have hm_lt : m < 2 ^ d := by omega
    have hm_le : m <= 2 ^ d := by omega
    have hadd : 2 ^ d + (m + 1) = (2 ^ d + m) + 1 := by omega
    rw [hadd, gouldSum_succ, ih hm_le, gouldSum_succ]
    rw [popcount_pow2_add d m hm_lt, Nat.pow_succ, Nat.mul_comm (2 ^ popcount m) 2]
    omega

theorem exists_pow2_interval (n : Nat) (hn : 1 <= n) :
    exists d : Nat, 2 ^ d <= n /\ n < 2 ^ (d + 1) := by
  induction n with
  | zero => omega
  | succ m ih =>
    by_cases hm0 : m = 0
    · subst hm0
      exact ⟨0, by decide, by decide⟩
    · have hm1 : 1 <= m := by omega
      rcases ih hm1 with ⟨d, hlo, hhi⟩
      by_cases hlt : m + 1 < 2 ^ (d + 1)
      · exact ⟨d, by omega, hlt⟩
      · have heq : m + 1 = 2 ^ (d + 1) := by omega
        have hlt2 : 2 ^ (d + 1) < 2 ^ (d + 2) := by
          rw [Nat.pow_succ 2 (d + 1)]
          have hpos : 1 <= 2 ^ (d + 1) := Nat.one_le_pow _ 2 (by omega)
          omega
        exact ⟨d + 1, Nat.le_of_eq heq.symm, heq ▸ hlt2⟩

-- ============================================================
-- PART 2: Key Inequality Proofs for M(k) = gouldSum k
-- ============================================================

theorem gouldSum_superadd_aux :
    forall n x y : Nat, x + y <= n -> gouldSum x + gouldSum y <= gouldSum (x + y)
  | 0, x, y, hxy => by
    have hx : x = 0 := by omega
    have hy : y = 0 := by omega
    subst hx; subst hy
    simp [gouldSum_zero]
  | n + 1, x, y, hxy => by
    by_cases hx0 : x = 0
    · subst hx0; simp [gouldSum_zero]
    · by_cases hy0 : y = 0
      · subst hy0; simp [gouldSum_zero]
      · have hxy2 : 2 <= x + y := by omega
        rcases exists_pow2_interval (x + y) (by omega) with ⟨d, hlo, hhi⟩
        let s := x + y - 2 ^ d
        have hs_lt : s < 2 ^ d := by
          rw [Nat.pow_succ] at hhi
          omega
        have hs_le : s <= 2 ^ d := by omega
        have hrhs : gouldSum (x + y) = 3 ^ d + 2 * gouldSum s := by
          have heq : x + y = 2 ^ d + s := by omega
          rw [heq, gouldSum_add_pow2 d s hs_le]
        by_cases hx_hi : 2 ^ d <= x
        · let u := x - 2 ^ d
          have hu_le : u <= 2 ^ d := by omega
          have hux : x = 2 ^ d + u := by omega
          have huy : u + y = s := by omega
          have ih_uy := gouldSum_superadd_aux n u y (by omega)
          rw [huy] at ih_uy
          rw [hrhs, hux, gouldSum_add_pow2 d u hu_le]
          omega
        · by_cases hy_hi : 2 ^ d <= y
          · let v := y - 2 ^ d
            have hv_le : v <= 2 ^ d := by omega
            have hvy : y = 2 ^ d + v := by omega
            have hxv : x + v = s := by omega
            have ih_xv := gouldSum_superadd_aux n x v (by omega)
            rw [hxv] at ih_xv
            rw [hrhs, hvy, gouldSum_add_pow2 d v hv_le]
            omega
          · have hx_lt : x < 2 ^ d := by omega
            have hy_lt : y < 2 ^ d := by omega
            have hd1 : 1 <= d := by
              by_cases hd0 : d = 0
              · subst hd0; omega
              · omega
            let k := d - 1
            have hdk : d = k + 1 := by omega
            have hpowk : 2 ^ d = 2 * 2 ^ k := by
              rw [hdk, Nat.pow_succ, Nat.mul_comm]
            have h3k : 3 ^ d = 3 * 3 ^ k := by
              rw [hdk, Nat.pow_succ, Nat.mul_comm]
            by_cases hxk : 2 ^ k <= x
            · by_cases hyk : 2 ^ k <= y
              · let u := x - 2 ^ k
                let v := y - 2 ^ k
                have hu_le : u <= 2 ^ k := by omega
                have hv_le : v <= 2 ^ k := by omega
                have hux : x = 2 ^ k + u := by omega
                have hvy : y = 2 ^ k + v := by omega
                have hs_eq : s = u + v := by omega
                have ih_uv := gouldSum_superadd_aux n u v (by omega)
                rw [hrhs, hux, hvy, gouldSum_add_pow2 k u hu_le, gouldSum_add_pow2 k v hv_le, hs_eq, h3k]
                omega
              · let u := x - 2 ^ k
                have hu_le : u <= 2 ^ k := by omega
                have hux : x = 2 ^ k + u := by omega
                have hpowk_le : 2 ^ k <= u + y := by omega
                have hsum_uy : u + y = 2 ^ k + s := by omega
                have hus_le : s <= 2 ^ k := by omega
                have ih_uy := gouldSum_superadd_aux n u y (by omega)
                rw [hsum_uy, gouldSum_add_pow2 k s hus_le] at ih_uy
                have hgu_cap : gouldSum u <= 3 ^ k := by
                  rw [← gouldSum_pow2 k]
                  exact gouldSum_mono hu_le
                rw [hrhs, hux, gouldSum_add_pow2 k u hu_le, h3k]
                omega
            · by_cases hyk : 2 ^ k <= y
              · let v := y - 2 ^ k
                have hv_le : v <= 2 ^ k := by omega
                have hvy : y = 2 ^ k + v := by omega
                have hsum_xv : x + v = 2 ^ k + s := by omega
                have hvs_le : s <= 2 ^ k := by omega
                have ih_xv := gouldSum_superadd_aux n x v (by omega)
                rw [hsum_xv, gouldSum_add_pow2 k s hvs_le] at ih_xv
                have hgv_cap : gouldSum v <= 3 ^ k := by
                  rw [← gouldSum_pow2 k]
                  exact gouldSum_mono hv_le
                rw [hrhs, hvy, gouldSum_add_pow2 k v hv_le, h3k]
                omega
              · exfalso
                omega

theorem gouldSum_superadd (x y : Nat) : gouldSum x + gouldSum y <= gouldSum (x + y) :=
  gouldSum_superadd_aux (x + y) x y (Nat.le_refl _)

theorem gouldSum_pow2_complement (k : Nat) :
    forall x v : Nat, x < 2 ^ k -> v < 2 ^ k -> 2 ^ k <= x + v ->
      gouldSum x + gouldSum v <= 3 ^ k + gouldSum (x + v - 2 ^ k) := by
  induction k with
  | zero =>
    intro x v hx hv hsum
    omega
  | succ k ih =>
    intro x v hx hv hsum
    have hpow : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have h3 : 3 ^ (k + 1) = 3 * 3 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    by_cases hxhi : 2 ^ k <= x
    · by_cases hvhi : 2 ^ k <= v
      · let u := x - 2 ^ k
        let w := v - 2 ^ k
        have hu : u < 2 ^ k := by omega
        have hw : w < 2 ^ k := by omega
        have hux : x = 2 ^ k + u := by omega
        have hwv : v = 2 ^ k + w := by omega
        by_cases huw : 2 ^ k <= u + w
        · have ih_uw := ih u w hu hw huw
          let s' := u + w - 2 ^ k
          have hs' : s' <= 2 ^ k := by omega
          change gouldSum u + gouldSum w <= 3 ^ k + gouldSum s' at ih_uw
          have heq_s : x + v - 2 ^ (k + 1) = 2 ^ k + s' := by omega
          rw [heq_s, gouldSum_add_pow2 k s' hs', hux, hwv]
          rw [gouldSum_add_pow2 k u (Nat.le_of_lt hu), gouldSum_add_pow2 k w (Nat.le_of_lt hw), h3]
          omega
        · have hsup := gouldSum_superadd u w
          let s := u + w
          have hsle : s <= 2 ^ k := by omega
          change gouldSum u + gouldSum w <= gouldSum s at hsup
          have hgs_le : gouldSum s <= 3 ^ k := by
            rw [← gouldSum_pow2 k]
            exact gouldSum_mono hsle
          have heq_s : x + v - 2 ^ (k + 1) = s := by omega
          rw [heq_s, hux, hwv, gouldSum_add_pow2 k u (Nat.le_of_lt hu), gouldSum_add_pow2 k w (Nat.le_of_lt hw), h3]
          omega
      · have hw_lt : v < 2 ^ k := by omega
        let u := x - 2 ^ k
        have hu_lt : u < 2 ^ k := by omega
        have huv : 2 ^ k <= u + v := by omega
        have ih_uv := ih u v hu_lt hw_lt huv
        have hgu_le : gouldSum u <= 3 ^ k := by
          rw [← gouldSum_pow2 k]
          exact gouldSum_mono (Nat.le_of_lt hu_lt)
        have hux : x = 2 ^ k + u := by omega
        have heq_s : x + v - 2 ^ (k + 1) = u + v - 2 ^ k := by omega
        rw [heq_s, hux, gouldSum_add_pow2 k u (Nat.le_of_lt hu_lt), h3]
        omega
    · by_cases hvhi : 2 ^ k <= v
      · have hx_lt : x < 2 ^ k := by omega
        let w := v - 2 ^ k
        have hw_lt : w < 2 ^ k := by omega
        have hxw : 2 ^ k <= x + w := by omega
        have ih_xw := ih x w hx_lt hw_lt hxw
        have hgw_le : gouldSum w <= 3 ^ k := by
          rw [← gouldSum_pow2 k]
          exact gouldSum_mono (Nat.le_of_lt hw_lt)
        have hwv : v = 2 ^ k + w := by omega
        have heq_s : x + v - 2 ^ (k + 1) = x + w - 2 ^ k := by omega
        rw [heq_s, hwv, gouldSum_add_pow2 k w (Nat.le_of_lt hw_lt), h3]
        omega
      · exfalso
        omega

theorem gouldSum_minimax_aux :
    forall N x y : Nat, y <= N -> x <= y -> 2 * gouldSum x + gouldSum y <= gouldSum (x + y)
  | 0, x, y, hy0, hxy => by
    have hyz : y = 0 := by omega
    subst hyz
    have hxz : x = 0 := by omega
    subst hxz
    simp [gouldSum_zero]
  | N + 1, x, y, hyN, hxy => by
    by_cases hy0 : y = 0
    · subst hy0
      have hx0 : x = 0 := by omega
      subst hx0
      simp [gouldSum_zero]
    · rcases exists_pow2_interval y (by omega) with ⟨d, hlo, hhi⟩
      let v := y - 2 ^ d
      have hv_lt : v < 2 ^ d := by
        rw [Nat.pow_succ] at hhi
        omega
      have hyv : y = 2 ^ d + v := by omega
      have hgy : gouldSum y = 3 ^ d + 2 * gouldSum v := by
        rw [hyv, gouldSum_add_pow2 d v (Nat.le_of_lt hv_lt)]
      by_cases hx_hi : 2 ^ d <= x
      · let u := x - 2 ^ d
        have hu_lt : u < 2 ^ d := by omega
        have hux : x = 2 ^ d + u := by omega
        have hgx : gouldSum x = 3 ^ d + 2 * gouldSum u := by
          rw [hux, gouldSum_add_pow2 d u (Nat.le_of_lt hu_lt)]
        have heq_xy : x + y = 2 ^ (d + 1) + (u + v) := by
          rw [Nat.pow_succ]
          omega
        have huv_le : u + v <= 2 ^ (d + 1) := by
          rw [Nat.pow_succ]
          omega
        have hgrhs : gouldSum (x + y) = 3 * 3 ^ d + 2 * gouldSum (u + v) := by
          rw [heq_xy, gouldSum_add_pow2 (d + 1) (u + v) huv_le, Nat.pow_succ, Nat.mul_comm (3 ^ d) 3]
        have huv_ih := gouldSum_minimax_aux N u v (by omega) (by omega)
        rw [hgx, hgy, hgrhs]
        omega
      · have hx_lt : x < 2 ^ d := by omega
        by_cases hxv_lt : x + v < 2 ^ d
        · have hsup := gouldSum_superadd x v
          have hgx_le : gouldSum x <= 3 ^ d := by
            rw [← gouldSum_pow2 d]
            exact gouldSum_mono (Nat.le_of_lt hx_lt)
          have heq_xy : x + y = 2 ^ d + (x + v) := by omega
          have hgrhs : gouldSum (x + y) = 3 ^ d + 2 * gouldSum (x + v) := by
            rw [heq_xy, gouldSum_add_pow2 d (x + v) (Nat.le_of_lt hxv_lt)]
          rw [hgy, hgrhs]
          omega
        · have hcomp := gouldSum_pow2_complement d x v hx_lt hv_lt (by omega)
          let s := x + v - 2 ^ d
          have hs_le : s <= 2 ^ d := by omega
          change gouldSum x + gouldSum v <= 3 ^ d + gouldSum s at hcomp
          have heq_xy : x + y = 2 ^ (d + 1) + s := by
            rw [Nat.pow_succ]
            omega
          have hs_le2 : s <= 2 ^ (d + 1) := by
            rw [Nat.pow_succ]
            omega
          have hgrhs : gouldSum (x + y) = 3 * 3 ^ d + 2 * gouldSum s := by
            rw [heq_xy, gouldSum_add_pow2 (d + 1) s hs_le2, Nat.pow_succ, Nat.mul_comm (3 ^ d) 3]
          rw [hgy, hgrhs]
          omega

theorem gouldSum_minimax_ineq (x y : Nat) (hxy : x <= y) :
    2 * gouldSum x + gouldSum y <= gouldSum (x + y) :=
  gouldSum_minimax_aux y x y (Nat.le_refl _) hxy

-- ============================================================
-- PART 3: Structural M(k) Definition and Exact Equality M(k) = gouldSum k
-- ============================================================

/-- Structural foldl max over `1 .. m`. -/
def foldlMax1 : Nat -> (Nat -> Nat) -> Nat -> Nat
  | 0, _, acc => acc
  | m + 1, g, acc => foldlMax1 m g (Nat.max acc (g (m + 1)))

theorem foldlMax1_le (m : Nat) (g : Nat -> Nat) (M : Nat)
    (hge : forall x : Nat, 1 <= x -> x <= m -> g x <= M) :
    forall acc : Nat, acc <= M -> foldlMax1 m g acc <= M := by
  induction m with
  | zero =>
    intro acc hacc
    exact hacc
  | succ m ih =>
    intro acc hacc
    simp only [foldlMax1]
    apply ih (fun x hx1 hxm => hge x hx1 (by omega))
    have htop := hge (m + 1) (by omega) (Nat.le_refl _)
    exact Nat.max_le.mpr ⟨hacc, htop⟩

theorem foldlMax1_ge_mem (m : Nat) (g : Nat -> Nat) :
    forall acc x : Nat, 1 <= x -> x <= m -> g x <= foldlMax1 m g acc := by
  have hmono : forall ys acc, acc <= foldlMax1 ys g acc := by
    intro ys
    induction ys with
    | zero => intro acc; exact Nat.le_refl _
    | succ y ih =>
      intro acc
      simp only [foldlMax1]
      exact Nat.le_trans (Nat.le_max_left _ _) (ih _)
  induction m with
  | zero =>
    intro _ x hx1 hx0
    omega
  | succ m ih =>
    intro acc x hx1 hxm
    simp only [foldlMax1]
    by_cases heq : x = m + 1
    · subst heq
      exact Nat.le_trans (Nat.le_max_right _ _) (hmono m _)
    · exact ih _ x hx1 (by omega)

/-- Structural fuel-bounded Conlon-Fox-Sudakov-Suk vertex bound `M(k)`. -/
def maxVertsAux : Nat -> Nat -> Nat
  | 0, _ => 0
  | _ + 1, 0 => 0
  | _ + 1, 1 => 1
  | fuel + 1, k =>
    foldlMax1 (k / 2) (fun x => 2 * maxVertsAux fuel x + maxVertsAux fuel (k - x)) 0

/-- Evaluable Conlon-Fox-Sudakov-Suk vertex function `M(k)`. -/
def evalMaxVerts (k : Nat) : Nat := maxVertsAux k k

theorem maxVertsAux_ge :
    forall f1 f2 k : Nat, k <= f1 -> k <= f2 -> maxVertsAux f1 k = maxVertsAux f2 k
  | 0, f2, k, hk1, _ => by
    have hk0 : k = 0 := by omega
    subst hk0
    cases f2 <;> rfl
  | f1 + 1, 0, k, _, hk2 => by
    have hk0 : k = 0 := by omega
    subst hk0
    rfl
  | f1 + 1, f2 + 1, 0, _, _ => rfl
  | f1 + 1, f2 + 1, 1, _, _ => rfl
  | f1 + 1, f2 + 1, m + 2, hk1, hk2 => by
    simp only [maxVertsAux]
    have hfold : forall cnt acc : Nat, cnt <= (m + 2) / 2 ->
        foldlMax1 cnt (fun x => 2 * maxVertsAux f1 x + maxVertsAux f1 (m + 2 - x)) acc =
        foldlMax1 cnt (fun x => 2 * maxVertsAux f2 x + maxVertsAux f2 (m + 2 - x)) acc := by
      intro cnt
      induction cnt with
      | zero => intro acc _; rfl
      | succ c ihc =>
        intro acc hc
        simp only [foldlMax1]
        have hx1 : c + 1 <= f1 := by omega
        have hx2 : c + 1 <= f2 := by omega
        have hy1 : m + 2 - (c + 1) <= f1 := by omega
        have hy2 : m + 2 - (c + 1) <= f2 := by omega
        rw [maxVertsAux_ge f1 f2 (c + 1) hx1 hx2]
        rw [maxVertsAux_ge f1 f2 (m + 2 - (c + 1)) hy1 hy2]
        exact ihc _ (by omega)
    exact hfold ((m + 2) / 2) 0 (Nat.le_refl _)

theorem evalMaxVerts_succ2 (n : Nat) :
    evalMaxVerts (n + 2) =
      foldlMax1 ((n + 2) / 2) (fun x => 2 * evalMaxVerts x + evalMaxVerts (n + 2 - x)) 0 := by
  change maxVertsAux ((n + 1) + 1) (n + 2) = _
  simp only [maxVertsAux]
  have hfold : forall cnt acc : Nat, cnt <= (n + 2) / 2 ->
      foldlMax1 cnt (fun x => 2 * maxVertsAux (n + 1) x + maxVertsAux (n + 1) (n + 2 - x)) acc =
      foldlMax1 cnt (fun x => 2 * evalMaxVerts x + evalMaxVerts (n + 2 - x)) acc := by
    intro cnt
    induction cnt with
    | zero => intro acc _; rfl
    | succ c ihc =>
      intro acc hc
      simp only [foldlMax1]
      have hx1 : c + 1 <= n + 1 := by omega
      have hy1 : n + 2 - (c + 1) <= n + 1 := by omega
      change foldlMax1 c _ (Nat.max acc (2 * maxVertsAux (n + 1) (c + 1) + maxVertsAux (n + 1) (n + 2 - (c + 1)))) =
        foldlMax1 c _ (Nat.max acc (2 * maxVertsAux (c + 1) (c + 1) + maxVertsAux (n + 2 - (c + 1)) (n + 2 - (c + 1))))
      rw [maxVertsAux_ge (n + 1) (c + 1) (c + 1) hx1 (Nat.le_refl _)]
      rw [maxVertsAux_ge (n + 1) (n + 2 - (c + 1)) (n + 2 - (c + 1)) hy1 (Nat.le_refl _)]
      exact ihc _ (by omega)
  exact hfold ((n + 2) / 2) 0 (Nat.le_refl _)

theorem M_eq_gouldSum_aux :
    forall n k : Nat, 1 <= k -> k <= n -> evalMaxVerts k = gouldSum k
  | 0, k, hk1, hk0 => by omega
  | n + 1, 0, hk1, _ => by omega
  | n + 1, 1, _, _ => rfl
  | n + 1, k + 2, _, hk => by
    have ih : forall j : Nat, 1 <= j -> j < k + 2 -> evalMaxVerts j = gouldSum j :=
      fun j hj1 hjlt => M_eq_gouldSum_aux n j hj1 (by omega)
    have hle_rhs : evalMaxVerts (k + 2) <= gouldSum (k + 2) := by
      rw [evalMaxVerts_succ2]
      apply foldlMax1_le ((k + 2) / 2) _ (gouldSum (k + 2))
      · intro x hx1 hxhalf
        have hxlt : x < k + 2 := by omega
        have hylt : k + 2 - x < k + 2 := by omega
        have hy1 : 1 <= k + 2 - x := by omega
        rw [ih x hx1 hxlt, ih (k + 2 - x) hy1 hylt]
        have hminimax := gouldSum_minimax_ineq x (k + 2 - x) (by omega)
        have heq_sum : x + (k + 2 - x) = k + 2 := by omega
        rw [heq_sum] at hminimax
        exact hminimax
      · exact Nat.zero_le _
    rcases exists_pow2_interval (k + 2) (by omega) with ⟨d, hlo, hhi⟩
    let r := k + 2 - 2 ^ d
    have hr_lt : r < 2 ^ d := by
      rw [Nat.pow_succ] at hhi
      omega
    have hge_rhs : gouldSum (k + 2) <= evalMaxVerts (k + 2) := by
      by_cases hr0 : r = 0
      · have heq : k + 2 = 2 ^ d := by omega
        have hd1 : 1 <= d := by
          by_cases hd0 : d = 0
          · subst hd0; omega
          · omega
        let d' := d - 1
        have hdk : d = d' + 1 := by omega
        have heq2 : 2 ^ d = 2 * 2 ^ d' := by
          rw [hdk, Nat.pow_succ, Nat.mul_comm]
        let x := 2 ^ d'
        have hx1 : 1 <= x := Nat.one_le_pow _ 2 (by omega)
        have hxhalf : x <= (k + 2) / 2 := by omega
        have hmem := foldlMax1_ge_mem ((k + 2) / 2)
          (fun z => 2 * evalMaxVerts z + evalMaxVerts (k + 2 - z)) 0 x hx1 hxhalf
        rw [← evalMaxVerts_succ2 k] at hmem
        have hxlt : x < k + 2 := by omega
        have hsub : k + 2 - x = x := by omega
        rw [hsub, ih x hx1 hxlt, gouldSum_pow2 d'] at hmem
        have hrhs_eq : gouldSum (k + 2) = 3 * 3 ^ d' := by
          rw [heq, gouldSum_pow2 d, hdk, Nat.pow_succ, Nat.mul_comm (3 ^ d') 3]
        omega
      · have hr1 : 1 <= r := by omega
        have hxhalf : r <= (k + 2) / 2 := by omega
        have hmem := foldlMax1_ge_mem ((k + 2) / 2)
          (fun z => 2 * evalMaxVerts z + evalMaxVerts (k + 2 - z)) 0 r hr1 hxhalf
        rw [← evalMaxVerts_succ2 k] at hmem
        have hrlt : r < k + 2 := by omega
        have h2d_eq : k + 2 - r = 2 ^ d := by omega
        have h2d_1 : 1 <= 2 ^ d := Nat.one_le_pow _ 2 (by omega)
        have h2d_lt : 2 ^ d < k + 2 := by omega
        rw [h2d_eq, ih r hr1 hrlt, ih (2 ^ d) h2d_1 h2d_lt, gouldSum_pow2 d] at hmem
        have hrhs_eq : gouldSum (k + 2) = 3 ^ d + 2 * gouldSum r := by
          have hk_split : k + 2 = 2 ^ d + r := by omega
          rw [hk_split, gouldSum_add_pow2 d r (Nat.le_of_lt hr_lt)]
        omega
    exact Nat.le_antisymm hle_rhs hge_rhs

/-- Universal Closed-Form Theorem: `M(k) = sum_{j=0}^{k-1} 2^(popcount j)` for ALL `k >= 1`. -/
theorem M_eq_gouldSum_all_k (k : Nat) (hk : 1 <= k) : evalMaxVerts k = gouldSum k :=
  M_eq_gouldSum_aux k k hk (Nat.le_refl _)

theorem M_pow2_exact_all_d (d : Nat) : evalMaxVerts (2 ^ d) = 3 ^ d := by
  have hpos : 1 <= 2 ^ d := Nat.one_le_pow _ 2 (by omega)
  rw [M_eq_gouldSum_all_k (2 ^ d) hpos, gouldSum_pow2 d]

-- ============================================================
-- PART 4: Structural beta(N) and Universal Minimax Duality
-- ============================================================

/-- Structural foldl min over `0 .. m - 1`. -/
def foldlMin0 : Nat -> (Nat -> Nat) -> Nat -> Nat
  | 0, _, acc => acc
  | m + 1, g, acc => foldlMin0 m g (Nat.min acc (g m))

theorem foldlMin0_ge (m : Nat) (g : Nat -> Nat) (M : Nat)
    (hge : forall x : Nat, x < m -> M <= g x) :
    forall acc : Nat, M <= acc -> M <= foldlMin0 m g acc := by
  induction m with
  | zero => intro acc hacc; exact hacc
  | succ m ih =>
    intro acc hacc
    simp only [foldlMin0]
    apply ih (fun x hx => hge x (by omega))
    have hm := hge m (by omega)
    exact Nat.le_min.mpr ⟨hacc, hm⟩

theorem foldlMin0_le_mem (m : Nat) (g : Nat -> Nat) :
    forall acc x : Nat, x < m -> foldlMin0 m g acc <= g x := by
  have hmono : forall ys acc, foldlMin0 ys g acc <= acc := by
    intro ys
    induction ys with
    | zero => intro acc; exact Nat.le_refl _
    | succ y ih =>
      intro acc
      simp only [foldlMin0]
      exact Nat.le_trans (ih _) (Nat.min_le_left _ _)
  induction m with
  | zero => intro _ x hx; omega
  | succ m ih =>
    intro acc x hx
    simp only [foldlMin0]
    by_cases heq : x = m
    · subst heq
      exact Nat.le_trans (hmono x _) (Nat.min_le_right _ _)
    · exact ih _ x (by omega)

/-- Structural fuel-bounded `beta(N)` helper. -/
def evalBetaAux : Nat -> Nat -> Nat
  | 0, _ => 0
  | _ + 1, 0 => 0
  | _ + 1, 1 => 1
  | _ + 1, 2 => 2
  | fuel + 1, n =>
    foldlMin0 (n / 3 + 1) (fun a =>
      foldlMin0 n (fun b =>
        let c := n - a - b
        if a <= b && b <= c && c < n then evalBetaAux fuel b + evalBetaAux fuel c else n) n) n

/-- Evaluable minimax index `beta(N)` of Conlon-Fox-Sudakov-Suk. -/
def evalBeta (n : Nat) : Nat := evalBetaAux n n

theorem evalBetaAux_ge :
    forall f1 f2 n : Nat, n <= f1 -> n <= f2 -> evalBetaAux f1 n = evalBetaAux f2 n
  | 0, f2, n, hn1, _ => by
    have hn0 : n = 0 := by omega
    subst hn0
    cases f2 <;> rfl
  | f1 + 1, 0, n, _, hn2 => by
    have hn0 : n = 0 := by omega
    subst hn0
    rfl
  | f1 + 1, f2 + 1, 0, _, _ => rfl
  | f1 + 1, f2 + 1, 1, _, _ => rfl
  | f1 + 1, f2 + 1, 2, _, _ => rfl
  | f1 + 1, f2 + 1, m + 3, hn1, hn2 => by
    simp only [evalBetaAux]
    have hfold_inner : forall a cnt2 acc2 : Nat, cnt2 <= m + 3 ->
        foldlMin0 cnt2 (fun b =>
          let c := m + 3 - a - b
          if a <= b && b <= c && c < m + 3 then evalBetaAux f1 b + evalBetaAux f1 c else m + 3) acc2 =
        foldlMin0 cnt2 (fun b =>
          let c := m + 3 - a - b
          if a <= b && b <= c && c < m + 3 then evalBetaAux f2 b + evalBetaAux f2 c else m + 3) acc2 := by
      intro a cnt2
      induction cnt2 with
      | zero => intro acc2 _; rfl
      | succ b ihb =>
        intro acc2 hb
        simp only [foldlMin0]
        by_cases hcond : a <= b && b <= m + 3 - a - b && m + 3 - a - b < m + 3
        · simp only [hcond, ite_true]
          simp only [Bool.and_eq_true, decide_eq_true_eq] at hcond
          have hbf1 : b <= f1 := by omega
          have hbf2 : b <= f2 := by omega
          have hcf1 : m + 3 - a - b <= f1 := by omega
          have hcf2 : m + 3 - a - b <= f2 := by omega
          rw [evalBetaAux_ge f1 f2 b hbf1 hbf2]
          rw [evalBetaAux_ge f1 f2 (m + 3 - a - b) hcf1 hcf2]
          exact ihb _ (by omega)
        · simp only [hcond, Bool.false_eq_true, ite_false]
          exact ihb _ (by omega)
    have hfun :
        (fun a => foldlMin0 (m + 3) (fun b =>
          let c := m + 3 - a - b
          if a <= b && b <= c && c < m + 3 then evalBetaAux f1 b + evalBetaAux f1 c else m + 3) (m + 3)) =
        (fun a => foldlMin0 (m + 3) (fun b =>
          let c := m + 3 - a - b
          if a <= b && b <= c && c < m + 3 then evalBetaAux f2 b + evalBetaAux f2 c else m + 3) (m + 3)) := by
      funext a
      exact hfold_inner a (m + 3) (m + 3) (Nat.le_refl _)
    rw [hfun]

theorem evalBeta_succ3 (n : Nat) :
    evalBeta (n + 3) =
      foldlMin0 ((n + 3) / 3 + 1) (fun a =>
        foldlMin0 (n + 3) (fun b =>
          let c := n + 3 - a - b
          if a <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3) (n + 3)) (n + 3) := by
  change evalBetaAux ((n + 2) + 1) (n + 3) = _
  simp only [evalBetaAux]
  have hfold_inner : forall a cnt2 acc2 : Nat, cnt2 <= n + 3 ->
      foldlMin0 cnt2 (fun b =>
        let c := n + 3 - a - b
        if a <= b && b <= c && c < n + 3 then evalBetaAux (n + 2) b + evalBetaAux (n + 2) c else n + 3) acc2 =
      foldlMin0 cnt2 (fun b =>
        let c := n + 3 - a - b
        if a <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3) acc2 := by
    intro a cnt2
    induction cnt2 with
    | zero => intro acc2 _; rfl
    | succ b ihb =>
      intro acc2 hb
      simp only [foldlMin0]
      by_cases hcond : a <= b && b <= n + 3 - a - b && n + 3 - a - b < n + 3
      · simp only [hcond, ite_true]
        simp only [Bool.and_eq_true, decide_eq_true_eq] at hcond
        have hbf : b <= n + 2 := by omega
        have hcf : n + 3 - a - b <= n + 2 := by omega
        change foldlMin0 b _ (Nat.min acc2 (evalBetaAux (n + 2) b + evalBetaAux (n + 2) (n + 3 - a - b))) =
          foldlMin0 b _ (Nat.min acc2 (evalBetaAux b b + evalBetaAux (n + 3 - a - b) (n + 3 - a - b)))
        rw [evalBetaAux_ge (n + 2) b b hbf (Nat.le_refl _)]
        rw [evalBetaAux_ge (n + 2) (n + 3 - a - b) (n + 3 - a - b) hcf (Nat.le_refl _)]
        exact ihb _ (by omega)
      · simp only [hcond, Bool.false_eq_true, ite_false]
        exact ihb _ (by omega)
  have hfun :
      (fun a => foldlMin0 (n + 3) (fun b =>
        let c := n + 3 - a - b
        if a <= b && b <= c && c < n + 3 then evalBetaAux (n + 2) b + evalBetaAux (n + 2) c else n + 3) (n + 3)) =
      (fun a => foldlMin0 (n + 3) (fun b =>
        let c := n + 3 - a - b
        if a <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3) (n + 3)) := by
    funext a
    exact hfold_inner a (n + 3) (n + 3) (Nat.le_refl _)
  rw [hfun]

theorem gouldSum_ge_id (k : Nat) : k <= gouldSum k := by
  induction k with
  | zero => exact Nat.le_refl 0
  | succ m ih =>
    rw [gouldSum_succ]
    have hp : 1 <= 2 ^ popcount m := Nat.one_le_pow _ 2 (by omega)
    omega

theorem beta_le_iff_le_gouldSum_aux :
    forall M N k : Nat, N <= M -> (evalBeta N <= k <-> N <= gouldSum k)
  | 0, N, k, hNM => by
    have hN0 : N = 0 := by omega
    subst hN0
    exact ⟨fun _ => Nat.zero_le _, fun _ => Nat.zero_le _⟩
  | M + 1, 0, k, _ => ⟨fun _ => Nat.zero_le _, fun _ => Nat.zero_le _⟩
  | M + 1, 1, k, _ => by
    cases k with
    | zero =>
      change 1 <= 0 <-> 1 <= 0
      exact Iff.rfl
    | succ m =>
      have h1 : 1 <= gouldSum (m + 1) := by
        have := gouldSum_mono (show 1 <= m + 1 by omega)
        rw [gouldSum_one] at this; exact this
      change 1 <= m + 1 <-> 1 <= gouldSum (m + 1)
      omega
  | M + 1, 2, k, _ => by
    cases k with
    | zero =>
      change 2 <= 0 <-> 2 <= 0
      exact Iff.rfl
    | succ m =>
      cases m with
      | zero =>
        change 2 <= 1 <-> 2 <= gouldSum 1
        rw [gouldSum_one]
      | succ t =>
        have h2 : 3 <= gouldSum (t + 2) := by
          have := gouldSum_mono (show 2 <= t + 2 by omega)
          have hg2 : gouldSum 2 = 3 := by decide
          rw [hg2] at this; exact this
        change 2 <= t + 2 <-> 2 <= gouldSum (t + 2)
        omega
  | M + 1, n + 3, k, hNM => by
    have ih : forall m j : Nat, m < n + 3 -> (evalBeta m <= j <-> m <= gouldSum j) :=
      fun m j hm => beta_le_iff_le_gouldSum_aux M m j (by omega)
    constructor
    · intro hle
      by_cases hk_big : n + 3 <= k
      · have hgk := gouldSum_ge_id k
        omega
      · by_cases hgood : n + 3 <= gouldSum k
        · exact hgood
        · exfalso
          have hmin : k + 1 <= evalBeta (n + 3) := by
            rw [evalBeta_succ3]
            apply foldlMin0_ge ((n + 3) / 3 + 1) _ (k + 1)
            · intro a _
              apply foldlMin0_ge (n + 3) _ (k + 1)
              · intro b hb_lt
                by_cases hcond : a <= b && b <= n + 3 - a - b && n + 3 - a - b < n + 3
                · simp only [hcond, ite_true]
                  simp only [Bool.and_eq_true, decide_eq_true_eq] at hcond
                  have hab : a <= b := hcond.1.1
                  have hbc : b <= n + 3 - a - b := hcond.1.2
                  have hclt : n + 3 - a - b < n + 3 := hcond.2
                  let c := n + 3 - a - b
                  by_cases hsum_le : evalBeta b + evalBeta c <= k
                  · exfalso
                    let kb := evalBeta b
                    let kc := evalBeta c
                    have hble : b <= gouldSum kb := (ih b kb (by omega)).mp (Nat.le_refl _)
                    have hcle : c <= gouldSum kc := (ih c kc (by omega)).mp (Nat.le_refl _)
                    have ha_le_b : a <= b := hab
                    have ha_bound : a <= gouldSum kb := by omega
                    have htot : a + b + c = n + 3 := by omega
                    have htri_le : a + b + c <= 2 * gouldSum kb + gouldSum kc := by omega
                    have hmin_kc : kb <= kc \/ kc <= kb := Nat.le_total kb kc
                    cases hmin_kc with
                    | inl hbc_k =>
                      have hg := gouldSum_minimax_ineq kb kc hbc_k
                      have hk_mono := gouldSum_mono (show kb + kc <= k by omega)
                      omega
                    | inr hcb_k =>
                      have hc_le_kb : c <= gouldSum kb := by
                        exact Nat.le_trans hcle (gouldSum_mono hcb_k)
                      have htri_alt : a + b + c <= gouldSum kb + 2 * gouldSum kc := by omega
                      have hg := gouldSum_minimax_ineq kc kb hcb_k
                      have hk_mono := gouldSum_mono (show kc + kb <= k by omega)
                      omega
                  · have hc_def : c = n + 3 - a - b := rfl
                    rw [← hc_def]
                    exact Nat.lt_of_not_le hsum_le
                · simp only [hcond, Bool.false_eq_true, ite_false]
                  omega
              · omega
            · omega
          omega
    · intro hle
      by_cases hk0 : k = 0
      · subst hk0; simp [gouldSum_zero] at hle
      · by_cases hk1 : k = 1
        · subst hk1; simp [gouldSum_one] at hle
        · rcases exists_pow2_interval k (by omega) with ⟨d0, hlo0, hhi0⟩
          have hsplit : exists d : Nat, 2 ^ d < k /\ k <= 2 ^ (d + 1) := by
            by_cases heq : k = 2 ^ d0
            · have hd1 : 1 <= d0 := by
                by_cases hd0 : d0 = 0
                · subst hd0; omega
                · omega
              refine ⟨d0 - 1, ?_, ?_⟩
              · have hd_eq : d0 = d0 - 1 + 1 := by omega
                have h2d : 2 ^ d0 = 2 * 2 ^ (d0 - 1) := by
                  calc
                    2 ^ d0 = 2 ^ (d0 - 1 + 1) := by rw [← hd_eq]
                    _ = 2 ^ (d0 - 1) * 2 := Nat.pow_succ 2 (d0 - 1)
                    _ = 2 * 2 ^ (d0 - 1) := Nat.mul_comm _ 2
                have hpos : 1 <= 2 ^ (d0 - 1) := Nat.one_le_pow _ 2 (by omega)
                rw [heq, h2d]
                omega
              · have hd_eq : d0 - 1 + 1 = d0 := by omega
                rw [hd_eq, heq]
                exact Nat.le_refl _
            · exact ⟨d0, by omega, by omega⟩
          rcases hsplit with ⟨d, hlt_d, hle_d⟩
          let r := k - 2 ^ d
          have hr1 : 1 <= r := by omega
          have hr_le : r <= 2 ^ d := by
            rw [Nat.pow_succ] at hle_d
            omega
          have hgk : gouldSum k = 3 ^ d + 2 * gouldSum r := by
            have hk_eq : k = 2 ^ d + r := by omega
            rw [hk_eq, gouldSum_add_pow2 d r hr_le]
          let A_cap := gouldSum r
          let C_cap := 3 ^ d
          have hA1 : 1 <= A_cap := by
            have := gouldSum_mono hr1
            rw [gouldSum_one] at this; exact this
          have hAC : A_cap <= C_cap := by
            change gouldSum r <= 3 ^ d
            rw [← gouldSum_pow2 d]
            exact gouldSum_mono hr_le
          rw [evalBeta_succ3]
          by_cases hc_fit : n + 1 <= C_cap
          · have ha_lt : 1 < (n + 3) / 3 + 1 := by omega
            have hb_lt : 1 < n + 3 := by omega
            have hfold1 := foldlMin0_le_mem ((n + 3) / 3 + 1)
              (fun a => foldlMin0 (n + 3) (fun b =>
                let c := n + 3 - a - b
                if a <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3) (n + 3))
              (n + 3) 1 ha_lt
            have hfold2 := foldlMin0_le_mem (n + 3)
              (fun b => let c := n + 3 - 1 - b; if 1 <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3)
              (n + 3) 1 hb_lt
            have hcond : (1 <= 1 && 1 <= n + 3 - 1 - 1 && n + 3 - 1 - 1 < n + 3) = true := by
              simp only [Bool.and_eq_true, decide_eq_true_eq]
              omega
            have hstep : foldlMin0 (n + 3)
                (fun b => let c := n + 3 - 1 - b; if 1 <= b && b <= c && c < n + 3 then evalBeta b + evalBeta c else n + 3)
                (n + 3) <= evalBeta 1 + evalBeta (n + 3 - 1 - 1) := by
              simpa [hcond] using hfold2
            have htot_le := Nat.le_trans hfold1 hstep
            have hb_le : evalBeta 1 <= r := by change 1 <= r; exact hr1
            have hc_le : evalBeta (n + 3 - 1 - 1) <= 2 ^ d := by
              apply (ih (n + 3 - 1 - 1) (2 ^ d) (by omega)).mpr
              rw [gouldSum_pow2 d]; omega
            omega
          · let rem := n + 3 - C_cap
            have hrem3 : 3 <= rem := by omega
            have hrem_ub : rem <= 2 * A_cap := by omega
            let a := rem / 2
            let b := rem - a
            have ha1 : 1 <= a := by omega
            have hab : a <= b := by omega
            have hba_cap : b <= A_cap := by omega
            have hbc_cap : b <= C_cap := by omega
            have hca_lt : C_cap < n + 3 := by omega
            have ha_lt : a < (n + 3) / 3 + 1 := by omega
            have hb_lt : b < n + 3 := by omega
            have hfold1 := foldlMin0_le_mem ((n + 3) / 3 + 1)
              (fun a' => foldlMin0 (n + 3) (fun b' =>
                let c := n + 3 - a' - b'
                if a' <= b' && b' <= c && c < n + 3 then evalBeta b' + evalBeta c else n + 3) (n + 3))
              (n + 3) a ha_lt
            have hfold2 := foldlMin0_le_mem (n + 3)
              (fun b' => let c := n + 3 - a - b'; if a <= b' && b' <= c && c < n + 3 then evalBeta b' + evalBeta c else n + 3)
              (n + 3) b hb_lt
            have hsub_c : n + 3 - a - b = C_cap := by omega
            have hcond : (a <= b && b <= n + 3 - a - b && n + 3 - a - b < n + 3) = true := by
              simp only [Bool.and_eq_true, decide_eq_true_eq]
              omega
            have hstep : foldlMin0 (n + 3)
                (fun b' => let c := n + 3 - a - b'; if a <= b' && b' <= c && c < n + 3 then evalBeta b' + evalBeta c else n + 3)
                (n + 3) <= evalBeta b + evalBeta C_cap := by
              have htmp : foldlMin0 (n + 3)
                  (fun b' => let c := n + 3 - a - b'; if a <= b' && b' <= c && c < n + 3 then evalBeta b' + evalBeta c else n + 3)
                  (n + 3) <= evalBeta b + evalBeta (n + 3 - a - b) := by
                simpa [hcond] using hfold2
              simpa [hsub_c] using htmp
            have htot_le := Nat.le_trans hfold1 hstep
            have hb_le : evalBeta b <= r := (ih b r (by omega)).mpr hba_cap
            have hc_le : evalBeta C_cap <= 2 ^ d := by
              apply (ih C_cap (2 ^ d) hca_lt).mpr
              rw [gouldSum_pow2 d]; exact Nat.le_refl _
            omega

theorem beta_le_iff_le_gouldSum_all_N_k (N k : Nat) :
    evalBeta N <= k <-> N <= gouldSum k :=
  beta_le_iff_le_gouldSum_aux N N k (Nat.le_refl _)

/-- Universal Minimax Duality Theorem for ALL `k >= 1`. -/
theorem beta_M_duality_all_k (k : Nat) (hk : 1 <= k) :
    evalBeta (evalMaxVerts k) = k /\ evalBeta (evalMaxVerts k + 1) = k + 1 := by
  rw [M_eq_gouldSum_all_k k hk]
  have hle1 : evalBeta (gouldSum k) <= k :=
    (beta_le_iff_le_gouldSum_all_N_k (gouldSum k) k).mpr (Nat.le_refl _)
  have hge1 : k <= evalBeta (gouldSum k) := by
    by_cases hlt : evalBeta (gouldSum k) <= k - 1
    · have hback := (beta_le_iff_le_gouldSum_all_N_k (gouldSum k) (k - 1)).mp hlt
      have hk1 : k = (k - 1) + 1 := by omega
      have hgs : gouldSum k = gouldSum (k - 1) + 2 ^ popcount (k - 1) := by
        calc
          gouldSum k = gouldSum ((k - 1) + 1) := by rw [← hk1]
          _ = gouldSum (k - 1) + 2 ^ popcount (k - 1) := rfl
      have hp : 1 <= 2 ^ popcount (k - 1) := Nat.one_le_pow _ 2 (by omega)
      omega
    · omega
  have hle2 : evalBeta (gouldSum k + 1) <= k + 1 := by
    apply (beta_le_iff_le_gouldSum_all_N_k (gouldSum k + 1) (k + 1)).mpr
    rw [gouldSum_succ]
    have hp : 1 <= 2 ^ popcount k := Nat.one_le_pow _ 2 (by omega)
    omega
  have hgt2 : ¬ (evalBeta (gouldSum k + 1) <= k) := by
    intro h
    have hb := (beta_le_iff_le_gouldSum_all_N_k (gouldSum k + 1) k).mp h
    omega
  exact ⟨by omega, by omega⟩

-- ============================================================
-- PART 5: Concrete Theorems (Subadditivity Gap + Conlon-Fox Exponent)
-- ============================================================

theorem theorem1_subadditivity_strict_gap :
    evalBeta 5 = 3 /\ evalBeta 2 + evalBeta 2 = 4 := by
  decide

def checkNonPow2Gould32 : Bool :=
  (List.range 30).all (fun idx =>
    let k := idx + 3
    if k == 4 || k == 8 || k == 16 || k == 32 then true
    else (gouldSum k) ^ 53 < k ^ 84)

theorem theorem1_nonpow2_log_ratio_all_to_32 : checkNonPow2Gould32 = true := by
  decide

theorem theorem1_nonpow2_M_bound_32 (k : Nat) (hk3 : 3 <= k) (hk32 : k <= 32)
    (h4 : k != 4) (h8 : k != 8) (h16 : k != 16) (h32 : k != 32) :
    (evalMaxVerts k) ^ 53 < k ^ 84 := by
  rw [M_eq_gouldSum_all_k k (by omega)]
  have hall := List.all_eq_true.mp theorem1_nonpow2_log_ratio_all_to_32 (k - 3) (List.mem_range.mpr (by omega))
  have hk_eq : k - 3 + 3 = k := by omega
  dsimp at hall
  rw [hk_eq] at hall
  have hcond : (k == 4 || k == 8 || k == 16 || k == 32) = false := by
    simp only [Bool.or_eq_false_iff, beq_eq_false_iff_ne]
    refine ⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩ <;> intro heq <;> subst heq <;> simp at *
  rw [hcond] at hall
  simp only [Bool.false_eq_true, ite_false, decide_eq_true_eq] at hall
  exact hall

-- ============================================================
-- PART 6: Theorem 2 (Minimal Non-IT Obstruction H_3 & Fano Threshold)
-- ============================================================

abbrev Edge3 := Nat × Nat × Nat

def sortTriple (a b c : Nat) : Edge3 :=
  if a <= b then
    if b <= c then (a, b, c)
    else if a <= c then (a, c, b) else (c, a, b)
  else
    if a <= c then (b, a, c)
    else if b <= c then (b, c, a) else (c, b, a)

def edgeColorClass (col : Nat -> Nat) (e : Edge3) : Nat :=
  let (a, b, c) := e
  let ca := col a
  let cb := col b
  let cc := col c
  if ca == cb && cb == cc then ca
  else if ca != cb && cb != cc && ca != cc then 3
  else 4

def checkAllValid (col : Nat -> Nat) : List Edge3 -> Bool
  | [] => true
  | e :: rest => edgeColorClass col e != 4 && checkAllValid col rest

def insertSortedUnique (v : Nat) : List Nat -> List Nat
  | [] => [v]
  | x :: xs =>
    if v < x then v :: x :: xs
    else if v == x then x :: xs
    else x :: insertSortedUnique v xs

def activeVerts : List Edge3 -> List Nat
  | [] => []
  | (a, b, c) :: rest =>
    insertSortedUnique a (insertSortedUnique b (insertSortedUnique c (activeVerts rest)))

/-- Depth-`O(|V|)` branching tripartition search over active vertices (`0` maxRecDepth overhead).
    Head vertex is placed in part `0` by 3-part symmetry. -/
def assignVertsAndCheck (edges : List Edge3) (recCheck : List Edge3 -> Bool)
    (col : Nat -> Nat) : List Nat -> Bool
  | [] =>
    if checkAllValid col edges then
      let e0 := edges.filter (fun e => edgeColorClass col e == 0)
      let e1 := edges.filter (fun e => edgeColorClass col e == 1)
      let e2 := edges.filter (fun e => edgeColorClass col e == 2)
      e0.length < edges.length && e1.length < edges.length && e2.length < edges.length &&
      recCheck e0 && recCheck e1 && recCheck e2
    else false
  | v :: rest =>
    assignVertsAndCheck edges recCheck (fun x => if x == v then 0 else col x) rest ||
    assignVertsAndCheck edges recCheck (fun x => if x == v then 1 else col x) rest ||
    assignVertsAndCheck edges recCheck (fun x => if x == v then 2 else col x) rest

def checkITFuel : Nat -> List Edge3 -> Bool
  | 0, edges => edges.isEmpty
  | fuel + 1, edges =>
    if edges.length <= 1 then true
    else
      match activeVerts edges with
      | [] => true
      | _ :: rest => assignVertsAndCheck edges (checkITFuel fuel) (fun _ => 0) rest

def isIteratedTripartite (_n : Nat) (edges : List Edge3) : Bool :=
  checkITFuel edges.length edges

def k4Minus : List Edge3 := [(0, 1, 2), (0, 1, 3), (0, 2, 3)]

def h2Edges : List Edge3 :=
  [(0, 1, 2), (0, 1, 3), (2, 3, 4), (3, 4, 5), (0, 4, 5)]

def h3Comp0 : List Edge3 := [(0, 1, 2), (0, 1, 3)]
def h3Comp1 : List Edge3 := [(2, 3, 4), (2, 3, 5)]
def h3Comp2 : List Edge3 := [(0, 4, 5), (1, 4, 5)]
def h3Edges : List Edge3 := [(0, 1, 2), (0, 1, 3), (0, 4, 5), (1, 4, 5), (2, 3, 4), (2, 3, 5)]

def c3LinEdges : List Edge3 := [(0, 1, 2), (2, 3, 4), (4, 5, 0)]

def fanoEdges : List Edge3 :=
  [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]

def pairInterSize (e1 e2 : Edge3) : Nat :=
  let (a, b, c) := e1
  let (x, y, z) := e2
  let mem (u : Nat) := if u == x || u == y || u == z then 1 else 0
  mem a + mem b + mem c

def allPairsAtMostOne (edges : List Edge3) : Bool :=
  (List.range edges.length).all (fun i =>
    (List.range edges.length).all (fun j =>
      if i < j then
        let e1 := edges.getD i (0, 0, 0)
        let e2 := edges.getD j (0, 0, 0)
        pairInterSize e1 e2 <= 1
      else true))

theorem theorem2_minimal_obstructions :
    isIteratedTripartite 4 k4Minus = false /\
    isIteratedTripartite 6 h2Edges = false /\
    isIteratedTripartite 6 h3Edges = false := by
  decide

theorem theorem2_h3_minimal_3comp_and_linear_c3 :
    isIteratedTripartite 6 (h3Comp0 ++ h3Comp1) = true /\
    isIteratedTripartite 6 (h3Comp0 ++ h3Comp2) = true /\
    isIteratedTripartite 6 (h3Comp1 ++ h3Comp2) = true /\
    isIteratedTripartite 6 (c3LinEdges.map (fun (a, b, c) => sortTriple a b c)) = true := by
  decide

theorem theorem2_fano_linear_and_7_of_7_single_del_non_IT :
    allPairsAtMostOne fanoEdges = true /\
    isIteratedTripartite 7 fanoEdges = false /\
    ((List.range 7).all (fun drop =>
      let sub6 := (List.range 7).filter (· != drop) |>.map (fun idx => fanoEdges.getD idx (0, 0, 0))
      !isIteratedTripartite 7 sub6)) = true := by
  decide

theorem theorem2_fano_21_of_21_double_del_IT :
    ((List.range 7).all (fun i =>
      (List.range 7).all (fun j =>
        if i < j then
          let sub5 := (List.range 7).filter (fun idx => idx != i && idx != j)
            |>.map (fun idx => fanoEdges.getD idx (0, 0, 0))
          isIteratedTripartite 7 sub5
        else true))) = true := by
  decide

-- ============================================================
-- PART 7: Theorem 3 (Conlon-Fox Thm 3.1 Coloring on K_6^(3) -> H_3)
-- ============================================================

/-- Exact Conlon-Fox Thm 3.1 5-rule coloring table `(phi, g, f1, f2, f3)` on pairs `(u < v)`. -/
def thm31Entry : Nat -> Nat -> Nat × Nat × Nat × Nat × Nat
  | 0, 1 => (10, 1, 0, 11, 12)
  | 1, 2 => (11, 2, 10, 0, 12)
  | 1, 3 => (11, 2, 10, 0, 12)
  | 0, 2 => (12, 3, 10, 11, 0)
  | 0, 3 => (12, 3, 10, 11, 0)
  | 2, 3 => (20, 1, 0, 21, 22)
  | 3, 4 => (21, 2, 20, 0, 22)
  | 3, 5 => (21, 2, 20, 0, 22)
  | 2, 4 => (22, 3, 20, 21, 0)
  | 2, 5 => (22, 3, 20, 21, 0)
  | 0, 4 => (30, 1, 0, 31, 32)
  | 1, 4 => (30, 1, 0, 31, 32)
  | 4, 5 => (31, 2, 30, 0, 32)
  | 0, 5 => (32, 3, 30, 31, 0)
  | 1, 5 => (32, 3, 30, 31, 0)
  | _, _ => (0, 0, 0, 0, 0)

def evalThm31Red (f1Override02 : Nat) : List Edge3 :=
  (List.range 6).flatMap (fun u =>
    (List.range 6).flatMap (fun v =>
      (List.range 6).filterMap (fun w =>
        if u < v && v < w then
          let (cuv, guv, _, f2uv, f3uv) := thm31Entry u v
          let (cvw, gvw, f1vw, _, f3vw) := thm31Entry v w
          let (cuw, guw, f1uw0, f2uw, _) := thm31Entry u w
          let f1uw := if u == 0 && w == 2 && f1Override02 != 0 then f1Override02 else f1uw0
          if cuv != cvw && cvw != cuw && cuv != cuw &&
             guv == 1 && gvw == 2 && guw == 3 &&
             f1uw == cuv && f1vw == cuv &&
             f2uv == cvw && f2uw == cvw &&
             f3uv == cuw && f3vw == cuw then
            some (u, v, w)
          else none
        else none)))

theorem thm31_k6_produces_exact_h3 : evalThm31Red 0 = h3Edges := by
  decide

theorem thm31_rule3_perturbation_5edges :
    (evalThm31Red 99).length = 5 /\ !((0, 1, 2) ∈ evalThm31Red 99) = true := by
  decide

end GouldMinimax

#print axioms GouldMinimax.M_eq_gouldSum_all_k
#print axioms GouldMinimax.beta_le_iff_le_gouldSum_all_N_k
#print axioms GouldMinimax.gouldSum_minimax_ineq
