# RUN_RECORD — 25541141 (1.0.1)

- **Manuscript**: *Exact 3-adic Henicosic Closure and Bipartite Mod-9 Structure Modulo 3^(66)*
- **Concept DOI**: `10.5281/zenodo.25541140`
- **Prior Version**: `1.0.0` (`10.5281/zenodo.25541141`, ZIP SHA-256 `9cd74d0472ae34d00b5cf7d1399faaebb2e6cff3e6875dd5d3671418d2abc59e`)
- **Build Date**: 2026-12-24
- **LaTeX Build**: 2-pass `pdflatex -interaction=nonstopmode main.tex` → exit `0`, 0 errors, 0 Overfull `\hbox`, 0 undefined references
- **PDF Output**: `paper/main.pdf` — 5 pages, A4 (`595.276 x 841.89 pts`), `403,353` bytes, SHA-256 `ca16f025444c39092cd3fbf1ce8d1bb2db16cb9cc743fb8117a90658bcaee32a`

## Verifier Execution (`verification/verify_mod30903154382632612361920641803529_henicosic.py`)

- **Full run** (`python3 -I -B verification/verify_mod30903154382632612361920641803529_henicosic.py`):
  - Result: `passed=67 failed=0`, exit `0`, 0-byte stderr
  - Elapsed: `real 1m47.068s`, `user 1m31.468s`
  - Stdout SHA-256: `11afdfa7dc7686570307336d9e5612faacea74cc5c2fe8d47ad586713d3bbf16`
- **Core dual-mode check** (`--core`, `-I -B` vs `-I -B -O`):
  - Result: `passed=48 failed=0 mode=core`, exit `0`, 0-byte stderr, 0-byte diff
  - Stdout SHA-256: `011122cdd1d51fd03acd10a2c1dbf9fd522dbf40f9301ed3dc1cb6ef9a658790`
- **Mutation / negative gates** (all exit `1`, `passed=47 failed=1 mode=core`):
  - `--mutate 1`: `c21_u9` got `7`, expected `6`
  - `--mutate 2`: `icosic_only_mismatches` got `66`, expected `65`
  - `--mutate 3`: `Q9_21_unit_split` got `(15, (15, 0, 0))`, expected `(14, (15, 0, 0))`
  - `--negative`: defaults to mutation `1`
- **Invalid argument check** (`--bogus`): exit `2`

## External Release Status

- `EXTERNAL_RELEASE: candidate at submission (released as 1.0.1)`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25614195
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
