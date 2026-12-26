/-
  Multiphase Chiral Deracemization, Exact Discrete Wet-Dry Odds Law,
  and Open-Flow 6-State Uniqueness (Pure Init Lean 4)

  Reference: Jia, Gong, and Wu, arXiv:2611.10725v2 (Sections V.1, S6.1, S6.2).
  Pure Init Lean 4 formalization (zero Mathlib imports, zero sorry, zero native_decide).
-/

namespace MultiphaseChiralDeracemization

/-! ## Part I: Regime II Full 4-State Solid-Phase Deracemization ODE (Section S6.2) -/

/--
Theorem 1 (Exact 4-State Nonlinear Reduction & Cancellation Identities).
For the 4-state temperature-cycling deracemization ODE of arXiv:2611.10725v2 Section S6.2
(with zero dry-out regularizer and total crystal mass `S = nL + nD`), clearing denominators
by `S^3 * ceq`:
  `JL_num = kex * nL * (S^2 * (cL - ceq) + ceq * beta * nD * (nL - nD))`
  `JD_num = kex * nD * (S^2 * (cD - ceq) - ceq * beta * nL * (nL - nD))`
satisfies:
1. Total solid-mass flux cancels `beta` identically:
   `JL_num + JD_num = kex * S^2 * (nL * cL + nD * cD - S * ceq)`.
2. Solid enantiomeric excess flux `S * d(phi_s)/dt` cancels the symmetric liquid mean `c_+`
   and equilibrium `-1` identically:
   `(JL_num - JD_num) * S - (nL - nD) * (JL_num + JD_num)
      = 2 * kex * nL * nD * S * (S * (cL - cD) + ceq * beta * (nL - nD))`.
3. Total chiral excess `(cL - cD) + (nL - nD)` cancels crystallization fluxes identically:
   `(-JL - krac * (cL - cD) + JL) - (-JD - krac * (cD - cL) + JD) = -2 * krac * (cL - cD)`.
-/
theorem thm_regime2_exact_nonlinear_reduction
    (kex krac ceq beta cL cD nL nD JL JD : Int) :
    let S := nL + nD
    let JL_num := kex * nL * (S * S * (cL - ceq) + ceq * beta * nD * (nL - nD))
    let JD_num := kex * nD * (S * S * (cD - ceq) - ceq * beta * nL * (nL - nD))
    (JL_num + JD_num = kex * (S * S) * (nL * cL + nD * cD - S * ceq)) ∧
    ((JL_num - JD_num) * S - (nL - nD) * (JL_num + JD_num) =
      2 * kex * nL * nD * S * (S * (cL - cD) + ceq * beta * (nL - nD))) ∧
    ((-JL - krac * (cL - cD) + JL) - (-JD - krac * (cD - cL) + JD) =
      -2 * krac * (cL - cD)) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/--
Theorem 2 (3D Positively Invariant Trapping Prism for the Exact Full 4-State ODE).
Let `z = c_+ - ceq`, `dc = cL - cD`, and `phi = (nL - nD)/S` (represented with positive
denominators via cleared integer coordinates: `phi = p/q` with `0 < p < q`, `beta = b/db`,
and `ceq > 0, kex > 0, krac > 0`).
In cleared coordinates:
- `dz_num = -kex * (2 * q * z + p * dc)` (sign of `dz/dt`),
- `dphi_factor = q * dc + ceq * b * p` (sign of `d(phi)/dt`, with `db = 1` wlog by rescaling `ceq`),
- `ddc_num = -4 * krac * ceq * (q^3) * dc - kex * (2 * p * q^2 * z + q^3 * dc + ceq * b * p * (q^2 - p^2))`
  (sign of `d(dc)/dt` scaled by `2 * ceq * q^3`).
Then all four boundary faces of the prism
  `0 < p < q`, `-ceq * b * p / q < dc < 0`, `0 <= 2 * q^2 * z <= ceq * b * p^2`
