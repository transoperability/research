# Exact stability bounds for translated anisotropic Gaussian FTPL

Version: `1.0.0` (2027-01-01)
Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · https://www.transoperability.com

## Contents

- `paper.pdf` — Compiled A4 manuscript (4 pp. A4, Version 1.0.0).
- `paper.tex` — Self-contained LaTeX source.
- `verify_negrea_2612_49037_anisotropic_ftpl.py` — Exact-integer pure Python verifier (no external dependencies).
- `verify_negrea_2612_49037_anisotropic_ftpl.c` — Parity-matched pure-integer ISO C99 verifier source.
- `negrea_2612_49037_anisotropic_ftpl_formal.lean` — Pure `Init` Lean 4 formalization source (22 theorems).
- `CITATION.cff` — Citation metadata (no own DOI assigned).
- `CHANGELOG.md` — Release notes.
- `RUN_RECORD.txt` — Exact verification commands, stdout SHA-256, and environment notes.
- `SHA256SUMS` — SHA-256 checksums for all release files.

## Quick Verification

Run from the top folder of the unpacked archive with no arguments:

```bash
python3 -I -B verify_negrea_2612_49037_anisotropic_ftpl.py
python3 -I -B -O verify_negrea_2612_49037_anisotropic_ftpl.py
```

Both invocations exit with status `0` and produce identical stdout (`SHA-256: 76c729d625f1ab3ac302eb69dc8a8a4341ee0cae449dd02c0eca6be5dc4a0e3c`). Negative controls `--negative 1` through `--negative 4` each exit with status `1`.

Verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

## Packaging Note

Header comments and the final status sentinel line in the three code files were cleaned of internal tracking labels for public release packaging; all mathematical checks match the revised manuscript after post-release review.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25866007
