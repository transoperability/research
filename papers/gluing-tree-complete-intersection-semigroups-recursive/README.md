# Gluing-Tree Complete-Intersection Semigroups, Recursive Asymmetric Box-Cap Frobenius Windows, and Tree-Guided Cut-Cone Realizability

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25446691](https://doi.org/10.5281/zenodo.25446691) · [All versions: 10.5281/zenodo.25446690](https://doi.org/10.5281/zenodo.25446690) · [Zenodo record](https://zenodo.org/records/25446691)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, complete intersections, Delorme gluing, finite-horizon Frobenius problem, asymmetric box caps, Lorentz cut cone, exact rational certification

## Abstract

By Delorme’s classification theorem, every complete-intersection numerical semigroup is obtained from ⟨1⟩ by a finite binary tree of coprime gluings C = (k₁A, k₂B). We establish an exact compositional theory of finite-horizon Frobenius windows under asymmetric coordinate box caps V = (V₁, …, V_(s)) ∈ ℤ_(≥ 1)^(s) for every gluing-tree complete intersection, removing the pairwise-coprime CRT-orthogonality restriction. At each internal gluing node C = (k₁A, k₂B) with gcd (k₁, k₂) = 1, k₁ ∈ ⟨B⟩₊, and k₂ ∈ ⟨A⟩₊, we prove that if sub-boxes V_(A), V_(B) fill the palindromic windows I_(V_(A))(A) and I_(V_(B))(B) with zero holes and widths W_(A) ≥ k₂ and W_(B) ≥ k₁, then the combined box V = (V_(A), V_(B)) fills I_(V)(C) = [g₊(C) + 1, S_(V)(C) − g₊(C) − 1] with zero holes and exact width W_(C) = k₁(W_(A) + 1) + k₂(W_(B) + 1) − 2k₁k₂ − 1, accompanied by an O(s) recursive constructive CRT solver. Crucially, this theorem yields sharp finite-horizon filling bounds even for balanced s = 4 gluings such as (14, 21, 15, 20), (15, 25, 16, 24), and (16, 40, 27, 45) whose leave-one-out GCDs are all identically 1. At any leaf-gluing node C = (k₁A, k₂ ⋅ 1), dropping the leaf cap from k₁ to k₁ − 1 while keeping W_(A) ≥ k₂ induces the exact missing set I_(V)(C) 𝒮_(V)(C) = {n ∈ I_(V)(C): k₁ ∣ n}. Applied to the Lorentz cut-cone boundary, the recursive gluing solver lifts non-CRT s = 3 and balanced s = 4 block profiles to certified full-rank (r + s) × (r + s) quadratic cut-variance orbit matrices (det M ≠ 0) and produces sharp leaf-cap chamber extinction and revival. All theorems and witnesses are verified by a standalone zero-float exact rational and integer script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gluing-tree-complete-intersection-semigroups-recursive-reproduction-1.0.0.zip | 184,344 | `a94716c8a88bb17f532cb3d89c14d36c961d5a7ada1af7123547a13fd4b26dad` | [Zenodo](https://zenodo.org/records/25446691/files/gluing-tree-complete-intersection-semigroups-recursive-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf](Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf) | 133,261 | `0e0c7f0467571f3b4157c4ee037962f75009227d71361f01b8ffe4a678094dde` | [Zenodo](https://zenodo.org/records/25446691/files/Jung_2026_gluing-tree-complete-intersection-semigroups-recursive.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_gluetree_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gluetree_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact integer/rational verification).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25446691](https://doi.org/10.5281/zenodo.25446691) |

## Cite

```bibtex
@misc{jung25446690,
  author = {Jung, Henry Chan},
  title = {Gluing-Tree Complete-Intersection Semigroups, Recursive Asymmetric Box-Cap Frobenius Windows, and Tree-Guided Cut-Cone Realizability},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25446691}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
