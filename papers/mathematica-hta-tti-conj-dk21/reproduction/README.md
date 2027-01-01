# Centroid branch majorization and the twenty-one-term transmission gap in trees

Henry Chan Jung, B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Version 1.0.10 (Concept DOI: https://doi.org/10.5281/zenodo.25639578)
Previous version v1.0.9: https://doi.org/10.5281/zenodo.25734206
Prior versions: v1.0.8 (https://doi.org/10.5281/zenodo.25729706), v1.0.6 (https://doi.org/10.5281/zenodo.25722001), v1.0.5 (https://doi.org/10.5281/zenodo.25711675), v1.0.4 (https://doi.org/10.5281/zenodo.25704583), v1.0.3 (https://doi.org/10.5281/zenodo.25702581), v1.0.2 (https://doi.org/10.5281/zenodo.25701377), v1.0.1 (https://doi.org/10.5281/zenodo.25700381)
Version 1.0.7 was not published; version 1.0.8 followed 1.0.6 directly.
Companion (k=3): https://doi.org/10.5281/zenodo.24985234
Companion (k=26): https://doi.org/10.5281/zenodo.25639675

For every tree T of order n >= 42, the sum of the 21 largest vertex transmissions minus the sum of the 21 smallest is at most its value for the path P_n, with equality only for P_n. This note gives an independent centroid-branch proof of the k = 21 case of Conjecture 7.2 of Tamura, Palacios and Petojevic (arXiv:2612.03860v1) — noting the general-k resolution recorded by Schubr (doi:10.5281/zenodo.25313218, 16 December 2026) — and sharpens it with the separation threshold n = 61 (lambda(60) = 762 < 770) and exact non-path gap n - 6 on 42 <= n <= 60.

- `paper/main.tex`, `paper/main.pdf`: the paper (6 pages, A4)
  - `paper/main.pdf` SHA-256: `78fb04ad0b70b0ca4c017af894bcb858cb92ac7b19caeb1f0ec36e3012dfe832`
  - `paper/main.tex` SHA-256: `f4dcd104314ff950ac9bc55bbbe3ca5ead8a74059b8adbd4ece2f14725882732`
- `verification/verify_hta_dk21.py`: exact integer checks (Python 3 standard library), including explicit `n = 52` minimum-margin check (`22` at `(7, 7, 7)`)
- `verification/verify_n0_table.py`: certifies `n_0(k)` and non-path gaps `n - 6` for `2 <= k <= 25` (Open Questions (1); supports `--negative`)
- `verification/verify_witness.py`: verifies `W_n` gap `n - 6` (`6 <= n <= 2000`, `3 <= k <= n//2`, `996,004` cases) and leaf-at-`j` boundary (`3 <= k <= 41`, `2k <= n <= 200`, `57,860` cases, enforcing via explicit `if ... raise SystemExit(1)` that the 20 coinciding pairs are odd `k` with `n = 2k + 4`; supports `--negative`)
- `expected.txt`: output of `verify_hta_dk21.py`
- `CHANGELOG.md`: version history
- `CITATION.cff`: citation metadata
- `SHA256SUMS`: checksums

Run:

    python3 -I -B verification/verify_hta_dk21.py
    python3 -I -B verification/verify_hta_dk21.py --negative   # expects exit 1
    python3 -I -B verification/verify_n0_table.py              # ~3-4 min for k=2..25 (N0_TABLE_PASS k=2..25)
    python3 -I -B verification/verify_n0_table.py --negative   # expects exit 1
    python3 -I -B verification/verify_witness.py               # W_WITNESS_PASS cases=996004 leaf_cases=57860 boundary_fails=6103
    python3 -I -B verification/verify_witness.py --negative    # expects exit 1
    shasum -a 256 -c SHA256SUMS

Typical runtime is host-dependent; `verify_hta_dk21.py` takes about 30 seconds of CPU time, `verify_n0_table.py` a few minutes, and `verify_witness.py` under a minute.

License: CC BY 4.0
Website: https://www.transoperability.com

Concept record: https://doi.org/10.5281/zenodo.25639578
Base record (v1.0.9): https://doi.org/10.5281/zenodo.25734206

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25864388

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 96732 bytes, SHA-256 78fb04ad0b70b0ca4c017af894bcb858cb92ac7b19caeb1f0ec36e3012dfe832. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
