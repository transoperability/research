# Run Record

- **Archive status:** Archived
- **Date:** 2026-12-19
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Verification:** `python3 verification/verify_mod1162261467_quintic.py` -> `50/50 PASS`, double-run `DIFF=0`.
- **Verifier SHA-256:** `c6807ee146a933301640e6eb207b64528148424155084a380a9cb2d7a3282cc7`
- **Stdout SHA-256:** `8f5ff26fcbf0d4aff5d5ee5f810c588dfb7aefa4671e97126badb40462f24df1`
- **Adversarial mutations:**
  - `mut1_T17` (`T_17 = 0`): `rc=1` (`FAIL: T_17, q_17 mod 3^19`)
  - `mut2_c5` (`c5 = 2 * 531441`): `rc=1` (`FAIL: Quintic law matches Hensel mod 3^19 (0<=k<120)`)
  - `mut3_rep364` (`d3=1 t=364 -> 0`): `rc=1` (`FAIL: d3=1 t=364 q'=29530 k=64582477`)
- **PDF build:** `pdflatex` (2 passes), 3 pages A4, 0 warnings, 0 overfull/underfull boxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25418718
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
