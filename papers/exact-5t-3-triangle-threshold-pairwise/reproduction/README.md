# Exact Clique Thresholds for Pairwise Crossing Cuts Under Tree Packing

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Website:** https://www.transoperability.com  
**Version:** 1.0.2 (January 1, 2027)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25421484  
**Prior Versions:** v1.0.1 (`10.5281/zenodo.25438762`), v1.0.0 (`10.5281/zenodo.25421485`)

## Summary

This package contains the LaTeX source, compiled PDF, figure, and standalone pure-integer verifier for *Exact Clique Thresholds for Pairwise Crossing Cuts Under Tree Packing* (Version 1.0.2).

## Contents

- `paper/main.tex`: LaTeX source file.
- `paper/main.pdf`: Compiled A4 PDF.
- `paper/fig_clique_threshold.pdf`: Vector figure used in `main.tex`.
- `verification/verify_clique_threshold.py`: Standalone pure-integer verification script (`84/84` checks).
- `README.md`: Package overview and reproduction instructions.
- `RUN_RECORD.md`: Dual-mode verification record and SHA-256 digests.
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Version history.
- `SHA256SUMS`: SHA-256 checksums of all package files except itself.

## Reproduction

```bash
python3 verification/verify_clique_threshold.py
python3 -O verification/verify_clique_threshold.py
```

Both modes produce identical stdout and exit code `0`.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858359
