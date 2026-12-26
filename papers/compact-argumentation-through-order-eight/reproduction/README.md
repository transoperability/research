# LIVING-536-24981600 (1.0.5)

**Title:** Stable extensions and stage separation in compact argumentation frameworks through order eight
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
**Baseline DOI:** https://doi.org/10.5281/zenodo.24981600

## Contents
- `paper/LIVING-536-24981600_PEN1_1.0.5.tex`: LaTeX source (Version 1.0.5, 17 December 2026)
- `paper/LIVING-536-24981600_PEN1_1.0.5.pdf`: Compiled 17-page US Letter PDF
- `verification/verify_witnesses_536_105rc1.py`: Pure-integer dual-mode (`-I -B` and `-I -B -O`) verifier for `n=1..4` (4,165 AFs), witnesses `P`, `Q`, `H`, one-step completion stabilization for `Q` and `H` (Proposition 1), isolated-argument paddings `P+I1`, `Q+I1`, `H+I1`, and 8 negative controls
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Verification
```bash
sha256sum -c SHA256SUMS
env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -W default verification/verify_witnesses_536_105rc1.py
env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O -W default verification/verify_witnesses_536_105rc1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25383122
