# Run Record

- Package: `MOD4710128697246244834921603689-OCTADECIC`
- Version: `1.0.1`
- Date: `2026-12-25`
- Concept DOI: `10.5281/zenodo.25541973`
- Previous version (v1.0.0): `10.5281/zenodo.25541974` (archived ZIP SHA-256 `f12f744e152297399b66ccb350b781ed4d3dc949228ff255f52249ce3883479c`, candidate PDF `369,455` bytes, deposited PDF `98,621` bytes)
- Verifier: `verification/verify_mod4710128697246244834921603689_octadecic.py`
- Standalone dual-mode verifier (`python3 -I -B` vs `python3 -I -B -O`): `passed=95 failed=0` (`rc=0` in both modes, `0`-byte stderr, `0`-byte diff; stdout SHA-256 `a1f3a9ace8098707ddcdc256664ef70fd6a9ba4979e1f88e70bc2748e3ed2300`).
- Divisibility-by-27 guards: `T_div27_nonzero_count=0`, `d_direct_div27_nonzero_count=0`.
- Built-in negative-control data mutations (`--mutate {1,2,3}`): all `rc=1`:
  - `--mutate 1` (`cm[18] + 3^52 mod 3^55`): `passed=84 failed=11`
  - `--mutate 2` (`d_hept[36] = d_direct[36]`): `passed=92 failed=3` (`heptadecic_only_mismatches got=75 expected=76`)
  - `--mutate 3` (`S_1 + 3^47 mod 3^60`): `passed=93 failed=2` (`B12_BS1_minus_B2e2_mod_3p60 got=0`)
- CLI rejection checks: `--mutate 99` (`rc=2`), `--bogus` (`rc=2`).
- PDF build: `paper/main.pdf`, 4 pages (A4), `455,641` bytes (`pdflatex` 3-pass `rc=0`, 0 errors, 0 warnings, 0 overfull boxes).
- Hygiene scan: 0 forbidden tokens, `fig1` generator uses `pathlib.Path` (zero `import os`), 0 `-rc` suffixes on Page 1.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25623846
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
