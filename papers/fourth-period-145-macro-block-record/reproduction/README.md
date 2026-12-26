# Fourth Period-145 Macro-Block, Record +22 Whiplash, Thirteenth Pre-Jump Drop, and Crossing Order 4000

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com/
Version: 1.0.0
Date: 2026-12-22

## Contents

- `main.pdf`: 3-page A4 manuscript reporting exact jump transition pairs `o = 1..171` (`6 <= m <= 4052`, `172` plateaus, `171` jumps, crossing `m = 4000`).
- `main.tex`: LaTeX source of `main.pdf`.
- `fig1_h164.png`: Two-panel figure (220 DPI) showing reset widths `L_res(o)` and pre-jump widths `L_pre(o)` across `141 <= o <= 171`.
- `verify_h164.py`: Pure standard-library (`fractions.Fraction`, `math.comb`, `sys`) exact integer verifier with dyadic floor/ceil enclosures and recursive binary-splitting fallback. Zero floats, zero `assert` statements, zero file writes.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproducibility

```sh
python3 -I -S -B verify_h164.py
python3 -I -B -O verify_h164.py
```

Both isolated modes produce byte-identical output and pass `5/5` checks.

## Verification Scope

`verify_h164.py` certifies outer positive brackets (`c_min - 1`, `c_max + 1`), interior nonpositive probe points (`c_min`, `c_max`, midpoint), and sampled next-gap clearance at `k + 1` for every jump pair `(m_o - 1, m_o)` (`1 <= o <= 171`), plus exhaustive interior signs at the start boundary `m = 6`. Intermediate non-jump orders (`m_o < m < m_{o+1}`) are stated explicitly as Conjecture 4 in the manuscript and are not exhaustively scanned by the script.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25512306
