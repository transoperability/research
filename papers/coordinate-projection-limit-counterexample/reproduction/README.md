# A Positive Counterexample to the Limit Variant of Huh's Conjecture 1.6 and Quantitative Upper Bounds toward 2.0975 on Coordinate Projection Volumes

- **Author:** Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI · TRANSOPERABILITY
- **Version:** 1.2.3 (2026-12-18)
- **Previous version:** `10.5281/zenodo.25370467` · **Related:** `10.5281/zenodo.25329121`, `10.5281/zenodo.24979607`, `10.5281/zenodo.24979356`, `10.5281/zenodo.25183865`

## Contents
- `Jung_2026_huh-conj16-limit-20975_1.2.3.pdf` — Compiled manuscript.
- `main.tex` — LaTeX source.
- `verify_flag04_huh_limit_20975.py` — Standalone pure-stdlib exact-rational verifier (`ast`, `fractions.Fraction`; zero floats/asserts/division operators; 4 negative controls).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.md` — Build and replay record.
- `SHA256SUMS` — Cryptographic checksums for all release files.

## Reproduction
```bash
python3 -I -B verify_flag04_huh_limit_20975.py
python3 -I -B -O verify_flag04_huh_limit_20975.py
```

Expected output (identical in both modes, `DIFF=0`):
```
FLAG04_HUH_LIMIT_VERIFIED AST_BAD=0 SPEC=OK LEN5_TUPLES=3125 C4_OBS=True BUDGETS=OK BRANCH_A=True DUALITY=True NEG_CTRL=4 STATUS=PASS_ALL
```

- Previous version: https://doi.org/10.5281/zenodo.25370467
- Prior-work credit added in 1.2.1: C. Folkerts (2026), Theorem 1.1, DOI: 10.5281/zenodo.24366445.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25383905
