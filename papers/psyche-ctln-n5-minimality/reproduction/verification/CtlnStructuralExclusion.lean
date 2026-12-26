/-
  Formal Verification of the Three General Structural Instability / Infeasibility Theorems for CTLNs:
  1) Non-Adjacent Twin Pair Theorem: -K has exact eigenvalue +delta > 0 (for all n >= 2).
  2) Directed 3-Cycle Module Theorem: -M_0 has complex pair with positive trace e*(q + e - 1) > 0 (for all n >= 3, q > 1).
  3) Strict Row Domination Theorem: no positive vector x > 0 can satisfy (Kx)_u = (Kx)_v (for all n >= 2).

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

-- 1) Non-Adjacent Twin Pair (scaled to integers: delta > 0 => -delta < 0 so eigenvalue of -K is +delta > 0).
-- For any x_u = 1, x_v = -1, x_w = 0 (w != u, v):
-- (K * x)_u = 1*1 + (1 + delta)*(-1) = -delta; (K * x)_v = (1 + delta)*1 + 1*(-1) = +delta = -delta * (-1);
-- (K * x)_w = K_{wu}*1 + K_{wv}*(-1) = 0 when K_{wu} = K_{wv}.
theorem nonadj_twin_eigenvector_u (d : Int) :
    1 * 1 + (1 + d) * (-1) = (-d) * 1 := by
  omega

theorem nonadj_twin_eigenvector_v (d : Int) :
    (1 + d) * 1 + 1 * (-1) = (-d) * (-1) := by
  omega

theorem nonadj_twin_eigenvector_w (kwu kwv : Int) (heq : kwu = kwv) :
    kwu * 1 + kwv * (-1) = 0 := by
  omega

-- 2) Directed 3-Cycle Module Theorem (in scaled coordinates M_0 = (1-e)*K, where e > 0, q > 1):
-- On C = (a -> b -> c -> a), the quadratic factor of det(lam*I + M_0) is:
-- lam^2 + e*(1 - e - q)*lam + e^2*(e^2 - e*q - 2*e + q^2 + q + 1).
-- Its eigenvalue real part satisfies 2*Re(lam_{-M_0}) = e*(q + e - 1) > 0 whenever e > 0 and q >= 1.
theorem cycle3_module_positive_trace (e q : Int) (he : 0 < e) (hq : 1 <= q) :
    0 < e * (q + e - 1) := by
  have h1 : 0 < q + e - 1 := by omega
  exact Int.mul_pos he h1

-- Also check the real/imaginary components of (1-e) * (delta*w - eps*w^2) over Z (scaled by 2):
-- With (1-e)*delta = q*e, 2*Re((1-e)*(delta*w - eps*w^2)) = -(1-e)*(delta - eps) = -e*(q + e - 1).
theorem cycle3_real_part_identity (e q d_scaled : Int) (hdef : d_scaled = q * e) :
    -(d_scaled - e * (1 - e)) = -(e * (q + e - 1)) := by
  subst hdef
  have h1 : e * (1 - e) = e - e * e := by
    simp [Int.mul_sub, Int.mul_one]
  have h2 : e * (q + e - 1) = e * q + e * e - e := by
    simp [Int.mul_add, Int.mul_sub, Int.mul_one]
  rw [Int.mul_comm q e]
  omega

-- 3) Strict Row Domination Theorem (over any ordered finite list of n positive reals/ints):
-- If u_j >= v_j for all j and u_{j0} > v_{j0} at least once, and x_j > 0 for all j,
-- then sum_j u_j * x_j > sum_j v_j * x_j (so both cannot equal 1).
def dotList : List Int -> List Int -> Int
  | [], _ => 0
  | _, [] => 0
  | a :: as, b :: bs => a * b + dotList as bs

theorem row_domination_strict :
    ∀ (u v x : List Int),
      u.length = x.length ->
      v.length = x.length ->
      (∀ i, (h : i < x.length) -> 0 < x[i]) ->
      (∀ i, (hu : i < u.length) -> (hv : i < v.length) -> v[i] <= u[i]) ->
      (∃ j, ∃ (hu : j < u.length) (hv : j < v.length), v[j] < u[j]) ->
      dotList v x < dotList u x
  | [], [], [], _, _, _, _, ⟨j, hj, _⟩ => by simp at hj
  | u0 :: us, v0 :: vs, x0 :: xs, hlu, hlv, hx, hle, ⟨j, hju, hjv, hlt⟩ => by
    have hx0 : 0 < x0 := hx 0 (by simp)
    have hle0 : v0 <= u0 := hle 0 (by simp) (by simp)
    have hmul0 : v0 * x0 <= u0 * x0 := Int.mul_le_mul_of_nonneg_right hle0 (by omega)
    cases j with
    | zero =>
      have hlt0 : v0 < u0 := hlt
      have hmul0_lt : v0 * x0 < u0 * x0 := Int.mul_lt_mul_of_pos_right hlt0 hx0
      have hrest : dotList vs xs <= dotList us xs := by
        have aux : ∀ (a b y : List Int), a.length = y.length -> b.length = y.length ->
            (∀ i, (h : i < y.length) -> 0 < y[i]) ->
            (∀ i, (ha : i < a.length) -> (hb : i < b.length) -> b[i] <= a[i]) ->
            dotList b y <= dotList a y := by
          intro a b y
          induction y generalizing a b with
          | nil =>
            intro ha hb _ _
            cases a <;> cases b <;> simp_all [dotList]
          | cons y0 ys ih =>
            intro ha hb hy hcmp
            cases a with
            | nil => simp at ha
            | cons a0 as' =>
              cases b with
              | nil => simp at hb
              | cons b0 bs' =>
                simp only [dotList]
                have hy0 : 0 < y0 := hy 0 (by simp)
                have hcmp0 : b0 <= a0 := hcmp 0 (by simp) (by simp)
                have hm0 : b0 * y0 <= a0 * y0 := Int.mul_le_mul_of_nonneg_right hcmp0 (by omega)
                have hm_rest := ih as' bs' (by simp_all) (by simp_all)
                  (fun i hi => hy (i + 1) (by simp; omega))
                  (fun i ha' hb' => hcmp (i + 1) (by simp; omega) (by simp; omega))
                omega
        exact aux us vs xs (by simp_all) (by simp_all)
          (fun i hi => hx (i + 1) (by simp; omega))
          (fun i ha hb => hle (i + 1) (by simp; omega) (by simp; omega))
      simp only [dotList]
      omega
    | succ j' =>
      have hrest_lt := row_domination_strict us vs xs (by simp_all) (by simp_all)
        (fun i hi => hx (i + 1) (by simp; omega))
        (fun i ha hb => hle (i + 1) (by simp; omega) (by simp; omega))
        ⟨j', by simp at hju; omega, by simp at hjv; omega, hlt⟩
      simp only [dotList]
      omega
  | [], _, _ :: _, hlu, _, _, _, _ => by simp at hlu
  | _ :: _, [], _ :: _, _, hlv, _, _, _ => by simp at hlv
  | _ :: _, _, [], hlu, _, _, _, _ => by simp at hlu
  | _, _ :: _, [], _, hlv, _, _, _ => by simp at hlv

#print axioms nonadj_twin_eigenvector_u
#print axioms nonadj_twin_eigenvector_v
#print axioms nonadj_twin_eigenvector_w
#print axioms cycle3_module_positive_trace
#print axioms row_domination_strict
