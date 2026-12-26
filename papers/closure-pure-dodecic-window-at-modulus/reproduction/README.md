# Closure of the Pure-Dodecic Window at Modulus 3^39

Preprint archive for the exact 3-adic certification of
$y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$ at modulus
$3^{39} = 4{,}052{,}555{,}153{,}018{,}976{,}267$ (delta $3^{36} = 150{,}094{,}635{,}296{,}999{,}121$).

## Contents
- `paper/main.tex` — LaTeX source (3-page A4 preprint)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_dodecic_3p39.pdf` — Figure 1 (pure-dodecic window closure and twin repunit tower)
- `verification/verify_mod4052555153018976267_dodecic.py` — Read-only pure-stdlib exact rational/integer verifier (66/66 PASS, dual-mode deterministic)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproducing the Verification
```bash
python3 -I -B verification/verify_mod4052555153018976267_dodecic.py
python3 -I -B -O verification/verify_mod4052555153018976267_dodecic.py
```
Both modes produce identical stdout (`0`-byte diff) with `SUMMARY: passed=66 failed=0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25436613
