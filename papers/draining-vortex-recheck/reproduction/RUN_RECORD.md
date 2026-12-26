# Run Record — draining-vortex-recheck-1.0.3

Date: 2026-12-26
Concept DOI: https://doi.org/10.5281/zenodo.25617818
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25634894

## Dual-Mode Python Execution

- `check_independent_draining_vortex.py`:
  - `python3 -I -S -B -W error`: exit 0, stderr 0 bytes, `8/8 PASS`.
  - `python3 -I -S -B -O -W error`: exit 0, stderr 0 bytes, byte-identical output.
  - `--mutate 1` through `--mutate 5`: all exit 1, rejecting altered `A(xi)`
    leading term, altered `Q_D` constant term, altered `K` constant term,
    altered jump head-loss relation, and altered dry-edge factor.
  - `--mutate 9`: exit 2 (`invalid mutation id (expected 1..5)`).
- `draining_vortex_verifier.py`:
  - `python3 -I -S -B -W error`: exit 0, stderr 0 bytes.
  - `python3 -I -S -B -O -W error`: exit 0, stderr 0 bytes, byte-identical output.
  - Scope note: Eq. (10) reduction check is a 20-point grid; curvature check
    (check 8) uses units `g = 1`; excluding checks 4, 12, 15, and 16 leaves 12
    substantive rows (11 if check 14 is also excluded).

## Proposition 2 Exact Rational Certification

- Bivariate reduction modulo `A(xi) x^2 + B(xi) x + C(xi) = 0` verified
  symbolically in `Q[xi]`: numerator of `alpha(xi)` matches
  `-30 xi (xi - 1) p_5(xi)` and numerator of `beta(xi)` matches `-2 xi^2 p_6(xi)`
  identically.
- Exact Sturm root counts on `(3/5, 3/4)`: `D_3` = 1, `Q_D` = 1, `p_5` = 0,
  `p_6` = 0.
- Endpoint signs: `p_5(3/5) = -47438/3125 < 0`, `p_5(3/4) = -1637/128 < 0`,
  `p_6(3/5) = 282538/15625 > 0`, `p_6(3/4) = 4993/256 > 0`.
- Numerical observations: `K(xi_C, 0) = -21 + 3 sqrt(105) ≈ 9.7409`,
  `K(xi_D, x_D) ≈ 16.9800`.

## Lean 4 Scope

- `DrainingVortexAlgebra.lean`: pure `Init` Lean 4 (no Mathlib, no `sorry`, no
  `native_decide`). Reference log `DrainingVortexAlgebra.lean.out` records
  `rc=0`. Not re-compiled in the current build environment (no Lean 4 CLI
  installed). Scope is limited to integer polynomial identities (jump positivity
  for integer `R > 1`) and literal integer arithmetic; no PDE connection is
  formalized in Lean.

## Key Computed Values

- `xi = 73/100`: `x_- ≈ 0.022107`, `rho_- ≈ 0.021629` (`0.022`); `x_+ ≈ 0.614801`, `rho_+ ≈ 0.380729` (`0.381`)
- `xi_A = (25 - sqrt(65)) / 28` ≈ `0.6049193661`
- `xi_C = (45 - sqrt(105)) / 48` ≈ `0.7240218590`
- `xi_D` (unique root of `Q_D` in `(0, 1)`) ≈ `0.7463560045`
- `rho_D` (turning point at `xi_D`) ≈ `0.1778797528`
- At `rho = 4/5, xi_h = 2/5`: `R1 = 1485/62`, `R2 = 5445/31`, `K = -265289/3844`, `s ≈ 3.001112` (outside admissible boundary `s ≈ 2.545882` at `rho = 0.8`)
- At `rho = 4/5, xi_h = 1/2`: `R1 = 135/8`, `R2 = 0`, `K = 13081/64`, `s ≈ 2.947871` (likewise outside admissible region)

## Build

- PDF built via 3-pass `pdflatex` with `T1`/`lmodern` fonts and clean topical
  metadata. Verified via `pdfinfo` and dynamic pre-Abstract page-1 header gate.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25639484
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
