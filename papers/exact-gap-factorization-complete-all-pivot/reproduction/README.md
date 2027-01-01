# Exact Gap Factorization and Complete All-Pivot Characterization for Product Grids {2, 3} × {r, s}

- **Author:** Henry Chan Jung
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **ORCID:** 0009-0007-6512-3326
- **Website:** https://www.transoperability.com
- **Version:** 1.0.1 (January 2, 2027)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25417353
- **Previous version (1.0.0) DOI:** https://doi.org/10.5281/zenodo.25417354
- **Keywords:** Apéry sets, Frobenius problem, product grids, optimality gap, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents and SHA-256 Digests

- `paper/main.pdf` — `539d2277efc6d7028bc4aaaad2a120590f616d56d2148d7694aef8564bd063c5`
- `paper/main.tex` — `ee494e0bad35c3bbdd7eb0354070411c0a75aa5a5fde4ec10677a66aae182cd1`
- `verification/verify_self_w2_p01_oq37.py` — `5a9d84520820924183ecae492311fb8ae0bf4510891b7aa8a799cf24ae6e6f99`
- `RUN_RECORD.txt` — `795be4cec76a850d59210a26379ae61a162d527180712f06c1802bcddd920821`
- `CITATION.cff` — `c2bf83362e26fe11b34ae26b4c3164dfe4f0e7310806cbe3057f5c5a6d25927a`
- `CHANGELOG.md` — `7a1094abbd68f3d3152f4cbbc522a73a7c5fd536733ccfe80214ff7a7c9827b9`

All file digests match `SHA256SUMS` at the root of this archive.

## Reproduction

```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq37.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq37.py
python3 -I -B -W error verification/verify_self_w2_p01_oq37.py --negative   # expects exit 1
python3 -I -B -W error verification/verify_self_w2_p01_oq37.py --bogus      # expects exit 2
```

Expected normal output ends with:
`SUMMARY PASSED=22 FAILED=0 THREE_CHECKS=10 GRID_PAIRS=12 PIVOT_CHECKS=48 ZERO_GAP_PAIRS=4`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876947
