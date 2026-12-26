# Run Record

- Manuscript: `MOD109418989131512359209-TRIDECIC`
- Title: `Exact Modulo-3^42 Tridecic Expansion of the Hensel Branch Series: Closing the Pure-Tridecic Window`
- Version: `1.0.2`
- Date: `2026-12-25`
- Modulus: `M_Y = 3^42 = 109418989131512359209`
- Difference modulus: `M_D = 3^39 = 4052555153018976267`
- Check modulus: `M_CHK = 3^44`
- Block size: `B = 3^10`
- Verifier: `verification/verify_mod109418989131512359209_tridecic.py`
- Verification results (re-run live):
  - Full suite (dual-mode `-I -B` vs `-I -B -O`): `passed=80 failed=0`, `0`-byte diff, stdout SHA-256 `c30f313fd6e3aed797b16b45359f07b34d4550fa0289bcef5ddb5d2a46b72dd3`.
  - Includes 4 quartic factorization residuals (`c_3, c_2, c_1, c_0`), `rho^2 == R`, and `(4S - P)^2 == 4R` modulo `3^42`.
  - Mutation/negative controls: `--mutate {1,2,3}` and `--negative {1,2,3}` all exited `1` (`6/6`).
  - Invalid CLI arguments: all 6 tested invalid invocations printed usage to `stderr` and exited `2` (`6/6`).
  - Independent small-block check (`n in {2,3,4,5,6}`): verified live (`n=2`: `(14,5)`, `n=3`: `(20,20)`, `n=4,5,6`: `(11,11)` mod 27).
- Typesetting: `pdflatex` 3-pass compile of `paper/main.tex` -> 4 pages A4, 0 errors, 0 warnings, 0 overfull/underfull boxes.
- Zenodo record: https://doi.org/10.5281/zenodo.25539039 (concept DOI: https://doi.org/10.5281/zenodo.25440216, previous v1.0.0: https://doi.org/10.5281/zenodo.25440217)


## Delta Update (1.0.2, 2026-12-25)
- Removed `.mkdir(parents=True, exist_ok=True)` from `generate_fig.py` line 63 (no change to `paper/main.pdf` or `verification/`).
- Regenerated `SHA256SUMS` and re-verified archive integrity.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25626265
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
