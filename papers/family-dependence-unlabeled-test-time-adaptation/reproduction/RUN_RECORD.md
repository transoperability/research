# Run Record

Date: December 26, 2026
Version: 1.0.2

## Build
- Compiler: `pdflatex -interaction=nonstopmode -halt-on-error domain-shattering-unlabeled-adaptation.tex` (3 passes)
- Output: `domain-shattering-unlabeled-adaptation.pdf` (8 pages, A4, 360,864 bytes)
- Status: exit 0, 0 errors, 0 warnings, 0 undefined references (`p.1..p.8` right margin >= 56.72 pt; one 5.66 pt overfull hbox on p. 6 from `Unif(B_i) x delta_1` line wrap, no clipping)
- Metadata (`pdfinfo`): `Author: Henry Chan Jung`, topical `Keywords` only (no brand/org strings), Concept DOI `10.5281/zenodo.25616459`, Previous version (v1.0.1) `10.5281/zenodo.25631349`.

## Verification
- `python3 -I -B scripts/verify_dwork_2506_16704.py`: exit 0, `SUMMARY PASS=50 TOTAL=50 FNV1A_64=1bb57882a45c2e1e`
- `python3 -I -B -O scripts/verify_dwork_2506_16704.py`: exit 0, byte-identical stdout (`diff=0`)
- `scripts/verify_dwork_2506_16704.c` (`cc -std=c99 -O3 -Wall -Wextra -Werror -lm`): exit 0, byte-identical stdout (`diff=0`)
- Negative controls `--negative 1|2|3` (Python and C): all exit 1 (`PASS=49 TOTAL=50`; FNVs `5dd93e8e5683e2ed`, `d0a682331bd8fd99`, `39e5297277ab0a0b`)
- `python3 -I -B scripts/check_independent_domain_shattering.py`: exit 0, `checks=142 pass=142 fail=0 mutation=0`, `RESULT PASS` (~0.10 s with exact integer bitmasks and downward-closure pruning)
- `python3 -I -B -O scripts/check_independent_domain_shattering.py`: exit 0, byte-identical stdout (`diff=0`)
- Mutations `--mutation 1|2|3`: all exit 1 (7, 6, and 15 failures, respectively); bogus CLI flag exit 2
- Lean 4 file (`scripts/dwork_2506_16704_domain_shattering_gaps.lean`): unchanged from v1.0.1 (integer-arithmetic steps only: 16 numbered theorems, 8 helper lemmas); not compiled in this environment (no Lean 4 CLI installed).

## Disclosures
- Suite S2 is near-tautological.
- Suite S4 assumes companions' baseline error is below `tau - alpha`.
- In `scripts/check_independent_domain_shattering.py`, the exhaustive 81-domain fiber check deduplicates identical `(good_mask, bad_mask)` signatures (exact, because disjoint good/bad sets prevent identical domains from sharing a shattered set) and uses downward-closure pruning.

## Previous Version
- Released v1.0.1: https://doi.org/10.5281/zenodo.25631349 (Concept DOI: https://doi.org/10.5281/zenodo.25616459)
- Released v1.0.0: https://doi.org/10.5281/zenodo.25616460

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25643398
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
