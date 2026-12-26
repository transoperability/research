# Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean--MAD--Variance Third-Moment Envelopes

**Identifier:** SELF-24961794-H69  
**Version:** 1.0.0 (19 December 2026)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  

## Summary

This package proves the exact piecewise global variance feasibility floor `v_feas_min(L, d)` for bounded-support mean--MAD--variance third-moment envelopes on `[0, 1]`, showing that every putative unpinned pocket point with `v < v_2pt^L` and `D > S_L^2` (including all 7 points `j = 0..6` at `(L, d) = (1/5, 4/15)`) is mathematically infeasible. Across the canonical 1,230-point sweep, 89 points are empty (`49` below `v_2pt^L`, `40` below `v_2pt^R`) and all `21/21` feasible left-clipped pocket points are dual-certified (`Q(-L) >= 0`).

## Package Contents

- `SELF-24961794-H69_1.0.0.pdf` — Two-page A4 manuscript (`pdflatex`, 0 warnings, 0 errors).
- `paper.tex` — LaTeX source for the manuscript.
- `fig1_feasfloor.pdf` — Two-panel vector figure (exact floor vs. naive `d^2` and 1,230-point global ledger).
- `verify_mmv_feasfloor.py` — Pure exact-rational verifier (`fractions.Fraction` and `sys` only).
- `out_norm.txt`, `out_opt.txt` — Captured outputs from normal and `-O` execution modes.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Metadata and reproduction log.
- `SHA256SUMS` — SHA-256 checksums for all archived payload files.

## Reproduction

```bash
python3 verify_mmv_feasfloor.py > out_norm.txt
python3 -O verify_mmv_feasfloor.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
pdflatex -interaction=nonstopmode paper.tex
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25420735
