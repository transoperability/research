# Run Record (Cleanroom Replay)

- Revision: v1.0.0 (2026-12-19) — verifier import hygiene patch only (`import ast` -> allow-listed `re` lexical scan)
- Verifier: `evidence/verify.py` (Python stdlib-only allow-list, bad_imports=0, Div=0, FloorDiv=0, Assert=0, Float=0)
- Dual-mode replay (`python3 -I -B` vs `python3 -I -B -O`): 0-byte diff
- Output: `VERIFIED_UNITAL_PPT_MAGIC scan_5zero=PASS stab60=60 max_stab=1 y_345=31/25 bell_345=16/25 y_512=239/169 bell_512=144/169 y_twirl=30/169 t_twirl_star=139/209 t_dep_star=169/239 pos_ctrl=3 neg_ctrl=3 sharpness=2 self_sha16=cc886182f414cab0`
- Manuscript: `paper/main.pdf` (unchanged from v1.0.0; 3 pages, US Letter, 0 warnings/overfulls/underfulls)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25398545
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## v1.0.1 (2026-12-21)
- Applied all 5 post-release review corrections for `10.5281/zenodo.25398545`.
- Recompiled `paper/main.pdf` via `pdflatex` (2 passes).
- Re-ran `/usr/bin/python3 -I -B evidence/verify.py` and `-O`: `rc=0/0`, byte-identical stdout.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25482459
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
