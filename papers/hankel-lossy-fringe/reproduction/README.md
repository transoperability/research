# Exact Hankel-rank dichotomy for full-contrast lossy interferometric fringe narrowing (`1.0.0`)

Companion to Christoph F. Wildfeuer, *"Quantum limit on fringe narrowing in interferometry with photon-number-resolving detection"* (`arXiv:2612.49108v1`, 2026).

## Contents
- `paper/main.pdf`: Compiled A4 manuscript.
- `paper/main.tex`: LaTeX source.
- `verify_lossy_fringe.py`: Pure-integer independent verifier (`import sys` only, zero floats, zero true division).
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all archive files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_lossy_fringe.py
python3 -I -B -O verify_lossy_fringe.py
```
Both modes produce identical output ending with `PASS_ALL WILDFEUER 2612.49108`.
Negative controls: `python3 -I -B verify_lossy_fringe.py --negative 1` (through `4`) exit with code `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858186

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 91539 bytes, SHA-256 09814846850dc7118f64f4b68da1e960d05fb8d4bc0d894d4eeac43f2f48996a. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
