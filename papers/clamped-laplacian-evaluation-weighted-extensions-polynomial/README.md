# Clamped-Laplacian Refinement of the Caro–Yuster k-Independence Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25684698](https://doi.org/10.5281/zenodo.25684698) · [All versions: 10.5281/zenodo.25627131](https://doi.org/10.5281/zenodo.25627131) · [Zenodo record](https://zenodo.org/records/25684698)

**Keywords:** k-independence, Caro-Wei bound, clamped-Laplacian, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-independence, Caro--Wei bound

## Abstract

Caro and Yuster (arXiv:2612.41282v1, December 24, 2026) resolved the Bojilov–Caro–Hansberg–Nenov conjecture by proving that for every finite simple graph G = (V, E) and integer k ≥ 0 (with r = k + 1 and p_(v) = r/(d_(v) + r)), the k-independence number satisfies α_k(G) ≥ max_x ∈ [0,1]^V F(x) ≥ F(p) = ∑_v ∈ V p_v + (1)/(r)∑_uv ∈ E (p_u - p_v)^2,whereF(x) = ∑_{v ∈ V}(2x_v - x_v^2) - {2}{r}∑_{uv ∈ E} x_u x_v, and gave a deterministic polynomial-time algorithm realizing ∑_(v ∈ V)p_(v). We contribute three refinements within this variational framework: (1) an exact clamped-Laplacian increment identity and closed-form one-step evaluation F(p + δ) = F(p) + Γ₁(G, r) with Γ₁(G, r) > 0 on every graph having a non-regular connected component, giving a monotone parameter-free iteration that strictly increases F away from stationary points (though it can stop at a non-maximizing stationary point, such as p on C₄); (2) a unified extension to arbitrary positive vertex weights w_(v), symmetric edge weights c_(uv), and heterogeneous vertex thresholds R_(v); and (3) a deterministic polynomial-time algorithm constructing a k-independent set of size at least F(p) itself. The finite exact cases listed in Section 5 were checked in exact rational arithmetic (and 16 cleared-denominator scalar algebra lemmas are included in a companion Lean 4.35.0 file without sorry).

Open question. Asymmetric weighted k-independence. For every graph G, integer k ≥ 1 (r = k + 1), and positive vertex weights w_(v) > 0, does the max -free Sakai–Togasaki–Yamazaki [cited in the paper] analogue α_k(G, w) ≥ ∑_v ∈ V r w_v^2r w_v + ∑_u ∈ N(v) w_u hold universally, or does a counterexample already exist at k = 1? (A separate exact-rational probe across 20,000 random instances with k ∈ {1, 2} and n ≤ 8 found no counterexample; this is empirical evidence only, not a proof.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_clamped-laplacian-evaluation-weighted-extensions-polynomial.pdf |  | `079ce04f9a2db8cd95000068ea756f15b312e999ab104096ca872fe78bf05312` | [Zenodo](https://zenodo.org/records/25684698/files/Jung_2026_clamped-laplacian-evaluation-weighted-extensions-polynomial.pdf?download=1) |
| clamped-laplacian-evaluation-weighted-extensions-polynomial-reproduction-1.0.4.zip |  | `f4a45bf21cbf75b176af336edcc4eb10b952abeabf658371b7e3bef7e0750272` | [Zenodo](https://zenodo.org/records/25684698/files/clamped-laplacian-evaluation-weighted-extensions-polynomial-reproduction-1.0.4.zip?download=1) |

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
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25684698](https://doi.org/10.5281/zenodo.25684698) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25676765](https://doi.org/10.5281/zenodo.25676765) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668347](https://doi.org/10.5281/zenodo.25668347) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25627132](https://doi.org/10.5281/zenodo.25627132) |

## Cite

```bibtex
@misc{jung25627131,
  author = {Jung, Henry Chan},
  title = {Clamped-Laplacian Refinement of the Caro–Yuster k-Independence Bound},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25684698}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
