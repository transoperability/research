# Verification Run Record (Version 1.0.5)

- **Date (UTC):** 2026-12-22
- **Previous public version DOI:** `10.5281/zenodo.25288633` (v1.0.4)
- **True Page Count:** 9 pages (`paper/main.pdf`)

## Verification Commands
```bash
python3 -I -S -B -W error verification/verify_zauner_cd_20261215.py
python3 -I -S -B -O -W error verification/verify_zauner_cd_20261215.py
```

## Exact Output (Byte-Identical Across Both Modes)
```text
ZAUNER_CD_PASS d_cycles=997 samples=12 t2m1=78 large_t=4 t2p3=80 large_t3=4 p_family_odd_r=98 mod4_12_odd_r=498 t2p3_v2_1=31 odd_pp_no_t2m1=1266 positive_controls=1 boundary_checks=5
```

- **Output SHA-256:** `b91b1cf3b51ae30390f835d72ecdd7c1da9cc7f4b7971020d4de8f764c2ab857`
- **Exit Codes / Stderr / Diff:** `EC1=0`, `EC2=0`, `ERR1=0`, `ERR2=0`, `DIFF_BYTES=0`

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25548441
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
