# Run Record

- **Archive status:** Archived
- **Date:** 2026-12-19
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Verification:** `python3 verification/verify_mod387420489_quintic.py` -> `52/52 PASS`, double-run `DIFF=0`.
- **Verifier SHA-256:** `8f702908415b3f3da64d25b09c42aedd6935c67127164852abe73ce7c883e3db`
- **Stdout SHA-256:** `4cd10285cb81da5956428209bcfd0d9ac6c9b62781008096befb25d8cb3af6e3`
- **Adversarial mutations:**
  - `mut1_T16` (`T_16 = 0`): `rc=1` (`FAIL: T_16, q_16 mod 3^18`)
  - `mut2_c5` (`c5 = 2 * 531441`): `rc=1` (`FAIL: Quintic law matches Hensel mod 3^18 (0<=k<120)`)
  - `mut3_rep121` (`d3=1 t=121 -> 0`): `rc=1` (`FAIL: d3=1 t=121 q'=9847 k=21535756`)
- **PDF build:** `pdflatex` (2 passes), 3 pages A4, 0 warnings, 0 overfull/underfull boxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25418760
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
