# Run Record — Version 1.0.1

- Date: 2027-01-01
- Verifier: `verification/verify_mod16677181699666569_undecic.py`
- Script SHA-256: `3b884304ebf49341fb04bf7f9128ce990c63228241a48c242578777f7486e55b`
- Dual-mode stdout SHA-256 (`-I -B` and `-O -I -B`, 0 byte diff): `a3a5003cf363a66136bdf09d6571af81a3642cc2c278e7dbb8e1dd0619e152f5`
- Normal / Optimized result: `SUMMARY: 68/68 PASS, 0 FAIL`, exit code `0`
- Negative mutation tests:
  - `--negative 1` (anchor `T_30` + 1): `SUMMARY: 67/68 PASS, 1 FAIL`, exit code `1`
  - `--negative 2` (`BS_1` + 1): `SUMMARY: 67/68 PASS, 1 FAIL`, exit code `1`
  - `--negative 3` (`m=21` `y_1` + 1): `SUMMARY: 67/68 PASS, 1 FAIL`, exit code `1`
- Unknown argument test (`--bogus-arg xyz`): exit code `2`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25858943
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 129246 bytes, SHA-256 1922921dcd65e5c01bebb031a26333a0a6a1492ab09eb6258b30f9ee94fc9fd4. SHA256SUMS lists the deposited bytes.
