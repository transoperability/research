# Limiting Even-Parity 3D Morse-Perfect Witness Modes on T_{m,k} x_sigma C_{12} via the sigma-Quotient Operator

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY (www.transoperability.com · www.transoperability.org, ORCID 0009-0007-6512-3326)
Version: 1.0.1
Concept DOI: 10.5281/zenodo.25614049 (previous version 1.0.0: 10.5281/zenodo.25614050)

## Contents
- `c12-quotient-limit-1.0.1.pdf` — Typeset preprint (A4)
- `c12-quotient-limit-1.0.1.tex` — LaTeX source
- `evidence/verify.py` — Pure-stdlib exact integer witness verifier (zero floats, zero division, zero asserts, strict CLI flag rejection)
- `witnesses/c12_quotient_limit_witnesses.json` — 13 individually certified lexicographic-limit witnesses (scale_psi=10^18, scale_phi=10^12) and base layer weight tables `w_h`, `w_v`
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Scope
`evidence/verify.py` certifies each of the 13 submitted witness modes individually (`untwisted`: 12 `[4,4,4]`, `half_twist`: 0 `[0,0,0]`, `point_inv`: 1 `[0,0,1]`). It does not perform an exact completeness enumeration over all 129 quotient modes or compute a quantitative Kato/Davis–Kahan spectral-gap bound; exact completeness certification is left open.

## Reproduction
```bash
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -W error -O evidence/verify.py
```
Expected result: `AST_SELF_AUDIT=PASS viols=[]`, `TOTALS untwisted=12 half_twist=0 point_inv=1`, `NEGATIVE_CONTROLS=PASS`, `WITNESS_TAMPER_REJECT=PASS`, `ORDER_CHECK=PASS`, `OVERALL=PASS`, zero stderr, byte-identical output between standard and `-O` modes.

Negative-control / tamper checks (both exit non-zero):
```bash
python3 -I -S -B -W error evidence/verify.py --negative
python3 -I -S -B -W error evidence/verify.py --tamper
```
Unknown flags exit with code `2`.

Concept record: https://doi.org/10.5281/zenodo.25614049

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618619
