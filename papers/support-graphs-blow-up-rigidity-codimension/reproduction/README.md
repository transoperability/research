# Support Graphs and Blow-Up Rigidity for Codimension-Two Coordinate Projection Volumes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.1  
**Previous version:** https://doi.org/10.5281/zenodo.25467543  
**Date:** 22 December 2026  

## Contents

- `main.pdf` — Compiled 12-page manuscript (pdfTeX-1.40.24, zero warnings, zero overfull boxes, 448,165 bytes).
- `main.tex` — Complete LaTeX source.
- `scripts/verify_support_graph_classification.py` — Standalone standard-library Python exact rational verifier (`fractions.Fraction`, zero floats, zero `assert` statements).
- `RUN_RECORD.txt` — Complete verification, `pdfinfo`, and integrity audit log.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducibility

Run the standalone exact rational verifier under both standard and optimized Python modes, plus the negative control:

```bash
python3 -I -S -B scripts/verify_support_graph_classification.py
python3 -I -S -B -O scripts/verify_support_graph_classification.py
python3 -I -S -B scripts/verify_support_graph_classification.py --negative
```

Expected exit codes: `0` for standard and `-O` (identical stdout), and `2` for `--negative`.

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509159
