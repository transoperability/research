# Low-Noise Tipping and Multi-Action Bounds in Self-Confirming Similarity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25821249](https://doi.org/10.5281/zenodo.25821249) · [All versions: 10.5281/zenodo.25821248](https://doi.org/10.5281/zenodo.25821248) · [Zenodo record](https://zenodo.org/records/25821249)

**Keywords:** self-confirming equilibrium, strategic complements, Curie-Weiss bifurcation, over-identification, Fisher information, Banach contraction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve both principal analytical open questions in Section 10 and Remark 4 of So Sasaki (arXiv:2612.38196v1 [cs.GT; econ.TH], December 23, 2026) on self-confirming similarity among AI agents. First, for two-action strategic complements (κ > 0), we prove that the global concavity threshold τ_(conc) = (1 − a₀)κ/2 strictly exceeds the uniqueness threshold τ_(uniq) = (1 − b₀ + 2c₀)κ/4 by (1 − b₀)κ/4 > 0; characterize global versus local τ-responses via β ≤ β_(glob)(x) < β_(loc)(x) (with boundary β_(glob)(1/2) = 2); exhibit a genuine Prisoner’s Dilemma monoculture inside (τ_(uniq), τ_(conc)) that is locally optimal yet strictly fails global optimality; and construct a K = 200 globally optimal equilibrium below τ_(uniq) with unique benchmark m^(∘) achieving (Ξ̄ − m^(∘))/ℋ_(∞)(Ξ) > 104, refuting uniform linear bounds below τ_(uniq). Second, for M ≥ 3 actions, we classify stationarity completely including the degenerate case v(x) = 0, exhibit a single-round (T = 1) monoculture falsification at the stationarity stage, prove the universal simplex Fisher-information bound ∑z_(i)²/x_(i) ≥ 4S² ≥ 2∥z∥₂², and derive the M-action global concavity threshold and high-noise Banach contraction bound (recovering τ_(uniq) exactly at M = 2). All numerical enclosures are verified by a zero-float pure-Python script.

Open question. (1) Along a 1D rationalizable curve γ(c) ⊂ Δ^(∘) for M ≥ 3, does Λ_(T)(Ξ; γ(c)) decay at O(1/T) or faster? (2) Below τ_(contr)^((M)) for M ≥ 3, what is the multidimensional analogue of the scalar Curie–Weiss threshold separating local-only from global τ-responses?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| low-noise-tipping-multi-action-bounds-reproduction-1.0.0.zip |  | `a2a0fa3f0df76cab0bb46ec8f48a5a43d34bc0d026c927d7d2093ac25cf5870b` | [Zenodo](https://zenodo.org/records/25821249/files/low-noise-tipping-multi-action-bounds-reproduction-1.0.0.zip?download=1) |
| Jung_2026_low-noise-tipping-multi-action-bounds.pdf |  | `c513329dab3097953109c106649ff78840ffd21dd7152566e2a6440c4b526e34` | [Zenodo](https://zenodo.org/records/25821249/files/Jung_2026_low-noise-tipping-multi-action-bounds.pdf?download=1) |

## Machine check before release

- `verify_self_confirming_similarity.py` (-ISB, -ISBO): `SELF_CONFIRMING_SIMILARITY_2612_38196_VERIFICATION=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821249](https://doi.org/10.5281/zenodo.25821249) |

## Cite

```bibtex
@misc{jung25821248,
  author = {Jung, Henry Chan},
  title = {Low-Noise Tipping and Multi-Action Bounds in Self-Confirming Similarity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821249}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
