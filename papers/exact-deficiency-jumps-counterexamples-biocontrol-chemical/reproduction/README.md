# Biocontrol CRN Deficiency Bounds — Reproduction Package (v1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.25579045
Previous release (v1.0.0): https://doi.org/10.5281/zenodo.25579046

## Contents
- `main.tex` / `biocontrol_crn_deficiency_bounds_1.0.1.pdf`: Manuscript analyzing Conjecture 1 of Banerjee, Goyal, Biswas, Verma, and Parshad (arXiv:2612.08546v1, December 2026) under the canonical one-step polynomial mass-action CRN realization ($s = 1/D(u,y)$).
- `figures/fig_deficiency_jump.pdf`: Two-panel summary figure (unbounded $D^{(k)}$ jump and exhaustive 990-pair census).
- `verification/verify_biocontrol_crn.py`: Pure-stdlib exact `Fraction`/integer 7-pillar verifier (dual-mode deterministic, `--mutate 1..4` fault injection).
- `verification/audit_biocontrol_crn_independent.py`: Auxiliary exact-integer checks of the formula $1+|U|$ and degree-1 witnesses (not an independent reconstruction of the canonical CRN; `--mutate 1..4`).
- `verification/BiocontrolCrnDeficiency.lean`: Pure `Init` Lean 4 formalization of the integer core of Theorem A and the arithmetic deductions in Theorems B and C (graph decomposition not formalized; not replayed in the build environment).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Scope
Strictly scoped to Conjecture 1 under the canonical one-step polynomial CRN realization. Conjectures 2 and 3 (bifurcation persistence and codimension increase) and transcendental functional responses are explicitly out of scope.

## Replay Instructions
```bash
python3 -I -B verification/verify_biocontrol_crn.py
python3 -I -B -O verification/verify_biocontrol_crn.py
python3 -I -B verification/verify_biocontrol_crn.py --mutate 1   # exits 1 (modes 1..4)

python3 -I -B verification/audit_biocontrol_crn_independent.py
python3 -I -B -O verification/audit_biocontrol_crn_independent.py
python3 -I -B verification/audit_biocontrol_crn_independent.py --mutate 1  # exits 1 (modes 1..4)
```
Note: The `lean` binary is not installed in the PDF build environment; `verification/BiocontrolCrnDeficiency.lean` is included for independent replay.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25610067
