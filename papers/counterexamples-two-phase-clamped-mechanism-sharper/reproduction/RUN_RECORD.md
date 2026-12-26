# Run Record — Version 1.0.4

Date: 2026-12-26
Revision scope: All 5 must-fix and 4 recommended items from the v1.0.3 review (39/82 -> 39/79 display fix, D_tight equality fix, 0.10 -> 0.108 SWDIFF upgrade, verification count 7511 -> 7514 with `(25, 2/25)` regression note, Phase 1 sketch, `pdfkeywords` and `.org` header cleanup, candidate vs. deposited PDF byte sizes, `CHANGELOG.md` descending order).

## Checks executed in this build (1.0.4)

- `pdflatex -interaction=nonstopmode main.tex` (3 passes): exit 0, 7 pages A4, `401,187 bytes` (candidate build; v1.0.3 deposited PDF was `127,454 bytes`, candidate build `399,481 bytes`), 0 warnings, 0 errors, 0 overfull hboxes, `pdftotext -bbox` max `xMax=529.37` on width `595.28`.
- `python3 -I -B code/verify_vadhan_2604_10443.py` and `-I -B -O`: byte-identical `SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`; `--negative 1|2` both exit 1.
- `gcc -std=c99 -O2 -Wall -Wextra -Werror code/verify_vadhan_2604_10443.c`: 0 warnings, stdout byte-identical to Python (`SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`); `--negative 1|2` both exit 1.
- `python3 -I -B code/check_independent_dp_facility.py` and `-I -B -O`: byte-identical `ALL OK checks=7514` (upgraded `Fr(27, 250)` = `0.108` bound); `--mutate 1|2|3` all exit 1.
- `lean/vadhan_2604_10443_dp_facility_minimax.lean`: unchanged from v1.0.3 (Lean 4 CLI not installed in sandbox VM).

## Candidate metadata

- Candidate version: 1.0.4 (displayed as Version 1.0.4, December 26, 2026 on page 1; no own-version DOI placeholder).
- Prior published version: 1.0.3, https://doi.org/10.5281/zenodo.25628048
- Concept DOI: https://doi.org/10.5281/zenodo.25586227

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25640988
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
