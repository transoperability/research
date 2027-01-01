# Pauli Closure Bounds and Single-Generator Clifford Extensions for Product-Check Quantum Codes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · www.transoperability.com)
Version: 1.0.0 (January 1, 2027)

## Contents
- `paper/pauli-closure-clifford-product-check-codes-1.0.0.pdf` (7 pp. A4, SHA-256: `87b3a665b9735dbae65bd237080a11aa86283fb8e163235a0b67e293fbbcb233`)
- `paper/main.tex` (SHA-256: `7498a77fd1e9a2bf0aa6824790732b8b9f924dbbfdfc909627a378571254d90a`)
- `verification/verify_product_check_qec.py` (SHA-256: `43a82649f99c0192946beafe28f8413450d717db48aae07ae330c6d2fdea9976`)
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Reproduction
Run the pure-integer companion verifier (standard library `sys` only, no floating-point arithmetic, no true-division operators) from the top directory of this archive:

```sh
python3 -I -B verification/verify_product_check_qec.py
python3 -I -B -O verification/verify_product_check_qec.py
```

Both invocations produce byte-identical stdout and exit with code `0`. Passing `--negative 1` through `--negative 4` tests tamper rejection (exit code `1`); invalid arguments exit with code `2`.

To verify archive checksums:

```sh
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867779

## Final deposited PDF

The deposited file paper/pauli-closure-clifford-product-check-codes-1.0.0.pdf was typeset again with its version DOI on page 1: 141071 bytes, SHA-256 87b3a665b9735dbae65bd237080a11aa86283fb8e163235a0b67e293fbbcb233. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
