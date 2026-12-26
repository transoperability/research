# Exact Cusp Thresholds, Fold Geometry, and Relaxation Peaks for Saturation-Regularized Shear-Thinning Active Brownian Particles

- **Author**: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Version**: 1.0.0 (December 2026)
- **Target model**: Yi He, *Dynamical classification of active Brownian particles with self-induced shear thinning: rheometer-anchored experimental tests*, `arXiv:2612.31080v1` [cond-mat.soft] (2026), Eqs. (30)-(31).

## Contents
- `shear_thinning_abp_cusp_v1.0.0.pdf`: Compiled 7-page A4 manuscript.
- `main.tex` and `fig_cusp_folds.pdf`: LaTeX source and vector figure.
- `verify_abp_rational.py` / `verify_abp_rational.out`: Exact-rational verifier (16/16 gates PASS; supports `--negative` and `--mutate 1..4`).
- `check_independent_abp.py` / `check_independent_abp.out`: Independent verifier using Sturm sequences, 5x5 Sylvester determinants, order-25 series substitution, and completed-square identities (14/14 checks PASS; supports `--mutate 1..8`).
- `AbpRational.lean` / `AbpRational.out` and `CondMatSoftABP.lean` / `CondMatSoftABP.out`: Unmodified archival Lean 4.35 algebraic certificates (narrower scope than Theorem 1; pre-recorded `.out` logs).
- `RUN_RECORD.md`, `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS.txt`: Provenance, citation metadata, changelog, and SHA-256 manifest.

## Quick Verification
```bash
python3 -I -B verify_abp_rational.py
python3 -I -B -O verify_abp_rational.py
python3 -I -B check_independent_abp.py
python3 -I -B -O check_independent_abp.py
```

## Use of AI tools
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621200
