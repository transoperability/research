# Run Record (1.0.8)

- **Date**: January 2, 2027
- **Package**: `regge-nevanlinna-pick-three-point-1.0.8`
- **Verifier**: `evidence/verify_regge_pick.py` (version `1.0.7`, unchanged)
  - Size: `40180` bytes
  - SHA-256: `9cc865baa97bfcb30da71ba69fe1230830e7924a8b538d8a8a45211b8cdf16bc`
- **PDF**: `paper/regge_nevanlinna_pick_three_point_1.0.8.pdf`
  - Size: `432364` bytes (9 pages, A4 `595.276 x 841.89 pts`)
  - SHA-256: `2f0c7e39a0fde51953e9096ffee3d78ab1aba4d6fb28bb3e1818c30891bcc625`
- **LaTeX Source**: `paper/main.tex`
  - Size: `36418` bytes
  - SHA-256: `a0853f3167482ff7fb45a6a73d61d2871ef01adde9c3e20a286b344f44e4d6a1`

## Deterministic Dual-Mode Verification

- `python3 -I -S -B -W error evidence/verify_regge_pick.py` -> exit `0`, stderr `0 B`, stdout `2260 B` (SHA-256 `8d65a976b4780b4e4ef7d212ded0219c65ae1887ad70e2ccc61d2337e269ed8a`), `SUMMARY | 24/24 ALL_PASS | RC=0`
- `python3 -I -S -B -O -W error evidence/verify_regge_pick.py` -> exit `0`, stderr `0 B`, byte-identical stdout
- `--negative`, `--mutate 1..5`, `--bogus` -> all exit `1`, stderr `0 B`

## Typesetting & Revision Context

- 3-pass `pdflatex` on `paper/main.tex`: `9` pages A4, zero warnings/errors/overfulls/underfulls, `Title: Three-Point Nevanlinna–Pick Bounds for Regge Trajectories`, `Author: Henry Chan Jung`.
- Revision addresses post-release review of version 1.0.7 (`https://doi.org/10.5281/zenodo.25777517`). All digests above are generated programmatically from the exact shipped files and match root-relative `SHA256SUMS`.

## Historical Record for v1.0.7 Deposited Archive

- The deposited v1.0.7 archive (`10.5281/zenodo.25777517`, ZIP `154647` bytes, SHA-256 `9d928fca2ce01f7eaf18b33fbc0da3769d9a57950a5b3c4bb870d419efa76fb0`) carried the minted DOI line and contained:
  - `paper/regge_nevanlinna_pick_three_point_1.0.7.pdf`: `124831` bytes, SHA-256 `607ef15e21259961f914c394e0a883642c751fe9ec2ea47c7c3e1f53f5a5e7e6` (candidate build was `428378` bytes).
  - `paper/main.tex`: `34882` bytes, SHA-256 `0fbc8e602f5e6dde582dec8dc33cc7c9c645b36eb25126308b49f395a0402b33` (candidate build was `34725` bytes).

## Release build

- Released version: 1.0.8, https://doi.org/10.5281/zenodo.25875851
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/regge_nevanlinna_pick_three_point_1.0.8.pdf was typeset again with its DOI: 127592 bytes, SHA-256 2f0c7e39a0fde51953e9096ffee3d78ab1aba4d6fb28bb3e1818c30891bcc625. SHA256SUMS lists the deposited bytes.
