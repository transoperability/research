# Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the l1-Conjugation Embedding

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25515605` (placeholder prior to Zenodo deposit)  
**License:** CC-BY-4.0  

## Overview

This package accompanies the paper *Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the l1-Conjugation Embedding* (Version 1.0.0). It establishes:

1. **Exact Cut-Cone Collapse (Theorem 1.1 & Corollary 1.2):** For every finite abelian group $G$ of order $n \ge 3$ acting regularly on coordinates (and every subgroup $H \subseteq S_n$ containing a transitive abelian subgroup), $\overline{\mathcal{Z}_n^{G,\mathrm{full}}} = \mathrm{CUT}_n^G$, proved via the three-line isometric $\ell_1$-conjugation embedding $\Phi(g) = S_g A S_g^{-1}$ ($A_{x,y} = u_x v_{-y}$) and a $G$-equivariant full-dimensional cut-lift construction.
2. **All-$n$ Strict Boundary Non-Attainment (Theorem 1.3):** For every cyclic group $\mathbb{Z}_n$ ($n \ge 4$, odd or even) and every generator $a \in (\mathbb{Z}/n\mathbb{Z})^\times$, no non-degenerate $\mathbb{Z}_n$-invariant zonoid attains $P_{0,2a}(Z) = 2 P_{0,a}(Z)$. For $n=5$, the realized chord-to-edge ratio is strictly $(1/2, 2)$.
3. **Sharp Hypermetric & Transitivity Separations (Theorem 1.4):** Exact integer $\mathbb{Z}_7$-circulants $\mathrm{Circ}_7(0,5,2,3,3,2,5)$ and $\mathrm{Circ}_7(0,10,5,6,6,5,10)$ in $(\mathrm{MET}_7^{\mathbb{Z}_7} \cap \mathrm{int}(\mathcal{L}\mathrm{or}_7^{+,\mathbb{Z}_7})) \setminus \mathrm{HYP}_7^{\mathbb{Z}_7}$, contrasted with an explicit $26$-generator full-dimensional $(S_3 \times S_4)$-invariant $7$-dimensional zonotope whose projection matrix lies in $\mathrm{int}(\mathrm{MET}_7) \setminus \mathrm{HYP}_7$.

## Files

- `abelian_zonoid_cut_1.0.0.pdf` — Compiled manuscript (9 pages, 502271 bytes, SHA-256 `ae9759cf7112e44f2ca5db6cfce410646f0a66d642d94e2b01619feb267c5156`).
- `abelian_zonoid_cut_1.0.0.tex` — LaTeX source.
- `verify_abelian_zonoid_cut.py` — Pure standard-library (`fractions.Fraction`, zero floats) exact rational verifier.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact build and verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files (excluding `SHA256SUMS.txt` itself).

## Running the Verifier

```bash
python3 -I -B verify_abelian_zonoid_cut.py
python3 -I -B -O verify_abelian_zonoid_cut.py
python3 -I -B verify_abelian_zonoid_cut.py --negative   # exits with status code 2
```

## Build Record

- Compiler: `pdflatex` (`pdfTeX-1.40.24`)
- CreationDate: `Tue Dec 22 03:50:51 2026 UTC`
- Pages: `9`
- File size: `502271` bytes
- SHA-256: `ae9759cf7112e44f2ca5db6cfce410646f0a66d642d94e2b01619feb267c5156`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25515605
