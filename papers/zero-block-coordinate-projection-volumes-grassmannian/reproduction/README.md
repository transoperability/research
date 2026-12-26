# Zero-Block Coordinate Projection Volumes: Grassmannian Characterization, Local-to-Global Ptolemy Rigidity, and Closure Lifting in All Dimensions (Version 1.0.2)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1 (extending Version 1.0.0, doi:10.5281/zenodo.25425574)  
**License:** CC-BY-4.0  
**DOI:** 10.5281/zenodo.25553135

## What is new in Version 1.0.1

- Added **Section 4** (*Sparse Support Classification and Codimension-Two Numerical Characterization*), partially resolving Open Question 2 of Version 1.0.0:
  - **Theorem 7**: Complete classification of nonzero support graphs in $\mathcal{R}_n$ ($n \ge 4$) as complete multipartite graphs with any number of isolated vertices (including the empty graph).
  - **Theorem 8**: Exact unsigned-Ptolemy numerical characterization whenever the support forces affine dimension $n - 2$ (including every nonzero matrix with an isolated vertex or at least two non-singleton independent parts), with explicit parallelotope realization.
  - **Example 9**: Weighted $K_{2,2} \sqcup K_1$ witness ($(3, 4, 6, 8)$ realized vs. $8 \to 9$ impossible) and two-disjoint-edges obstruction.
- Added standalone exact rational verifier `scripts/verify_sparse_projection_support.py` (81 rational parallelotope constructions + 2 negative controls).

## Reproducibility

```bash
python3 -I -S -B scripts/verify_zero_block_plucker.py
python3 -I -S -B -O scripts/verify_zero_block_plucker.py
python3 -I -S -B scripts/verify_zero_block_plucker.py --negative

python3 -I -S -B scripts/verify_sparse_projection_support.py
python3 -I -S -B -O scripts/verify_sparse_projection_support.py
python3 -I -S -B scripts/verify_sparse_projection_support.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25553135
