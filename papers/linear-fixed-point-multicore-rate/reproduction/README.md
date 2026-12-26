# The Exact Asymptotic Rate 7/15 of Multi-Core Doubling Lifts Under the Codimension-c Bound and Small-Block Half-Rate Obstructions in L_3

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 (16 December 2026)

## Contents
- `paper/main.tex` — LaTeX source of the manuscript
- `paper/main.pdf` — Compiled PDF manuscript
- `verification/verify_multicore_rate.py` — Pure-integer, argument-free, read-only verification script
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.md` — Verification run log
- `SHA256SUMS` — Integrity manifest for all package files

## Reproducing All Verifications
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_multicore_rate.py
python3 -I -B -O verification/verify_multicore_rate.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25313005
