# Third Period-145 Macro-Block, Record Reset Width 26, Record +20 Whiplash, and Ninth Pre-Jump Drop Through Order 3326

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1
Date: 2026-12-26
Concept DOI: https://doi.org/10.5281/zenodo.25512181
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25512182

## Contents

- `main.pdf`: 4-page A4 manuscript reporting certified transition pairs `o = 1..141` (`6 <= m <= 3326`, `142` recorded regimes, `141` jumps, `140` complete plateau durations).
- `main.tex`: LaTeX source of `main.pdf`.
- `fig1_h161.png`: Two-panel figure (220 DPI) showing reset widths `L_res(o)` and pre-jump widths `L_pre(o)` across `105 <= o <= 141`.
- `verify_h161.py`: Pure standard-library (`fractions.Fraction`, `math.comb`, `sys`) exact integer verifier with dyadic floor/ceil enclosures and recursive binary-splitting fallback. Zero floats, zero `assert` statements, zero file writes.
- `CITATION.cff`: Citation metadata (CC-BY-4.0).
- `CHANGELOG.md`: Summary of changes from v1.0.0 to v1.0.1.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproducibility

Quick replay (`o = 132..141` + exhaustive `m = 6` boundary + Checks 3–5; ~65 s per run):

```sh
python3 -I -S -B verify_h161.py --quick
python3 -I -B -O verify_h161.py --quick
```

Both isolated modes produce byte-identical output passing `5/5` checks (stdout SHA-256 `8ac392167a23c7864c03e37b497cee2cd82e44cafbee6f90b268c88306526e63`).

Negative control (mutates `o = 138` reset window `cmax_res: 7305 -> 7306`; exits `1`):

```sh
python3 -I -S -B verify_h161.py --negative
```

Full replay over all 141 transitions (~5.5 min standard mode):

```sh
python3 -I -S -B verify_h161.py
python3 -I -B -O verify_h161.py
```

Unknown or extra CLI arguments exit `2` with a usage message on stderr.

## Verification Scope

`verify_h161.py` certifies outer positive brackets (`c_min - 1`, `c_max + 1`), interior nonpositive probe points (`c_min`, `c_max`, midpoint), and sampled next-gap clearance at `k + 1` for every transition pair `(m_o - 1, m_o)` (`1 <= o <= 141`, or `132 <= o <= 141` in `--quick`), plus exhaustive interior signs at the start boundary `m = 6`. Intermediate non-jump orders (`m_o < m < m_{o+1}`) and window contiguity/maximality are stated explicitly as Conjectures 4 and 5 in the manuscript.

Subsequent series notes extending beyond `o = 141` (updating the `L_res` and whiplash maxima) are at https://doi.org/10.5281/zenodo.25536692 (`o = 241`) and https://doi.org/10.5281/zenodo.25547288 (`o = 271`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638174
