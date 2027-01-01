# Non-Nested Linear Necklace Darboux Refutation and Planar Flip Proof for Pairs

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Date: January 2, 2027
Version: 1.0.2
License: CC-BY-4.0
Concept DOI: https://doi.org/10.5281/zenodo.25820331
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25820332

## Revision Note (1.0.2)
Updated following post-release review to clarify the scope of the circular $2(t-1)$-cut remark in Theorem 1, the Abstract, and the Key idea box: the linear witnesses do not transfer to circular cuts ($L$-witness uses $2t-1$ circular cuts), and exhaustive enumeration shows no gap for $W_{t,m}$ at $t=3, m=4,5,6$; whether $W_{t,m}$ or another necklace refutes circular $2(t-1)$-cut Darboux in general remains open. No mathematical proofs or verifier code changed.

## Contents
- `main.pdf`: Manuscript (5 pages, A4 PDF, 140886 bytes, SHA-256 `2a54b6f486e3a78745e49a7cf0b0cec50d6ce0b7006f49c7040f5b7136499b22`).
- `main.tex`: LaTeX source (SHA-256 `d5adf6f75034fc3cc4f1c58f6b9d01acccf226eb2314a1ed899cb9bea0024d9a`).
- `verify_necklace_darboux_m2.py`: Standalone standard-library exact-integer verifier (zero floats, zero external dependencies, SHA-256 `369a39662df0aa0726c1f7929163611b3eafc39a58c8b603c8f9d50492a1c44b`).
- `CITATION.cff`: Citation metadata.
- `RUN_RECORD.txt`: Recorded dual-mode verification output and build metadata.
- `SHA256SUMS`: SHA-256 digests for all files.

## Verification
Run from the top directory with no arguments:
```
python3 -I -S -B verify_necklace_darboux_m2.py
python3 -I -B -O verify_necklace_darboux_m2.py
```
Both commands exit with status 0 and produce byte-identical stdout ending in `ALL_CHECKS_PASSED` (stdout SHA-256 `7882691578493a30ca2a2cb9c2ba7cfcf1df360272da438c7bb08a5bb60efc06`).
Negative controls (`--negative 1` through `--negative 4`) exit with status 1; any other arguments (including `--negative 5` or `--negative x`) exit with status 2.
Verify file integrity with `sha256sum -c SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25873270
