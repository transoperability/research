# Support Graphs and Blow-Up Rigidity for Codimension-Two Coordinate Projection Volumes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25678127](https://doi.org/10.5281/zenodo.25678127) · [All versions: 10.5281/zenodo.25467542](https://doi.org/10.5281/zenodo.25467542) · [Zenodo record](https://zenodo.org/records/25678127)

**Keywords:** coordinate projection volumes, convex bodies, Lorentzian matrices, support graphs, complete multipartite graphs, positive Grassmannian, permutohedron, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Which zero patterns can appear in the matrix of codimension-two coordinate projection volumes of a compact convex set in ℝ^(n), and when does a zero pattern collapse the surviving volumes onto an algebraic variety? We give a complete classification of the support graphs of realizable matrices ℛ_(n), their Euclidean closure R_n, and the ambient cone ℒ_(n)⁺ of nonnegative hollow symmetric Lorentzian matrices for every n ≥ 3. First, we prove that all three sets share the exact same support graphs: the complete multipartite graphs with isolated vertices, K_c_1,…,c_r K_z_0 (r ≥ 2, ∑_a=1^r c_a + z_0 = n), characterized by avoiding the three 4-vertex induced subgraphs 2K₂, P₄, and the paw graph, and counted on [n] by ∑_m=2^n C(n,m)(B(m)-1). Behind this combinatorial dichotomy lies a single 4 × 4 determinant identity, det M = (ad − bc)² independent of the remaining entry e, which forces every nonzero P ∈ ℒ_(n)⁺ to be a positive diagonal scaling of a vertex blow-up of a strictly positive r × r Lorentzian core Q ∈ ℒ_(r)⁺⁺, padded with z₀ zero rows. Second, we prove a universal blow-up and zero-padding closure theorem: for every Q ∈ R_r, every weighted blow-up and zero-padding lies in R_n, via explicit one-parameter Minkowski-sum and cylinder limits. Combining this with the n = 4 theorem of Huang, Huh, Michałek, Wang, and Wang yields R_n = L_n^+ on every stratum with r ≤ 4 parts, and in particular at n = 5 on every matrix of ℒ₅⁺ with an off-diagonal zero (the coordinate boundary of ℒ₅⁺). Third, we establish a sharp geometric split inside ℛ_(n): on every non-split multipartite stratum (z₀ ≥ 1 or at least two parts of size ≥ 2), realizations are forced to have dimension n − 2, locking the reduced core Q onto the positive Grassmannian Gr_(> 0)(2, r) for r ≥ 4 and yielding zero-row-free boundary witnesses in R_n ∖ R_n starting at n = 6 via blowup (J₄ − I₄; 2, 2, 1, 1). By contrast, on every split-graph stratum K_s K_z (s ≥ 3, z ≥ 2), the non-Ptolemy blow-up blowup (J_(s + 1) − I_(s + 1); 1, …, 1, z) lies in ℛ_(s + z), realized explicitly by an (n − 1)-dimensional permutohedron-box zonotope governed by the matrix-tree theorem. A standalone pure-rational Python script independently verifies all graph enumerations, determinant identities, parallelotope realizations, blow-up limits, and permutohedron-box witnesses; no full-proof Lean formalization is claimed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| support-graphs-blow-up-rigidity-codimension-reproduction-1.0.2.zip |  | `82356324624ba2b4c80212cc94bb3a6d26f48b5059eefe2cdd8fb9eb81ccc101` | [Zenodo](https://zenodo.org/records/25678127/files/support-graphs-blow-up-rigidity-codimension-reproduction-1.0.2.zip?download=1) |
| Jung_2026_support-graphs-blow-up-rigidity-codimension.pdf |  | `ebc4ad0ee5de9fe1643f400f4788f324f0efef917b6ad836da4f76f25fffbf6c` | [Zenodo](https://zenodo.org/records/25678127/files/Jung_2026_support-graphs-blow-up-rigidity-codimension.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_support_graph_classification.py` (-ISB, -ISBO): `OVERALL: PASS (5/5 exact pure-Fraction checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678127](https://doi.org/10.5281/zenodo.25678127) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509159](https://doi.org/10.5281/zenodo.25509159) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467543](https://doi.org/10.5281/zenodo.25467543) |

## Cite

```bibtex
@misc{jung25467542,
  author = {Jung, Henry Chan},
  title = {Support Graphs and Blow-Up Rigidity for Codimension-Two Coordinate Projection Volumes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25678127}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
