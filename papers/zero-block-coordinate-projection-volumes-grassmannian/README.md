# Zero-Block Coordinate Projection Volumes: Grassmannian Characterization, Local-to-Global Ptolemy Rigidity, and Closure Lifting in All Dimensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25553135](https://doi.org/10.5281/zenodo.25553135) · [All versions: 10.5281/zenodo.25425573](https://doi.org/10.5281/zenodo.25425573) · [Zenodo record](https://zenodo.org/records/25553135)

**Keywords:** coordinate projection volumes, convex bodies, positive Grassmannian, Plucker relations, Ptolemy equality, closure boundary, complete multipartite support, isolated vertices, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Pl\"ucker relations

## Abstract

When a compact convex set in ℝ^(n) has zero projection volume whenever one of the last k coordinates is deleted, what constrains the remaining projection volumes? Every surviving 4-tuple must satisfy Ptolemy’s equality, and these local identities glue globally with no higher-order sign obstruction. Formally, for n ≥ 4, let ℛ_(n) denote the set of n × n hollow symmetric matrices recording the (n − 2)-dimensional volumes of all codimension-two coordinate projections of a nonempty compact convex set in ℝ^(n), and let R_n denote its Euclidean closure. We completely characterize the zero-block boundary strata P = Q ⊕ 0_(k) in ℛ_(n) and R_n for every ambient dimension n ≥ 4, every zero-block size 1 ≤ k ≤ n − 2, and every strictly off-diagonally positive m × m hollow symmetric matrix Q (m = n − k). For m ∈ {2, 3}, every such Q ⊕ 0_(k) lies in ℛ_(n) unconditionally. For every m ≥ 4, we prove that Q ⊕ 0_(k) ∈ ℛ_(n) if and only if Q is realized by the absolute 2 × 2 minors |det (b_(i), b_(j))| of m vectors in ℝ² (equivalently, up to permutation of [m], the entries of Q are Plücker coordinates in the positive Grassmannian Gr_(> 0)(2, m)), if and only if Q ⊕ 0_(k) is realized by an explicit (n − 2)-dimensional parallelotope, and if and only if every 4-subset of [m] satisfies the unsigned Ptolemy equality. Furthermore, we prove a local-to-global Ptolemy rigidity theorem showing that there is no higher-order sign obstruction in any dimension: only the (1)/(2)(m-3)(3m-10) anchor quadruples containing at least two indices from {1, 2, 3} are needed (dropping to (m − 3)² generically away from C(m − 3, 2) coincidence hyperplanes), and we prove that every one of the 3C(m − 3, 2) pair-anchors is strictly irredundant for all m ≥ 5, extending sharpness at m = 5 to every dimension. Finally, we prove an all-dimension closure-lifting theorem: whenever Q ∈ ℛ_(m), the anisotropic family K_(t) = (t^(k/(m − 2))K₀) × [0, t⁻¹]^(k) converges in projection volume to Q 0_k ∈ R_m+k, yielding explicit boundary witnesses (J_m - I_m) 0_k ∈ R_m+k ∖ R_m+k for all m ≥ 4 and k ≥ 1. A standalone standard-library exact rational Python script independently verifies the exhaustive 3⁵ = 243 five-label signature audit, anchor reconstruction, Hodge-duality parallelotopes, sharpness counterexample, and closure-lifting exponents. In Version 1.0.1 (Section 4), partially resolving Open Question 2 of Version 1.0.0 (doi:10.5281/zenodo.25425574), we further classify all nonzero support graphs of matrices in ℛ_(n) (n ≥ 4) as complete multipartite graphs with any number of isolated vertices (including the empty graph), and prove that unsigned Ptolemy equality on all 4-subsets is necessary and sufficient for realizability whenever the support forces affine dimension n − 2 (including every nonzero matrix with an isolated vertex or at least two non-singleton independent parts), independently verified across 81 rational parallelotope constructions and two negative controls; no full-proof Lean formalization is claimed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_zero-block-coordinate-projection-volumes-grassmannian.pdf |  | `136788822902c7f6baa681add255318183a6c7a9760158471d3a45f05823e908` | [Zenodo](https://zenodo.org/records/25553135/files/Jung_2026_zero-block-coordinate-projection-volumes-grassmannian.pdf?download=1) |
| zero-block-coordinate-projection-volumes-grassmannian-reproduction-1.0.2.zip |  | `1a9690c9932cdccd8fa4fa1b8fb3d078e2cd0660ab03df4fee66e06dda582317` | [Zenodo](https://zenodo.org/records/25553135/files/zero-block-coordinate-projection-volumes-grassmannian-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sparse_projection_support.py` (-ISB, -ISBO): `ALL_SPARSE_VERIFICATIONS_PASSED`
- `verify_zero_block_plucker.py` (-ISB, -ISBO): `VERIFY_ZERO_BLOCK_PLUCKER_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553135](https://doi.org/10.5281/zenodo.25553135) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25452609](https://doi.org/10.5281/zenodo.25452609) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25425574](https://doi.org/10.5281/zenodo.25425574) |

## Cite

```bibtex
@misc{jung25425573,
  author = {Jung, Henry Chan},
  title = {Zero-Block Coordinate Projection Volumes: Grassmannian Characterization, Local-to-Global Ptolemy Rigidity, and Closure Lifting in All Dimensions},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25553135}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
