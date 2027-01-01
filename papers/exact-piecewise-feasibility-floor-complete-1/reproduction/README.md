# Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean--MAD--Variance Third-Moment Envelopes

**Version:** 1.0.1 (January 2, 2027)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Web:** https://www.transoperability.com  

## Summary

This package proves the exact piecewise global variance feasibility floor `v_feas_min(L, d)` for bounded-support mean--MAD--variance third-moment envelopes on `[0, 1]` via a self-contained negative/positive-part Cauchy--Schwarz proof (complementing the prior feasible-region characterization in `doi:10.5281/zenodo.25301385`), derives the closed-form excess-floor identity `v_feas_min - d^2 = d(d-L)^2/(2L-d)` (and symmetric `R` form), and audits the canonical 1,230-entry grid (`1,190` distinct `(L, d, v)` triples plus `40` repeated entries at `(L, r) = (3/5, 5/6)`). Across the sweep, 89 entries are provably infeasible (`49` below `v_2pt^L`, `40` below `v_2pt^R`), all `7` entries `j = 0..6` at `(1/5, 4/15)` are empty, and all `21/21` feasible left-clipped pocket points are dual-certified (`Q(-L) >= 0`).

## Package Contents

- `25420735_1.0.1.pdf` — Three-page A4 manuscript (`pdflatex`).
- `paper.tex` — LaTeX source for the manuscript.
- `fig1_feasfloor.pdf` — Two-panel vector figure (exact floor vs. naive `d^2` and 1,230-entry global ledger).
- `verify_mmv_feasfloor.py` — Pure exact-rational verifier (`fractions.Fraction` and `sys` only, fail-closed CLI).
- `out_norm.txt`, `out_opt.txt` — Captured outputs from normal and `-O` execution modes.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Metadata and reproduction log.
- `SHA256SUMS` — SHA-256 checksums for all archived payload files.

## Reproduction

```bash
python3 -I -B verify_mmv_feasfloor.py > out_norm.txt
python3 -I -B -O verify_mmv_feasfloor.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
python3 -I -B verify_mmv_feasfloor.py --negative
pdflatex -interaction=nonstopmode paper.tex
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876141
