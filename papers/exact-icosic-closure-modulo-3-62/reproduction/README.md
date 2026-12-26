# MOD381520424476945831628649898809-ICOSIC

Exact icosic closure modulo $3^{62} = 381{,}520{,}424{,}476{,}945{,}831{,}628{,}649{,}898{,}809$ (shifted precision $h - 3 = 59$), opening the 20th-order ($m = 20$) truncation window.

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled A4 PDF.
- `paper/generate_fig.py`, `paper/fig1_icosic_3p62.pdf`: Vector figure script and output (relative output path).
- `verification/verify_mod381520424476945831628649898809_icosic.py`: Standalone read-only dual-mode verifier (pure stdlib: `fractions`, `sys`; zero `math`, floats, asserts, `eval`, `exec`, or file writes).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod381520424476945831628649898809_icosic.py
python3 -I -B -O verification/verify_mod381520424476945831628649898809_icosic.py
```
Expected: `passed=73 failed=0`, identical output under both modes (`0`-byte diff, ~40s CPU time).

### Additional CLI flags
- `--skip-b`: Skip the `B = 3^13` sub-block check (`passed=50 failed=0 SKIPPED_B=1`).
- `--negative`: Run an explicit negative sanity check (`rc=1`, `passed=72 failed=1`).
- `--mutate 1`, `--mutate 2`, `--mutate 3`: Run built-in single-defect mutation tests (`rc=1`, `passed=72 failed=1`).
- Unknown arguments exit with status `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25541640
Prior v1.0.0 archive: https://doi.org/10.5281/zenodo.25541641

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615777
