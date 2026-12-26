# Run Record

- **Release:** MOD94143178827_SEPTIC 1.0.0
- **Status:** Archived
- **Date:** 2026-12-19
- **Verifier:** `verification/verify_mod94143178827_septic.py`
  - Double-run determinism: `RC1=0`, `RC2=0`, `DIFF=0` (2.80 s)
  - Checks: `59/59 PASS`
  - Script SHA-256: `f1a184c56b0b21f0771175eafa221d55b6b192c40bc4ee57b1666ecd3d916ad9`
  - Stdout SHA-256: `2e8cfe5509b4ba9cb174937a29d623459799c6c648546f1806e7726d8599b451`
- **Adversarial mutations (all detected, `rc=1`):**
  - `mut1_drop_septic` (drop septic term): `rc=1`
  - `mut2_flip_T22` (perturb `T_22` by `-1`): `rc=1`
  - `mut3_wrong_m10` (perturb `m=10` witness by `+1`): `rc=1`
- **PDF build:** `pdflatex` (2 passes), `3 pages`, `471605 bytes`, SHA-256 `603955d4461b102993c9a17c8d3904a9ef2ab31195c624060eff7115f25e26a4`
- **Overfull/Underfull boxes:** 0
- **Visual inspection:** Pages 1–3 checked; zero clipping, overlap, or undefined references.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25422141
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
