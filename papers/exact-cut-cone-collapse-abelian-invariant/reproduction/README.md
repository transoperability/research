# Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the l1-Conjugation Embedding

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.3  
**Concept DOI:** `10.5281/zenodo.25634919`  
**Previous Version (1.0.2) DOI:** `10.5281/zenodo.25655151`  
**Previous Version (1.0.1) DOI:** `10.5281/zenodo.25634920`  
**License:** CC-BY-4.0  

## Overview

This reproduction package accompanies *Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the $\ell_1$-Conjugation Embedding* (Version 1.0.3). It establishes:

1. **Exact Cut-Cone Collapse (Theorem 1.1 & Corollary 1.2):** For every finite abelian group $G$ of order $n \ge 3$ acting regularly on coordinates (and every subgroup $H \subseteq S_n$ containing a transitive abelian subgroup), $\overline{\mathcal{Z}_n^{G,\mathrm{full}}} = \mathrm{CUT}_n^G$, proved via the explicit $\ell_1$-distance realization $\Phi(g) = S_g A S_g^{-1}$ ($A_{x,y} = u_x v_{-y}$) and a $G$-equivariant full-dimensional cut-lift construction with explicit error bound $K(C) = \frac{1}{8}W^2 + 2W + 12$.
2. **General Finite-Abelian Defect & Boundary Non-Attainment (Theorem 1.3, Corollary 4.1 & Proposition 4.2):** For every finite abelian group $G$ of order $n \ge 3$ and every $a \in G$, $2 F_a(u,u) - F_{2a}(u,u) \ge 2 \sum_{k \in G} |u_k u_{k+2a} - u_{k+a}^2|$. Whenever $\operatorname{ord}(a) = m \ge 3$, equality $P_{0,2a}(Z) = 2 P_{0,a}(Z)$ forces $\operatorname{supp}(\mu) \subseteq V_\sigma$ of dimension $n/m < n$; consequently, no $G$-invariant zonoid with $\dim(Z) > n/m$ (in particular, no full-dimensional $G$-invariant zonoid, and no non-degenerate $\mathbb{Z}_n$-invariant zonoid for a generator $a$ and $n \ge 4$) attains this facet, while coset-indicator zonoids sharply attain it at $\dim(Z) = n/m$. For $n = 5$, non-degenerate $C_5$-invariant zonoids realize strictly the open interval $(1/2, 2)$.
3. **Sharp Hypermetric & Two-Orbit Separations (Theorem 1.4):** Exact integer $\mathbb{Z}_7$-circulants $\mathrm{Circ}_7(0,5,2,3,3,2,5)$ and $\mathrm{Circ}_7(0,10,5,6,6,5,10)$ in $(\mathrm{MET}_7^{\mathbb{Z}_7} \cap \mathrm{int}(\mathcal{L}\mathrm{or}_7^{+,\mathbb{Z}_7})) \setminus \mathrm{HYP}_7^{\mathbb{Z}_7}$, contrasted with an explicit $26$-generator full-dimensional two-orbit $(S_3 \times S_4)$-invariant $7$-dimensional zonotope whose projection matrix lies in $\mathrm{int}(\mathrm{MET}_7) \setminus \mathrm{HYP}_7$.

## Files

- `abelian_zonoid_cut_1.0.3.pdf` — Compiled manuscript (12 pages A4, 180826 bytes, SHA-256 `fa6d4a989bf9447027c5fc7ce5b4de82a449b83731b110b6f29c6ff19e003d19`).
- `abelian_zonoid_cut_1.0.3.tex` — LaTeX source (52223 bytes, SHA-256 `b134fe205d988473276c77f8745fb0930e84e6fb49be5d31b54f568523457c11`).
- `verify_abelian_zonoid_cut.py` — Pure standard-library (`fractions.Fraction`, zero floats) exact rational verifier (24939 bytes, SHA-256 `5cb164918d8765b66ebe58a4e6b27b3d2615dd1d2e9b8b5752cefde7279dc6e6`).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Detailed record of changes from Version 1.0.2 to Version 1.0.3.
- `RUN_RECORD.md` — Deterministic build and exact rational verification record.
- `SHA256SUMS` — SHA-256 checksums for all 7 other files in the extracted top folder.

## Running the Verifier

From the extracted top folder:

```bash
python3 -I -S -B -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -O -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -W error verify_abelian_zonoid_cut.py --negative   # negative control; exits with status 1
python3 -I -S -B -W error verify_abelian_zonoid_cut.py --invalid    # invalid CLI flag; exits with status 2
```

## Build Parity

From the extracted top folder, `abelian_zonoid_cut_1.0.3.pdf` is reproduced deterministically by a three-pass `pdflatex` build:

```bash
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error abelian_zonoid_cut_1.0.3.tex
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error abelian_zonoid_cut_1.0.3.tex
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error abelian_zonoid_cut_1.0.3.tex
sha256sum -c SHA256SUMS
```

- Authoritative PDF: `abelian_zonoid_cut_1.0.3.pdf` (12 pages A4, `180826` bytes, SHA-256 `fa6d4a989bf9447027c5fc7ce5b4de82a449b83731b110b6f29c6ff19e003d19`), byte-identical to the standalone release PDF `exact-cut-cone-collapse-abelian-invariant-1.0.3.pdf`.

Concept record: https://doi.org/10.5281/zenodo.25634919

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25862878
