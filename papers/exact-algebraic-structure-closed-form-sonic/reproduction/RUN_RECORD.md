# Run Record

Date: 2026-12-24  
Version: `1.0.1`

## Dual-Mode Exact Verification

Each Python verifier was executed under both `python3 -I -S -B` and `python3 -I -B -O`; outputs were byte-identical across modes with exit code `0`:

- `verify/verify_shock_exact.py`: `rc1=0`, `rc2=0`, byte-identical (`C00`–`C07`, 8/8 PASS).
- `verify/verify_shock_extended.py`: `rc1=0`, `rc2=0`, byte-identical (`G01`–`G16`, 16/16 PASS).
- `verify/check_independent_shock.py`: `rc1=0`, `rc2=0`, byte-identical (`ALL 1745 CHECKS PASS`).

## Negative and Mutation Controls

All 13 negative/mutation controls exited with status `1`:

- `verify_shock_exact.py`: `--negative` (`rc=1`), `--mutate 1..4` (`rc=1` each).
- `verify_shock_extended.py`: `--negative` (`rc=1`), `--mutate 1..4` (`rc=1` each).
- `check_independent_shock.py`: `--mutate 1..3` (`rc=1` each).

## Formal File Scope

- `verify/StandingShockExact.lean` (core Lean 4, no Mathlib) compiles with three theorems (`StandingShockExact.lean.out` included). Scope is strictly limited to polynomial identities and benchmark arithmetic; it does not formalize the Mach-number law derivation, closed-form sonic-radius equation, general `L(gamma)` formula, Taylor series, linearized ODE system, or simple-root argument.

## Typesetting

- `paper/main.tex` compiled twice with `pdflatex -interaction=nonstopmode -halt-on-error main.tex`: 9 pages A4, 379,527 bytes, 0 warnings, 0 overfull hboxes.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25610847
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
