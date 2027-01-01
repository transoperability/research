# Strong NP-completeness of symmetric numerical k-dimensional matching for all k >= 3

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25672179](https://doi.org/10.5281/zenodo.25672179) · [All versions: 10.5281/zenodo.25560902](https://doi.org/10.5281/zenodo.25560902) · [Zenodo record](https://zenodo.org/records/25672179)

**Keywords:** numerical k-dimensional matching, class symmetry, strong NP-completeness, job rotation scheduling, Mobius ladder, circulant graph, degree-d replication gadget, B2AGI, Transoperability, Theory of Transoperability, ToT, numerical $k$-dimensional matching, M\"obius ladder, degree-$d$ replication gadget

## Abstract

In Class Symmetry in Multidimensional Matching: Complexity and Approximability (arXiv:2612.24779v1), Zhi-Long Chen and Nicholas G. Hall prove (Theorems 3.4 and 3.11 together) that symmetric numerical k-dimensional matching (SNkDM) is strongly NP-complete for every fixed arity k in the multiplicative family 𝒦 = {3} ∪ {2^(a): a ≥ 2} ∪ {3 ⋅ 2^(a): a ≥ 1} (= {3, 4, 6, 8, 12, 16, …}, with Theorem 3.4 covering k = 3 and Theorem 3.11 covering {2^(a): a ≥ 2} ∪ {3 ⋅ 2^(a): a ≥ 1}), and remark that “the case k = 2 is polynomially solvable … and the arities k ≥ 5 outside 𝒦 remain open” (p. 10). We extend Chen and Hall’s Theorems 3.4 and 3.11 to every fixed integer arity k ≥ 3, closing all arities k ∉ 𝒦 beginning with k = 5, 7, 9, 10, 11, … and, with them, time-invariant T-period job rotation for every fixed T ≥ 3 (including the five-period workweek T = 5). The core construction is a closed-form, d-regular, 3-uniform multihypergraph gadget ℋ_(d) = (V_(d), ℱ_(d)) built by attaching a d-regular circulant graph on n_(R) = 6q ≥ 12 vertices to a doubly subdivided 3-regular Möbius ladder M_(m₁) with m₁ = 2(dq + 1) ≥ 14. We prove that 3 ∣ |V_(d)|, that the filler multiplicities are uniquely locked (degree d at every private vertex and d − 1 at the three ports, hence degree d everywhere together with the port triple), that no spurious 3-multiset lies in the rational row space of the fillers together with the port triple, and that the gadget admits explicit nonzero group-locality coefficients and Kirchhoff source flows. We then present the complete polynomial-time reduction from consistent Numerical 3-Dimensional Matching (N3DM) to SNkDM using explicit structural nullspace coordinates, two-moment locality coordinates, signed mixed-radix no-carry packing, and Chen and Hall’s (k − 3)-dummy padding step (p. 57). As consequences, time-invariant T-period job rotation and b-identical-bag scheduling are strongly NP-hard and admit no FPTAS (unless P = NP) for every fixed T, b ≥ 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_snkdm-all-arities.pdf |  | `080a6b978a2c8a05e1cf04e310c15b8861ab3bdfa20886f44a9e991ce1cb5c1e` | [Zenodo](https://zenodo.org/records/25672179/files/Jung_2026_snkdm-all-arities.pdf?download=1) |
| snkdm-all-arities-reproduction-1.0.2.zip |  | `3ff60bfae9ca16349eecf67a5520d9fedf0858b4f2a3e51585ce98101e37651b` | [Zenodo](https://zenodo.org/records/25672179/files/snkdm-all-arities-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `snkdm-all-arities-1.0.1.tex`, `verify_snkdm_all_arities.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_snkdm_all_arities.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672179](https://doi.org/10.5281/zenodo.25672179) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25617419](https://doi.org/10.5281/zenodo.25617419) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25560903](https://doi.org/10.5281/zenodo.25560903) |

## Cite

```bibtex
@misc{jung25560902,
  author = {Jung, Henry Chan},
  title = {Strong NP-completeness of symmetric numerical k-dimensional matching for all k >= 3},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25672179}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
