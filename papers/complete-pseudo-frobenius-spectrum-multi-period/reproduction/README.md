# The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave

Version: `1.0.2` (2027-01-01)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Concept DOI: `10.5281/zenodo.25469174`
Previous deposited version (1.0.1): `10.5281/zenodo.25834601`
Prior version (1.0.0): `10.5281/zenodo.25469175`

## Artifact Integrity (this archive)
- `paper/main.pdf`: `4` pages, A4 (`595.276 x 841.89 pts`), `153928` bytes, SHA-256 `850405e1c4266f891918ead184f535d54f57f398461b5fe10bf69ecde213bb65`
- `paper/main.tex`: `25047` bytes, SHA-256 `26326f65aa286fab913c004ad6cc2d866b6111d7a3e2ad901302e16e5befab26`
- `verification/verify_self_w2_p01_oq86.py`: `9012` bytes, SHA-256 `923c239b59bf2dd50e1511ec7a07b02845ba107bf98feb7a42a58ce4544b9e5e` (byte-identical to v1.0.1)

## Build & Replay Commands
1. **Manuscript PDF**
   ```sh
   cd paper && pdflatex -interaction=nonstopmode -halt-on-error main.tex && pdflatex -interaction=nonstopmode -halt-on-error main.tex
   ```
   Expected: `0` errors, `0` undefined references, `0` overfull boxes, `4` pages (A4).

2. **Exact Integer Verifier (stdlib `sys` only; zero floats, divisions, modulo, or assertions)**
   ```sh
   python3 -I -B verification/verify_self_w2_p01_oq86.py
   python3 -I -B -O verification/verify_self_w2_p01_oq86.py
   python3 -I -B verification/verify_self_w2_p01_oq86.py --negative
   ```
   Expected runtime (full 2,035-check run): ~5.5 min CPU (~15 min wall-clock under contention).
   Prior verified v1.0.1 stdout SHA-256 (unchanged script): `0c2d0b0cec2a3ba780c80606d1483317bf70724596cbbf5fa53bdd7a5cce99c4` (`TOTAL_PASS: 2035/2035`).
   Negative check exits `1`; unknown CLI flags (`--bogus`) exit `2`.

3. **Checksums**
   ```sh
   sha256sum -c SHA256SUMS
   ```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25850682
