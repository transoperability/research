# INTAKE-FLAG-10 — Panel HAC Negative Variance and Fejér Sum-of-Squares Repair

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Job / Version:** `INTAKE-FLAG-10` · `1.0.0` (17 December 2026)
- **Paper:** `paper/main.pdf` (5 pp., Letter) and `paper/main.tex`
- **Source Estimator Audited:** Hahn, Liao, Menzel, Vuong, and Zhou (`arXiv:2612.22043v1`, 14 Dec 2026), Section 3.2 Eqs. (17)–(19) and Section 3.3.

## Contents
- `verify_flag10_oikos15.py` — Pure standard-library Python exact-rational (`Fraction`) verifier (zero `os`, `numpy`, `scipy`, `subprocess`, `float`, `assert`, `/`). Run `python3 -I -B verify_flag10_oikos15.py`; negative controls: `--neg=hlmvz_t3`, `--neg=hlmvz_t4`, `--neg=nw_bad_scale`.
- `verify_oikos15_c99.c` — Float-free ISO C99 verifier (128-bit integer limbs, 14/14 checks).
- `Oikos15GroupedPanelHac.lean` — Pure-`Init` Lean 4 formalization (22 theorems, 0 `sorry`).
- `fatalities_panel_1982_1988.tsv` — Exact integer-scaled `AER/Fatalities` panel (48 US states, 1982–1988).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25342429