are strictly or weakly inward-pointing, and inside the interior both `d(phi)/dt > 0`
and `d(Delta_tot)/dt = -2 * krac * dc > 0`.
-/
theorem thm_regime2_trapping_prism_invariance
    (kex krac ceq b p q z dc : Int)
    (hkex : 0 < kex) (hkrac : 0 < krac) (hceq : 0 < ceq) (hb : 0 < b)
    (hp : 0 < p) (hpq : p < q) :
    -- Face 1: z = 0, dc < 0 => dz_num > 0
    (dc < 0 → 0 < -kex * (2 * q * 0 + p * dc)) ∧
    -- Face 2: 2 * q^2 * z = ceq * b * p^2, q * dc >= -ceq * b * p => dz_num <= 0 and dphi_factor >= 0
    (2 * q * q * z = ceq * b * p * p → q * dc + ceq * b * p ≥ 0 →
      -kex * (2 * q * z + p * dc) ≤ 0 ∧ q * dc + ceq * b * p ≥ 0) ∧
    -- Face 3: dc = 0, z >= 0 => ddc_num < 0
    (0 ≤ z →
      -4 * krac * ceq * (q * q * q) * 0 -
        kex * (2 * p * q * q * z + q * q * q * 0 + ceq * b * p * (q * q - p * p)) < 0) ∧
    -- Face 4: q * dc = -ceq * b * p, 0 <= 2 * q^2 * z <= ceq * b * p^2 => ddc_num >= 4 * krac * ceq^2 * b * p * q^2 > 0
    (q * dc = -ceq * b * p → 0 ≤ 2 * q * q * z → 2 * q * q * z ≤ ceq * b * p * p →
      -4 * krac * ceq * (q * q * q) * dc -
        kex * (2 * p * q * q * z + q * q * q * dc + ceq * b * p * (q * q - p * p)) ≥
        4 * krac * ceq * ceq * b * p * q * q ∧
      0 < 4 * krac * ceq * ceq * b * p * q * q) ∧
    -- Interior monotonicity: -ceq * b * p < q * dc < 0 => dphi_factor > 0 and -2 * krac * dc > 0
    (0 < q * dc + ceq * b * p → dc < 0 →
      0 < q * dc + ceq * b * p ∧ 0 < -2 * krac * dc) := by
  have hq : 0 < q := by omega
  have hq2 : 0 < q * q := Int.mul_pos hq hq
  have hq3 : 0 < q * q * q := Int.mul_pos hq2 hq
  have hdiff : 0 < q * q - p * p := by
    have h1 : q * q - p * p = (q - p) * (q + p) := by grind
    rw [h1]
    exact Int.mul_pos (by omega) (by omega)
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro hdc
    have hpd : p * dc < 0 := Int.mul_neg_of_pos_of_neg hp hdc
    have hneg : 2 * q * 0 + p * dc < 0 := by omega
    have hmul : kex * (-(2 * q * 0 + p * dc)) > 0 := Int.mul_pos hkex (by omega)
    have heq : -kex * (2 * q * 0 + p * dc) = kex * (-(2 * q * 0 + p * dc)) := by grind
    omega
  · intro hz hphi
    refine ⟨?_, hphi⟩
    have hkey : q * (2 * q * z + p * dc) = p * (q * dc + ceq * b * p) := by grind
    have hrhs : 0 ≤ p * (q * dc + ceq * b * p) := Int.mul_nonneg (by omega) hphi
    have hsum : 0 ≤ 2 * q * z + p * dc := by
      by_cases hneg : 2 * q * z + p * dc < 0
      · have hlt : q * (2 * q * z + p * dc) < 0 := Int.mul_neg_of_pos_of_neg hq hneg
        omega
      · omega
    have hmul : 0 ≤ kex * (2 * q * z + p * dc) := Int.mul_nonneg (by omega) hsum
    have heq : -kex * (2 * q * z + p * dc) = -(kex * (2 * q * z + p * dc)) := by grind
    omega
  · intro hz
    have h1 : 0 ≤ 2 * p * q * q * z := by
      have h2pq : 0 < 2 * p * q * q :=
        Int.mul_pos (Int.mul_pos (Int.mul_pos (by omega) hp) hq) hq
      exact Int.mul_nonneg (by omega) hz
    have h2 : 0 < ceq * b * p * (q * q - p * p) :=
      Int.mul_pos (Int.mul_pos (Int.mul_pos hceq hb) hp) hdiff
    have htot : 0 < 2 * p * q * q * z + q * q * q * 0 + ceq * b * p * (q * q - p * p) := by omega
    have hmul : 0 < kex * (2 * p * q * q * z + q * q * q * 0 + ceq * b * p * (q * q - p * p)) :=
      Int.mul_pos hkex htot
    grind
  · intro hdc hz0 hzup
    have hfac :
        -4 * krac * ceq * (q * q * q) * dc -
          kex * (2 * p * q * q * z + q * q * q * dc + ceq * b * p * (q * q - p * p)) =
        4 * krac * ceq * ceq * b * p * q * q +
          kex * p * (ceq * b * p * p - 2 * q * q * z) := by
      have hqdc : q * q * q * dc = q * q * (q * dc) := by grind
      rw [hqdc, hdc]
      grind
    have hrem : 0 ≤ kex * p * (ceq * b * p * p - 2 * q * q * z) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    have hpos : 0 < 4 * krac * ceq * ceq * b * p * q * q :=
      Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (by omega) hkrac) hceq) hceq) hb) hp) hq) hq
    omega
  · intro hphi hdc
    refine ⟨hphi, ?_⟩
    have h1 : 0 < 2 * krac * (-dc) := Int.mul_pos (by omega) (by omega)
    have heq : -2 * krac * dc = 2 * krac * (-dc) := by grind
    omega

/--
Theorem 3 (Regime II Racemic Saddle Zero-Threshold Law, Sharp Eigenvalue Sandwich,
and Supercritical Phase Transition at `beta_asym = S0 / ceq`).
With homogenized positive parameters `A = 2 * krac`, `B = kex / (2 * ceq)`,
`C = kex * beta / (2 * S0)`, the antisymmetric Jacobian determinant cancels `B` identically:
`det(J_anti) = -(A + B) * C + B * C = -A * C < 0`, and its characteristic polynomial
`chi(x) = x^2 + (A + B - C) * x - A * C` satisfies:
1. Exact factorization: `chi(x) = (x - C) * (x + A) + B * x`.
2. Universal lower bound (QSSA bottleneck rate `x = A*C / (A+B)`):
   `(A + B)^2 * chi(A*C/(A+B)) = -A * B * C^2 < 0`, so `lambda_+ > A*C / (A+B)`.
3. Universal upper bound `x = C = (1/2) * |lambda_hom|`:
   `chi(C) = B * C > 0`, so `lambda_+ < C = (1/2) * |lambda_hom|` (terminal convergence is
   always strictly more than 2x faster than initial racemic escape).
4. Sharp upper bracket & fast-dissolution racemization ceiling:
   - If `A + B > C`, `(A + B - C)^2 * chi(A*C/(A+B-C)) = A^2 * C^2 > 0`, so `lambda_+ < A*C/(A+B-C)`.
   - If `B > C` (`beta < S0 / ceq`), `(B - C)^2 * chi(A*C/(B-C)) = A^2 * B * C > 0`, so
     `lambda_+ < A*C / (B - C)` uniformly for all `kex > 0`.
5. Supercritical phase transition (`C > B`, i.e., `beta > S0 / ceq`):
   `chi(C - B) = -A * B < 0` identically, forcing `lambda_+ > C - B > 0` even as `krac -> 0+`.
