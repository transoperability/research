# Run record — version 1.0.0, 4 December 2026

Fresh unpack of `oikos-cds-select-incompleteness-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 14/14 OK; the file set equals the list |
| C1 verification/CdsSelectObstruction.lean | PASS | 0.6 s | 'CdsSelectObstruction.select_e10_universal_dual_bound' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_cds_select_20261203_v2.py | PASS | 0.2 s | VERIFIED_OIKOS_CDS_SELECT checks=28 fails=0 cex3_e10_opt=81/26000 cex3_e10_gap=243/1274000 propL7_non_union=True select_ |
| tectonic main.tex | PASS |  | 0 warnings, 11 pages |


---

## Revision 1.0.2-rc1 Verification Record (2026-12-13)

- **Baseline rational verifier**: `python3 -I -B verification/verify_cds_select_20261203_v2.py` -> `VERIFIED_OIKOS_CDS_SELECT checks=28 fails=0 cex3_e10_opt=81/26000 cex3_e10_gap=243/1274000 propL7_non_union=True select_branch_all=PASS`.
- **Tolerance-range verifier (`-I -B` and `-I -B -O`)**: `python3 -I -B verification/verify_e10_tolerance_ranges.py` and `python3 -I -B -O verification/verify_e10_tolerance_ranges.py` -> `VERIFIED_E10_TOLERANCE_RANGES checks=101 fails=0 dual_margin_range=(0,355/3469) unique_F2_range=(70/851,355/3469) window_width=59275/2952119 stall_ceiling=30/259`.
- **AST hygiene (`verify_e10_tolerance_ranges.py`)**: `floats=0 asserts=0 divs=0`.
- **LaTeX build**: `pdflatex -interaction=nonstopmode paper/main.tex` (3 passes) -> `CLEAN_TEX_LOG` (10 pages, zero errors/warnings/overfull hboxes; Page-1 bank-0 forcing proof visually verified).
- **Lean 4.35.0 module**: `verification/CdsSelectObstruction.lean` preserved byte-identical from `v1.0.1`; Lean 4.35.0 was not installed in the build container, so the Lean replay was not re-executed in this run.


## Revision 1.0.2-rc2 Metadata & Replay Update (2026-12-14)

- Added `pdftitle` and `pdfauthor` to `paper/main.tex` `\hypersetup`, recompiled 3x (`CLEAN_TEX_LOG`, 10 pages), and verified `pdfinfo` Title/Author/Keywords.
- Re-verified `verify_cds_select_20261203_v2.py` (28/28 PASS), `verify_e10_tolerance_ranges.py` (`-I -B` and `-I -B -O`, 101/101 PASS, `floats=0 asserts=0 divs=0`), `SHA256SUMS` (16/16 OK), and public-bundle hygiene scan (0 hits). `CdsSelectObstruction.lean` remains byte-identical to `v1.0.1` (Lean 4.35.0 not installed in container).

## Revision 1.0.2 Hygiene Update (2026-12-14)

- Replaced internal hygiene wording in `RUN_RECORD.md` with neutral public wording, re-sealed `SHA256SUMS` (16/16 OK), and re-verified all three Python scripts under `-I -B` and `-I -B -O` (`paper/main.pdf` and `CdsSelectObstruction.lean` unchanged).
