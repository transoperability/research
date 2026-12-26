# Cycles of Arbitrary Period in Non-Ellipsoidal Heterogeneous Hegselmann–Krause Dynamics (Version 1.0.4)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY ([https://www.transoperability.com/](https://www.transoperability.com/), [https://www.transoperability.org/](https://www.transoperability.org/))  
**ORCID:** 0009-0007-6512-3326  
**Date:** December 26, 2026  
**Concept DOI:** `10.5281/zenodo.25579995` (Previous version 1.0.3: `10.5281/zenodo.25628609`)  
**Status:** Preprint

## Contents
- `paper/main.tex` — LaTeX source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `scripts/verify_hk_nonellipsoidal.py` — Exact rational (`fractions.Fraction` only, zero floats, AST-clean) verifier for 5-agent HK escape orbits and symmetry breaking.
- `scripts/audit_hk_nonellipsoidal.py` — Independent 6-pillar exact rational adversarial audit script (real input mutations `--mutate 1..4`, `--negative`).
- `scripts/hk_nonellipsoidal_identities.lean` — Pure `Init` Lean 4.35 algebraic identity file (13 theorems, zero `sorry`, no Mathlib).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Scope Notice
The Python scripts and Lean 4 file certify algebraic identities, finite-norm witnesses, Remark 6 no-go bounds, and the Step 5 non-smooth line obstruction (`q=(1,1,0)`). Continuum convex-geometric steps (Jordan–von Neumann, Reidemeister, Ewald–Larman–Rogers, Step 3 measure-theoretic obligations (A)–(C), Step 5 Hausdorff-continuity transfer and dual-density closure, and Step 6 Olovjanishnikov's theorem) are outlined in `paper/main.pdf`; in particular, Theorem 1 is explicitly **conditional** on the three measure-theoretic obligations (A)–(C) in Step 3 and the dual-density obligation `closure(F_D) = bd(B^o)` in Step 5.

## Reproducing Checks
```bash
python3 -I -B scripts/verify_hk_nonellipsoidal.py
python3 -I -B scripts/audit_hk_nonellipsoidal.py
python3 -I -B -O scripts/audit_hk_nonellipsoidal.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25579995
Previous version (v1.0.3): https://doi.org/10.5281/zenodo.25628609

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642111
