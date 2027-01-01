# All-m Algebraic Classification of Clipped L-Shaped Apery Sets, Split Eviction Drops, and Complete Modulo-4 Closure

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25697765](https://doi.org/10.5281/zenodo.25697765) · [All versions: 10.5281/zenodo.25432485](https://doi.org/10.5281/zenodo.25432485) · [Zenodo record](https://zenodo.org/records/25697765)

**Keywords:** Numerical Semigroups, Apery Set, Frobenius Number, Genus, Bellman-Ford Certificate, Modulo-4 Classification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work gave an exact all-m algebraic proof that the three-generator numerical semigroup S₀ = ⟨x, g₁, g₂⟩ with x = 3d + 2, g₁ = 2d + 2, g₂ = 3d + 1, extended by h = 3d + 3 = x + 1, exhibits zero base clipping (L₁ = L₀) and uniform eviction drop 2x on the residue classes d = 4m − 2 and d = 4m − 1. Here we complete the classification across all four residue classes modulo 4 by proving the exact structure for d = 4m + r with r ∈ {0, 1} and every integer m ≥ 1. Setting k = 2m + 2 + r, we prove via a contiguous-interval bijection onto [−2m, x − 2m − 1] and three outer corner relations that Ap (S₀, x) equals the exact L-shaped region R_(A) ⊔ R_(B), where R_(A) = {0, 1, 2} × {0, …, k − 1} and R_(B) = {3, …, 3m} × {0, 1}. A direct Bellman–Ford shortest-path certificate then establishes that adjoining h evicts precisely Ev (h) = E_(A) ⊔ E_(B) of cardinality 3m + 1, where E_(A) = {0, 1, 2} × {k − 1} drops in weight by (1 + r)x and E_(B) = {3, …, 3m} × {1} drops by 2x. Thus d = 4m exhibits a split eviction drop (1x and 2x) while d = 4m + 1 restores a uniform 2x drop, and both branches clip the maximal surviving g₂-coordinate by exactly 1 (L_(1, 2) = L_(0, 2) − 1 = k − 2), reduce the Frobenius number by exactly g₂, have extension order a^(*)(h) = k − 1, and yield closed-form genera g(S₀) = 12m² + (12 + 6r)m + 6r and g(S) = 12m² + (6 + 6r)m + (1 + 3r), showing that S₀ is symmetric if and only if r = 1.

Open question. Higher-width base strips (c₁ ≥ 4). For the generalized family x = pd + 2, g₁ = (p − 1)d + 2, g₂ = x − 1, h = x + 1 (p ≥ 4), does the Apéry set remain a two-rectangle L-shape R_(A) ⊔ R_(B) with width p in R_(A), and does the split-drop phenomenon occur in exactly one residue class modulo 2p − 2?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| all-m-algebraic-classification-clipped-l-reproduction-1.0.2.zip |  | `2ab4047455a859128325ed19ee05b79c0c319f0d4c930deea3df9fc78b3488f2` | [Zenodo](https://zenodo.org/records/25697765/files/all-m-algebraic-classification-clipped-l-reproduction-1.0.2.zip?download=1) |
| Jung_2026_all-m-algebraic-classification-clipped-l.pdf |  | `13a2765e0bf733a9ce7018e16b78de059a1e48d7eeec3a59437b763a4fd22193` | [Zenodo](https://zenodo.org/records/25697765/files/Jung_2026_all-m-algebraic-classification-clipped-l.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_clipped_l_mod4.py` (-ISB, -ISBO): `SUMMARY: 9/9 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25697765](https://doi.org/10.5281/zenodo.25697765) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510105](https://doi.org/10.5281/zenodo.25510105) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25432486](https://doi.org/10.5281/zenodo.25432486) |

## Cite

```bibtex
@misc{jung25432485,
  author = {Jung, Henry Chan},
  title = {All-m Algebraic Classification of Clipped L-Shaped Apery Sets, Split Eviction Drops, and Complete Modulo-4 Closure},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25697765}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
