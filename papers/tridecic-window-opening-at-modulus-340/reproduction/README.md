# Tridecic Window Opening at Modulus 3^40

**Title:** Tridecic Window Opening at Modulus 3^40: Full-Density Q_3^13, Complete k=1 (mod 3) Cancellation (22/0/13), and Twin Repunit Observation at h = 40
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
**Version:** 1.0.1
**Date:** 2026-12-31
**Web:** https://www.transoperability.com

## Contents
- `paper/main.tex` — LaTeX source (A4)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_tridecic_3p40.pdf` — Vector figure (panels a and b)
- `verification/verify_mod12157665459056928801_tridecic.py` — Pure Python stdlib read-only exact verifier (`passed=77 failed=0`, dual-mode deterministic, `--negative` control)
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducing
```bash
python3 -I -B verification/verify_mod12157665459056928801_tridecic.py
python3 -I -B -O verification/verify_mod12157665459056928801_tridecic.py
python3 -I -B verification/verify_mod12157665459056928801_tridecic.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858047
