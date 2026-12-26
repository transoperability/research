# Run Record

Date: 2026-12-26
Version: 1.0.3 (delta revision of v1.0.2 `10.5281/zenodo.25629368`; Concept DOI `10.5281/zenodo.25526355`)

## Build
- Compiler: `pdflatex -interaction=nonstopmode -jobname=star-or-ring-strict-or-weak_1.0.3 paper.tex` (3 passes)
- Output: `star-or-ring-strict-or-weak_1.0.3.pdf` (A4, 6 pages, 268,259 bytes)
- PDF metadata: `Author: Henry Chan Jung`, strictly topical `Keywords` (no brand/org terms)
- Right-margin gate (`pdftotext -bbox`): worst token `p4 'Thresh-' xMax=540.18/595.28` (`55.09 pt` right margin)

## Verification
- `python3 -I -B verify_majority_cascades.py` vs `-I -B -O`: both exit `0`, byte-identical (`MAJORITY_CASCADES_PASS`, including `prism_2seed=6/15 Q3_2seed=0/28 Q3_3seed=32/56 Q4_2seed=0/120 Q4_3seed=144/560 K13_two_leaf_weak=(4, 2)`).
- `--negative-check`: exit `1` (`ValueError: star leaf strict failed at n=8: (1, 0)`).
- `--bogus`: exit `2` (`usage: verify_majority_cascades.py [--negative-check]`).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25643072
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
