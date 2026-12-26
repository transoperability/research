# Build and Verification Record

- **Manuscript**: Recovering an Absolute Lens Distance from Four Finite Stellar Annuli
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Version**: 1.0.1 (December 2026)
- **Previous version**: https://doi.org/10.5281/zenodo.25543672 (v1.0.0; concept: https://doi.org/10.5281/zenodo.25543671)
- **LaTeX Engine**: 3-pass `pdflatex` (A4, 5 pages, 0 errors, 0 warnings, 0 overfull/underfull hboxes).
- **Verification Script**: `verification/verify_finite_annular_distance.py` (standard library only: `fractions`, `itertools`, `math`, `sys`; pure exact `fractions.Fraction` arithmetic, zero floats, zero filesystem writes, no subprocesses).

## Dual-Mode Verification Replay

- `python3 -I -S -B -W error verification/verify_finite_annular_distance.py` -> exit `0`, empty stderr, all 6 suites PASS:
  - `FINITE_ANNULAR_RANK_PASS`
  - `BESSEL_KERNEL_PASS`
  - `CALIBRATION_PRECISION_PASS`
  - `FINITE_DISPERSION_ENVELOPE_PASS`
  - `LOW_REDSHIFT_CUBIC_SCALE_PASS`
  - `PROP2_BOUNDARY_PASS` (`open_points=63 endpoint_zero=True supercritical_flip=True`)
- `python3 -O -I -S -B -W error verification/verify_finite_annular_distance.py` -> exit `0`, empty stderr, byte-identical stdout.
- **Dual-Mode Stdout SHA-256**: `3c3ea9614385554ffa81c2536fd9d02cb3ab7970edb2817309ca504d5307b571`
- `python3 -I -S -B -W error verification/verify_finite_annular_distance.py --negative` -> exit `2` (`PROP2_NEGATIVE_CONTROL_FAIL: f'''(1)=0 at c2/c1=5 (not strictly negative on closed (0,1])`).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25556602
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
