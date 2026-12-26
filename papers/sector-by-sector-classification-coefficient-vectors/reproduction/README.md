# Sector-by-Sector Classification of Coefficient Vectors in One-Loop HVBM Polarized Gluon Mixing

Version 1.0.2 (December 24, 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ | https://www.transoperability.org/
ORCID: https://orcid.org/0009-0007-6512-3326
Concept DOI: 10.5281/zenodo.25588590 (previous version: 10.5281/zenodo.25588591)

## Contents
- `hvbm-polarized-gluon-sectors.pdf` — 5-page A4 short note (Version 1.0.2).
- `hvbm-polarized-gluon-sectors.tex` — LaTeX source (`pdflatex` 2x, 0 errors, 0 warnings, 0 overfull/underfull boxes).
- `check_independent_hvbm_gluon.py` — Independent exact rational checker (20/20 PASS; `--mutate 1|2|3` exit 1).
- `verify_hvbm_gluon_release.py` — Release verifier (8/8 PASS; `--negative` exit 1; note: residue gate quotes residues rather than deriving them).
- `HVBMGluonMixing.lean` — Lean 4 core (integer arithmetic on the active 4x4 block only; no `sorry`/axioms; not recompiled in this release).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25610892
