# Quadruple Period-121 Return, Record Reset Widths 28 and 29, Cycle-Head Trough 12, and Eleventh Pre-Jump Drop Through Order 3810

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: 10.5281/zenodo.25511740
Previous version (v1.0.0): 10.5281/zenodo.25511742
Version: 1.0.1
Date: 2026-12-26

## Contents

- `main.pdf`: 3-page A4 manuscript reporting certified transition pairs `o = 1..161` (`6 <= m <= 3810`, `162` recorded regimes, `160` complete plateau durations, `161` jumps).
- `main.tex`: LaTeX source of `main.pdf`.
- `fig1_h163.png`: Two-panel figure (220 DPI) showing reset widths `L_res(o)` and pre-jump widths `L_pre(o)` across `131 <= o <= 161`.
- `verify_h163.py`: Pure standard-library (`fractions.Fraction`, `math.comb`, `sys`) exact integer verifier with dyadic floor/ceil enclosures, recursive binary-splitting fallback, and CLI argument guard (exits `2` on unknown arguments). Zero floats, zero `assert` statements, zero file writes.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Revision history.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproducibility

```sh
python3 -I -S -B verify_h163.py
python3 -I -B -O verify_h163.py
```

Note: A full single-core isolated run exceeds 240 seconds and was not re-executed to completion in v1.0.1; unrecognized CLI arguments are rejected immediately with exit status `2`.

## Verification Scope

`verify_h163.py` certifies outer positive brackets (`c_min - 1`, `c_max + 1`), interior nonpositive probe points (`c_min`, `c_max`, midpoint), and sampled next-gap clearance at `k + 1` for every jump pair `(m_o - 1, m_o)` (`1 <= o <= 161`), plus exhaustive interior signs at the start boundary `m = 6`. Interior contiguity, absence of nonpositive points outside the recorded window, maximality of `k`, and intermediate non-jump orders (`m_o < m < m_{o+1}`) are stated explicitly in Conjecture 4 and are not exhaustively scanned by the script.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640779
