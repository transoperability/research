# Re-Indexed Feasible 1,230-Point Sweep and Exact Rational Enclosures for Interior Two-Point Mean--MAD--Variance Envelopes

**Identifier:** SELF-24961794-H70  
**Version:** 1.0.2 (22 December 2026)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  

## Summary

This package re-indexes the canonical five-mean, six-MAD, 41-variance sweep directly onto the two-point window `[v_feas_min(L, d), v_2pt^R]` (whose left end is the exact feasibility floor; the full feasible variance range is `[v_feas_min(L, d), d/2]`), yielding 1,230/1,230 feasible grid indices (1,150 distinct `(L, d, v)` triples, 0 empty, 30/30 left-clipped pocket points dual-certified). For the 305 `BELOW_EDGE_INTERIOR_2PT` points, it proves the ordered (`0 < a <= b`) radical-squared third-moment law `mu_3^2pt(d, v) = sqrt(4v^3(v - d^2)/d^2)` (`M_3 in Q>=0`), exhibits exact rational-square attainment along `v = d^2/(1 - s^2)` (19/305 points including `(1/2, 1/4, 1/15)` with support `{-1/5, +1/3}` and `mu_3 = 2/225`), and certifies width-`10^-3` pure-integer Stern--Brocot enclosing brackets on all 305/305 points (strictly reducing denominator sum on 280 of the 286 irrational points, 97.9%; 281 of all 305 points counting the exact-square witness `(1/2, 1/4, 1/15)`).

## Package Contents

- `SELF-24961794-H70_v1.0.2.pdf` — Compiled two-page A4 manuscript PDF (`pdflatex`).
- `paper.tex` — LaTeX source for the manuscript.
- `fig1_below_edge.pdf` — Two-panel vector figure (re-indexed feasible ledger and exact rational-square witnesses).
- `verify_mmv_below_edge.py` — Pure exact-rational verifier (`fractions.Fraction`, `math.isqrt`, and `sys` only).
- `out_norm.txt`, `out_opt.txt` — Captured outputs from normal and `-O` execution modes.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Metadata and reproduction log.
- `SHA256SUMS` — SHA-256 checksums for all archived payload files.

## Reproduction

```bash
python3 -I -B verify_mmv_below_edge.py > out_norm.txt
python3 -O -I -B verify_mmv_below_edge.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
pdflatex -interaction=nonstopmode paper.tex
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Previous public version DOI: https://doi.org/10.5281/zenodo.25509800

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25544855
