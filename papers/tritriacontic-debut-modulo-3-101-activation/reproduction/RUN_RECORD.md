# Run Record — 1.0.1 (2026-12-25)

- Verifier: `verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py`
- Pure stdlib: `math`, `sys` (zero floats, zero asserts, zero file writes)
- Normal run (`python3 -I -B`): `rc=0`, `PASSED=75 FAILED=0`, `VERIFY_STATUS=PASS`, stderr `0 B`, `1.32s`
- Optimized run (`python3 -I -B -O`): `rc=0`, `PASSED=75 FAILED=0`, `VERIFY_STATUS=PASS`, stderr `0 B`, `1.31s`
- Stdout diff (`-I -B` vs `-I -B -O`): `0 B`
- Stdout SHA-256: `93aa74011e76c9e228544c11eb9e4e398794d97087049e8dd4f2465f9bd01613`
- `--mutate 1`: `rc=1` (`FAIL: T_101`, `PASSED=74 FAILED=1`)
- `--mutate 2`: `rc=1` (`FAIL: Q3_33_entries`, `FAIL: Q3_33_untruncated_15`, `PASSED=73 FAILED=2`)
- `--mutate 3`: `rc=1` (`FAIL: B21_defect_v3_104`, `PASSED=74 FAILED=1`)
- `--negative`: `rc=1` (`FAIL: T_101`, `PASSED=74 FAILED=1`)
- `--mutate 99`: `rc=2` (usage on stderr)
- `--mutate x`: `rc=2` (usage on stderr)
- `--bogus`: `rc=2` (usage on stderr)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25620833
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
