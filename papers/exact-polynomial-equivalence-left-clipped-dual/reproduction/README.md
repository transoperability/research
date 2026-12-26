# Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier

**Identifier:** SELF-24961794-H68  
**Version:** 1.0.0 (19 December 2026)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  

## Summary

This package proves the exact algebraic equivalence between the unclipped right-endpoint contact guard (`D = S_L^2`) and the left-clipped concave dual endpoint condition (`Q(-L) = 0`) for bounded-support mean--MAD--variance third-moment envelopes, derives the closed-form rational handoff variance `v_handoff(L, d)` and the `d`-independent contact atom `y_2*(L) = L(1+L)/(1-L)`, and recovers the one-third exclusion barrier (`y_2*(L) < R` iff `L < 1/3`).

## Package Contents

- `SELF-24961794-H68_1.0.0.pdf` — Two-page A4 manuscript (`pdflatex`, 0 warnings, 0 errors).
- `paper.tex` — LaTeX source for the manuscript.
- `fig1_handoff_curve.pdf` — Two-panel vector figure (handoff curve and contact deviation vs. right wall).
- `verify_mmv_handoff.py` — Pure exact-rational verifier (`fractions.Fraction` and `sys` only).
- `out_norm.txt`, `out_opt.txt` — Captured outputs from normal and `-O` execution modes.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Metadata and reproduction log.
- `SHA256SUMS` — SHA-256 checksums for all archived files.

## Reproduction

```bash
python3 verify_mmv_handoff.py > out_norm.txt
python3 -O verify_mmv_handoff.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
pdflatex -interaction=nonstopmode paper.tex
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25419859
