# Closure of the Pure-Undecic Window at Modulus 3^36

Version: `1.0.1`
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Website: https://www.transoperability.com
Keywords: 3-adic valuation, Hensel lift, undecic expansion, modular arithmetic, Wolstenholme shift, B2AGI, Transoperability, Theory of Transoperability, ToT

Exact integer and rational certification of the generating function
`y(sigma) = (1 + sigma/2 + 54 Q(sigma))^(1/2)` at modulus `3^36 = 150,094,635,296,999,121`
(delta `3^33 = 5,559,060,566,555,523`).

## Contents

- `paper/main.tex` — LaTeX source (4-page A4 manuscript, self-contained notation and definitions)
- `paper/main.pdf` — Compiled manuscript (zero errors, zero overfull/underfull warnings)
- `paper/fig_undecic_3p36.pdf` — Two-panel vector figure
- `verification/verify_mod150094635296999121_undecic.py` — Pure-stdlib dual-mode verifier (`61/61 PASS`, 3 bundled mutation controls)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B verification/verify_mod150094635296999121_undecic.py
python3 -I -B -O verification/verify_mod150094635296999121_undecic.py
python3 -I -B verification/verify_mod150094635296999121_undecic.py --negative 1   # expected exit code 1
python3 -I -B verification/verify_mod150094635296999121_undecic.py --negative 2   # expected exit code 1
python3 -I -B verification/verify_mod150094635296999121_undecic.py --negative 3   # expected exit code 1
```

Both positive modes produce byte-identical stdout (`0`-byte diff, `SUMMARY: passed=61 failed=0`) and exit with status `0`. Invalid flags exit with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25857692
