# Mod-9 Dodecic Lift at Modulus 3^38

Preprint archive for the exact 3-adic certification of
$y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$ at modulus
$3^{38} = 1{,}350{,}851{,}717{,}672{,}992{,}089$ (delta $3^{35} = 50{,}031{,}545{,}098{,}999{,}707$).

## Contents
- `paper/main.tex` — LaTeX source (3-page A4 preprint)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_dodecic_3p38.pdf` — Figure 1 (stacked 32/32/32 balance and twin repunit tower)
- `verification/verify_mod1350851717672992089_dodecic.py` — Read-only pure-stdlib exact rational/integer verifier (65/65 PASS, dual-mode deterministic)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproducing the Verification
```bash
python3 -I -B verification/verify_mod1350851717672992089_dodecic.py
python3 -I -B -O verification/verify_mod1350851717672992089_dodecic.py
```
Both modes produce identical stdout (`0`-byte diff) with `SUMMARY: passed=65 failed=0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25482325
