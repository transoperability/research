# Cut-Cone Rigidity on the Split-Graph Stratum of Coordinate Projection Volumes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25790274](https://doi.org/10.5281/zenodo.25790274) · [All versions: 10.5281/zenodo.25467531](https://doi.org/10.5281/zenodo.25467531) · [Zenodo record](https://zenodo.org/records/25790274)

**Keywords:** coordinate projection volumes, convex bodies, Lorentzian matrices, split graphs, cut cone, Minkowski existence theorem, brightness function, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a compact convex set in ℝ^(n) has vanishing codimension-two coordinate projection volume precisely on the coordinate pairs inside an independent set of size z ≥ 2, which positive matrices on the remaining s = n − z coordinates can arise—and why does a single zero block replace a square-root metric inequality by a linear cut-cone inequality? We resolve the exact realizability problem on the split-graph stratum G(P) = K_s K_z of codimension-two coordinate projection volumes ℛ_(n) for every s ≥ 3 and z ≥ 2 (n = s + z). Normalizing P by positive diagonal congruence to P(M) = (smallmatrix M & 1 1^ & 0 smallmatrix), we prove that P̃(M) ∈ ℛ_(s + z) if and only if M belongs to the full-rank cut cone CUT_(s)^(full): the set of ℓ₁-embeddable metrics on [s] admitting a positive cut decomposition whose cut vectors span the (s − 1)-dimensional hyperplane 1_(s)^(⟂). Every (n − 2)-dimensional (Ptolemy) realization reduces to a 1-dimensional line metric whose nested cuts already span 1_(s)^(⟂), so CUT_(s)^(full) unifies both codimension-one and codimension-two realizations. For s = 3 and every z ≥ 2, this yields a complete closed-form dichotomy: P̃(x, y, z₃) ∈ ℛ_(3 + z) if and only if (x, y, z₃) satisfies the linear triangle inequalities (realized explicitly by a weighted permutohedron-box zonotope), whereas P(x, y, z_3) ∈ R_3+z (equivalently, P̃(x, y, z₃) ∈ ℒ_(3 + z)⁺) if and only if (√(x), √(y), √(z_3)) satisfies the square-root triangle inequalities. In particular, P(3, 1, 1) ∈ R_5 ∖ R_5 furnishes an explicit zero-row-free boundary-minus-interior witness in the lowest possible ambient dimension n = 5. At s = 4 (n ≥ 6), the 4-cycle metric M_(C₄) lies in CUT₄ CUT₄^(full) with unique rank-2 cut support, proving P(M_C_4) ∈ R_4+z ∖ R_4+z even inside the cut cone; for all z ≥ 2, both witnesses have closed-form characteristic polynomials with exact signatures (1, z − 1, 3) for P̃(3, 1, 1) and (1, z, 3) for P̃(M_(C₄)). A standalone pure-rational Python script independently checks representative finite instances of the spectral factorizations, weighted permutohedron-box realizations (8 triples), Abel-summation identities (8 vectors), and 4-cycle cut-rank obstructions; no full-proof Lean formalization is claimed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cut-cone-rigidity-split-graph-stratum.pdf |  | `3a3956366f6bc9895b9d4dd167fd525f77de79c9503f741ff74f0af1763ce87e` | [Zenodo](https://zenodo.org/records/25790274/files/Jung_2026_cut-cone-rigidity-split-graph-stratum.pdf?download=1) |
| cut-cone-rigidity-split-graph-stratum-reproduction-1.0.7.zip |  | `64615aaad274ff1d7b2ca2e7c8a965402596334aa6f90601b6a09aef4146e52d` | [Zenodo](https://zenodo.org/records/25790274/files/cut-cone-rigidity-split-graph-stratum-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_split_stratum_cut_cone.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact pure-Fraction checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25790274](https://doi.org/10.5281/zenodo.25790274) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25770954](https://doi.org/10.5281/zenodo.25770954) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25649224](https://doi.org/10.5281/zenodo.25649224) |
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25572390](https://doi.org/10.5281/zenodo.25572390) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25557854](https://doi.org/10.5281/zenodo.25557854) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544531](https://doi.org/10.5281/zenodo.25544531) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25505851](https://doi.org/10.5281/zenodo.25505851) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467532](https://doi.org/10.5281/zenodo.25467532) |

## Cite

```bibtex
@misc{jung25467531,
  author = {Jung, Henry Chan},
  title = {Cut-Cone Rigidity on the Split-Graph Stratum of Coordinate Projection Volumes},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25790274}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
