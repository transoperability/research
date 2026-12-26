# Neighbor Cancellation, Non-Neighbor Collapse, and Mutual Neighbor Veto in Multi-Hub Clusters under avg-EQ (v1.0.1)

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliation:** B2AGI · TRANSOPERABILITY, Seoul, South Korea  
**DOI:** `10.5281/zenodo.25466267`  
**Version:** 1.0.1 (2026-12-22)

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled A4 PDF manuscript.
- `verification/verify_multihub_avg_eq.py` — Standalone exact-rational verifier (`fractions.Fraction` and integers only, 123 checks, unchanged from v1.0.0).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Revision notes for v1.0.1.
- `SHA256SUMS` — SHA-256 checksums of all package files.

## Reproducing the Verification

```bash
python3 -I -S -B verification/verify_multihub_avg_eq.py
python3 -I -B -O verification/verify_multihub_avg_eq.py
```

Both modes produce identical output with `THEOREM1_CHECKS=114 THEOREM2_AND_SC_CHECKS=9 TOTAL_CHECKS=123 STATUS=PASS_ALL`.

## Notes

Version 1.0.1 applies targeted corrections following post-release review; the verification script is unchanged from v1.0.0.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25507100
