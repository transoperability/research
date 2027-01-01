# Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier

**Identifier:** SELF-24961794-H68  
**Version:** 1.0.1 (January 2, 2027)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Web:** https://www.transoperability.com

## Summary

This package proves the exact algebraic equivalence between the unclipped right-endpoint contact guard (`D = S_L^2`) and the left-clipped concave dual endpoint condition (`Q(-L) = 0`) on the guarded domain `{(L, d, v) in Q^3 : L in (0, 1), d in (0, 2LR), v < LR}` for bounded-support mean--MAD--variance third-moment envelopes, derives the closed-form rational handoff variance `v_handoff(L, d) = d/R - L(1+L)` and the `d`-independent contact atom `y_2*(L) = L(1+L)/(1-L)`, establishes the one-third exclusion barrier (`y_2*(L) < R` iff `L < 1/3`, and `Q(-L) < 0` for all `L >= 1/3` with `y_2 < R` and `y_2 + L > 0`), and resolves the exact active-wedge threshold `d_crit(L) = L(1+L)`.

## Package Contents

- `SELF-24961794-H68_1.0.1.pdf` — Three-page A4 manuscript (`pdflatex`, deterministic build).
- `paper.tex` — LaTeX source for the manuscript.
- `fig1_handoff_curve.pdf` — Two-panel vector figure (handoff curve and contact deviation vs. right wall).
- `verify_mmv_handoff.py` — Pure exact-rational verifier (`fractions.Fraction` and `sys` only, fail-closed CLI).
- `out_norm.txt`, `out_opt.txt` — Captured outputs from normal (`-I -B`) and `-O` execution modes.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Metadata and reproduction log.
- `SHA256SUMS` — SHA-256 checksums for all archived files.

## Reproduction

```bash
python3 -I -B verify_mmv_handoff.py > out_norm.txt
python3 -I -B -O verify_mmv_handoff.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
python3 -I -B verify_mmv_handoff.py --negative
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876877
