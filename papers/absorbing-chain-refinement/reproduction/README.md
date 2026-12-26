# When does sequential self-correction beat independent retries? An absorbing-chain answer

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Links: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: 0009-0007-6512-3326
Version: 1.0.4 (24 December 2026)
Concept DOI: `10.5281/zenodo.25524055`
Previous version (1.0.3): `10.5281/zenodo.25579877`

## Contents

- `main.pdf`: Compiled A4 paper.
- `main.tex`: LaTeX source.
- `fig_absorbing_chain.pdf`, `fig_absorbing_chain.png`: Dual-panel figure comparing sequential refine trajectories against the independent-retry ceiling and illustrating repeated AND-verification collapse under imperfect TPR.
- `verify_absorbing_chain.py`: Pure standard-library exact rational verifier (read-and-print only).
- `raw/make_figure.py`: Script used to generate the figures (uses `matplotlib`).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce verification

```bash
python3 -I -B verify_absorbing_chain.py
python3 -I -B -O verify_absorbing_chain.py
```

Both commands produce identical output ending with `SUMMARY PASSED=26 FAILED=0 MUTATE=0`.
Negative-control mutation checks:

```bash
python3 -I -B verify_absorbing_chain.py --mutate 1
python3 -I -B verify_absorbing_chain.py --mutate 2
python3 -I -B verify_absorbing_chain.py --mutate 3
python3 -I -B verify_absorbing_chain.py --mutate 4
```

Each mutation exits with status `1`.

## Integrity

```bash
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25524055
Previous released version (1.0.3): https://doi.org/10.5281/zenodo.25579877

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25606131
