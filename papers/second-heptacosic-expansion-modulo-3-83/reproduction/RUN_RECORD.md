# Run Record — MOD3990838394187339929534246675572349035227-HEPTACOSIC 1.0.1

- Date: 2026-12-24
- Concept DOI: `10.5281/zenodo.25541656` (prior v1.0.0: `10.5281/zenodo.25541657`)
- Moduli: `MOD_Y = 3^83`, `MOD_D = 3^80`, `MOD_PREV = 3^82`, `MOD_CHK = 3^84`, `MOD_CHK2 = 3^85`
- Verifier: `verification/verify_mod3990838394187339929534246675572349035227_heptacosic.py`
- Environment: Python 3 stdlib only (`fractions`, `sys`); zero `math`, floats, asserts, `eval`, `exec`, or file writes
- Full run (`-I -B` and `-I -B -O`): `passed=103 failed=0`, `0`-byte dual-mode diff (`1.01s` / `1.04s`)
- Fast run (`--skip-b`): `passed=69 failed=0 SKIPPED_B=1` (`0.11s`)
- Negative & mutation tests: `--negative`, `--mutate 1`, `--mutate 2`, `--mutate 3` each exited `rc=1` with `passed=102 failed=1`
- Unknown-argument gate: `--bogus` exited `rc=2` with `ERROR: unknown argument: --bogus`
- AST Audit: `0` violations

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25615896
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
