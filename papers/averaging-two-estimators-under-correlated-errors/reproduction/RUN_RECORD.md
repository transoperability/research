# Run Record

- **Package:** `cross-moment-averaging-1.0.4`
- **Date:** 2026-12-26
- **Version:** 1.0.4 (revision following post-release review of `1.0.3`, `doi:10.5281/zenodo.25633768`; concept DOI `doi:10.5281/zenodo.25522269`)
- **Verifier script:** `verify_cross_moment.py` (byte-identical to 1.0.3; SHA-256 `150ce7e88d0cf6ebc758730f66d77d3e17b14d215b756ac85e31e51a0f2a2cea`, stdlib only, `fractions.Fraction`, read and print only, zero file writes)
- **Commands executed:**
  - `python3 -I -S -B -W error verify_cross_moment.py` (exit `0`, zero stderr)
  - `python3 -I -S -B -O -W error verify_cross_moment.py` (exit `0`, zero stderr, byte-identical stdout)
  - `python3 -I -S -B -W error verify_cross_moment.py --negative` (exit `1`, 3/3 injected mutations caught, zero stderr)
  - `python3 -I -S -B -W error verify_cross_moment.py --bogus` (exit `2`, unknown argument rejected)
- **Verified outputs:**
  - `pairs=625` (`interior=392`, `boundary=208`, `degenerate=25`)
  - `grid_checks=12600`, `penalty_gen_checks=600`, `penalty_int_checks=392`
  - Shared-noise counterexample: `a=1 b=4 c=2 D=1 lam_opt=0 R_opt=1 lam_ind=1/5 R_ind=36/25`
  - Chain extremes: `t2_same=4 t2_orth=2 t2_opp=0 t3_same=9 t3_alt=1`
  - Analytic-only items (not covered by script): boundary penalty and harm-threshold corollary, `[0, t^2 v]` sharpness construction, `H=R` uniform-phase construction, and interior monotonicity remark.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25639443
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
