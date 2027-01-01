# The Unbalanced Blow-Up Master Theorem: Multivariate Substitution, Euler-Characteristic Invariance, and Weighted Twin-Class Ratios for Neighborhood-Supported Weightings

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25438624](https://doi.org/10.5281/zenodo.25438624) · [All versions: 10.5281/zenodo.25430991](https://doi.org/10.5281/zenodo.25430991) · [Zenodo record](https://zenodo.org/records/25438624)

**Keywords:** neighborhood-supported weightings, unbalanced graph blow-up, multivariate generating functions, Euler characteristic, asymptotic ratio, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a finite simple loopless graph G = (V, E) with minimum degree δ(G) ≥ 1 and any positive integer vector k = (k_(v))_(v ∈ V) ∈ ℤ_(≥ 1)^(V), the unbalanced blow-up G(k) replaces each vertex v ∈ V with an independent set I_(v) of size k_(v) and joins I_(u) completely to I_(v) whenever {u, v} ∈ E. We establish a master theorem unifying both complete multipartite graphs K_(p₁, …, p_(k)) = K_(k)(p₁, …, p_(k)) and balanced k-blow-ups G(k) for neighborhood-supported weightings F(G(k), â). First, the f-vector of the open-neighborhood complex 𝒩(G(k)) satisfies e_r(G(k)) = ∑_∅≠ T(G) |T|≤ r c_k(r,T), c_k(r,T):= [x^r]_u∈ T((1+x)^k_u-1).Second, the ordinary generating function obeys the multivariate substitution law_G(k)(z) = ∑_∅≠ T(G)_u∈ T(1(1-z)^k_u-1) = _G((1-(1-z)^k_v)_v∈ V). Third, the Euler characteristic is universally invariant: χ(𝒩(G(k))) = χ(𝒩(G)) for every k ∈ ℤ_(≥ 1)^(V). Fourth, letting d_(v)(k) = ∑_(u ∈ N_(G)(v))k_(u), Δ_(k) = max_(v)d_(v)(k), and M_(k) = {v ∈ V: d_(v)(k) = Δ_(k)} partitioned into c false-twin classes of G, the asymptotic ratio equals ρ_(∞)(G(k)) = c/∑_(v ∈ M_(k))k_(v). Setting G = K_(n) immediately recovers the exact laws for all complete multipartite graphs. All identities are verified exactly by dual-mode, zero-assert pure-rational computation (96 checks, 0 failures). In this revised edition (building on a post-release review of v1.0.0, DOI 10.5281/zenodo.25430992), we additionally resolve Open Questions 2 and 3: for fixed maximum degree Δ ≥ 1, the attainable asymptotic ratios are precisely ℚ ∩ [1/Δ, 1], and for every C₄-free base graph the f-vector and weighting counts collapse to an exact vertex-level inclusion–exclusion formula (verified by 432 rational ratio realizations, 3 weighted graphs, and a C₄ negative control).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unbalanced-blow-up-master-theorem-multivariate.pdf |  | `56638512525a665bf7f3ca5d9983651e7a5f6ba5db2aaa5fb2ad426e17b7c32c` | [Zenodo](https://zenodo.org/records/25438624/files/Jung_2026_unbalanced-blow-up-master-theorem-multivariate.pdf?download=1) |
| unbalanced-blow-up-master-theorem-multivariate-reproduction-1.0.1.zip |  | `9af585982d3efad0136b8725c8390f967f8c1aa40305b7b116f6d11ada75cb2f` | [Zenodo](https://zenodo.org/records/25438624/files/unbalanced-blow-up-master-theorem-multivariate-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h100.py`, `verify_q2_q3.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h100.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `verify_q2_q3.py` (-ISB, -ISBO): `432 inverse ratio instances, three weighted graphs, and the 4-cycle control passed.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25438624](https://doi.org/10.5281/zenodo.25438624) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25430992](https://doi.org/10.5281/zenodo.25430992) |

## Cite

```bibtex
@misc{jung25430991,
  author = {Jung, Henry Chan},
  title = {The Unbalanced Blow-Up Master Theorem: Multivariate Substitution, Euler-Characteristic Invariance, and Weighted Twin-Class Ratios for Neighborhood-Supported Weightings},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25438624}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
