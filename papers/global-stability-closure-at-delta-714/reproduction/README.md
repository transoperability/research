# INTAKE-QUIN-15 — Global Stability Closure at delta <= 714 and the U_13 Phase Transition

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Version:** 1.0.1 (20 December 2026)
- **DOI:** `10.5281/zenodo.25396566` (Concept DOI `10.5281/zenodo.25082789`)
- **Paper:** `paper/main.pdf` and `paper/main.tex` (standalone copy included at archive root)

## Contents
- `verify_quin15_integration.py` — Pure standard-library Python exact-integer verifier (`collections.Counter`, `itertools.combinations`, `math.comb`, `sys`; zero `os`, `numpy`, `scipy`, `subprocess`, `float`, `assert`, `/`). Run with `python3 -I -B verify_quin15_integration.py` (negative control: `--neg-d58`).
- `certificates/verify_flagship02_sortie339.py` — Verified `delta <= 714` Python certificate (`SHA-256: 27940887ad3b72d7eb75f466a27623461c0e0e5d0e68f84d3bce481e3e8d129f`).
- `certificates/verify_flagship02_sortie339.c` — Verified `delta <= 714` ISO C99 exhaustive closure verifier (`SHA-256: 32459a4e9f3b39b44ef998843d7a379bb8d67c5364f1cb10b77939da71b3c168`).
- `certificates/Flagship0225Sortie339.lean` — Pure-`Init` Lean 4 formalization (`SHA-256: 0672ea9cf61af191c7b879df33d18dd17fedf56d1d21d111fdaf336049b23e0b`).
- `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25448512
