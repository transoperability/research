# Linear Rainbow Uncommonness and Exponential Amplification for Paths and Degree-2-Rich Trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-02 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25878933](https://doi.org/10.5281/zenodo.25878933) · [All versions: 10.5281/zenodo.25878932](https://doi.org/10.5281/zenodo.25878932) · [Zenodo record](https://zenodo.org/records/25878933)

**Keywords:** rainbow commonness, rainbow uncommonness, graphons, paths, trees, exponential random graph models, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Dionigi and Zucal (arXiv:2612.51107v1) proved that a path P_(ℓ) on ℓ vertices is rainbow common if and only if ℓ ≤ 4, established m-rainbow uncommonness of P_(m + 1) for every m ≥ 4 with asymptotic density ratio R/U → e/2, and left the supercritical regime q > m open. We resolve this question across a linear range of colours and extend the mechanism to trees and coloured exponential random graph models. First, we prove that P_(m + 1) is (m + 1)-rainbow uncommon for all m ≥ 10 and, for every fixed λ ∈ [1, λ₂) with λ_2 = 2/(1 + √(2 2 - 1)) ∈ (1.2334, 1.2335), is q-rainbow uncommon for every integer q ∈ [m, ⌊λm⌋] once m ≥ m₀(λ). Second, a multi-satellite graphon construction amplifies R/U exponentially in m, replacing the e/2 ceiling by e^(c(λ)m) with c(λ) > 0. Third, every tree on m edges with asymptotic degree-2 fraction η ∈ (2/e, 1] is q-rainbow uncommon for λ ∈ [1, λ₂(η)), with a finite-m certificate for m ≥ 16 and v₂(T) ≥ ⌈4m/5⌉ at q = m. Fourth, we prove local second-variation maximality of the uniform graphon for all forests and deduce replica-symmetry breaking in the single-interaction coloured path ERGM.

Open question. The five small supercritical cases: Are P₆, P₇, P₈, P₉, P₁₀ respectively 6-, 7-, 8-, 9-, 10-rainbow uncommon? Our one-satellite graphon falls slightly short (R/U = 0.990588 at m = 9, q = 10).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rainbow-paths-trees-uncommonness-reproduction-reproduction-1.0.0.zip | 230,586 | `c98f6ae064a154948642f5cab8461fd762960ce97943f0b5b7afd3d7a99a1b1e` | [Zenodo](https://zenodo.org/records/25878933/files/rainbow-paths-trees-uncommonness-reproduction-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_rainbow-paths-trees-uncommonness-reproduction.pdf](Jung_2026_rainbow-paths-trees-uncommonness-reproduction.pdf) | 179,613 | `e69fad7e41eb3d036507f7a1a77a0dc409e5e069901b12c3d5b2c6f8fb4d91cd` | [Zenodo](https://zenodo.org/records/25878933/files/Jung_2026_rainbow-paths-trees-uncommonness-reproduction.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_rainbow_paths_trees.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rainbow_paths_trees.py` (-ISB, -ISBO): `LAMBDA2_BRACKET=1.2334<lambda_2<1.2335`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-02 | [10.5281/zenodo.25878933](https://doi.org/10.5281/zenodo.25878933) |

## Cite

```bibtex
@misc{jung25878932,
  author = {Jung, Henry Chan},
  title = {Linear Rainbow Uncommonness and Exponential Amplification for Paths and Degree-2-Rich Trees},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25878933}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