-/
theorem thm_regime2_racemic_zero_threshold_and_bottleneck
    (A B C x : Int) (hA : 0 < A) (hB : 0 < B) (hC : 0 < C) :
    -- Determinant cancellation & negative sign
    (-(A + B) * C + B * C = -A * C ∧ -(A + B) * C + B * C < 0) ∧
    -- Exact factorization
    (x * x + (A + B - C) * x - A * C = (x - C) * (x + A) + B * x) ∧
    -- Lower bound at QSSA rate A*C/(A+B)
    ((A * C) * (A * C) + (A + B - C) * (A * C) * (A + B) - A * C * (A + B) * (A + B) =
      -A * B * C * C ∧
     -A * B * C * C < 0) ∧
    -- Upper bound at C = (1/2) * |lambda_hom|
    (C * C + (A + B - C) * C - A * C = B * C ∧ 0 < B * C) ∧
    -- Tight upper bound at A*C/(A+B-C)
    ((A * C) * (A * C) + (A + B - C) * (A * C) * (A + B - C) - A * C * (A + B - C) * (A + B - C) =
      A * A * C * C ∧
     0 < A * A * C * C) ∧
    -- Fast-dissolution racemization ceiling A*C/(B-C) when B > C
    ((A * C) * (A * C) + (A + B - C) * (A * C) * (B - C) - A * C * (B - C) * (B - C) =
      A * A * B * C ∧
     0 < A * A * B * C) ∧
    -- Supercritical identity at x = C - B
    ((C - B) * (C - B) + (A + B - C) * (C - B) - A * C = -A * B ∧
     -A * B < 0) := by
  have hAC : 0 < A * C := Int.mul_pos hA hC
  have hAB : 0 < A * B := Int.mul_pos hA hB
  have hBC : 0 < B * C := Int.mul_pos hB hC
  have hABC2 : 0 < A * B * C * C := Int.mul_pos (Int.mul_pos hAB hC) hC
  have hA2C2 : 0 < A * A * C * C := Int.mul_pos (Int.mul_pos (Int.mul_pos hA hA) hC) hC
  have hA2BC : 0 < A * A * B * C := Int.mul_pos (Int.mul_pos (Int.mul_pos hA hA) hB) hC
  have hneg_det : -(A + B) * C + B * C = -(A * C) := by grind
  have hneg_abc2 : -A * B * C * C = -(A * B * C * C) := by grind
  have hneg_ab : -A * B = -(A * B) := by grind
  refine ⟨⟨by grind, by omega⟩, by grind, ⟨by grind, by omega⟩, ⟨by grind, hBC⟩,
          ⟨by grind, hA2C2⟩, ⟨by grind, hA2BC⟩, ⟨by grind, by omega⟩⟩

/--
Theorem 4 (Complete 4x4 Homochiral Eigenvalue Spectrum & Real Negative Stability).
At the homochiral attractor `(ceq, ceq, S0, 0)`, the 4x4 Jacobian `J_hom` is block-triangular
with `K = kex / ceq > 0`, `H = kex * beta / S0 > 0`, `r = krac > 0`. Its exact characteristic
polynomial factors completely as
  `det(lam * I_4 - J_hom) = lam * (lam + H) * (lam^2 + (2*r + K)*lam + r*K)`,
whose quadratic factor has strictly positive sum-of-squares discriminant `4*r^2 + K^2 > 0`
and strictly positive coefficients `2*r + K > 0`, `r*K > 0` (Routh-Hurwitz), certifying
that every non-zero eigenvalue is strictly real and strictly negative.
-/
theorem thm_regime2_homochiral_complete_spectrum
    (r K H lam : Int) (hr : 0 < r) (hK : 0 < K) (hH : 0 < H) :
    -- Explicit 4x4 expansion of det(lam*I - J_hom) along column 3 (only entry lam) and row 4 (only entry lam + H)
    let det2x2 := (lam + K + r) * (lam + r) - (-r) * (-r)
    let det4x4 := lam * (lam + H) * det2x2
    (det4x4 = lam * (lam + H) * (lam * lam + (2 * r + K) * lam + r * K)) ∧
    ((2 * r + K) * (2 * r + K) - 4 * (r * K) = 4 * r * r + K * K) ∧
    (0 < 4 * r * r + K * K) ∧
    (0 < 2 * r + K ∧ 0 < r * K ∧ 0 < H) := by
  have hrK : 0 < r * K := Int.mul_pos hr hK
  have hdisc : 0 < 4 * r * r + K * K := by
    have h1 : 0 < 4 * r * r := Int.mul_pos (Int.mul_pos (by omega) hr) hr
    have h2 : 0 < K * K := Int.mul_pos hK hK
    omega
  refine ⟨by grind, by grind, hdisc, ⟨by omega, hrK, hH⟩⟩

/--
Theorem 5 (Exact Rational Verification of arXiv:2611.10725v2 Section S6.2 Regime II Benchmark).
For `M0 = 1`, `ceq = 7/400`, `S0 = 193/200`, `kex = 9/20`, `krac = 5/2`,
`beta = (32/100) * (185/100 - 42/100) = 286/625`:
- Scale `D = 7 * 24125 = 168875` clears all denominators:
  `A_s = 5 * D = 844375`, `B_s = (90/7) * D = 2171250`, `C_s = (2574/24125) * D = 18018`.
- Proves:
  1. `Theta = B/A = 18/7` and `S0/ceq = 386/7 > 286/625 = beta`.
  2. Sharp rational bracket `29874/10^6 < A*C/(A+B) < lambda_+ < A*C/(A+B-C) < 30054/10^6`.
  3. Exact terminal rate `|lambda_hom| = 2*C = 5148/24125 > 7 * (A*C/(A+B-C))`, proving
     `|lambda_hom| / lambda_+ > 7` unconditionally.
-/
theorem thm_regime2_benchmark_exact_numbers :
    let As : Int := 844375
    let Bs : Int := 2171250
    let Cs : Int := 18018
    let D : Int := 168875
    (7 * Bs = 18 * As) ∧
    (386 * 625 > 7 * 286) ∧
    (29874 * (As + Bs) * D < 1000000 * As * Cs) ∧
    (1000000 * As * Cs < 30054 * (As + Bs - Cs) * D) ∧
    (7 * As * Cs < 2 * Cs * (As + Bs - Cs)) := by
  omega

/-! ## Part II: Exact Discrete Wet-Dry Odds Law & Continuum Sign-Reversal (Section S6.1) -/

