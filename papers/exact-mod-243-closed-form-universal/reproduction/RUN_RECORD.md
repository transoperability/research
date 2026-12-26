# Verification Run Record

- **Verifier:** `verification/verify_mod243_exc4.py` (Python 3.9+ / 3.12+, imports `fractions`, `math`, `sys`; read-only, zero floats, zero assertions, zero `eval`/`exec`).
- **Clean-room runs:** 4/4 identical runs in `/tmp`, `rc=0`, `stderr=0B`, runtime `0.09 s`.
- **Checks passed:** `166/166`
- **Stdout SHA-256:** `ca6b9b78e10e864823c910ed286b4542069f61aa3aef0da79dc041aff982edca`
- **Key certified outputs:**
  - `MOD243_POLY: [1, 122, 54, 108, 108, 81]`
  - `M41_Y243: [108, 81, 108]` (`M41_DT9: [1, 0, 1]`)
  - `M122_Y243: [216, 0, 216]` (`M122_DT9: [8, 0, 8]`)
  - `M284_Y243: [216, 162, 216]` (`M284_DT9: [2, 0, 2]`)
- **Negative mutation tests:** `neg1_S5_perturb`, `neg2_P9_shift`, `neg3_m41_val` all exited with `rc=1`.
- **Visual PDF check:** `pdftoppm -png -r 150` rendered all 3 A4 pages (`main.pdf`); Figure 1(b) legend moved to `upper center` with `ylim=52` to remove bar-label overlap.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25405837
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
