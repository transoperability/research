# A sharper rate–weight bound for distance-three stabilizer codes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org
Version: 1.0.3 (25 December 2026)

## Summary

For every binary stabilizer code [[n, k, d; w]] with k >= 1, distance d >= 3, and maximum generator weight w >= 4, this paper proves

    (6w + 1)(n - k) >= 18n + 1,

equivalently R = k/n <= (6w - 17)/(6w + 1) - 1/((6w + 1)n). This lowers the asymptotic rate ceilings from 5/17 to 7/25 (w = 4), from 3/7 to 13/31 (w = 5), and from 13/25 to 19/37 (w = 6), and is pointwise stronger than the concurrent bound 15n <= (5w + 1)(n - k) of Eriksson (2026).

## Contents

- `INTAKE-LM-14_1.0.3.pdf` — typeset manuscript (8 pp., A4)
- `INTAKE-LM-14_1.0.3.tex` — LaTeX source
- `verify_rate_weight_bound.py` — stdlib-only exact-rational verifier (`python3 -I -S -B -W error` and `-O`; 13/13 benchmark codes; rejects unknown CLI flags with exit code 1)
- `raw/verify_rate_weight_bound.c` — independent integer-only ISO C99 verifier (rejects unknown CLI flags with exit code 1)
- `raw/RateWeightBoundProof.lean` — Lean 4 checker for finite integer arithmetic and case tables (does not formalize the linear-algebra steps of Lemmas 1 and 2)
- `raw/check_against_known_codes.py` — comparison script against Tables I–II of Wei et al. (arXiv:2601.19848v2)
- `RUN_RECORD.txt` — verification run record
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all files in the package

## Running the verifier

```bash
python3 -I -S -B -W error verify_rate_weight_bound.py
python3 -I -S -B -W error -O verify_rate_weight_bound.py
python3 -I -S -B -W error verify_rate_weight_bound.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25548042
Previous public version DOI (v1.0.2): https://doi.org/10.5281/zenodo.25620823

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620823

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628636
