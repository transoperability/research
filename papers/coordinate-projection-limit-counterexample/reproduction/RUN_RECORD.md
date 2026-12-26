# Run Record — Version 1.2.3

- Paper: *A Positive Counterexample to the Limit Variant of Huh's Conjecture 1.6 and Quantitative Upper Bounds toward 2.0975 on Coordinate Projection Volumes*
- Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
- Version: 1.2.3
- Previous version: 10.5281/zenodo.25370467 (v1.2.2)
- Date (UTC): 2026-12-18

## Build Record (Deposited PDF)

- File: `Jung_2026_huh-conj16-limit-20975_1.2.3.pdf`
- Tool: `pdflatex` (2 passes, `-interaction=nonstopmode`)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Fri Dec 18 09:42:27 2026 UTC`
- Page size: `595.276 x 841.89 pts (A4)`
- Pages: `4`
- File size: `402434` bytes
- SHA-256: `7c8c186a2cbcba41beca4e04aaea088056a123fd3bdd98b2645c20ac6044d328`

## Changes in v1.2.3 (Editorial Art Pass — Mathematics Unchanged)

- Opened Section 1 with a focused framing for the original authors (Huh, Zhang--Zhao, Wang, Folkerts) and separated the quantitative target sentence (049/500 = 2.0980$; lowering by /2000$ reaches 195/2000 = 2.0975$).
- Standardized the `Use of AI tools.` disclosure to the exact house sentence.
- Updated `Previous version:` lineage to direct predecessor `10.5281/zenodo.25370467`.
- Adjusted page margin from `1.65cm` to `1.55cm` so all four pages balance cleanly on A4, and fixed line break on `fractions.Fraction` in Section 4.
- All theorems, proofs, tables, citations, and `verify_flag04_huh_limit_20975.py` are unchanged.

## Exact-Rational Verifier Replay

- Command: `python3 -I -B verify_flag04_huh_limit_20975.py` and `python3 -I -B -O verify_flag04_huh_limit_20975.py` (Python 3.11.2)
- Output (byte-identical, `DIFF=0`):
  `FLAG04_HUH_LIMIT_VERIFIED AST_BAD=0 SPEC=OK LEN5_TUPLES=3125 C4_OBS=True BUDGETS=OK BRANCH_A=True DUALITY=True NEG_CTRL=4 STATUS=PASS_ALL`

## Release build

- Released version: 1.2.3, https://doi.org/10.5281/zenodo.25383905
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
