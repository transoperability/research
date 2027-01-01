# Two-Sided Mean--MAD--Variance Concentration Envelopes and Unimodal Sharpening

Reproduction package (Concept DOI `10.5281/zenodo.24961794`).

## Contents
- `paper/main.tex`: LaTeX manuscript (A4).
- `paper/generated_tables.tex`: Exact rational witness table.
- `paper/fig1_concentration_envelopes.pdf`: Two-panel analytical comparison figure.
- `verification/verify_release.py`: exact `fractions.Fraction` verifier of all witnesses and controls (standard library only; reads and writes no files).
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: Cryptographic checksums for all release files.

## Verification
```bash
python3 verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865415

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 117637 bytes, SHA-256 4c275aa45b2ca4ccdda12090861fd9e4b15b685a9e3dee9ea53d7c96a06898d3. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
