# Monotone Optimal-Cover Path-Splitting Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25625511](https://doi.org/10.5281/zenodo.25625511) · [All versions: 10.5281/zenodo.25625510](https://doi.org/10.5281/zenodo.25625510) · [Zenodo record](https://zenodo.org/records/25625511)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, path splitting, optimal contiguous cover, dynamic programming

## Abstract

Endpoint-trimming path absorption shrinks each residual path P_(i) to the contiguous span P_(i)^(trim)(τ) between its first and last vertices with staggered effective center distance d_(π)(v) > τ, but still pays across any heavy interior bridge vertices on P_(i) already absorbed by the staggered centers. Conversely, naive splitting of U_(i)(τ) = {k: d_(π)(p_(i, k)) > τ} into maximal contiguous unburned components is non-monotone in τ: absorbing the middle vertex of a [2, 1, 2] weight subpath raises ⌈√(5)⌉ = 3 to ⌈√(2)⌉ + ⌈√(2)⌉ = 4. We resolve this via monotone optimal-cover path-splitting absorption, defining C_(i)^(opt)(τ) as the minimum sum ∑_r=1^k ⌈√(L(Q_r))⌉ over all families of disjoint contiguous subpaths of P_(i) covering U_(i)(τ). Because τ^(′) ≥ τ ⟹ U_(i)(τ^(′)) ⊆ U_(i)(τ), every valid cover at τ remains valid at τ^(′), yielding exact monotonicity of the residual operator H_(π)(τ), pointwise dominance H_(π)(τ) ≤ G_(π)(τ), and O(ℓ_(i)²) integer dynamic programming evaluation. Pure-integer dual-mode verification (16/16 checks, DIFF=0) confirms the [2, 1, 2] counterexample and strict separation b_(w)(G) < b_(opt) < b_(trim) (e.g., 6 < 7 < 11).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-optimal-cover-path-splitting-absorption-reproduction-1.0.0.zip | 110,902 | `be3b58b446a43c85a5e2861bb7157a6f090750670ed066bfe2991e19f1e1f891` | [Zenodo](https://zenodo.org/records/25625511/files/monotone-optimal-cover-path-splitting-absorption-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_monotone-optimal-cover-path-splitting-absorption.pdf](Jung_2026_monotone-optimal-cover-path-splitting-absorption.pdf) | 104,768 | `f8165ae07b61984827551cd33573f1eba0987ecb7939aa64746d28a8b819ed38` | [Zenodo](https://zenodo.org/records/25625511/files/Jung_2026_monotone-optimal-cover-path-splitting-absorption.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 large=3 neg=2 cex=1 total=16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625511](https://doi.org/10.5281/zenodo.25625511) |

## Cite

```bibtex
@misc{jung25625510,
  author = {Jung, Henry Chan},
  title = {Monotone Optimal-Cover Path-Splitting Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625511}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
