# Run Record

- **Archive status:** Archived
- **Date:** 2026-12-19
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Verification:** `python3 verification/verify_mod129140163_quintic.py` -> `48/48 PASS`, double-run `DIFF=0`.
- **Verifier SHA-256:** `eb6e84f78c5994636b63da1ae207718e554004686ec070318560eb913c010b77`
- **Stdout SHA-256:** `8a7303028b0bbd3b7cee906ad951d5675f555d72b574260754eadcdd1ff88d13`
- **Adversarial mutations:**
  - `mut1_T16` (`T_16 = 0`): `rc=1` (`FAIL: T_16 mod 129140163`)
  - `mut2_c5` (`c5 = 1 * 531441`): `rc=1` (`FAIL: Quintic law matches Hensel mod 3^17 (0<=k<120)`)
  - `mut3_w1` (`d3=1 t=40 -> 0`): `rc=1` (`FAIL: d3=1 t=40 q'=3286 k=7186849`)
- **PDF build:** `pdflatex` (2 passes), 3 pages A4, 0 warnings, 0 overfull/underfull boxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25418181
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
