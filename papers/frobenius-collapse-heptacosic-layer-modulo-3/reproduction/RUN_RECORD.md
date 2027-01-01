# Run Record — Version 1.0.7

- Date: 2027-01-01
- Manuscript: `paper/main.pdf` (172980 B, 6 pages A4, SHA-256 `0090bc0926c0aa718413b2135a24011e2c1e48590ffe6b9a09e07178bbc98d07`)
- Source: `paper/main.tex` (29510 B, SHA-256 `4941c84f4b38553771a5c980bb8ccae442d81578e39484d87056f39e9a472042`)
- Verifier: `verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py` (25812 B, SHA-256 `e70e63c77f51b87e63d38ecf4ea500a50f8e4cd4db13aa73182744757033b4fe`)

## Verifier Execution
- `python3 -I -B verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py`: exit `0`, stderr `0` B, wall time `0.92 s`, stdout `passed=136 failed=0`, stdout SHA-256 `9bad32044279e86381eeb8eacfb7f300a2ade5c7ae491d7d37850bb9fcce3950`.
- `python3 -I -B -O verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py`: exit `0`, stderr `0` B, wall time `0.93 s`, byte-identical stdout (`passed=136 failed=0`).
- `--negative`: exit `1`, `passed=135 failed=1` (`FAIL Q3_27_frobenius`).
- `--mutate 1`: exit `1`, `passed=135 failed=1` (`FAIL Q3_27_frobenius`).
- `--mutate 2`: exit `1`, `passed=135 failed=1` (`FAIL Q243_25_k73_val`).
- `--mutate 3`: exit `1`, `passed=135 failed=1` (`FAIL B17_defect_mod_3p84`).
- `--bogus`: exit `2`, stderr `ERROR: unknown or invalid argument: --bogus`.

## Build
- `pdflatex` (3 passes): exit `0`, 6 pages A4 (`595.276 x 841.89 pts`), 0 errors, 0 Overfull/Underfull boxes.
- Revision scope: post-release review update to Open Questions (gap {112} settled, general s open) and exact `Use of AI tools.` paragraph formatting before References.

## Release build

- Released version: 1.0.7, https://doi.org/10.5281/zenodo.25870580
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 172980 bytes, SHA-256 0090bc0926c0aa718413b2135a24011e2c1e48590ffe6b9a09e07178bbc98d07. SHA256SUMS lists the deposited bytes.
