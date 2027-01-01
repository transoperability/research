# Heavy-Head Dichotomy, Zero-Slack Tightness, and Fast-Head Monotonicity in Two-Weight Spiders

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25625665](https://doi.org/10.5281/zenodo.25625665) · [All versions: 10.5281/zenodo.25625664](https://doi.org/10.5281/zenodo.25625664) · [Zenodo record](https://zenodo.org/records/25625665)

**Keywords:** graph burning, weighted spiders, zero-slack dichotomy, head-delay phase transition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When does a heavy head delay force a two-weight spider to pay an extra round above its arm-forest burning number, and can fast-head resolution hold without arm-length hypotheses? Advancing our uniform-weight spider framework (Concept DOI 10.5281/zenodo.25064290) and our first two-weight cross-head reach study, we settle both questions unconditionally. First, we prove pointwise vertex-weight monotonicity for general weighted graph burning, immediately yielding b_W_0,W(T) ≤ b_W,W(T) ≤ ⌈√(nW)⌉ for every n-vertex fast-head spider (1 ≤ W₀ ≤ W) with no restriction on ℓ₂. Second, in the heavy-head regime, let R^(′):= b_(W)(A₁ ⊔ … ⊔ A_(k)) be the uniform-W burning number of the disjoint arm forest and cap_W(R'):= ∑_t=1^R' (2⌊ (R'-t)/W ⌋ + 1). We prove that for all W₀ ≥ R^(′), no source can cross the head h in R^(′) rounds, and b_(W₀, W)(T) obeys an exact zero-slack dichotomy: b_(W₀, W)(T) = R^(′) + 1 if and only if ∑_i=1^k _i = cap_W(R'), and b_(W₀, W)(T) = R^(′) otherwise. Third, we prove that every zero-slack spider undergoes a single +1 step transition at a threshold W₀^(*)(T, W) ≤ R^(′), and exhibit sharp witnesses attaining W₀^(*)(T, W) = R^(′) (such as S(4, 3, 1) at W = 2 with R^(′) = 4 and W₀^(*) = 4) alongside positive-slack spiders where b_(W₀, W)(T) = R^(′) for all W₀ ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_heavy-head-dichotomy-zero-slack-tightness.pdf |  | `60377f3e881ebf9ff4656533d24be21159a6c63fd0d531693e85ae71c67708fc` | [Zenodo](https://zenodo.org/records/25625665/files/Jung_2026_heavy-head-dichotomy-zero-slack-tightness.pdf?download=1) |
| heavy-head-dichotomy-zero-slack-tightness-reproduction-1.0.0.zip |  | `0c1bad1a11b5591cdbfd9d594dad8886bd53e6834ac42b1ab097d0c3bcc27f95` | [Zenodo](https://zenodo.org/records/25625665/files/heavy-head-dichotomy-zero-slack-tightness-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) mono=715 dichotomy=336 witness=6 neg=2 total=1060`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625665](https://doi.org/10.5281/zenodo.25625665) |

## Cite

```bibtex
@misc{jung25625664,
  author = {Jung, Henry Chan},
  title = {Heavy-Head Dichotomy, Zero-Slack Tightness, and Fast-Head Monotonicity in Two-Weight Spiders},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625665}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
