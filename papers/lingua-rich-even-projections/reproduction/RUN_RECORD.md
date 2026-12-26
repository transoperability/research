# Reproduction record (1.0.9)

All five verifiers ran in standard (`-I -B`) and optimized (`-I -B -O`) Python modes. Both modes produced byte-for-byte identical output for each script, and all five rejected unexpected CLI arguments (`--negative`) with exit code `2`:

    LINGUA_RICH_EVEN_PASS checks=123 fails=0 even_d=2,4..20 matrix_d=4..12 prop74_d=4..10 prefix_d=4,6,8 baseline=2 counterexamples=4
    UNIFORM_RESIDUAL_V105_PASS checks=120 fails=0 even_d=4..40 induction_d=4..8_horizon=4s counterexamples=3
    UNIFORM_RICHNESS_V106_PASS checks=540 fails=0 even_d=4..20 bruteforce_d=4,6,8 counterexamples=3
    UNIFORM_ZEROFREE_EXPONENT_V107_PASS checks=114 fails=0 even_d_lengths=4..20 exhaustive_d=4,6,8 threshold_violation_checks=2
    UNIFORM_0_BISPECIAL_V108_PASS checks=3402 fails=0 even_d=4..20 exact_w_d=4,6 neg_controls=2

The PDF was built with `pdflatex` (3 passes, 27 pages, 0 warnings, 0 overfulls, 0 errors; `pdftotext -bbox` max `xMax=480.18` on width `612.00`). `SHA256SUMS` lists every file except itself.

## Candidate build

- Candidate version: 1.0.9 (displayed as Version 1.0.9, 26 December 2026 on page 1; no own-version DOI placeholder).
- Prior published version: 1.0.8, https://doi.org/10.5281/zenodo.25627005
- Concept DOI: https://doi.org/10.5281/zenodo.24748840

## Release build

- Released version: 1.0.9, https://doi.org/10.5281/zenodo.25640675
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
