# Run Record

- **Release:** MOD94143178827_SEPTIC 1.0.1
- **Date:** 2027-01-01
- **Verifier:** `verification/verify_mod94143178827_septic.py`
  - Dual-mode determinism (`-I -B` vs `-I -B -O`): `RC1=0`, `RC2=0`, `BYTE_IDENTICAL=True`
  - Checks: `74/74 PASS` (25 + 8 + 6 + 12 + 23)
  - Script SHA-256: `594b62df5ccd13412647dd8f3f2c76fe1c1f348c1b6dd4e1b8868d27a6135f88`
  - Stdout SHA-256: `de99b0e0d8f01615ddf3270325fd67f89d0031a334a75584b21655dccad1f1fb`
- **Built-in negative controls (all detected, `rc=1`):**
  - `--negative-drop-septic`: `rc=1`, `FAIL: Septic law matches Hensel mod 3^23 (0 <= k < 120)`
  - `--negative-flip-t22`: `rc=1`, `FAIL: T_22, q_22 mod 3^23`
  - `--negative-wrong-m10`: `rc=1`, `FAIL: d3=2 witness m=10 (k=15690601249)`
- **Fail-closed unknown argument check:**
  - `--bogus`: `rc=2`, usage message printed
- **PDF build:** `pdflatex` (3 passes), `5 pages`, `A4` (`595.276 x 841.89 pts`), `518932 bytes`, SHA-256 `b967cda1e386c2ba42de2975f8117479ab7d459575a25972c3238ab7cc8dfdcf`
- **Errors / Warnings / Overfull / Underfull boxes:** 0

## Post-release review rebuild (2027-01-02)
- `paper/main.tex` SHA-256: `25c62cb5f16d567a37956a66db6e598a2cb88525ed77888be81fb5e6492bd575`
- `paper/main.pdf` SHA-256: `38d5dfdb33f8f9cc1ac8e5bc615f23d4cce7f8d5e07517d47a7f4ac17e5f8952` (148439 bytes, 5 pages A4)
- `verification/verify_mod94143178827_septic.py` SHA-256: `594b62df5ccd13412647dd8f3f2c76fe1c1f348c1b6dd4e1b8868d27a6135f88` (unchanged)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25876257
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 148439 bytes, SHA-256 38d5dfdb33f8f9cc1ac8e5bc615f23d4cce7f8d5e07517d47a7f4ac17e5f8952. SHA256SUMS lists the deposited bytes.
