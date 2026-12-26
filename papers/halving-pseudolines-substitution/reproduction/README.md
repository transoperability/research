# Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline Substitution Constructions

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.1 (Previous version: `doi:10.5281/zenodo.25578884`, December 2026)

## Contents

- `main.pdf` — Typeset manuscript (8 pages, A4).
- `main.tex` — LaTeX source for `main.pdf`.
- `verify_halving_substitution.py` — Standalone Python 3 standard-library exact integer verifier (zero floating-point arithmetic, zero `assert` statements).
- `README.md` — Package overview and reproduction commands.
- `CHANGELOG.md` — Summary of changes from Version 1.0.0 to Version 1.0.1.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Recorded dual-mode verification transcript, negative-test exit code, and environment notes.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files.

## Reproduction

Run the exact integer verifier in standard and optimized isolated modes, and check the negative-control exit code:

```bash
python3 -I -S -B -W error verify_halving_substitution.py
python3 -O -I -S -B -W error verify_halving_substitution.py
python3 -I -S -B -W error verify_halving_substitution.py --negative
```

Expected normal-mode digest: `TOTAL_FNV1A_64=d0f4f2c4830108a3` with `STATUS=PASS_ALL`. Expected `--negative` exit status: `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651398
