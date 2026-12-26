# Run Record

- **Verifier:** `verification/verify_mod3_frobenius.py`
- **AST hygiene:** CLEAN (zero floats, zero asserts, zero eval/exec/open)
- **Clean-room executions (`/tmp`, 4-way):**
  - Run 1: `rc=0`, `15.78s`, `stderr=0B`, stdout SHA-256 `37b5f0f0d96a98157f0b509bd5faecc6600710cb302727d28de67594758429b2`
  - Run 2: `rc=0`, `18.35s`, `stderr=0B`, stdout SHA-256 `37b5f0f0d96a98157f0b509bd5faecc6600710cb302727d28de67594758429b2`
  - Run 3: `rc=0`, `17.77s`, `stderr=0B`, stdout SHA-256 `37b5f0f0d96a98157f0b509bd5faecc6600710cb302727d28de67594758429b2`
  - Run 4: `rc=0`, `18.01s`, `stderr=0B`, stdout SHA-256 `37b5f0f0d96a98157f0b509bd5faecc6600710cb302727d28de67594758429b2`
- **Negative controls:**
  - `neg1`: `rc=1` (`FAIL: exact mod-9 identity for F(2+pi*y+3*z, a, b, 3*s)`)
  - `neg2`: `rc=1` (`FAIL: 3^12*r_12^(b) mod 3`)
  - `neg3`: `rc=1` (`FAIL: 3*c_1^(a) == 3 (mod 9)`)
- **Total exact checks:** `325/325` PASS (`ORDER_N=40`, `NONZERO_DIGIT01_INDICES=22`, `ZERO_DIGIT2_INDICES=18`).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25405055
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
