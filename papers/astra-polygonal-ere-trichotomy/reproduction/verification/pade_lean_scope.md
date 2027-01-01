# Lean Verification Scope — POLYGONAL_ERE_TRICHOTOMY

STATUS: COMPLETE

## Scope and Environment
- File: `verification/PolygonalEreCoercivityFullPade.lean`
- Imports: Lean 4 core `Init` only (zero Mathlib, zero external packages).
- Build check: `lean -DwarningAsError=true verification/PolygonalEreCoercivityFullPade.lean` exited with code `0` and `0` warnings.
- Sorry count: `0` (`sorryAx` absent from all `#print axioms` outputs).

## Formalized Universal Theorems (Arbitrary `k, eta, m, s, a, b, cSq, h, p, q, u, v, x : Int`)
1. `PolygonalEre.reflection_preserves_resonantPoly`: `resonantPoly b a cSq = resonantPoly a b cSq`.
2. `PolygonalEre.reflection_preserves_detShifted`: `detShifted b a cSq h = detShifted a b cSq h`.
3. `PolygonalEre.resonant_det_identity`: on `resonantPoly a b cSq = 0`, `4*(a*b - cSq) = -(a - 3*b + 3)*(3*a - b - 3)`.
4. `PolygonalEre.se_constant_identity`: exact tridiagonal constant-mode identity `2*k^2 - k*(k-1)*(1+eta) - k*(k+1)*(1-eta) = 2*eta*k`.
5. `PolygonalEre.se_linear_identity`: exact tridiagonal linear-mode identity `2*k^3 - k*(k-1)^2*(1+eta) - k*(k+1)^2*(1-eta) = 2*(2*eta*k - 1)*k`.
6. `PolygonalEre.m_matrix_weighted_split`: exact 2x2 weighted M-matrix energy splitting identity `(B.2)`.
7. `PolygonalEre.pade21_square_gap`: `(8 + 8*x + x^2)^2 - (8 + 4*x)^2*(1 + x) = x^4`.
8. `PolygonalEre.l0_pade_cleared_identity`: universal cleared `Pade [2,1]` identity showing `L_0(k) - 1/8 >= k/(2*(2k-1)*(2k+3))` for all `k >= 2`.
9. `PolygonalEre.l1_pade_cleared_ge_half_k`: universal `k = m + 2 >= 2` cleared `Pade [2,1]` lower bound `L_1(k) >= k/2` via positive `415 + 547*m + 232*m^2 + 32*m^3`.
10. `PolygonalEre.u2_half_nonneg_all_k_ge_2_all_eta`: universal bivariate nonnegativity of cleared `(U2)` remainder at `E = 1/2` for ALL `m >= 0, s >= 0` (`k = m + 2 >= 2`, `eta = 1/(1+s) in (0, 1]`).
11. `PolygonalEre.u2_tenth_nonneg_all_k_ge_2_all_eta`: universal bivariate nonnegativity of cleared `(U2)` remainder at `E = 1/10` for ALL `m >= 0, s >= 0` (`k = m + 2 >= 2`, `eta = 1/(1+s) in (0, 1]`).

12. `PolygonalEre.u2_strong_half_nonneg` and
    `PolygonalEre.u2_strong_tenth_nonneg`: all coefficients of the full
    Padé remainder are nonnegative at the two values of E. Lean verifies
    their evaluation at nonnegative integer arguments. The manuscript
    extends the sign to real s >= 0 by monomial nonnegativity.

## Exact `#print axioms` Transcript
```
'PolygonalEre.reflection_preserves_resonantPoly' depends on axioms: [propext, Quot.sound]
'PolygonalEre.reflection_preserves_detShifted' depends on axioms: [propext]
'PolygonalEre.resonant_det_identity' depends on axioms: [propext, Quot.sound]
'PolygonalEre.se_constant_identity' depends on axioms: [propext, Quot.sound]
'PolygonalEre.se_linear_identity' depends on axioms: [propext, Quot.sound]
'PolygonalEre.m_matrix_weighted_split' depends on axioms: [propext, Quot.sound]
'PolygonalEre.pade21_square_gap' depends on axioms: [propext, Quot.sound]
'PolygonalEre.l0_pade_cleared_identity' depends on axioms: [propext, Quot.sound]
'PolygonalEre.l1_pade_cleared_ge_half_k' depends on axioms: [propext, Classical.choice, Quot.sound]
'PolygonalEre.u2_half_nonneg_all_k_ge_2_all_eta' depends on axioms: [propext, Classical.choice, Quot.sound]
'PolygonalEre.u2_tenth_nonneg_all_k_ge_2_all_eta' depends on axioms: [propext, Classical.choice, Quot.sound]
'PolygonalEre.u2_strong_half_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'PolygonalEre.u2_strong_tenth_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
```
