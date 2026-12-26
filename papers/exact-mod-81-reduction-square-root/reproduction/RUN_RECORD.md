# Run Record

- **Verifier:** `verification/verify_mod81_sqrt.py`
- **AST hygiene:** CLEAN (zero floats, zero asserts, zero eval/exec/open)
- **Clean-room executions (`/tmp`, 4-way):**
  - Run 1: `rc=0`, `15.77s`, `stderr=0B`, stdout SHA-256 `7b2bf45d8bb1c4238207df7e2581389270ac1ca612cc1846b184b2d55b639caa`
  - Run 2: `rc=0`, `15.67s`, `stderr=0B`, stdout SHA-256 `7b2bf45d8bb1c4238207df7e2581389270ac1ca612cc1846b184b2d55b639caa`
  - Run 3: `rc=0`, `17.22s`, `stderr=0B`, stdout SHA-256 `7b2bf45d8bb1c4238207df7e2581389270ac1ca612cc1846b184b2d55b639caa`
  - Run 4: `rc=0`, `19.71s`, `stderr=0B`, stdout SHA-256 `7b2bf45d8bb1c4238207df7e2581389270ac1ca612cc1846b184b2d55b639caa`
- **Negative controls:**
  - `neg1`: `rc=1` (`FAIL: exact mod-81 identity F == 54*e + 27*pi*y*(e - u)`)
  - `neg2`: `rc=1` (`FAIL: 3^15*r_15^(b) == gamma_15 (mod 27)`)
  - `neg3`: `rc=1` (`FAIL: 3^3*r_3^(a) mod 81`)
- **Total exact checks:** `627/627` PASS (`ORDER_N=40`, `KUMMER_CARRY_EQUIV=500/500`, `EXCESS_COUNTS=0:22,1:12,2:6`).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25405083
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
