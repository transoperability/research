# Exact hypercube-orientation bounds and optimality for multipartite nonlocal XOR boxes (`1.0.3`)

Companion to H. R. Amer, A. S. Gilani, P. Høyer, and J. Rashid, *"Towards Units of Multipartite Nonlocality"* (`arXiv:2612.48802v1`, 2026). Prior released version: `1.0.2` (`https://doi.org/10.5281/zenodo.25868878`).

## Contents
- `paper/main.pdf`: Compiled A4 manuscript (`1.0.3`).
- `paper/main.tex`: LaTeX source.
- `verify_nonlocality.py`: Pure-integer independent verifier (`import sys` only, zero floats, zero true division, zero exponentiation, zero bit-ops).
- `CHANGELOG.md`: Revision history.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all archive files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_nonlocality.py
python3 -I -B -O verify_nonlocality.py
```
Both modes produce identical output ending with `PASS_ALL: Hoyer 2612.48802 Multipartite Nonlocality Verified`.
Negative controls: `python3 -I -B verify_nonlocality.py --negative 1` through `4` exit with code `1`; out-of-range or unknown flags exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25872233

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 123558 bytes, SHA-256 273f0cf422477f17b73258d77bc081a208c8942aa648eceee0d4eec9cabb17fe. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