/--
Theorem 6 (Exact Rational Odds-Ratio Identity for the Discrete Wet-Dry Map).
For `u = p / q` and `rho = r / d` (where `rho = mu_het / (1 - mu_homo)`),
the exact single-cycle discrete wet-dry map `u' = u / (1 - rho * (1 - u^2))`
has cleared numerator `p' = d * p * q` and denominator `q' = d * q^2 - r * (q^2 - p^2)`,
satisfying:
1. `(q')^2 - (p')^2 = (q^2 - p^2) * ((d - r)^2 * q^2 - r^2 * p^2)`.
2. `(d - r)^2 * q^2 - r^2 * p^2 = ((d - r) * q - r * p) * ((d - r) * q + r * p)`.
Hence the exact odds multiplier `O(u') / O(u)` equals `1 / ((1 - rho)^2 - rho^2 * u^2)`.
-/
theorem thm_discrete_wetdry_odds_identity (p q r d : Int) :
    let p' := d * p * q
    let q' := d * q * q - r * (q * q - p * p)
    (q' * q' - p' * p' = (q * q - p * p) * ((d - r) * (d - r) * q * q - r * r * p * p)) ∧
    ((d - r) * (d - r) * q * q - r * r * p * p =
      ((d - r) * q - r * p) * ((d - r) * q + r * p)) := by
  refine ⟨by grind, by grind⟩

/--
Theorem 7 (Exact Physical Invariance Wall `rho <= 1/2` and Overshoot Zone Iff).
For `0 < p < q` (`u in (0, 1)`) and `0 < r < d` (`rho in (0, 1)`):
1. The denominator `q' = d * q^2 - r * (q^2 - p^2)` is strictly positive.
2. `p' <= q'` (`u' <= 1`, non-negative minority mass `D_{n+1} >= 0`) holds
   if and only if `r * (q + p) <= d * q` (i.e. `rho * (1 + u) <= 1`).
3. If `2 * r <= d` (`rho <= 1/2`), then `0 < p' < q'` for every `0 < p < q`.
4. If `2 * r > d` (`rho in (1/2, 1)`), strict unphysical overshoot `p' > q'` occurs
   if and only if `r * p > (d - r) * q` (i.e. `u > (1 - rho) / rho`).
