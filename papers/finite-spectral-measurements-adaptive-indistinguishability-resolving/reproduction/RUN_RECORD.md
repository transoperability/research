# Build and Verification Record

- **Manuscript**: Finite Spectral Measurements, Adaptive Indistinguishability, and the Resolving Power of the Full Line Profile
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Status**: Release candidate for Version 1.0.0 (DOI pending archival assignment)
- **LaTeX Engine**: 3-pass `pdflatex` (`pdfTeX-1.40.24`), A4, 0 errors, 0 warnings, 0 overfull/underfull hboxes.
- **Verification Script**: `verification/verify_full_line_profile_edge.py` (standalone, stdout-only, zero filesystem writes, no subprocesses).
- **Dual-Mode Replay**:
  - `python3 -I -B verification/verify_full_line_profile_edge.py` → `VERIFICATION_STATUS=PASS`, `PASSED=40/40 FAIL=0`
  - `python3 -I -B -O verification/verify_full_line_profile_edge.py` → `VERIFICATION_STATUS=PASS`, `PASSED=40/40 FAIL=0`
  - JSON payload SHA-256: `52d5079ba2f0cda78235c4d34f85180b42bbef556f271c20dc73f53aa1173ef9`
  - Stdout SHA-256 (identical in both modes): `5beb352c522dcf20bdd1d0edace7909859ab45733ef3eab90bdc482030eb8d65`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25543597
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
