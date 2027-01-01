# Build and Verification Record

- **Version:** 1.0.4 (January 1, 2027) — revision candidate; concept DOI `10.5281/zenodo.25818286`; prior public versions: 1.0.0 (`10.5281/zenodo.25818287`), 1.0.1 (`10.5281/zenodo.25829761`), 1.0.2 (`10.5281/zenodo.25833328`).
- **LaTeX build:** 3-pass `pdflatex` (`SOURCE_DATE_EPOCH=1700000000`), A4, 6 pages, 0 errors, 0 warnings, 0 overfull boxes, 0 underfull boxes.
- **Packaged PDF:** `hilbert-elasticity-gs-ces-gravity-1.0.4.pdf` (176204 bytes, 6 pp. A4, SHA-256 `ab5feadcb9ef340893b118d5eac5200d9e5251c060d669afd3deb7312cfcb26d`).
- **Packaged TeX:** `main.tex` (36953 bytes, SHA-256 `5d0761fb0571a838270e83a5411beeb1b52cfe5381701f571541aad2bad0384b`).
- **Verifier:** `verify.py` (13789 bytes, SHA-256 `3beb90d62c2f0740923279c1f1c4aae7af7881419e9c1e9ff401946672943e20`, unchanged from v1.0.2).
  - `python3 -I -S -B -W error verify.py`: exit 0, stdout 374 B, stderr 0 B, `VERIFICATION_PASS`.
  - `python3 -I -S -B -O -W error verify.py`: exit 0, stdout 374 B, stderr 0 B, 0-byte diff vs. standard mode.
  - stdout SHA-256: `61e4c7b1790014864e124341b47f92c124d68919a3d9ea43b86d7a31f9c80f71`.
  - `--negative 1..4`: exit 1.
  - `--negative 99`, `--negative x`, `--bogus`: exit 2.
- **Prior-art check:** References Cao and Wang (`arXiv:2612.40982v1`, 24 December 2026), Dobrushin (1956), Seneta (1981), and Gebhardt, Lankeit, and Steinbach (`arXiv:2608.24264`, 25 August 2026, unrelated PDE elasticity). Overlapping follow-up preprints were not found in a limited search (checked 31 December 2026).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25864360
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file hilbert-elasticity-gs-ces-gravity-1.0.4.pdf was typeset again with its DOI: 176204 bytes, SHA-256 ab5feadcb9ef340893b118d5eac5200d9e5251c060d669afd3deb7312cfcb26d. SHA256SUMS lists the deposited bytes.
