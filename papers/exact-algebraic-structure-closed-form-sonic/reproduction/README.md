# Exact Algebraic Structure, Closed-Form Sonic Points, and First-Order Response in a Time-Steady Spherical Standing Accretion Shock

Version: `1.0.1` (2026-12-24)  
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Scope

This package accompanies the 9-page note (`paper/main.pdf`) providing exact algebraic, closed-form, and perturbative complements to the idealized time-steady, spherically symmetric standing accretion shock with pressureless free fall analyzed by Thompson, Coughlin, and Raives (2026, `arXiv:2612.28961v1`). All results apply strictly to that model and make no claim about real core-collapse supernova explosions.

## Contents

- `paper/main.tex`, `paper/main.pdf` — manuscript source and compiled 9-page A4 PDF.
- `verify/verify_shock_exact.py`, `verify/verify_shock_exact.out` — 8-gate pure-rational exact verifier (`C00`–`C07`).
- `verify/verify_shock_extended.py`, `verify/verify_shock_extended.out` — 16-gate extended exact rational verifier (`G01`–`G16`).
- `verify/check_independent_shock.py`, `verify/check_independent_shock.out` — independent exact re-implementation (1,745 checks).
- `verify/StandingShockExact.lean`, `verify/StandingShockExact.lean.out` — core Lean 4 file (no Mathlib) verifying polynomial identities and benchmark arithmetic only (not the Mach law derivation, sonic formula, general `L(gamma)` formula, Taylor series, linearized ODE, or simple-root argument).
- `RUN_RECORD.md` — reproducible command log and dual-mode / negative-control verification summary.
- `CHANGELOG.md` — version history.
- `CITATION.cff` — citation metadata.
- `SHA256SUMS` — SHA-256 digests for all packaged files.

## Reproducing the Checks

```bash
python3 -I -S -B verify/verify_shock_exact.py
python3 -I -B -O verify/verify_shock_exact.py
python3 -I -S -B verify/verify_shock_extended.py
python3 -I -B -O verify/verify_shock_extended.py
python3 -I -S -B verify/check_independent_shock.py
python3 -I -B -O verify/check_independent_shock.py
```

Negative and mutation controls (each must exit with code `1`):

```bash
python3 -I -B verify/verify_shock_exact.py --negative
python3 -I -B verify/verify_shock_exact.py --mutate 1   # through 4
python3 -I -B verify/verify_shock_extended.py --negative
python3 -I -B verify/verify_shock_extended.py --mutate 1   # through 4
python3 -I -B verify/check_independent_shock.py --mutate 1   # through 3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25610847