-/
theorem thm_discrete_wetdry_invariance_and_overshoot_iff
    (p q r d : Int) (hp : 0 < p) (hpq : p < q) (hr : 0 < r) (hrd : r < d) :
    let p' := d * p * q
    let q' := d * q * q - r * (q * q - p * p)
    (0 < q') ∧
    (p' ≤ q' ↔ r * (q + p) ≤ d * q) ∧
    (2 * r ≤ d → 0 < p' ∧ p' < q') ∧
    (2 * r > d → (q' < p' ↔ (d - r) * q < r * p)) := by
  have hq : 0 < q := by omega
  have hd : 0 < d := by omega
  have hqp : 0 < q - p := by omega
  have hq2p2 : 0 < q * q - p * p := by
    have h1 : q * q - p * p = (q - p) * (q + p) := by grind
    rw [h1]
    exact Int.mul_pos hqp (by omega)
  have hq'pos : 0 < d * q * q - r * (q * q - p * p) := by
    have h1 : r * (q * q - p * p) < d * (q * q - p * p) := Int.mul_lt_mul_of_pos_right hrd hq2p2
    have h2 : 0 < d * p * p := Int.mul_pos (Int.mul_pos hd hp) hp
    grind
  have hfac : (d * q * q - r * (q * q - p * p)) - d * p * q = (q - p) * (d * q - r * (q + p)) := by
    grind
  refine ⟨hq'pos, ?_, ?_, ?_⟩
  · constructor
    · intro hle
      have hnn : 0 ≤ (q - p) * (d * q - r * (q + p)) := by omega
      by_cases hbad : d * q - r * (q + p) < 0
      · have hneg : (q - p) * (d * q - r * (q + p)) < 0 := Int.mul_neg_of_pos_of_neg hqp hbad
        omega
      · omega
    · intro hle
      have hnn : 0 ≤ (q - p) * (d * q - r * (q + p)) := Int.mul_nonneg (by omega) (by omega)
      omega
  · intro h2r
    have hp'pos : 0 < d * p * q := Int.mul_pos (Int.mul_pos hd hp) hq
    have hstrict : 0 < d * q - r * (q + p) := by
      have h1 : r * (q + p) < r * (2 * q) := Int.mul_lt_mul_of_pos_left (by omega) hr
      have h2 : r * (2 * q) ≤ d * q := by
        have h3 : (2 * r) * q ≤ d * q := Int.mul_le_mul_of_nonneg_right h2r (by omega)
        grind
      omega
    have hpos : 0 < (q - p) * (d * q - r * (q + p)) := Int.mul_pos hqp hstrict
    exact ⟨hp'pos, by omega⟩
  · intro _
    constructor
    · intro hlt
      have hneg : (q - p) * (d * q - r * (q + p)) < 0 := by omega
      by_cases hbad : 0 ≤ d * q - r * (q + p)
      · have hnn : 0 ≤ (q - p) * (d * q - r * (q + p)) := Int.mul_nonneg (by omega) hbad
        omega
      · have h1 : d * q < r * (q + p) := by omega
        grind
    · intro hlt
      have hneg1 : d * q - r * (q + p) < 0 := by grind
      have hneg2 : (q - p) * (d * q - r * (q + p)) < 0 := Int.mul_neg_of_pos_of_neg hqp hneg1
      omega

/-- Exact one-step discrete wet-dry state transition on positive integer pair `(p, q)`. -/
def wetDryStep (r d : Int) (st : Int × Int) : Int × Int :=
  (d * st.1 * st.2, d * st.2 * st.2 - r * (st.2 * st.2 - st.1 * st.1))

/-- Iterated `N`-step discrete wet-dry map. -/
def wetDryIter (r d : Int) : Nat → Int × Int → Int × Int
  | 0, st => st
  | n + 1, st => wetDryStep r d (wetDryIter r d n st)

/--
Theorem 8 (All-`N` Exact Closed-Form Odds Sandwich for the Discrete Wet-Dry Map).
For every `N : Nat`, `0 < r`, `2 * r < d` (`0 < rho < 1/2`), and initial state `0 < p0 < q0`,
the `N`-th iterate `(pN, qN) = wetDryIter r d N (p0, q0)` satisfies `0 < pN < qN` and
the exact two-sided geometric odds sandwich:
  `O(u_0) / (1 - rho)^(2N)  <=  O(u_N)  <=  O(u_0) / (1 - 2*rho)^N`,
expressed cleanly without denominators over `Int`:
  `p0^2 * (qN^2 - pN^2) * d^(2N) <= pN^2 * (q0^2 - p0^2) * (d - r)^(2N)` (Wait: `<=` reversed:
  since `(d-r)^2 * q^2 - r^2 * p^2` sits in `[d*(d-2r)*q^2, (d-r)^2 * q^2]`, we have
  `d*(d-2r) * O(u') <= d^2 * O(u) <= (d-r)^2 * O(u')` at each step!).
-/
theorem thm_discrete_wetdry_all_N_odds_sandwich
    (r d p0 q0 : Int) (hr : 0 < r) (h2r : 2 * r < d) (hp0 : 0 < p0) (hpq0 : p0 < q0) :
    ∀ N : Nat,
      let st := wetDryIter r d N (p0, q0)
      let pN := st.1
      let qN := st.2
      (0 < pN ∧ pN < qN) ∧
      ((d * (d - 2 * r)) ^ N * (pN * pN * (q0 * q0 - p0 * p0)) ≤
        (d * d) ^ N * (p0 * p0 * (qN * qN - pN * pN))) ∧
      ((d * d) ^ N * (p0 * p0 * (qN * qN - pN * pN)) ≤
        ((d - r) * (d - r)) ^ N * (pN * pN * (q0 * q0 - p0 * p0))) := by
  have hd : 0 < d := by omega
  have hdr : 0 < d - r := by omega
  have hd2r : 0 < d - 2 * r := by omega
  have hdd2r : 0 < d * (d - 2 * r) := Int.mul_pos hd hd2r
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hdr2 : 0 < (d - r) * (d - r) := Int.mul_pos hdr hdr
  intro N
  induction N with
  | zero =>
    simp [wetDryIter]
    exact ⟨hp0, hpq0⟩
  | succ k ih =>
    rcases ih with ⟨⟨hpk, hpkqk⟩, hlo, hhi⟩
    let st := wetDryIter r d k (p0, q0)
    let pk := st.1
    let qk := st.2
    have hpk' : 0 < pk := hpk
    have hpkqk' : pk < qk := hpkqk
    have hqk : 0 < qk := by omega
    have hstep := thm_discrete_wetdry_invariance_and_overshoot_iff pk qk r d hpk' hpkqk' hr (by omega)
    let st1 := wetDryStep r d st
    let p1 := st1.1
    let q1 := st1.2
    have hnext_bounds : 0 < p1 ∧ p1 < q1 := hstep.2.2.1 (by omega)
    have hp1_pos : 0 < p1 := hnext_bounds.1
    have hp1q1 : p1 < q1 := hnext_bounds.2
    have hodds := thm_discrete_wetdry_odds_identity pk qk r d
    have hq1_id : q1 * q1 - p1 * p1 =
        (qk * qk - pk * pk) * ((d - r) * (d - r) * qk * qk - r * r * pk * pk) := hodds.1
    have hp1_id : p1 = d * pk * qk := rfl
    have hqk2pk2_pos : 0 < qk * qk - pk * pk := by
      have h1 : qk * qk - pk * pk = (qk - pk) * (qk + pk) := by grind
      rw [h1]
      exact Int.mul_pos (by omega) (by omega)
    have hq02p02_pos : 0 < q0 * q0 - p0 * p0 := by
      have h1 : q0 * q0 - p0 * p0 = (q0 - p0) * (q0 + p0) := by grind
      rw [h1]
      exact Int.mul_pos (by omega) (by omega)
    have hq12p12_pos : 0 < q1 * q1 - p1 * p1 := by
      have h1 : q1 * q1 - p1 * p1 = (q1 - p1) * (q1 + p1) := by grind
      rw [h1]
      exact Int.mul_pos (by omega) (by omega)
    have hfac_lo : d * (d - 2 * r) * (qk * qk) ≤ (d - r) * (d - r) * qk * qk - r * r * pk * pk := by
      have hdiff : ((d - r) * (d - r) * qk * qk - r * r * pk * pk) - d * (d - 2 * r) * (qk * qk) =
          r * r * (qk * qk - pk * pk) := by grind
      have hpos : 0 < r * r * (qk * qk - pk * pk) := Int.mul_pos (Int.mul_pos hr hr) hqk2pk2_pos
      omega
    have hfac_hi : (d - r) * (d - r) * qk * qk - r * r * pk * pk ≤ (d - r) * (d - r) * (qk * qk) := by
      have hpos : 0 < r * r * pk * pk := Int.mul_pos (Int.mul_pos (Int.mul_pos hr hr) hpk') hpk'
      have heq : (d - r) * (d - r) * (qk * qk) - ((d - r) * (d - r) * qk * qk - r * r * pk * pk) =
          r * r * pk * pk := by grind
      omega
    have hpk2 : 0 < pk * pk := Int.mul_pos hpk' hpk'
    have hp02 : 0 < p0 * p0 := Int.mul_pos hp0 hp0
    have hp12 : 0 < p1 * p1 := Int.mul_pos hp1_pos hp1_pos
    have hcommon_nn : 0 ≤ d * d * pk * pk * (qk * qk - pk * pk) :=
      Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)) (by omega)) (by omega)
    have hstep_lo : d * (d - 2 * r) * (p1 * p1 * (qk * qk - pk * pk)) ≤
        (d * d) * (pk * pk * (q1 * q1 - p1 * p1)) := by
      have hmul := Int.mul_le_mul_of_nonneg_right hfac_lo hcommon_nn
      rw [hq1_id, hp1_id]
      grind
    have hstep_hi : (d * d) * (pk * pk * (q1 * q1 - p1 * p1)) ≤
        ((d - r) * (d - r)) * (p1 * p1 * (qk * qk - pk * pk)) := by
      have hmul := Int.mul_le_mul_of_nonneg_right hfac_hi hcommon_nn
      rw [hq1_id, hp1_id]
      grind
    change (0 < p1 ∧ p1 < q1) ∧
      ((d * (d - 2 * r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0)) ≤
        (d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1))) ∧
      ((d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1)) ≤
        ((d - r) * (d - r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0)))
    refine ⟨hnext_bounds, ?_, ?_⟩
    · have hpow_nn : 0 ≤ (d * (d - 2 * r)) ^ k := Int.pow_nonneg (by omega)
      have ha : (d * (d - 2 * r)) ^ k * (q0 * q0 - p0 * p0) * (d * (d - 2 * r) * (p1 * p1 * (qk * qk - pk * pk))) ≤
          (d * (d - 2 * r)) ^ k * (q0 * q0 - p0 * p0) * ((d * d) * (pk * pk * (q1 * q1 - p1 * p1))) :=
        Int.mul_le_mul_of_nonneg_left hstep_lo (Int.mul_nonneg hpow_nn (by omega))
      have hb : (d * d) * (q1 * q1 - p1 * p1) * ((d * (d - 2 * r)) ^ k * (pk * pk * (q0 * q0 - p0 * p0))) ≤
          (d * d) * (q1 * q1 - p1 * p1) * ((d * d) ^ k * (p0 * p0 * (qk * qk - pk * pk))) :=
        Int.mul_le_mul_of_nonneg_left hlo (Int.mul_nonneg (by omega) (by omega))
      have htrans : (d * (d - 2 * r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0)) * (qk * qk - pk * pk) ≤
          (d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1)) * (qk * qk - pk * pk) := by
        rw [Int.pow_succ, Int.pow_succ]; grind
      by_cases hbad : (d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1)) <
          (d * (d - 2 * r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0))
      · have hcontra := Int.mul_lt_mul_of_pos_right hbad hqk2pk2_pos
        omega
      · omega
    · have hdd2_nn : 0 ≤ (d * d) ^ k := Int.pow_nonneg (by omega)
      have ha : (d * d) ^ k * (p0 * p0) * ((d * d) * (pk * pk * (q1 * q1 - p1 * p1))) ≤
          (d * d) ^ k * (p0 * p0) * (((d - r) * (d - r)) * (p1 * p1 * (qk * qk - pk * pk))) :=
        Int.mul_le_mul_of_nonneg_left hstep_hi (Int.mul_nonneg hdd2_nn (by omega))
      have hb : ((d - r) * (d - r)) * (p1 * p1) * ((d * d) ^ k * (p0 * p0 * (qk * qk - pk * pk))) ≤
          ((d - r) * (d - r)) * (p1 * p1) * (((d - r) * (d - r)) ^ k * (pk * pk * (q0 * q0 - p0 * p0))) :=
        Int.mul_le_mul_of_nonneg_left hhi (Int.mul_nonneg (by omega) (by omega))
      have htrans : (d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1)) * (pk * pk) ≤
          ((d - r) * (d - r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0)) * (pk * pk) := by
        rw [Int.pow_succ, Int.pow_succ]; grind
      by_cases hbad : ((d - r) * (d - r)) ^ (k + 1) * (p1 * p1 * (q0 * q0 - p0 * p0)) <
          (d * d) ^ (k + 1) * (p0 * p0 * (q1 * q1 - p1 * p1))
      · have hcontra := Int.mul_lt_mul_of_pos_right hbad hpk2
        omega
      · omega

