# Logarithmic-Over-Linear Dispersion Gap and Improved Rate Bounds on the Unit Square

- **Version:** `1.0.5` (January 2, 2027)
- **Prior public DOI:** `10.5281/zenodo.25867511` (v1.0.2; prior v1.0.1: `10.5281/zenodo.25851683`; concept DOI: `10.5281/zenodo.25840649`)
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
- **Paper:** `paper.pdf` (8 pages, A4) and LaTeX source `paper.tex`
- **Reference Preprint:** T. Huang, *The Optimal Dispersion Constant of the Unit Square*, arXiv:2612.48008v1 [math.MG; cs.CG; math.CO], December 30, 2026

## Reproducing the Verification Checks

Run from the top-level directory with no arguments:

```bash
python3 -I -B verify_huang_2612_48008.py
python3 -I -B -O verify_huang_2612_48008.py
gcc -std=c99 -O2 -Wall -Wextra -Werror verify_huang_2612_48008.c -o /tmp/verify_huang_c && /tmp/verify_huang_c
```

All three commands exit with status `0`, emit `0` bytes to stderr, and produce byte-identical stdout at integer scale `10^7`. Adversarial negative controls (`--negative 1` through `--negative 4`) exit with status `1`; invalid CLI flags exit with status `2`.

The Lean 4.35.0 certificate `verify_huang_2612_48008.lean` (pure `Init`, zero Mathlib, 22 theorems) is included in the archive; Lean was not installed in the packaging sandbox, so it was not re-executed during this build.

## Contents

- `paper.pdf` — typeset manuscript (8 pages, A4)
- `paper.tex` — LaTeX source
- `verify_huang_2612_48008.py` — pure-integer Python verifier (imports `sys` only, no floats, no file writes)
- `verify_huang_2612_48008.c` — pure-integer ISO C99 verifier
- `verify_huang_2612_48008.lean` — pure-Init Lean 4.35.0 formal certificate
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — release history
- `README.md` — reproduction instructions
- `SHA256SUMS` — SHA-256 checksums for all bundled files

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875715

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 153996 bytes, SHA-256 d41e11dc0169e3baa4eca10afd467c315a4571bc616f38a6c9668e8706a119d6. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
