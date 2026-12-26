# The Grand Inter-Zero Collision Law on Certified Regions (Version 1.0.3)

**Title:** The Grand Inter-Zero Collision Law on Certified Regions: Unifying Even and Odd Widths w_L in {5, ..., 12} and Lattice Transitions r in {3, 4, 5} via M_ex = 2 k_{r-1} - w_L + 2
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents
- `paper/main.tex` — LaTeX source (A4, 3 pages).
- `paper/main.pdf` — Compiled PDF manuscript.
- `paper/fig_oq108.png` — Two-panel figure.
- `verification/verify_inter_zero_collision.py` — Pure-integer dual-mode verifier (`sys` only, zero float/div/mod/assert).
- `RUN_RECORD.txt` — Revision and verification log.
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Verification
```bash
python3 -I -S -B -W error verification/verify_inter_zero_collision.py
# Expected: TOTAL: 252/252 passing checks (exit 0)

python3 -I -S -B -O -W error verification/verify_inter_zero_collision.py
# Expected: byte-identical TOTAL: 252/252 passing checks (exit 0)

python3 -I -S -B -W error verification/verify_inter_zero_collision.py --negative
# Expected: TOTAL: 0/252 passing checks (exit 1)
```

## Use of AI Tools
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Prior release archives:
- Version 1.0.2: https://doi.org/10.5281/zenodo.25553327
- Version 1.0.1: https://doi.org/10.5281/zenodo.25513368
- Version 1.0.0: https://doi.org/10.5281/zenodo.25478480
- Concept DOI: https://doi.org/10.5281/zenodo.25478479

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25603603
