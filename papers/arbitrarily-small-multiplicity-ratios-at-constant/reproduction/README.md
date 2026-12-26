# Arbitrarily Small Multiplicity Ratios at Constant Apéry Height Five (v1.0.4)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)  
**ORCID:** `0009-0007-6512-3326`  
**Version:** `1.0.4` (supersedes `1.0.3`, `doi:10.5281/zenodo.25588014`; concept DOI `10.5281/zenodo.25480406`)  
**License:** CC-BY-4.0  
**Web:** https://www.transoperability.com/

## Overview

This package contains the Version 1.0.4 manuscript, LaTeX source, vector figure, and exact rational/integer Python verifier for *Arbitrarily Small Multiplicity Ratios at Constant Apéry Height Five: Zero-Gap Odd Realization, Gap-One Even Realization, and k-Block Invariance*. Following post-release review of Version 1.0.3, Version 1.0.4 corrects three proof-step justifications (Theorem 3.1(2) residue-class interval count, Theorem 3.1(4) block-0 height-2 column inventory, and Theorem 4.1(3) $b = r_0$ carry separation) and synchronizes package records while leaving all theorem statements, Table 1, Figure 1, and `verify_smallratio.py` unchanged.

## Contents

- `smallratio_1.0.4.pdf` — Compiled 17-page manuscript (PDF, 504150 bytes, SHA-256 `7437d9dc2720b899df35f87b94c9f764c7c310ec2e4657b969a98d034c73169d`).
- `main.tex` — LaTeX source for the manuscript.
- `fig_smallratio.pdf` — Vector figure (Figure 1, unchanged from Version 1.0.0).
- `make_fig_smallratio.py` — Script reproducing Figure 1.
- `verify_smallratio.py` — Pure-integer/Fraction verifier (20,076 bytes, SHA-256 `bc2313f5644a369694d95adb6047954ac871549ba431b991575aca8769a984a6`, unchanged from v1.0.1–v1.0.3).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Full version history.
- `RUN_RECORD.md` — Build and dual-mode verification log.
- `SHA256SUMS.txt` — SHA-256 checksum manifest for all release files.

## Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_smallratio.py --smoke
python3 -I -S -B -W error verify_smallratio.py --audit
python3 -I -S -B -W error verify_smallratio.py --self-test
python3 -I -S -B -W error verify_smallratio.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25593381
