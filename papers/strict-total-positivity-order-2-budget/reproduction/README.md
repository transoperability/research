# Strict Total Positivity of Order 2 and Budget Monotonicity of the Normalized Defect Function

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com
Date: 2027-01-01
Version: 1.0.3
Base published record: https://doi.org/10.5281/zenodo.25435404 (concept DOI: https://doi.org/10.5281/zenodo.25435403)

## Contents

- `main.pdf`: Compiled PDF (`pdflatex`, 3 A4 pages, 595.276 × 841.89 pts, 428,291 B, SHA-256 `aee4435013df0732ee7bbb363a4676ac844dd995e35ced4a5d2b8f597077d955`).
- `main.tex`: LaTeX source (18,781 B, SHA-256 `5a1a45edfa6cc650c7cb6e6448b34ebfc3404ed97d6f67f5eb21a86dd6e7e67d`).
- `verify_h104.py`: Standalone pure-integer and rational Python verifier (zero floating-point arithmetic, zero `assert` statements; byte-identical under `python3 -I -S -B` and `python3 -I -B -O`).
- `CITATION.cff`: Machine-readable citation metadata (`type: article`, `license: CC-BY-4.0`, version `1.0.3`).
- `CHANGELOG.md`: Summary of revisions from version 1.0.0 and 1.0.1.
- `SHA256SUMS`: SHA-256 digests of the packaged files.

## Reproduction

```bash
python3 -I -S -B verify_h104.py
python3 -I -B -O verify_h104.py
python3 -I -B verify_h104.py --negative   # expects exit 1 (mutation caught)
python3 -I -B verify_h104.py --bogus      # expects exit 2 (unknown argument rejected)
```

Expected output (byte-identical in both isolated modes, exit 0):

```text
DET_32_32=1/2
SYM_G23=2 SYM_G32=3/2
SYM_D32_43=3/2 SYM_D43_32=1
SYM_D42_32=4/3 SYM_D32_42=3/2
RATIO_23_A2=2/3
RATIO_23_A5=4/9
RATIO_23_A10=2/7
ASYMP_C24=18
SCALED_24_A50=3750/239
STP3_MINORS=1225 STP3_MIN=1/6
STP4_BASE_DET=1/24
STP2_CHECKS=258
STATUS=PASS_ALL
```


## Revision 1.0.3 (post-release review)

Updated Open Questions wording per post-release review. `main.pdf`: 4 pages A4, SHA-256 `23dcc77691382d694f8f5004aff7ecd53f3b9ca9d039684f02add21e3056b759`; `main.tex`: SHA-256 `e5f71f1b239e16cb72933b8c39bfe4975517e0a348310d7ac563fa87b833866a`; `verify_h104.py`: SHA-256 `5e8f46e68516a339d84ccd4e6395090faffd64ea5342c6124b28e0c5e97cffaa`; stdout SHA-256 `d9987cfe129ab4d1da583ac1bde176a3be264fabf795682e47e2d56cbf6822fb`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25860810

## Final deposited PDF

The deposited file main.pdf was typeset again with its version DOI on page 1: 107082 bytes, SHA-256 23dcc77691382d694f8f5004aff7ecd53f3b9ca9d039684f02add21e3056b759. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
