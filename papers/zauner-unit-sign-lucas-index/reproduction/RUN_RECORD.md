# Release verification — version 1.0.2, 25 December 2026

Environment: Python `3.11.2`.

- `python3 -I -S -B -W error verification/unit-arithmetic/verify_units.py`: exit 0, 0 stderr bytes, byte-identical to `verification/unit-arithmetic/RUN_ZAUNER_V09.txt`.
- `python3 -I -S -B -O -W error verification/unit-arithmetic/verify_units.py`: exit 0, 0 stderr bytes, 0-byte diff vs. unoptimized run.
- Output line: `ZAUNER_UNIVERSAL_CD_AND_LUCAS_INDEX_PASS exact_4_500=497/497(even=249,odd_t2m1=10,odd_other=238,in_P=56) table6_20k=19697/19997(r_gt1=300) census_100k_r_gt1=671 census_1m_r_gt1=2088 beyond_20k=6/6 pow3_2_12=11/11 mobius_1e12=2010066 negative_controls=3/3`
- PDF compiled with 3-pass `pdflatex` (0 errors, 0 undefined references, 0 hyperref warnings).
- Single root `SHA256SUMS` covers all other files in the archive.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617245
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
