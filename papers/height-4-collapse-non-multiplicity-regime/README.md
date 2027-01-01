# Height-4 Collapse of the Non-Multiplicity Regime: Exact Midpoint-Buffered Realization Across All Symmetry Drops

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25805460](https://doi.org/10.5281/zenodo.25805460) · [All versions: 10.5281/zenodo.25474108](https://doi.org/10.5281/zenodo.25474108) · [Zenodo record](https://zenodo.org/records/25805460)

**Keywords:** numerical semigroups, Apery set, Kunz height, symmetry drop, embedding dimension, type, Sidon set, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S ⊆ ℕ with embedding dimension e(S), type t(S), multiplicity μ(S), and a non-multiplicity minimal generator μ(S) < m ∈ MinGen (S), let d = d_(m)(S) = m − max_(C)N_(m)(C) be the Apéry symmetry drop. Companion work established the universal sharp ceiling T^(*)(d) = d − 2 (1 ≤ d ≤ 4) and ⌊(d² − 4d + 2)/2⌋ (d ≥ 5) and showed that the non-multiplicity constraint imposes zero penalty relative to T^(*)(d), using Apéry height 4 for even d ≥ 6 at center C^(*) = 6m − 1 (𝒩₄^(even)) but requiring Apéry height 5 for odd d ≥ 5 at center C^(*) = 6m (𝒩₅^(odd)), leaving open whether height 5 is strictly necessary for odd drops. We settle this question negatively: Apéry height 4 suffices across every symmetry drop d ≥ 1 under the single unified center C^(*) = 6m − 1. For every odd d = 2q + 3 ≥ 5 (q ≥ 1), choosing m odd makes the midpoint r₀ = (m − 1)/2 a fixed point of r ↦ m − 1 − r that is automatically unmatched at C^(*) = 6m − 1. Combining H(r₀) = 1, self-buffering H(m − 1) = 0, H(m − 2) = 1, H(1) = 4, and an 8-interval background with a triple-sum buffer window M₂ = 2max (X_(L)) + 2 yields an explicit height-4 family 𝒩₄^(odd)(B_(q), K) (K ≥ 0) achieving μ(S) = m − 1 < m ∈ MinGen (S), exact runner-up gap Δ = 4q + 10 (attained at C = 6m − 2 and C = 6m), and exact excess t(S) − e(S) = (d² − 4d + 1)/2 = T^(*)(d). Using the explicit Sidon set B_(q) = {(2q² + 1)i + i²: 0 ≤ i < q} makes the realization unconditional at polynomial scale m = O(q³), and incrementing K ↦ K + 1 induces a midpoint-coupled infinite lifting (m, μ, e, t) ↦ (m + 2, μ + 2, e + 1, t + 1).

Open question. Height-3 impossibility threshold in the non-multiplicity lane. With height 4 now proved sufficient for every d ≥ 1 (Theorem (in the paper)), whereas height 3 is known to be exact for 1 ≤ d ≤ 5 [cited in the paper] and achieves the constructive lower bound ⌊(d − 6)²/2⌋ in prior height-3 non-multiplicity families [cited in the paper], what is the exact value of T_(max)^(non-mult, mingen, h ≤ 3)(d) for d ≥ 6? Specifically, is height 4 strictly required for d = 6?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_height-4-collapse-non-multiplicity-regime.pdf |  | `77bb968c87328e1602313e1bf6d528ab145b341791507851f2c3357af10a3d7d` | [Zenodo](https://zenodo.org/records/25805460/files/Jung_2026_height-4-collapse-non-multiplicity-regime.pdf?download=1) |
| height-4-collapse-non-multiplicity-regime-reproduction-1.0.1.zip |  | `135e18479d5985d052b00c9bce20212115e571cfc20e8cc0b34f9cebafcda3a9` | [Zenodo](https://zenodo.org/records/25805460/files/height-4-collapse-non-multiplicity-regime-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_height4odd.py`, `verify_height4odd.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_height4odd.py` (-ISB, -ISBO): `HEIGHT4ODD_REPLAY_PASS mode=STANDARD odd=12 explicit=3 even=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25805460](https://doi.org/10.5281/zenodo.25805460) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25474109](https://doi.org/10.5281/zenodo.25474109) |

## Cite

```bibtex
@misc{jung25474108,
  author = {Jung, Henry Chan},
  title = {Height-4 Collapse of the Non-Multiplicity Regime: Exact Midpoint-Buffered Realization Across All Symmetry Drops},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25805460}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
