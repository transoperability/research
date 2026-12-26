# Exact Tetradecic Closure Modulo $3^{46}$ and Full Contiguous Support of $Q_{81}^{14}$

- Version: `1.0.0` (December 20, 2026)
- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- Web: https://www.transoperability.com | https://www.transoperability.org

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig_tetradecic_mod81.png`
- `verification/verify_mod8862938119652501095929_tetradecic.py` (82/82 exact checks, pure stdlib, dual-mode deterministic)
- `generate_fig.py`
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod8862938119652501095929_tetradecic.py
python3 -I -B -O verification/verify_mod8862938119652501095929_tetradecic.py
```
Both modes produce identical output (`passed=82 failed=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25444476
