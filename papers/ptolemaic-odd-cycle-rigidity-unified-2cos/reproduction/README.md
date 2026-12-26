# Ptolemaic Odd-Cycle Rigidity: A Unified 2 cos(pi/n) Barrier for Ellipsoids and Lorentzian-Squared Matrices, and Universal Parallelotope Escape

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.2  
**DOI:** https://doi.org/10.5281/zenodo.25546543  
**Previous version:** https://doi.org/10.5281/zenodo.25510320

## Summary of Version 1.0.2

Following post-release review of Version 1.0.1, Version 1.0.2 corrects three mathematical scope and characterization errors and applies seven clarifications:

- **Two-dimensional vs. codimension-two bodies:** Replaced "codimension-two" with "two-dimensional" throughout for this paper's 2-D projection-area matrix $P_{ij}(K) = \operatorname{Area}(\pi_{ij}(K))$ (Abstract, Introduction, Corollary 2.4(2), Theorem 4.2(3), Theorem 5.1), while explicitly defining the complementary $(n-2)$-volume matrix $P^{\mathrm{comp}}_{ij}(K) = \operatorname{Vol}_{n-2}(\pi_{[n]\setminus\{i,j\}}(K))$ when citing prior work.
- **Metric bound vs. flat bodies:** Removed the false claim that 2-D projection areas of flat bodies form a metric, added a direct 3-line proof of $\min_i T_i^{(n)}(P) \le 2$ for every metric $P \in \mathcal{M}_n^{++}$ (Theorem 5.1(3)), and noted in Open Question 2 that whether any convex body (flat or full-dimensional) can exceed $2$ for $P(K)$ remains open.
- **Rank-two ellipsoid equality characterization:** Corrected the row-space characterization of $P(E_A) = D R_n D$ in the Introduction and Theorem 3.1(c) to $v_{km} = s_m M (\cos(\pi m/n), \sin(\pi m/n))^T$ for some $M \in GL_2(\mathbb{R})$ and nonzero scalars $s_m$ (including regular $n$-gon vertices in original cyclic order $i$), and corrected the description of $R_n$ in Section 2.
- **Clarifications & packaging:** Added $P_{i,i+k}(E) > 0$ to $\mathcal{E}_n$ in Theorem 5.1, fixed the linear-term sign in the determinant expansion of Theorem 4.2, aligned the Introduction summary of $n_+(P^{\circ 2}) \ge 2$ with Theorem 4.2(2), separated the asymptotic $\varepsilon \to 0^+$ bound from the finite certification for $k=2,3,4,5$, clarified the scope of Alexandrov-Fenchel and of the finite-instance verifier, added the primary CAT(0) Ptolemy citation (Foertsch-Lytchak-Schroeder 2007), and standardized `SHA256SUMS.txt`.

## Contents

- `main.pdf` — Compiled manuscript (US Letter, 13 pages).
- `main.tex` — Complete LaTeX source.
- `scripts/verify_ptolemy_rigidity.py` — Pure-rational (`fractions.Fraction`) verifier (Python 3.9+ / 3.12+, standard library only; verifies finite instances $n \le 13$, Veronese identities, inertia signatures, and explicit parallelotope witnesses).
- `RUN_RECORD.txt` — Reproducible dual-mode verification and PDF metadata log.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproduction

```bash
python3 -I -S -B -W error scripts/verify_ptolemy_rigidity.py
python3 -I -S -B -O -W error scripts/verify_ptolemy_rigidity.py
python3 -I -S -B -W error scripts/verify_ptolemy_rigidity.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546543
