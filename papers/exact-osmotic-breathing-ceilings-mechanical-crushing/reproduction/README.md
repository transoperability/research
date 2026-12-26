# Exact Osmotic Breathing Ceilings, Mechanical Crushing Thresholds, Binary-Mixture OFAST Critical Compositions, and Closed-Pore Gate-Opening Bounds in Flexible Metal–Organic Frameworks

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.2 (2026-12-26)  
**Concept DOI:** `10.5281/zenodo.25607041`  
**Baseline Archives:** v1.0.1 (`10.5281/zenodo.25635555`), v1.0.0 (`10.5281/zenodo.25607042`)  
**Website:** https://www.transoperability.com · https://www.transoperability.org

## Contents
- `paper/main.tex` — LaTeX source for the revised v1.0.2 manuscript.
- `paper/main.pdf` — Compiled A4 PDF (v1.0.2).
- `code/verify_mof_osmotic.py` — Pure `fractions.Fraction` verifier for all four theorem witness sets (supports the former short negative-control flag and strict CLI validation).
- `code/expected.txt` — Expected verifier stdout line.
- `README.md`, `CHANGELOG.md`, `CITATION.cff` — Package documentation and citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all archive files.

## Verification
```bash
python3 -I -S -B -W error code/verify_mof_osmotic.py
python3 -O code/verify_mof_osmotic.py
python3 code/verify_mof_osmotic.py the former short negative-control flag
```
Expected normal stdout matches `code/expected.txt`; the former short negative-control flag prints `NEGATIVE_CONTROL detected=2/2` and exits `0`; invalid CLI flags print usage to stderr and exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640061
