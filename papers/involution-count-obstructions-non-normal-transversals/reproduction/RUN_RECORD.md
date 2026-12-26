# Run Record — SELF-24864452-H2 (1.0.1)

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Date:** 2026-12-23
- **Previous public version:** v1.0.0 (`doi:10.5281/zenodo.25316405`)
- **Revision trigger:** post-release review (ordered vs. unordered 1/4-ACFU partition count factor of 6).
- **Verifier:** `verification/verify_order16_acfu.py` (pure-integer, read-only stdlib)
  - AST audit: `floats=0, float_calls=0, asserts=0`
  - Dual-mode (`python3 -I -S -B -W error` vs `python3 -I -S -B -O -W error`): `rc=0/0`, identical stdout, empty stderr
  - Result: `ORDER16_ACFU_PASS unique_sigs=14 z16_parts=9216 z4x4_parts=6144 m16_parts=3072 q8c2_parts=43008 q16_parts=657408 hybrid=393216`
- **Build:** 3-pass deterministic `pdflatex` (`SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1`)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25548259
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25602131
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