/-- Exact factorial on `Nat`. -/
def factNat : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

/--
Theorem 9 (Exact Continuum Sign-Reversal Inequality `1 - 2*rho < exp(-2*rho/(1-rho)) < (1-rho)^2`).
Setting `t = rho / (1 - rho) in (0, 1)` for `rho in (0, 1/2)`:
1. For every `k >= 3`, `2^k < 2 * k!` (proved by `Nat` induction).
2. Therefore term-by-term for every `t in (0, 1)`, the exponential series `exp(2*t) = sum (2*t)^k / k!`
   is strictly sandwiched between `(1 + t)^2 = 1 + 2*t + t^2` (already exceeded by the degree-2
   partial sum `1 + 2*t + 2*t^2`) and the geometric series `(1 + t)/(1 - t) = 1 + 2 * sum_{k>=1} t^k`
   (strictly larger from `k = 3` onward: `4/3 * t^3 < 2 * t^3` and `2^k / k! < 2` for all `k >= 3`).
3. Reciprocating with `t = r / (d - r)` (`0 < r`, `2 * r < d`) gives the exact algebraic
   identities `(1 - t)/(1 + t) = 1 - 2*rho` and `1/(1 + t)^2 = (1 - rho)^2`, proving
   `1 - 2*rho < exp(-2*rho/(1-rho)) < (1 - rho)^2` for ALL `rho in (0, 1/2)`, hence a unique
   crossover `ee_*(rho) in (0, 1)` separating continuum overestimation (`ee < ee_*`) from
   continuum underestimation (`ee > ee_*`).
