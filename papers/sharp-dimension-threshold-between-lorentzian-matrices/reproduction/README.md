# The Sharp Dimension Threshold Between Lorentzian Matrices and Diagonally Scaled Cut Cones

Version: 1.0.2 (Previous version: https://doi.org/10.5281/zenodo.25509127)  
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID: 0009-0007-6512-3326)  
Date: December 2026

## Changes from Version 1.0.1
Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25509127`), Version 1.0.2:
- Adds the closure bar to the Introduction's two-block slice statement (`closure(DCUT_{p+q})` and `Lor_{p+q}^+` coincide on the `S_p x S_q`-invariant slice for all `p, q >= 2`).
- Adds the explicit `K_3` and `P_3` reduction for `n = 3` in the proof of Theorem 2.1.
- Scopes the Abstract and Section 5 computational summaries to the representative rational instances audited, fixes docstring escape warnings, and adds a `--negative` falsification control (`M_5(3)`, exit code `2`) to `verify_dimfive_dcut.py`.
- Synchronizes `README.md`, `RUN_RECORD.txt`, `CITATION.cff`, and `SHA256SUMS.txt` with the compiled Version 1.0.2 PDF.

## Contents
- `dimfive-lorentzian-dcut.tex` / `dimfive-lorentzian-dcut_1.0.2.pdf`: Full manuscript (8 pages, 453,689 bytes, SHA-256 `8140002bf5a052400658db4615f156e7da314fa8abe1a139199f7a50eeeedc73`) proving the exact dimension threshold between `n <= 4` (`closure(DCUT_n) = closure(DMET_n) = Lor_n^+`) and `n >= 5` (`closure(DMET_n) intersect Lor_n^+ != Lor_n^+` via the `D_5`-circulant family `M_5(alpha)`, half the squared-distance matrix of the regular `n`-gon on the unit circle, and strictly nonsingular rational lifts `M_{5->n}(5/2, 1/10)`).
- `verify_dimfive_dcut.py`: Pure integer / `fractions.Fraction` exact rational verifier (zero floating-point operations, zero `assert` statements, zero external dependencies).
- `RUN_RECORD.txt`: Build and verification provenance record matching the compiled PDF.
- `SHA256SUMS.txt`: Cryptographic SHA-256 digests for all package files.
- `CITATION.cff`, `LICENSE`: Citation metadata (`CC-BY-4.0` for manuscript) and MIT license for verification code.

## Reproduction
```bash
python3 -I -S -B -W error verify_dimfive_dcut.py
python3 -I -S -B -O -W error verify_dimfive_dcut.py
python3 -I -S -B -W error verify_dimfive_dcut.py --negative
sha256sum -c SHA256SUMS.txt
```

Previous version DOI: https://doi.org/10.5281/zenodo.25509127

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25545086
