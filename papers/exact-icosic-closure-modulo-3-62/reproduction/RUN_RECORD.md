# Run Record — MOD381520424476945831628649898809-ICOSIC 1.0.1

- Date: 2026-12-24
- Concept DOI: `10.5281/zenodo.25541640` (prior v1.0.0: `10.5281/zenodo.25541641`)
- Moduli: `MOD_Y = 3^62`, `MOD_D = 3^59`, `MOD_PREV = 3^61`, `MOD_CHK = 3^65`
- Verifier: `verification/verify_mod381520424476945831628649898809_icosic.py`
- Environment: Python 3 stdlib only (`fractions`, `sys`); zero `math`, floats, asserts, `eval`, `exec`, or file writes
- Full run (`-I -B` and `-I -B -O`): `passed=73 failed=0`, `0`-byte dual-mode diff (`real 1m37.505s`, `user 0m40.104s`)
- Fast run (`--skip-b`): `passed=50 failed=0 SKIPPED_B=1`
- Negative & mutation tests: `--negative`, `--mutate 1`, `--mutate 2`, `--mutate 3` each exited `rc=1` with `passed=72 failed=1`
- Unknown-argument gate: `--bogus` exited `rc=2` with `ERROR: unknown argument: --bogus`
- AST Audit: `0` violations
- Figure script: `paper/generate_fig.py` writes relative `"fig1_icosic_3p62.pdf"`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25615777
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