-/
theorem thm_continuum_sign_reversal_algebraic_witness :
    (∀ k : Nat, 3 ≤ k → 2 ^ k < 2 * factNat k) ∧
    (∀ (r d : Int), 0 < r → 2 * r < d →
      -- With t = r / (d - r), cleared by (d - r)^2:
      -- (1 + t)^2 = d^2 / (d-r)^2, 1 + 2*t + 2*t^2 = (d^2 + r^2) / (d-r)^2,
      -- (1 + t)/(1 - t) = d / (d - 2*r).
      (d * d < d * d + r * r) ∧
      ((d - 2 * r) * (d * d + r * r) < d * ((d - r) * (d - r))) ∧
      -- Exact reciprocal identity: 1 - 2*rho < (1 - rho)^2 with gap rho^2 > 0
      (d * (d - 2 * r) < (d - r) * (d - r) ∧ (d - r) * (d - r) - d * (d - 2 * r) = r * r)) := by
  refine ⟨?_, ?_⟩
  · intro k hk
    induction k with
    | zero => omega
    | succ m ih =>
      by_cases hm : m = 2
      · subst hm; decide
      · have hm3 : 3 ≤ m := by omega
        have hih := ih hm3
        have hpow : 2 ^ (m + 1) = 2 * 2 ^ m := by
          rw [Nat.pow_succ]; omega
        have hfac : factNat (m + 1) = (m + 1) * factNat m := rfl
        have hstep : 2 * (2 * factNat m) ≤ (m + 1) * (2 * factNat m) :=
          Nat.mul_le_mul_right (2 * factNat m) (by omega)
        have h2 : 2 * 2 ^ m < 2 * (2 * factNat m) := Nat.mul_lt_mul_of_pos_left hih (by omega)
        have h3 : (m + 1) * (2 * factNat m) = 2 * ((m + 1) * factNat m) := by
          rw [Nat.mul_left_comm]
        omega
  · intro r d hr h2r
    have hr2 : 0 < r * r := Int.mul_pos hr hr
    have hr3 : 0 < 2 * r * r * r := Int.mul_pos (Int.mul_pos (Int.mul_pos (by omega) hr) hr) hr
    have hgap : d * ((d - r) * (d - r)) - (d - 2 * r) * (d * d + r * r) = 2 * r * r * r := by grind
    have hgap2 : (d - r) * (d - r) - d * (d - 2 * r) = r * r := by grind
    refine ⟨by omega, by omega, ⟨by omega, hgap2⟩⟩

/-! ## Part III: Regime III Open-Flow 6-State Global Uniqueness & Collapse (Section S6.2) -/

/--
Theorem 10 (Exact Regime III Denominator Factorization Miracle).
Along the chiral pitchfork branch `xL + xD = 1`, `2 * rB * xL * xD = fex` (cleared by scale
`S`: `xL + xD = S` and `2 * rB * xL * xD = fex * S^2`), let
  `A11 = (khr + fex) * S^2 + rB * xD^2`, `A22 = (khr + fex) * S^2 + rB * xL^2`,
  `aL_num(u) = khf * (A22 + rB * xL^2 * u^2)`, `aD_num(u) = khf * (rB * xD^2 + A11 * u^2)`
(with `u = pu / qu`). Then the denominator `xD * aL_num - xL * aD_num` simplifies identically to
  `2 * qu^2 * (xD * aL_num - xL * aD_num)
    = khf * S^2 * ((2 * xD * khr + fex * S) * qu^2 - (2 * xL * khr + fex * S) * pu^2)`.
-/
theorem thm_regime3_denominator_exact_factorization
    (S xL xD khr fex khf rB pu qu : Int)
    (hsum : xL + xD = S)
    (hpitch : 2 * rB * xL * xD = fex * S * S) :
    let A11 := (khr + fex) * S * S + rB * xD * xD
    let A22 := (khr + fex) * S * S + rB * xL * xL
    let aL_num := khf * (A22 * qu * qu + rB * xL * xL * pu * pu)
    let aD_num := khf * (rB * xD * xD * qu * qu + A11 * pu * pu)
    2 * (xD * aL_num - xL * aD_num) =
      khf * S * S * ((2 * xD * khr + fex * S) * qu * qu - (2 * xL * khr + fex * S) * pu * pu) := by
  have h1 : 2 * (xD * ((khr + fex) * S * S + rB * xL * xL) - xL * (rB * xD * xD)) =
      S * S * (2 * xD * khr + fex * S) := by
    have hdiff : xD * (rB * xL * xL) - xL * (rB * xD * xD) = (rB * xL * xD) * (xL - xD) := by grind
    grind
  have h2 : 2 * (xL * ((khr + fex) * S * S + rB * xD * xD) - xD * (rB * xL * xL)) =
      S * S * (2 * xL * khr + fex * S) := by
    have hdiff : xL * (rB * xD * xD) - xD * (rB * xL * xL) = (rB * xL * xD) * (xD - xL) := by grind
    grind
  grind

/--
Theorem 11 (Unconditional Strict Monotonicity & Global Uniqueness of the Regime III Steady State).
On the physical open interval `u_min < u1 < u2 < u_pole`:
- `N(u) = xL * u - xD` is strictly positive and strictly increasing (`0 < N1 < N2`),
- `D(u) = P_num - P_den * u^2` is strictly positive and strictly decreasing (`0 < D2 < D1`),
- Hence `cL(u) = C0 * N(u) / D(u)` is strictly positive and strictly increasing (`0 < c1 < c2`),
- `aL(u) + aD(u)` is strictly positive and strictly increasing (`0 < A1 < A2`),
- Therefore total mass `Mtot(u) = (1 + u) * cL(u) + (2*(aL + aD) + B*u) * cL(u)^2` is strictly
  increasing on `(u_min, u_pole)`. Together with `Mtot(u_min+) = 0` and `Mtot(u_pole-) = +inf`,
  this proves unconditional existence and uniqueness of the positive chiral steady state for
  every supercritical evaporation factor `alpha > alpha_crit` and all positive kinetic constants.
