# Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25859041](https://doi.org/10.5281/zenodo.25859041) · [All versions: 10.5281/zenodo.25422448](https://doi.org/10.5281/zenodo.25422448) · [Zenodo record](https://zenodo.org/records/25859041)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, iterated product grid, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Iterating the product-grid map B ↦ B ⋅ {x, y} doubles the number of labelled generators at each stage, producing m ⋅ 2^(d) generators after d steps. Extending single-step product-grid decoupling to arbitrary depth d ≥ 1, we prove an exact representation-preserving bijection between the depth-d Apéry set Ap (B_(d); u_(d)) (with u_d = u_0 _t=0^d-1 x_t) and the Minkowski sum of the scaled base Apéry set and d intermediate branch Apéry sets Ap (C_(t); x_(t)), where C_(t) = ⟨x_(t), B_(t)⟩. This yields exact tree-sum laws for the coordinate-envelope gap gap (B_(d); u_(d)), the maximum Apéry element M_(B_(d)), and the Frobenius number F(B_(d)). When the first multiplier is held constant (x₀ = … = x_(d − 1) = x), every generator of B_(t) carrying a factor of x is divisible by x and therefore inactive in every pivot-free representation modulo x. Consequently, multiplication by Y_t = _j=0^t-1 y_j is a representation-preserving bijection Ap (⟨x, B₀⟩; x) → Ap (C_(t); x), collapsing all d branch invariants to explicit scalar multiples of those of C₀ = ⟨x, B₀⟩. Six finite suites are checked by a pure-integer dual-mode script (full depth-2 Apéry bijection, exact depth-1 gap, three constant-x collapse witnesses, depth-2 closed-form arithmetic, and a threshold-separation witness at y = M_(B)); the universal statements rest on the written proofs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf](Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf) | 144,095 | `5092e6b02f17426103a24f9fe1a2beecff8eeabc41b221f003bf4eb57b3089bb` | [Zenodo](https://zenodo.org/records/25859041/files/Jung_2026_iterated-product-grid-decoupling-tree-sum.pdf?download=1) |
| iterated-product-grid-decoupling-tree-sum-reproduction-1.0.1.zip | 156,738 | `030c614349564c5e18838441f9220c71f18bb292ea6be0574681c4bc9a1e30d0` | [Zenodo](https://zenodo.org/records/25859041/files/iterated-product-grid-decoupling-tree-sum-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq43.py` (-ISB, -ISBO): `SUMMARY PASSED=6 FAILED=0 BIJ_CHECKS=2 COLLAPSE_CHECKS=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25859041](https://doi.org/10.5281/zenodo.25859041) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25422449](https://doi.org/10.5281/zenodo.25422449) |

## Cite

```bibtex
@misc{jung25422448,
  author = {Jung, Henry Chan},
  title = {Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25859041}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
