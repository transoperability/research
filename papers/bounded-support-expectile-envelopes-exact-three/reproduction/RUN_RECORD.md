# Verification Run Record (Version 1.0.2)

- **Date (UTC):** 2026-12-22
- **Previous public version DOI:** `10.5281/zenodo.25316099` (v1.0.1); v1.0.0: `10.5281/zenodo.25303274`
- **True Page Count:** 4 pages (`paper/main.pdf`)

## Verification Commands
```bash
python3 -I -S -B -W error verification/verify_release.py
python3 -I -S -B -O -W error verification/verify_release.py
```

## Exact Output (Byte-Identical Across Both Modes)
```text
BOUNDED_EXPECTILE_PASS left=33/145 scarf=13/20 right=14/15 emin_refl=1/15 sym_gap=1/18 uni_gap=7441/87316 neg_ctrl=3/3
```

- **Output SHA-256:** `7effa8e44e322535a9643ed1c75bf009d70ef95e65aa159b9138395a139ecf46`
- **Exit Codes / Stderr / Diff:** `EC1=0`, `EC2=0`, `ERR1=0`, `ERR2=0`, `DIFF_BYTES=0`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25548416
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
