# Opening of the Pure-Dodecic Window at Modulus 3^37

Preprint archive for the exact 3-adic certification of
$y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$ at modulus
$3^{37} = 450{,}283{,}905{,}890{,}997{,}363$ (delta $3^{34} = 16{,}677{,}181{,}699{,}666{,}569$).

## Contents
- `paper/main.tex` — LaTeX source (3-page A4 preprint)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_dodecic_3p37.pdf` — Figure 1 (exact 23/23/23 equipartition and twin repunit tower)
- `verification/verify_mod450283905890997363_dodecic.py` — Read-only pure-stdlib exact rational/integer verifier (57/57 PASS, dual-mode deterministic)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproducing the Verification
```bash
python3 -I -B verification/verify_mod450283905890997363_dodecic.py
python3 -I -B -O verification/verify_mod450283905890997363_dodecic.py
```
Both modes produce identical stdout (`0`-byte diff) with `SUMMARY: passed=57 failed=0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510056
