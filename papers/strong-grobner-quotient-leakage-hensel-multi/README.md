# Strong Gröbner Quotient Leakage, Hensel Multi-Claim Batching Blowup, and Non-Grid Smith Normal Form Kernels over Composite Rings

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25552628](https://doi.org/10.5281/zenodo.25552628) · [All versions: 10.5281/zenodo.25290486](https://doi.org/10.5281/zenodo.25290486) · [Zenodo record](https://zenodo.org/records/25552628)

**Keywords:** strong Grobner basis, Hensel lifting, Smith Normal Form, composite rings, B2AGI, Transoperability, Theory of Transoperability, ToT, strong Gr\"obner basis

## Abstract

Building on the univariate and multivariate polynomial-commitment analyses of doi:10.5281/zenodo.24942156 and its non-grid Gröbner and linear-batching extensions, we remove three remaining structural restrictions over composite rings ℤ/nℤ (n = _=1^t p_^e_): (1) lifting non-grid Gröbner quotients from fields F to ℤ/nℤ, (2) extending linear (2-claim) ring batching to general degree-d polynomial (m = d + 1-claim) batching, and (3) recording that Smith’s classical count of the solutions of a system of linear congruences gives the Smith Normal Form (SNF) kernel formula for arbitrary non-grid integer domains Ω ⊂ ℤ^(k), with no product-grid assumption. First, on the scaled triangle T_(a) = {(0, 0), (a, 0), (0, a)} ⊂ (ℤ/nℤ)² with g:= gcd (a, n) > 1, the monic field Gröbner basis G_(ℚ) = {XY, X² − aX, Y² − aY} fails to generate I_(ℤ/nℤ)(T_(a)): the coefficient-divisor elements (n/g)X and (n/g)Y vanish on T_(a) modulo n while remaining nonzero in normal form, and adjoining them yields a strong Gröbner basis with staircase kernel order g². Second, for m-claim polynomial batching f(γ) = ∑_j=0^d c_j γ^j 0 n, (γ − r)^(d) modulo p^(e) admits exactly p^(e − ⌈e/d⌉) roots (all units when p ∤ r); over n = ∏_(ℓ)p_(ℓ)^(dk_(ℓ)), this yields n^(1 − 1/d) unit roots (15 unit roots over ℤ/225ℤ and 35 over ℤ/1225ℤ at d = 2, versus ≤ 1 in the linear unit-coefficient case). Third, by Smith’s theorem, any finite evaluation matrix E_(Ω, ℳ) ∈ ℤ^(M × M) with ℤ-SNF invariant factors (d₁, …, d_(M)) has exact ℤ/nℤ-kernel order _i=1^M (d_i, n), grid or not; we check this by enumeration on Ω₄ = {(0, 0), (2, 0), (0, 2), (2, 6)} (SNF (1, 2, 2, 12), kernel 48 over ℤ/12ℤ).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_strong-grobner-quotient-leakage-hensel-multi.pdf |  | `0660fd299793a0076f81f0357a6f72fb278235bea7f2930f3cb593a1f78433cc` | [Zenodo](https://zenodo.org/records/25552628/files/Jung_2026_strong-grobner-quotient-leakage-hensel-multi.pdf?download=1) |
| strong-grobner-quotient-leakage-hensel-multi-reproduction-1.0.2.zip |  | `a35878b7a1fa263fa167914e04270aae88a1ad7dc04b4e1b0be9c54efde8e1e2` | [Zenodo](https://zenodo.org/records/25552628/files/strong-grobner-quotient-leakage-hensel-multi-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552628](https://doi.org/10.5281/zenodo.25552628) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25480336](https://doi.org/10.5281/zenodo.25480336) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25290487](https://doi.org/10.5281/zenodo.25290487) |

## Cite

```bibtex
@misc{jung25290486,
  author = {Jung, Henry Chan},
  title = {Strong Gröbner Quotient Leakage, Hensel Multi-Claim Batching Blowup, and Non-Grid Smith Normal Form Kernels over Composite Rings},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25552628}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