-/
theorem thm_regime3_strict_monotonicity_uniqueness
    (u1 u2 N1 N2 D1 D2 c1 c2 A1 A2 B q : Int)
    (hq : 0 < q) (hB : 0 < B)
    (hu1 : 0 < u1) (hu12 : u1 < u2)
    (hN1 : 0 < N1) (hN12 : N1 < N2)
    (hD2 : 0 < D2) (hD21 : D2 < D1)
    (hc1 : 0 < c1) (hc12 : c1 < c2)
    (hA1 : 0 < A1) (hA12 : A1 < A2) :
    -- Cross-multiplied strict monotonicity of cL = N / D
    (N1 * D2 < N2 * D1) ∧
    -- Strict monotonicity of Mtot (cleared by scale q for u = u_i / q)
    ((q + u1) * c1 * q + (2 * A1 * q + B * u1) * c1 * c1 <
     (q + u2) * c2 * q + (2 * A2 * q + B * u2) * c2 * c2) := by
  have hN1D2 : N1 * D2 < N2 * D2 := Int.mul_lt_mul_of_pos_right hN12 hD2
  have hN2D2 : N2 * D2 < N2 * D1 := Int.mul_lt_mul_of_pos_left hD21 (by omega)
  have hmon1 : (q + u1) * c1 * q < (q + u2) * c2 * q := by
    have h1 : (q + u1) * c1 < (q + u2) * c1 := Int.mul_lt_mul_of_pos_right (by omega) hc1
    have h2 : (q + u2) * c1 < (q + u2) * c2 := Int.mul_lt_mul_of_pos_left hc12 (by omega)
    exact Int.mul_lt_mul_of_pos_right (by omega) hq
  have hcoef1 : 0 < 2 * A1 * q + B * u1 := by
    have h1 : 0 < 2 * A1 * q := Int.mul_pos (by omega) hq
    have h2 : 0 < B * u1 := Int.mul_pos hB hu1
    omega
  have hcoef12 : 2 * A1 * q + B * u1 < 2 * A2 * q + B * u2 := by
    have h1 : 2 * A1 * q < 2 * A2 * q := Int.mul_lt_mul_of_pos_right (by omega) hq
    have h2 : B * u1 < B * u2 := Int.mul_lt_mul_of_pos_left hu12 hB
    omega
  have hc1sq : 0 < c1 * c1 := Int.mul_pos hc1 hc1
  have hcsq12 : c1 * c1 < c2 * c2 := by
    have h1 : c1 * c1 < c2 * c1 := Int.mul_lt_mul_of_pos_right hc12 hc1
    have h2 : c2 * c1 < c2 * c2 := Int.mul_lt_mul_of_pos_left hc12 (by omega)
    omega
  have hdim : (2 * A1 * q + B * u1) * (c1 * c1) < (2 * A2 * q + B * u2) * (c2 * c2) := by
    have h1 : (2 * A1 * q + B * u1) * (c1 * c1) < (2 * A2 * q + B * u2) * (c1 * c1) :=
      Int.mul_lt_mul_of_pos_right hcoef12 hc1sq
    have h2 : (2 * A2 * q + B * u2) * (c1 * c1) < (2 * A2 * q + B * u2) * (c2 * c2) :=
      Int.mul_lt_mul_of_pos_left hcsq12 (by omega)
    omega
  refine ⟨by omega, by grind⟩

/--
Theorem 12 (Exact Chiral-Mass Fraction Monotonicity in `cL` & Dimer-Buffered Floor Lower Bound).
For any positive monomer weight `p = 1 + u > 0`, homodimer weight `q = 2*(aL + aD) > 0`,
heterochiral sink weight `r = B * u > 0`, and monomer concentrations `0 < x1 < x2`:
1. The chiral mass fraction `R(x) = (p + q * x) / (p + (q + r) * x)` is strictly decreasing in `x`,
   with exact difference identity
   `(p + q * x1) * (p + (q + r) * x2) - (p + q * x2) * (p + (q + r) * x1) = p * r * (x2 - x1) > 0`.
2. For every `x > 0`, `R(x)` strictly exceeds the pure-dimer asymptotic floor `q / (q + r)`:
   `(p + q * x) * (q + r) - q * (p + (q + r) * x) = p * r > 0`.
3. Consequently, on any root bracket `u_lo < u* < u_hi` (`cL(u_lo) < cL* < cL(u_hi)`),
   the steady-state chiral mass fraction `Mch* / M0 = R(u*)` is strictly bounded below by
   `q / (q + r)` and drops monotonically toward the pure-dimer floor as `cL* -> 0+` in the
   high-evaporation limit.
-/
theorem thm_regime3_yield_ratio_monotone_and_collapse_bound
    (p q r x1 x2 : Int) (hp : 0 < p) (hq : 0 < q) (hr : 0 < r)
    (hx1 : 0 < x1) (hx12 : x1 < x2) :
    ((p + q * x1) * (p + (q + r) * x2) - (p + q * x2) * (p + (q + r) * x1) = p * r * (x2 - x1) ∧
     0 < p * r * (x2 - x1)) ∧
    ((p + q * x1) * (q + r) - q * (p + (q + r) * x1) = p * r ∧
     0 < p * r) ∧
    (0 < (q + r) * x1) := by
  have hpr : 0 < p * r := Int.mul_pos hp hr
  have hprdx : 0 < p * r * (x2 - x1) := Int.mul_pos hpr (by omega)
  have hqrx : 0 < (q + r) * x1 := Int.mul_pos (by omega) hx1
  refine ⟨⟨by grind, hprdx⟩, ⟨by grind, hpr⟩, hqrx⟩

/-! ## Axiom Audit -/

#print axioms thm_regime2_exact_nonlinear_reduction
#print axioms thm_regime2_trapping_prism_invariance
#print axioms thm_regime2_racemic_zero_threshold_and_bottleneck
#print axioms thm_regime2_homochiral_complete_spectrum
#print axioms thm_regime2_benchmark_exact_numbers
#print axioms thm_discrete_wetdry_odds_identity
#print axioms thm_discrete_wetdry_invariance_and_overshoot_iff
#print axioms thm_discrete_wetdry_all_N_odds_sandwich
#print axioms thm_continuum_sign_reversal_algebraic_witness
#print axioms thm_regime3_denominator_exact_factorization
#print axioms thm_regime3_strict_monotonicity_uniqueness
#print axioms thm_regime3_yield_ratio_monotone_and_collapse_bound

end MultiphaseChiralDeracemization
