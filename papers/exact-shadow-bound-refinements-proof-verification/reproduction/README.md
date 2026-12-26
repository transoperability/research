# Exact Shadow-Bound Refinements and Proof Verification for Approximate k-Uniform Quantum States

Version: 1.0.4
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Concept DOI: 10.5281/zenodo.25574656
Prior Version: 1.0.3 (10.5281/zenodo.25619584)
Date: December 25, 2026

## Reproduction
```bash
python3 -I -S -B -W error code/verify_kuniform_shadow.py
python3 -I -S -B -O -W error code/verify_kuniform_shadow.py
python3 -I -S -B -W error code/check_series_product.py 400
```

Expected: `SUMMARY | 26/26 ALL_PASS | RC=0`.

Note: `code/check_series_product.py` cross-checks the four `q=4` Lemma V.2 exceptions (`n <= 400`) and the 242 Lemma V.7 tuples (exiting non-zero on invalid `NMAX`, `q=4` list mismatch, or V.7 failure); the five `q=3` Lemma IV.4 exceptions are verified by `code/verify_kuniform_shadow.py` (gate `G3C`).

Concept DOI: https://doi.org/10.5281/zenodo.25574656
Prior version 1.0.3 archive: https://doi.org/10.5281/zenodo.25619584
Prior version 1.0.2 archive: https://doi.org/10.5281/zenodo.25618223

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25624922
