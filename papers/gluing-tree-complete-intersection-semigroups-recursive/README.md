# Box-Cap Frobenius Windows on Glued Complete-Intersection Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25876023](https://doi.org/10.5281/zenodo.25876023) · [All versions: 10.5281/zenodo.25446690](https://doi.org/10.5281/zenodo.25446690) · [Zenodo record](https://zenodo.org/records/25876023)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, complete intersections, Delorme--Rosales gluing, finite-horizon Frobenius problem, asymmetric box caps, cut-variance orbit matrices, exact integer certification

## Abstract

By Delorme’s decomposition theorem (in Rosales’s gluing terminology), every complete-intersection numerical semigroup of embedding dimension at least two arises from ⟨1⟩ via a binary tree of coprime gluings C = (k₁A, k₂B). We prove a recursive sufficient condition for finite-horizon Frobenius windows under asymmetric coordinate box caps V = (V₁, …, V_(s)) across this entire class. Whenever both child boxes fill their palindromic windows with widths W_(A) ≥ k₂ and W_(B) ≥ k₁, the glued box fills I_(V)(C) with zero holes and exact width W_(C) = k₁(W_(A) + 1) + k₂(W_(B) + 1) − 2k₁k₂ − 1, via an O(s) top-down CRT solver after one-time inverse precomputation (). This yields explicit filling bounds even for balanced four-generator gluings whose leave-one-out GCDs all equal 1. At any leaf-gluing node, lowering the leaf cap from k₁ to k₁ − 1 while keeping W_(A) ≥ k₂ removes precisely the multiples of k₁ inside I_(V)(C) (). Applying both theorems to balanced block configurations, we certify ten full-rank cut-variance orbit matrices and selective leaf-cap extinction and revival using a standalone exact integer script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gluing-tree-complete-intersection-semigroups-recursive-reproduction-1.0.3.zip | 198,089 | `76dea4fd3da9dd31d0f0751f553dd00574a0006d80374959e217279c79e5505e` | [Zenodo](https://zenodo.org/records/25876023/files/gluing-tree-complete-intersection-semigroups-recursive-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf](Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf) | 145,527 | `f2cf0f896518a24ad0ba846bf0becfa4871ef14c0b2785389acfcd2cbad5d042` | [Zenodo](https://zenodo.org/records/25876023/files/Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_gluetree_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gluetree_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact integer/rational verification).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25876023](https://doi.org/10.5281/zenodo.25876023) |
| 1.0.2 | 2027-01-02 | [10.5281/zenodo.25870431](https://doi.org/10.5281/zenodo.25870431) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25846095](https://doi.org/10.5281/zenodo.25846095) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25446691](https://doi.org/10.5281/zenodo.25446691) |

## Cite

```bibtex
@misc{jung25446690,
  author = {Jung, Henry Chan},
  title = {Box-Cap Frobenius Windows on Glued Complete-Intersection Numerical Semigroups},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876023}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
