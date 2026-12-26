# Reproduction Package: Breaking the 2^((r-1)/2) Barrier at Even Redundancy (Version 1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
Website: https://www.transoperability.com/  
Version: 1.0.2 (previous version: https://doi.org/10.5281/zenodo.25549039; concept DOI: https://doi.org/10.5281/zenodo.25314384)

## Contents

- `main.tex`: LaTeX manuscript source.
- `main.pdf`: Compiled A4 PDF manuscript.
- `verify_subsqrt_even_redundancy.py`: Standalone pure-integer verifier (Python 3 standard library only, zero `float`, zero division, zero `assert`, zero file I/O, zero subprocess calls; supports `--negative` control mode; byte-identical to Version 1.0.1).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.md`: Clean-room verification record.
- `SHA256SUMS.txt`: SHA-256 checksums for all other files in this package.

## Verification

Unpack the archive into an empty directory and run:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_subsqrt_even_redundancy.py
python3 -O -I -S -B -W error verify_subsqrt_even_redundancy.py
```

Both commands must produce byte-identical stdout, empty stderr, exit code `0`, and final line `ALL_CHECKS_PASSED: TRUE`.

To run the negative control (confirming in pure integer arithmetic that the erroneous v1.0.0 Table 2 entry `183` at `r = 16` contradicts `floor(2^7.5) + 3 = 184`):

```bash
python3 -I -S -B -W error verify_subsqrt_even_redundancy.py --negative
```

Expected exit code: `2`.

## Notes on Version 1.0.2

Version 1.0.2 corrects the weight-3 codeword count notation from `A_3(C)` to `A_3(C^\perp)` with a self-contained derivation of the dual odd-incidence moment identities, narrows `sqrt(5/6)` explicitly to the linear-depth third-moment sieve threshold, adds a self-contained notation summary and verified DOI for Reference [3], makes the proof of Theorem 1.1 uniform over all unbounded `t >= n` (and tightens Proposition 2.1 Case 1/3 monotonicity), and corrects the odd-redundancy Case 2 parity-dichotomy formula for the `eps = 1` parity term and admissibility at `t = n = M`. All positive verification certificates in `verify_subsqrt_even_redundancy.py` remain unchanged.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648703
