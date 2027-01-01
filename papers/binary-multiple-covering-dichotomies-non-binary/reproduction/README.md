# Binary Multiple Covering Dichotomies and Non-Binary Rigidity in Hamming Graphs

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · www.transoperability.com)
Version: 1.0.0 (January 2, 2027)

## Contents
- `paper/binary-multiple-covering-dichotomies-1.0.0.pdf` (6 pp. A4, SHA-256: `7c63140f6cb7282133b1f765826974622086c50dfbef25565053bb166161cf25`)
- `paper/main.tex` (SHA-256: `13dd685ced8f833f2344959b33c3bfcb2ef18a0e49bfe1a7d568f673cb822796`)
- `verification/verify_multiple_covering_bounds.py` (SHA-256: `b983d76a18516e7aece6e01403acb8db8994ae16515c01dfa3020c6694783fcf`)
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Reproduction
Run the pure-integer companion verifier (standard library `sys` only, zero floating-point arithmetic, zero true-division operators) from the top directory of this archive:

```sh
python3 -I -B verification/verify_multiple_covering_bounds.py
python3 -I -B -O verification/verify_multiple_covering_bounds.py
```

Both invocations produce byte-identical stdout and exit with code `0`. Passing `--negative 1` through `--negative 4` tests tamper rejection (exit code `1`); invalid arguments exit with code `2`.

To verify archive checksums:

```sh
sha256sum -c SHA256SUMS
```

- `README.md` — overview and reproduction commands

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25871088

## Final deposited PDF

The deposited file paper/binary-multiple-covering-dichotomies-1.0.0.pdf was typeset again with its version DOI on page 1: 117322 bytes, SHA-256 0f9c733aa34d0dd0f725883a8f774ba2537b8eded677569938f8e702f4edc31f. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
