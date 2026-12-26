# Run Record — 1.0.1 (2026-12-25)

- Verifier: `verification/verify_mod14130386091738734504764811067_nonadecic.py`
- Pure stdlib: `fractions`, `math`, `sys` (zero floats, zero asserts, zero file writes)
- Normal run (`python3 -I -B`): `rc=0`, `passed=97 failed=0`, stderr `0 B`, `160.84s` (isolated)
- Optimized run (`python3 -I -B -O`): `rc=0`, `passed=97 failed=0`, stderr `0 B`
- Stdout diff (`-I -B` vs `-I -B -O`): `0 B`
- Stdout SHA-256: `843bfe67488bbe75890b73808c093917d2acda62ee62d5aebaaa93858df688bd`
- `--mutate 1`: `rc=1` (`FAIL: c19_u81_exact (got=2, expected=56)`, `passed=96 failed=1`)
- `--mutate 2`: `rc=1` (`Q3_19_*` 5 failures, `passed=92 failed=5`)
- `--mutate 3`: `rc=1` (`FAIL: B12_defect_mod_3p61 (got=0, expected=84782316550432407028588866402)`, `passed=96 failed=1`)
- `--negative`: `rc=1` (`FAIL: c19_u81_exact (got=2, expected=56)`, `passed=96 failed=1`)
- `--bogus`: `rc=2` (usage message on stderr)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25620594
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
