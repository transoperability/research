# Run Record

- Target: MOD1824800363140073127359051977856583921-TETRACOSIC (1.0.1)
- Date: 2026-12-25
- Precision: M_Y = 3^76, M_D = 3^73, block engine B = 3^16 = 43046721 (ceiling v_3 = 79, lead 2 verified modulo 3^82)
- Verification: dual-mode pure standard library (fractions, math, sys), read-only, zero floats, deterministic across `-I -B` and `-I -B -O`.
- Standard mode (`python3 -I -B verification/verify_mod1824800363140073127359051977856583921_tetracosic.py`): exit 0, stderr 0 bytes, `passed=84 failed=0`
- Optimized mode (`python3 -I -B -O verification/verify_mod1824800363140073127359051977856583921_tetracosic.py`): exit 0, stderr 0 bytes, byte-identical (`DIFF=0`)
- Stdout SHA-256: `79e001224fcd2936be3466e47808fc7096ecbb6b642733669ccc92ef913a8c22`
- Negative controls: `--mutate 1` (exit 1, `passed=83 failed=1`), `--mutate 2` (exit 1, `passed=83 failed=1`), `--mutate 3` (exit 1, `passed=83 failed=1`)
- CLI validation: `--mutate 99`, `--mutate x`, `--bogus` each exit 2

## Release build

- Concept DOI: https://doi.org/10.5281/zenodo.25540602
- Prior released version: 1.0.0, https://doi.org/10.5281/zenodo.25540603
- Current revision: 1.0.1 (recompiled cleanly from updated `paper/main.tex` with `pdflatex`, 3 passes)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618675
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
