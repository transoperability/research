# Ancilla-Free Single-Edge Fault Detours in k-Dimensional Grids (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Website: https://www.transoperability.com
Concept DOI: https://doi.org/10.5281/zenodo.25405727
Previous Version (1.0.0) DOI: https://doi.org/10.5281/zenodo.25405728

## Contents & Checksums
- `paper/main.pdf` (113741 bytes, 5 pp. A4) — SHA-256 `48f77255eeaf843bcc5699fd13ea0f221b1f6848a52b15ecb720ed94eb3d2b32`
- `paper/main.tex` — SHA-256 `2ebd009a9eae3e1a99cc3c7dbc1faeb5d2ee3461aea94c089466acb956f4334d`
- `verification/verify_self_w2_p01_oq7.py` — SHA-256 `ab3bf330188a13f8b8d1c2bfbdaa6d666f3ca4c560ad611f802ee035e1293cb4`
- `out_norm.txt`, `out_opt.txt`, `out_neg.txt` — captured verifier outputs
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_self_w2_p01_oq7.py
python3 -I -B -O verification/verify_self_w2_p01_oq7.py
python3 -I -B verification/verify_self_w2_p01_oq7.py --negative
```
Both standard and `-O` modes exit `0` with byte-identical output (`SUMMARY passed=7 failed=0 formula_checks=20`). The negative control exits `1` (`SUMMARY passed=5 failed=2 formula_checks=20`), and unknown CLI flags exit `2`.

The verifier independently checks the two 4-vertex plaquette detour identities, the P4 BFS optimum over S_4, the 2x3 grid BFS optima with the broken edge removed, the 120-multiset descending-axis check, and that untabulated edges such as `(4, 2)` raise `ValueError`. It does not simulate the full kD schedule or derive mu from scratch; Table 1 entries are arithmetic consequences of Theorem 1 and the three tabulated Eq. (1) values imported from doi:10.5281/zenodo.25696760.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25873740
