# Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25422449](https://doi.org/10.5281/zenodo.25422449) · [All versions: 10.5281/zenodo.25422448](https://doi.org/10.5281/zenodo.25422448) · [Zenodo record](https://zenodo.org/records/25422449)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, iterated product grid, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Iterating the product-grid map B ↦ B ⋅ {x, y} doubles the number of labelled generators at each stage, producing m ⋅ 2^(d) generators after d steps. Extending single-step product-grid decoupling to arbitrary depth d ≥ 1, we prove an exact representation-preserving bijection between the depth-d Apéry set Ap (B_(d); u_(d)) (with u_d = u_0 _t=0^d-1 x_t) and the Minkowski sum of the scaled base Apéry set and d intermediate branch Apéry sets Ap (C_(t); x_(t)), where C_(t) = ⟨x_(t), B_(t)⟩. This yields exact tree-sum laws for the coordinate-envelope gap gap (B_(d); u_(d)), the maximum Apéry element M_(B_(d)), and the Frobenius number F(B_(d)). When the first multiplier is held constant (x₀ = … = x_(d − 1) = x), every generator of B_(t) carrying a factor of x is divisible by x and therefore inactive in every pivot-free minimal representation modulo x. Consequently, multiplication by Y_t = _j=0^t-1 y_j is a representation-preserving bijection Ap (⟨x, B₀⟩; x) → Ap (C_(t); x), collapsing all d branch invariants to explicit scalar multiples of those of C₀ = ⟨x, B₀⟩. All theorems are verified by a pure-integer dual-mode script across full depth-2 Apéry sets and triply active witnesses.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf](Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf) | 131,533 | `b6335d539005917be83531296afa9ba5f4dc20fd57cdb040d67353888aab010a` | [Zenodo](https://zenodo.org/records/25422449/files/Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf?download=1) |
| iterated-product-grid-decoupling-tree-sum-reproduction-1.0.0.zip | 139,089 | `203eac4768dc2cd7bb86ea548bc98089319e6a6ea5785999b16227d9413be646` | [Zenodo](https://zenodo.org/records/25422449/files/iterated-product-grid-decoupling-tree-sum-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq43.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 BIJ_CHECKS=2 COLLAPSE_CHECKS=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25422449](https://doi.org/10.5281/zenodo.25422449) |

## Cite

```bibtex
@misc{jung25422448,
  author = {Jung, Henry Chan},
  title = {Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25422449}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
