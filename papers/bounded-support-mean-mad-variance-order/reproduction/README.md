# Bounded-Support Mean--MAD--Variance Order-Statistic and Range Envelopes

Manuscript `SELF-24961794-H44` (`1.0.2`), companion to Concept DOI `10.5281/zenodo.24961794`.

## Contents
- `paper/main.pdf` — Compiled manuscript (A4, 2 pages).
- `paper/main.tex` — LaTeX source.
- `verification/verify_mmv_order_stat_envelopes.py` — Standard-library exact rational verifier.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_mmv_order_stat_envelopes.py
python3 -I -B -O verification/verify_mmv_order_stat_envelopes.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25459242
