# Build and Verification Record

- **Manuscript**: Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Status**: Release candidate for Version 1.0.0 (DOI pending archival assignment)
- **LaTeX Engine**: 3-pass `pdflatex` (`pdfTeX-1.40.24`), A4, 0 errors, 0 warnings, 0 overfull/underfull hboxes.
- **Verification Script**: `verification/verify_galaxy_mass_delay_witness.py` (standalone, pure Python integer interval arithmetic at scale `10^54`, stdout-only, zero filesystem writes, no subprocesses).
- **Dual-Mode Replay**:
  - `python3 -I -B verification/verify_galaxy_mass_delay_witness.py` → `ALL CHECKS SUMMARY: 46/46 PASS`, `GALAXY_MASS_DELAY_WITNESS_VERIFIED_PASS`
  - `python3 -I -B -O verification/verify_galaxy_mass_delay_witness.py` → `ALL CHECKS SUMMARY: 46/46 PASS`, `GALAXY_MASS_DELAY_WITNESS_VERIFIED_PASS`
  - JSON payload SHA-256: `70007a5194e751c4e26aa116b87bb1e64367a7413f42221e4aaa47db9b17133d`
  - Stdout SHA-256 (identical in both modes): `1bdce244f5fa0ce6aaf9fe73ee1c44a5303eca3f67ae831a9ae55dc6b1ed027a`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25543733
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
