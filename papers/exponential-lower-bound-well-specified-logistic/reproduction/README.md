# Exponential lower bound for well-specified logistic regression under coordinate erasures

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Website: https://www.transoperability.com
Version: 1.0.3 (January 1, 2027)
Concept DOI: `10.5281/zenodo.25826154`
Previous public versions: `10.5281/zenodo.25838207` (1.0.2), `10.5281/zenodo.25832159` (1.0.1), `10.5281/zenodo.25826155` (1.0.0)
Keywords: logistic regression, coordinate erasures, sample complexity, moment matching, Vandermonde-Lagrange, B2AGI, Transoperability, Theory of Transoperability, ToT
License: CC-BY-4.0

## Summary
Upgrades the well-specified erased-only logistic regression sample lower bound relative to Kou, Wang, and Meka (`arXiv:2612.39885v1`, Section 6) and prior public work (GitHub issue #394) from `exp(Omega_q(min{d, R^(1/3)}))` to `Omega(eps^-1) exp(Omega_q(min{d, sqrt(B)}))` (`B = R`).

## Contents (flat root)
- `paper/main.pdf` — manuscript (A4, 8 pages, 484169 bytes, SHA-256 `1dac1bcdd72dc3d307e7348ef2fc146e698bb256a79ccf4ae712f0d8a99da43f`)
- `paper/main.tex` — LaTeX source (35975 bytes, SHA-256 `0a5b333914f995a197ffa314ad18592bceee3fcbd8a2bc92332b59061fd59b24`)
- `verify_logistic_erasures.py` — standalone exact rational verifier (stdlib only, 14223 bytes, SHA-256 `fe50de92ffbff6dfd4fb997481edae0f08ed05c7eb0b9ec40b2240d7d2907e12`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Replay
Run from the unpacked top directory:
- `sha256sum -c SHA256SUMS`
- `python3 -I -S -B -W error verify_logistic_erasures.py`
- `python3 -I -S -B -O -W error verify_logistic_erasures.py`
- Negative controls: `--negative 1` .. `--negative 4` (each exits 1)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25864651
