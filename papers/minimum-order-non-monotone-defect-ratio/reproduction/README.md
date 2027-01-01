# The Minimum-Order Non-Monotone Defect Ratio: Sharp Thresholds n_min=3 and n_min^tree=4, and a Degree-6 Positivity Certificate

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com
Date: 2027-01-01
Version: 1.0.2
Base published record: https://doi.org/10.5281/zenodo.25435533 (concept DOI: https://doi.org/10.5281/zenodo.25435532)
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, defect ratio, total positivity, unimodality

## Contents
- `main.pdf` — compiled PDF (`pdflatex`, 3 A4 pages, 595.276 × 841.89 pts, 481,705 B, SHA-256 `5ce74ae7c5ab3e4153413dc121c9fd29241ae28200592f72e62d004c3a5ae62f`)
- `main.tex` — LaTeX source (21,073 B, SHA-256 `9c3c47333f2073edbc7ca780b2b51efe86a5d2cfd6fd37483cf788f60cb95a97`)
- `verify_h107.py` — standalone exact verifier (pure `int` / `fractions.Fraction`, zero `assert`, zero `float`)
- `CITATION.cff` — machine-readable citation metadata (`type: article`, `license: CC-BY-4.0`, version `1.0.2`)
- `CHANGELOG.md` — summary of revisions from version 1.0.0
- `SHA256SUMS` — SHA-256 checksums

## Reproduction
Run inside the extracted directory:
```bash
python3 -I -S -B verify_h107.py
python3 -I -B -O verify_h107.py
python3 -I -B verify_h107.py --negative   # expects exit 1 (mutation caught)
python3 -I -B verify_h107.py --bogus      # expects exit 2 (unknown argument rejected)
```
Both isolated modes exit 0 with byte-identical output:
```text
N_MIN=3 N_MIN_TREE=4 TOTAL_N_MIN_K3=8 K3_GLOBAL_N_LE9=1,2,5|1,2,6 R2=27/11 R3=39/16 R4=42/17 DEG_CERT=6 CERT_POS=TRUE MIN_ORDER_CHECKS=623 STATUS=PASS_ALL
```

## Use of AI tools
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.


## Revision 1.0.2 (post-release review)

Updated Open Questions wording per post-release review. `main.pdf`: 3 pages A4, SHA-256 `81bda4d70ea19763ac51dd31652ee2348ee6fd425b2d98250d65d3da7b281044`; `main.tex`: SHA-256 `af68959471f7a7f07e0ef37c33abe524e156585b9191d8877ebbe6a0af44f15a`; `verify_h107.py`: SHA-256 `013904b1ac4e2eb21819bf10bc8bd4303e23be2563bd704e0259945ef3130f6e`; stdout SHA-256 `ecaa6100669ff5cf388ecaa118be513ee5de67ad42e1f9c84f1718e4ed1fbec9`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25861006

## Final deposited PDF

The deposited file main.pdf was typeset again with its version DOI on page 1: 116404 bytes, SHA-256 81bda4d70ea19763ac51dd31652ee2348ee6fd425b2d98250d65d3da7b281044. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
