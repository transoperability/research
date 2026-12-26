# Run Record

- Package: `MOD1570042899082081611640534563-OCTADECIC`
- Version: `1.0.1`
- Date: `2026-12-25`
- Concept DOI: `10.5281/zenodo.25540397`
- Previous release (v1.0.0) DOI: `10.5281/zenodo.25540398` (deposited v1.0.0 PDF was `100,899` bytes vs v1.0.0 candidate `368,156` bytes)
- Verifier: `verification/verify_mod1570042899082081611640534563_octadecic.py` (`14,317` bytes)
- Standalone dual-mode verifier (`python3 -I -B` vs `-I -B -O`):
  - Normal (`-I -B`): `rc=0`, `passed=89 failed=0`, runtime `124.91s` (parallel run), stderr `0` bytes
  - Optimized (`-I -B -O`): `rc=0`, `passed=89 failed=0`, runtime `124.91s` (parallel run), stderr `0` bytes
  - Diff: `0` bytes; stdout SHA-256 `1f327360491f5b566ae91dde572f1ac52955d9fc58351c8f9322ce24cb79a1c6`
- Mutation checks (3/3 via CLI `--negative {1,2,3}` / `--mutate {1,2,3}`): all `rc=1` (`passed=88 failed=1`, stderr `0` bytes):
  - `--negative 1` / `--mutate 1`: `FAIL: c18_u3 (got=2, expected=1)` (`124.91s` / `125.38s`)
  - `--negative 2`: `FAIL: heptadecic_only_mismatches (got=66, expected=65)` (`125.38s`)
  - `--negative 3`: `FAIL: B12_BS1_minus_B2e2_mod_3p59 (got=0, expected=1)` (`125.38s`)
- Invalid CLI checks (`--bogus`, `--negative 99`, `--mutate x`): all `rc=2` (`0.04s`, stderr `99` bytes).
- Build artifacts:
  - `paper/main.pdf`: 5 pages (A4), `382,728` bytes (`pdflatex` 3-pass: `warns=0 errors=0 overfull=0 underfull=0`)
  - `paper/main.tex`: `17,160` bytes
  - `paper/fig1_octadecic_3p57.pdf`: `30,799` bytes
  - `paper/generate_fig.py`: `2,420` bytes
- Hygiene scan: 0 forbidden tokens, 0 `\nolinkurl`, 0 `import os` in figure script, 0 `-rc` tags on PDF page 1.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25620865
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
