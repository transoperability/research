# Clamped-Laplacian Evaluation, Weighted Extensions, and Polynomial-Time Realization of the Caro–Yuster k-Independence Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25627132](https://doi.org/10.5281/zenodo.25627132) · [All versions: 10.5281/zenodo.25627131](https://doi.org/10.5281/zenodo.25627131) · [Zenodo record](https://zenodo.org/records/25627132)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, clamped-laplacian evaluation, weighted extensions, polynomial-time realization

## Abstract

Caro and Yuster (arXiv:2612.41282v1, December 24, 2026) resolved the Bojilov–Caro–Hansberg–Nenov conjecture by proving that for every finite simple graph G = (V, E) and integer k ≥ 0 (with r = k + 1 and p_(v) = r/(d_(v) + r)), the k-independence number satisfies α_k(G) ≥ max_x ∈ [0,1]^V F(x) ≥ F(p) = ∑_v ∈ V p_v + (1)/(r)∑_uv ∈ E (p_u - p_v)^2,whereF(x) = ∑_{v ∈ V}(2x_v - x_v^2) - {2}{r}∑_{uv ∈ E} x_u x_v, and gave a deterministic polynomial-time algorithm realizing ∑_(v ∈ V)p_(v). We contribute three refinements within this variational framework: (1) an exact clamped-Laplacian increment identity and closed-form one-step evaluation F(p + δ) = F(p) + Γ₁(G, r) with Γ₁(G, r) > 0 on every graph having a non-regular connected component, giving a monotone iteration within max_(x ∈ [0, 1]^(V))F(x); (2) a unified extension to arbitrary positive vertex weights w_(v), symmetric edge weights c_(uv), and heterogeneous vertex thresholds R_(v); and (3) a deterministic polynomial-time algorithm constructing a k-independent set of size at least F(p) itself. All exact algebraic identities and bounds were checked in exact rational arithmetic (and 16 cleared-denominator scalar algebra lemmas were verified in Lean 4.35.0 without sorry).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_clamped-laplacian-evaluation-weighted-extensions-polynomial.pdf](Jung_2026_clamped-laplacian-evaluation-weighted-extensions-polynomial.pdf) | 103,516 | `460a9a9533c313474106a93f3b04eb5213608ad9e9ecacd965e6141260497b3a` | [Zenodo](https://zenodo.org/records/25627132/files/Jung_2026_clamped-laplacian-evaluation-weighted-extensions-polynomial.pdf?download=1) |
| clamped-laplacian-evaluation-weighted-extensions-polynomial-reproduction-1.0.0.zip | 117,993 | `4cd11e3311868393595929759110b699ab61babc99d28ccf0401d56e29a31aad` | [Zenodo](https://zenodo.org/records/25627132/files/clamped-laplacian-evaluation-weighted-extensions-polynomial-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `WeightedLaplacianKIndependence.lean`, `clamped_laplacian_k_independence.tex`, `independent_check_k_independence.py`, `independent_screen_n7.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `WeightedLaplacianKIndependence.lean`: ` Quot.sound]`
- `independent_screen_n7.c` (-O0, -O3): `n=7 labelled graphs x k=0..2: cases=6291456 exceed=0 nonmonotone=0 strict_fail=0 max(bound-alpha_k)=0.000000`
- `independent_check_k_independence.py` (-ISB, -ISBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25627132](https://doi.org/10.5281/zenodo.25627132) |

## Cite

```bibtex
@misc{jung25627131,
  author = {Jung, Henry Chan},
  title = {Clamped-Laplacian Evaluation, Weighted Extensions, and Polynomial-Time Realization of the Caro–Yuster k-Independence Bound},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627132}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
