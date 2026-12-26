# The n=4 versus n=5 Threshold and Certified Single-Sample Balance Bounds in Online Contention Resolution

Version 1.0.2 (December 26, 2026)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ | https://www.transoperability.org/
ORCID: 0009-0007-6512-3326

Concept DOI: https://doi.org/10.5281/zenodo.25615843
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25629272

## Contents

- `sample-ocrs-threshold.pdf` — compiled manuscript (6 pages, A4)
- `sample-ocrs-threshold.tex` — LaTeX source
- `scripts/check_independent_ocrs.py` — independent verifier (Parts A–H, 23 checks, 9 mutations, strict CLI argument parsing rejecting unknown flags with exit code 2); Part D certifies `c*(5) <= 272/545` against all history-dependent online policies, and Parts G1–G2 certify `0.48424` and `0.48567` by exhaustive interval subdivision
- `scripts/verify_sample_ocrs.py` — exact verifier (60 checks, Python stdlib)
- `scripts/verify_sample_ocrs.c` — matching C99 verifier (60 checks, byte-identical output)
- `scripts/sample_ocrs.lean` — Lean 4 core algebra/elimination identities (16 theorems, `n <= 4` only; not the `n = 5` online-policy bound)
- `logs/` — captured stdout logs from running the verifiers (plus bundled `sample_ocrs.lean.out` and `check_independent_ocrs.out`)
- `CITATION.cff` — machine-readable citation metadata (v1.0.2, Concept DOI)
- `CHANGELOG.md` — release notes
- `RUN_RECORD.md` — build and verification record
- `SHA256SUMS` — SHA-256 checksums for all files in the package

## Scope Disclosures

- The `n = 5` upper bound (`c*(5) <= 272/545`, `<= 323/647`) relies on Part D (`dual_general`) of `scripts/check_independent_ocrs.py` against all history-dependent online policies. The older 38-weight dual in `scripts/verify_sample_ocrs.py` covers fixed acceptance sets only.
- `scripts/sample_ocrs.lean` covers `n <= 4` algebra and elimination identities only; Lean 4 CLI was not installed in the build environment, so the bundled `logs/sample_ocrs.lean.out` is cited without re-compilation.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B scripts/check_independent_ocrs.py
python3 -I -B scripts/verify_sample_ocrs.py
cc -std=c99 -O3 -Wall -Wextra -Werror -o /tmp/verify_ocrs scripts/verify_sample_ocrs.c -lm && /tmp/verify_ocrs
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643059
