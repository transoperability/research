# A w-Independent Gorenstein Zero Residue 1-2m and the m=3 Twin-Peak Midpoint Crater

- **Version:** 1.0.1
- **Date:** January 1, 2027
- **Author:** Henry Chan Jung, B2AGI · TRANSOPERABILITY (ORCID 0009-0007-6512-3326, https://www.transoperability.com)
- **Concept DOI:** 10.5281/zenodo.25468126
- **Prior version DOI (1.0.0):** 10.5281/zenodo.25468127

## Contents
- `paper/main.pdf`: 4 pages, A4 (595.276 x 841.89 pts (A4)), 125771 bytes, SHA-256 `75ef77d7b44171f9ad9f9644ceb7fb678dbdb5bfa01a2a9f95f92efd68382280`
- `paper/main.tex`: SHA-256 `ed68a738c679a8fcf1274b3cafb79de47d356fad37c5c3d9ffca14a47b7d11e1`
- `verification/verify_self_w2_p01_oq70.py`: Pure-integer Python 3.9+ verification script (`sys` only; zero floats, zero `/`, `//`, `%`, zero `assert`), SHA-256 `2e6f276d76a00223b9b46bcf1500eab578a7f057dc2ee3d28c5ef742d5b72461`
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`

## Verified Scope vs. Open Questions
| Claim | Status |
|---|---|
| Theorem 1(1) algebraic collapse identity | Exact for all integers `w, m` |
| Theorem 1(2)–(3) Gorenstein zero `r0 == 1 - 2m (mod T)` | Checked on all 18 pairs `w=2..7, m=1..3` (Gates 1, 2, 10); general proof open (OQ1) |
| Theorem 2 `m=3` six-point stencils | Checked for `w=3..7` (Gates 4, 5, 8); sharp (`w=2, k=5` fails); general proof open (OQ2) |
| Theorem 3 `m=3` odd-`w` twin-peak crater | Checked for `w=3,5,7` (Gates 6, 7, 8); general proof open (OQ2) |
| `m=2` odd-`w` midpoint spike triple | Checked for `w=3,5,7` (Gate 9) |

## Reproducing Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq70.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq70.py
python3 -I -B -W error verification/verify_self_w2_p01_oq70.py --negative
```
Standard and `-O` runs produce byte-identical output and exit `0` (`10/10 PASS`, 52 checked items). `--negative` shifts targets by `+1` and exits `1` (`0/10 PASS`, `0/52`). Invalid or duplicate flags exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25847997
