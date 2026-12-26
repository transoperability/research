# Two Hundred Twenty-One Transitions: First Reset Width 32, Tied Record 33, Pre-Jump Width 169, and Double Period-121 Return

**Author:** Henry Chan Jung (`0009-0007-6512-3326`), B2AGI · TRANSOPERABILITY  
**Version:** 1.0.3 (Concept DOI `10.5281/zenodo.25520237`; series concept DOI `10.5281/zenodo.24763403`; previous versions: `1.0.2`, `doi:10.5281/zenodo.25589061`; `1.0.1`, `doi:10.5281/zenodo.25584496`; `1.0.0`, `doi:10.5281/zenodo.25520238`)  
**Date:** 2026-12-24 (prior release 1.0.1: 2026-12-22)  
**License:** CC-BY-4.0  

## Contents

- `main.pdf` — Typeset manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `fig1_h169.png` — Window-width and macro-block evolution figure (`o = 160..221`, ending at `m = 5262`)
- `verify_h169.py` — Pure standard-library exact rational verifier (exhaustive jump-pair window scan, strict CLI, `--negative` control, zero floating-point arithmetic, zero `assert` statements)
- `CITATION.cff` — Citation metadata (`type: article`, `license: CC-BY-4.0`)
- `CHANGELOG.md` — Summary of changes from 1.0.1
- `SHA256SUMS` — SHA-256 checksums for package files

## Verification

Run the exact verifier in isolated mode (`python3 -I -B`). Full Check 1 scans all 28,577 signs across 442 jump-pair windows (`o = 1..221`). Optional `--o-range lo hi` slicing allows chunked or parallel replay, and `--negative` mutates the last reset window upper bound (`11812 -> 11813`) and must exit with code `1`. Unknown arguments print usage and exit with code `2`.

```bash
python3 -I -B verify_h169.py --o-range 1 40
python3 -I -B -O verify_h169.py --o-range 1 40
python3 -I -B verify_h169.py --negative
python3 -I -B verify_h169.py
```

In this revision, Checks 3–5, the exhaustive slice `--o-range 1 40` (`2,120` signs, `bad=0`, `3.74 s` in `-I -B` and `3.63 s` in `-I -B -O`), and `--negative` (`exit=1`, `0.42 s`, `sign=1` at `o=221, m=5262, k=10735, c=11813`) were executed directly. The full 28,577-sign Check 1 run uses the same loop and was not re-executed end-to-end in this revision.

## Scope

Check 1 of `verify_h169.py` certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and every integer `c` inside `[c_min, c_max]` across all 442 jump-pair windows (`o = 1..221`, 28,577 signs total). Check 2 certifies sampled next-gap clearance at `k + 1` at three points per active window (`max(k+3, c_min)`, midpoint, `c_max`) and exhaustively checks the start boundary `m = 6`. Check 4 explicitly compares all 42 macro-block lengths against the expected sequence. Maximality outside those three sample points and intermediate non-jump orders are not exhaustively scanned by `verify_h169.py` and are separated as Conjecture 4 in the manuscript.

Concept DOI: https://doi.org/10.5281/zenodo.25520237
Previous versions: v1.0.2 (https://doi.org/10.5281/zenodo.25589061), v1.0.1 (https://doi.org/10.5281/zenodo.25584496), v1.0.0 (https://doi.org/10.5281/zenodo.25520238)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25606614
