# Minimum Longest Common Subsequence of Three-Symbol Permutation Blocks

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
DOI: doi:10.5281/zenodo.25504233

## Contents
- `paper.tex` / `paper.pdf`: Manuscript covering explicit upper-bound witnesses, the cyclic boundary-saturation induction, the two-step induction from the 120-point grid (`b <= 15`), the alternative residue-class induction, and the exhaustive bit-parallel replay of `(4,5)>=7`, `(5,9)>=11`, and `(6,9)>=12`.
- `verify_ternary_lcs.py`: Read-and-print Python 3 standard-library verifier (`python3 -I verify_ternary_lcs.py`).
- `raw/base_replay.py` and `raw/base.log`: Exhaustive normalized-`U` bit-parallel replay source and output log (shipped as raw supporting material, not run by the lightweight verifier).
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 digests of all package files.

## Running the verifier
```sh
python3 -I verify_ternary_lcs.py
```

Expected table SHA-256 (`a,b,L` ordered by `b` then `a`, LF endings):
`13dc3c2014c75887a5f7af692447baf93207ed47680fc6c3293169735ac639aa`

## Scope note
Ten of the thirteen non-elementary input lower bounds—`(5,5)`, `(8,8)`, `(9,9)`, `(12,12)`, `(15,15)`, `(7,8)`, `(7,9)`, `(8,9)`, `(11,12)`, and `(14,15)`—remain conditional inputs pending separate independent verification.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25504233
