# Exact Activity-Reachability Polytopes, Interior Nonspecific Optima, Singleton Cut Certificates, and Iso-Affinity Error Floors for the Coupled Reversible Hopfield–Ninio Kinetic Proofreading Network

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.2 (2026-12-25)  
**Concept DOI:** `10.5281/zenodo.25607079`  
**Baseline Archive (v1.0.0):** `10.5281/zenodo.25607080`

## Contents
- `paper/main.tex` — LaTeX source for the revised v1.0.2 manuscript.
- `paper/main.pdf` — Compiled A4 PDF (v1.0.2).
- `code/verify_hopfield_proofreading.py` — Pure `fractions.Fraction` verifier for all four theorem witness sets (supports `--negative-check` and strict CLI validation).
- `code/expected.txt` — Expected verifier stdout line.
- `README.md`, `CHANGELOG.md`, `CITATION.cff` — Package documentation and citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all archive files.

## Verification
```bash
python3 -I -S -B -W error code/verify_hopfield_proofreading.py
python3 -O code/verify_hopfield_proofreading.py
python3 code/verify_hopfield_proofreading.py --negative-check
```
Expected normal stdout matches `code/expected.txt`; `--negative-check` prints `NEGATIVE_CHECK detected=4/4` and exits `0`; invalid CLI flags print usage to stderr and exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25634768
