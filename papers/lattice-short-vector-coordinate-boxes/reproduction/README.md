# Coordinate Boxes and Fraction-Free Ellipsoidal Certificates for Exact Short Vectors

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · https://www.transoperability.com/ · https://www.transoperability.org/

- Concept DOI: `10.5281/zenodo.24881204`
- Prior published version (v1.0.2) DOI: `10.5281/zenodo.24984414`

## Scope of Proposition 1 (`B_k` Unimodular Family at `R = 1`)

- For every positive integer `k >= 1`, `B_k = [[1, k], [0, 1]]` satisfies `k^2 < k^2 + 1 < (k + 1)^2`, so `M_1 = k`, `M_2 = 1`, the coordinate box contains `6k + 2` nonzero integer points, and the ellipsoid contains `4` nonzero integer points.
- At the unskewed boundary `k = 0`, `B_0 = I_2` has `M_1 = floor(sqrt(0^2 + 1)) = 1` and `M_2 = 1`, so the coordinate box contains `3^2 - 1 = 8` nonzero integer points while the ellipsoid contains `4` nonzero integer points.

## Contents

- `paper/main.pdf` — compiled paper (Version 1.0.3).
- `paper/main.tex` — LaTeX source.
- `verification/check_lattice_box.py` — deterministic pure-integer verifier (`496` 2D bases, printed 2D example, `k = 0` boundary `(1, 1) / 8 vs 4`, positive unimodular skew family `k in {1, 5, 10, 50}`, `A2`, `A3`, `A4`, `D4`, `D4_skew`, `E8`, and 3 rejection controls).
- `RUN_RECORD.md` — recorded replay output.
- `CHANGELOG.md` — version history.
- `CITATION.cff` — citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all other bundle files.

## Replay

Run from this directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/check_lattice_box.py
python3 -I -B -O verification/check_lattice_box.py
```

## Formal-Proof Scope

No Lean 4 formalization files are included in this archive; all computational verifications are deterministic pure-integer Python 3.9+ scripts.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25176928
