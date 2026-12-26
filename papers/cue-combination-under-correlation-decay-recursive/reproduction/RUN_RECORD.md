# Run Record

- **Package:** `cue_bsc_decay_1.0.1`
- **Date:** 2026-12-22
- **Version:** 1.0.1 (revision following post-release review of `1.0.0`, `doi:10.5281/zenodo.25522480`)
- **Verifier script:** `verify_cue_bsc.py` (stdlib only, `fractions.Fraction`, read and print only, zero file writes, unchanged from 1.0.0)
- **Commands executed:**
  - `python3 -I -B verify_cue_bsc.py` (exit 0)
  - `python3 -I -B -O verify_cue_bsc.py` (exit 0, byte-identical stdout)
  - Three-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (0 errors, 0 undefined references, 0 overfull boxes)
- **Verified outputs:**
  - `gap_checks=100`, `corr_checks=45`, `degenerate_zero_gain=3`
  - `rho1_equal_var_combined=1`
  - Exact `BSC(1/8)` rational matrix powers for `k=0..6` (crossing below `1/3` first at `k=4`: `81/256`, accuracy `337/512`)
  - `BSC(1/2)` collapse boundary verified for `k=1..5`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25545011
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
