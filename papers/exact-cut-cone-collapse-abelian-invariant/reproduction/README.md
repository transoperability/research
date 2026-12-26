# Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the l1-Conjugation Embedding

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.1  
**Concept DOI:** `10.5281/zenodo.25515604`  
**Previous Version (1.0.0) DOI:** `10.5281/zenodo.25515605`  
**License:** CC-BY-4.0  

## Overview

This reproduction archive accompanies *Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the l1-Conjugation Embedding* (Version 1.0.1). It establishes:

1. **Exact Cut-Cone Collapse (Theorem 1.1 & Corollary 1.2):** For every finite abelian group $G$ of order $n \ge 3$ acting regularly on coordinates (and every subgroup $H \subseteq S_n$ containing a transitive abelian subgroup), $\overline{\mathcal{Z}_n^{G,\mathrm{full}}} = \mathrm{CUT}_n^G$, proved via the explicit $\ell_1$-distance realization $\Phi(g) = S_g A S_g^{-1}$ ($A_{x,y} = u_x v_{-y}$) and a $G$-equivariant full-dimensional cut-lift construction with explicit error bound $K(C) = \frac{1}{8}W^2 + 2W + 12$.
2. **All-$n$ Strict Boundary Non-Attainment (Theorem 1.3 & Corollary 4.1):** For every cyclic group $\mathbb{Z}_n$ ($n \ge 4$, odd or even) and every generator $a \in (\mathbb{Z}/n\mathbb{Z})^\times$, no non-degenerate $\mathbb{Z}_n$-invariant zonoid attains $P_{0,2a}(Z) = 2 P_{0,a}(Z)$. For $n = 5$, the realized chord-to-edge ratio is strictly $(1/2, 2)$.
3. **Sharp Hypermetric & Two-Orbit Separations (Theorem 1.4):** Exact integer $\mathbb{Z}_7$-circulants $\mathrm{Circ}_7(0,5,2,3,3,2,5)$ and $\mathrm{Circ}_7(0,10,5,6,6,5,10)$ in $(\mathrm{MET}_7^{\mathbb{Z}_7} \cap \mathrm{int}(\mathcal{L}\mathrm{or}_7^{+,\mathbb{Z}_7})) \setminus \mathrm{HYP}_7^{\mathbb{Z}_7}$ (with $M_7' \in \mathrm{int}(\mathrm{MET}_7)$), contrasted with an explicit $26$-generator full-dimensional two-orbit $(S_3 \times S_4)$-invariant $7$-dimensional zonotope whose projection matrix lies in $\mathrm{int}(\mathrm{MET}_7) \setminus \mathrm{HYP}_7$.

## Files

- `abelian_zonoid_cut_1.0.1.pdf` — Compiled manuscript (10 pages, 511406 bytes, SHA-256 `10714398cc20922be208dd637dca39c1cfc53e2caf23520a6601df3f163409ca`).
- `abelian_zonoid_cut_1.0.1.tex` — LaTeX source.
- `verify_abelian_zonoid_cut.py` — Pure standard-library (`fractions.Fraction`, zero floats) exact rational verifier.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Detailed record of changes from v1.0.0 to v1.0.1.
- `RUN_RECORD.md` — Deterministic build and exact rational verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files (excluding `SHA256SUMS.txt` itself).

## Running the Verifier

```bash
python3 -I -S -B -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -O -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -W error verify_abelian_zonoid_cut.py --negative   # exits with status code 2
```

## Build Record

- Compiler: `pdflatex` (deterministic 3-pass build with `SOURCE_DATE_EPOCH=1700000000`, `FORCE_SOURCE_DATE=1`, byte-identical across independent clean builds)
- Pages: `10`
- File size: `511406` bytes
- SHA-256: `10714398cc20922be208dd637dca39c1cfc53e2caf23520a6601df3f163409ca`

Concept record: https://doi.org/10.5281/zenodo.25515604

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25634920
