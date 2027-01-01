# Monotone Optimal-Cover Path-Splitting Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25725774](https://doi.org/10.5281/zenodo.25725774) · [All versions: 10.5281/zenodo.25625510](https://doi.org/10.5281/zenodo.25625510) · [Zenodo record](https://zenodo.org/records/25725774)

**Keywords:** weighted graph burning, path splitting, optimal contiguous cover, dynamic programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Endpoint-trimming path absorption shrinks each residual path P_(i) to the contiguous span P_(i)^(trim)(τ) between its first and last vertices with staggered effective center distance d_(π)(v) > τ, but still pays across any heavy interior bridge vertices on P_(i) already absorbed by the staggered centers. Conversely, naive splitting of U_(i)(τ) = {k: d_(π)(p_(i, k)) > τ} into maximal contiguous unburned components is non-monotone in τ: absorbing the middle vertex of a [2, 1, 2] weight subpath raises ⌈√(5)⌉ = 3 to ⌈√(2)⌉ + ⌈√(2)⌉ = 4. We resolve this via monotone optimal-cover path-splitting absorption, defining C_(i)^(opt)(τ) as the minimum sum ∑_r=1^k ⌈√(L(Q_r))⌉ over all families of disjoint contiguous subpaths of P_(i) covering U_(i)(τ). Because τ^(′) ≥ τ ⟹ U_(i)(τ^(′)) ⊆ U_(i)(τ), every valid cover at τ remains valid at τ^(′), yielding exact monotonicity of the residual operator H_(π)(τ), pointwise dominance H_(π)(τ) ≤ G_(π)(τ), and O(ℓ_(i)²) integer dynamic programming evaluation. Conditional on the weighted-path lemma in exact radius form, a radius-assignment counting argument yields soundness b_(w)(G) ≤ c_(r) + τ_(opt)^(*); replacing ⌈√(·)⌉ with the triangular-number cost κ(L) = min {k: k(k + 1)/2 ≥ L} yields an unconditional counterpart. We also characterize the exact interior-bridge weight threshold above which splitting strictly beats a single trimmed interval. Pure-integer dual-mode verification (21/21 checks: thm1=5, gap=5, large=3, neg=2, thresh=5, cex=1; DIFF=0) confirms the [2, 1, 2] counterexample, the symmetric splitting thresholds, and strict separation b_(w)(G) < b_(opt) < b_(trim) on five interior-bridge witnesses (e.g., 6 < 7 < 11 on split_3star_b45).

Open question. Does the weighted-path lemma in radius form hold unconditionally for arbitrary positive integer vertex weights, or do non-uniform weights admit a counterexample requiring an additive correction?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-optimal-cover-path-splitting-absorption-reproduction-1.0.5.zip |  | `b7c9df8b07170fb165a49b6819a228631721b75f5b2f8ccb80085d0fff0640db` | [Zenodo](https://zenodo.org/records/25725774/files/monotone-optimal-cover-path-splitting-absorption-reproduction-1.0.5.zip?download=1) |
| Jung_2026_monotone-optimal-cover-path-splitting-absorption.pdf |  | `d6104e599dd3ff299d21c3d146d1574e8881dd655131cda38675290883947620` | [Zenodo](https://zenodo.org/records/25725774/files/Jung_2026_monotone-optimal-cover-path-splitting-absorption.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 large=3 neg=2 thresh=5 cex=1 total=21`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25725774](https://doi.org/10.5281/zenodo.25725774) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25698721](https://doi.org/10.5281/zenodo.25698721) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25693383](https://doi.org/10.5281/zenodo.25693383) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25674237](https://doi.org/10.5281/zenodo.25674237) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662629](https://doi.org/10.5281/zenodo.25662629) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625511](https://doi.org/10.5281/zenodo.25625511) |

## Cite

```bibtex
@misc{jung25625510,
  author = {Jung, Henry Chan},
  title = {Monotone Optimal-Cover Path-Splitting Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725774}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
