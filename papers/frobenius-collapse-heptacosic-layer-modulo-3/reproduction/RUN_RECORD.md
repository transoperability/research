# Run Record — Version 1.0.2

Date: 2026-12-24 (UTC)

## Full Exact Verification
- Command: `python3 -I -B verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py`
- Optimized check: `python3 -I -B -O verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py`
- Result: `passed=95 failed=0` (exit code `0`)
- Dual-mode byte diff (`normal` vs `-O`): `0 bytes`
- stdout SHA-256: `a1f3a9ace8098707ddcdc256664ef70fd6a9ba4979e1f88e70bc2748e3ed2300`

## Negative Controls & Argument Validation
- `--mutate 1` (Frobenius coeff at `k=81`: `2 -> 1`): exit `1` (`passed=94 failed=1`)
- `--mutate 2` (`Q243_25[73]`: `162 -> 81`): exit `1` (`passed=94 failed=1`)
- `--mutate 3` (`B17` defect mod `3^84`: `0 -> 1`): exit `1` (`passed=94 failed=1`)
- `--negative` (alias for `--mutate 1`): exit `1`
- `--bogus`: exit `2` (`ERROR: unknown or invalid argument: --bogus`)

## Typesetting & Checksums
- `python3 -I -B paper/generate_fig.py`: regenerated `paper/fig1_heptacosic_3p82.pdf`.
- 2-pass `pdflatex -interaction=nonstopmode main.tex`: 5 pages, 0 errors, 0 overfull `\hbox`, 0 undefined references.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25615190
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
