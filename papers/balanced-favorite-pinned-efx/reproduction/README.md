# A ten-good obstruction to balanced favorite-pinned EFX0 allocations

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

Homepages:
- https://www.transoperability.com/
- https://www.transoperability.org/

Version: `1.0.9` (revision of v1.0.8 `doi:10.5281/zenodo.25638759`; Concept DOI: `doi:10.5281/zenodo.24706570`; baseline v1.0.1: `doi:10.5281/zenodo.24978739`)

- `paper/main.pdf` — the paper (17 pages).
- `paper/main.tex` — LaTeX source.
- `PREDICTIONS.md`
- `certificates/efx4_m10_proof.md`
- `certificates/mapping_efx4_m10_v1.md`
- `witnesses/verify_efx4_m10_20261201.py` — baseline finite enumerations & censuses.
- `witnesses/verify_pinned_classification_20261214.py` — favorite-pinned EFX0 classification, full shape distributions, and `m >= 9` threshold extension.
- `witnesses/verify_m6_cover_and_efx_switch_20261214.py` — six-good full-region four-allocation cover and positive-value EFX assumption-switch verification.
- `witnesses/verify_strictly_positive_obstruction_20261215.py` — strictly positive and unique-favorite all-`m >= 10` obstruction verification.
- `witnesses/verify_global_min_cover_and_general_m_20261215.py` — global minimum cover cardinality `4` for `D_6`, closed-form canonical census for `m >= 4`, and all-`m >= 10` positive-value EFX extension.
- `witnesses/verify_m7_binary_min_cover_20261215.py` — seven-good binary minimum cover (`7`) and `>= 7` lower bound for `D_7`.
- `witnesses/witnesses_efx4_m10.json`

## Replay

Run from this folder:

- `python3 -I -B witnesses/verify_efx4_m10_20261201.py`
- `python3 -I -B witnesses/verify_pinned_classification_20261214.py`
- `python3 -I -B witnesses/verify_m6_cover_and_efx_switch_20261214.py`
- `python3 -I -B witnesses/verify_strictly_positive_obstruction_20261215.py`
- `python3 -I -B witnesses/verify_global_min_cover_and_general_m_20261215.py`
- `python3 -I -B witnesses/verify_m7_binary_min_cover_20261215.py`

Concept DOI: https://doi.org/10.5281/zenodo.24706570 (previous version v1.0.8: https://doi.org/10.5281/zenodo.25638759)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25644346
