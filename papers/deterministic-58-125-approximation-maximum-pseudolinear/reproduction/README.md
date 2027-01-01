# Deterministic (1 - epsilon) * 58/125 Approximation for Maximum Pseudolinear and Rectilinear Crossing Numbers

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY  
ORCID: https://orcid.org/0009-0007-6512-3326  
Website: https://www.transoperability.com  
Version: 1.0.3  
License: CC-BY-4.0  
Concept DOI: https://doi.org/10.5281/zenodo.25848941 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25848942)

## Paper Parity

- `main.pdf`: 6 pages, A4 (`595.276 x 841.89 pts`), SHA-256 `8fd0ec1b3585e4486a61dc482c24e478d962a5214eb5b470a6595252783773fc`
- `main.tex`: SHA-256 `cfd04df8f53e036e13c483883272170b66794d6f401217634204ba32fa50da56`

## Contents

- `main.pdf`: A4 paper (6 pages) with complete proofs.
- `main.tex`: LaTeX source of the paper.
- `verify_convex_crossing_approx.py`: Pure-integer Python standard-library verifier (imports `sys` only; unknown/invalid arguments exit with status `2`).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of revisions from version 1.0.0 to 1.0.3.
- `RUN_RECORD.md`: Build, checksum, and verification summary.
- `SHA256SUMS`: SHA-256 checksums for all archive files.

## Reproducibility

From the extracted top-level directory, run:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B verify_convex_crossing_approx.py
```

The Python run exits with status `0` (about 25 seconds) and prints `ALL_CHECKS_PASSED`. Running with `-O` produces identical stdout as a reproducibility check, but strips assertions and is not a verification check. Negative controls can be checked with `--negative 1` through `--negative 4` (each exits with status `1`); unknown or invalid arguments exit with status `2`.


## Revision 1.0.3 (post-release review)

Updated Open Questions wording per post-release review. `main.pdf`: 6 pages A4, SHA-256 `db2c0f45c0727b8c44b818123d5f8f3c2b043e5a9d17d9bc1289c330a110eeae`; `main.tex`: SHA-256 `d97212a7d7aa4040bf6f3640e77f31d27e4cc9dcd555dd45f44fab8c357914a5`; `verify_convex_crossing_approx.py`: SHA-256 `c5af02d9afb21b791140a6ca65c3eb1ebd238c8d6aacc4cf7c827f229532a9c2`; stdout SHA-256 `17ad9d4655b514732d2e55e6c30c89b34f4d5f6a446813a0aa1c0c2e6a1779b9`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25864628
