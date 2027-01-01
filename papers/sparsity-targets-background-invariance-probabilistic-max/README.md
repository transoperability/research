# Sparsity Targets and Background Invariance in Probabilistic Max-Pooling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25577807](https://doi.org/10.5281/zenodo.25577807) · [All versions: 10.5281/zenodo.25526163](https://doi.org/10.5281/zenodo.25526163) · [Zenodo record](https://zenodo.org/records/25577807)

**Keywords:** probabilistic max-pooling, convolutional deep belief networks, sparsity regularization, partition normalisation, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Probabilistic max-pooling, introduced by Lee, Grosse, Ranganath, and Ng (2009, 2011) for convolutional deep belief networks (CDBNs), enforces mutual exclusivity across every m-unit pooling block so that at most one detector unit activates at a time. While the block partition function Z = 1 + ∑_i=1^m w_i supports exact bottom-up and top-down inference, three algebraic consequences govern how sparsity targets and block-size normalisation behave as m grows. First, imposing a common target sparsity ρ_(det) ∈ (0, 1) on every detector unit of a block at once—equivalently, on the block-average detector marginal, which is the quantity Lee et al.’s group sparsity penalty controls—admits a positive finite neutral weight w₀ = ρ_(det)/(1 − mρ_(det)) if and only if ρ_(det) < 1/m, since ∑_i=1^m P(h_i=1) = P(p_α=1) < 1 for any weights (a single named detector under a strong input is not bounded by 1/m, e.g., P(h₁ = 1) = 2/7 at m = 25, W = 10, w₀ = 1); for ρ_(det) = 1/10, block sizes m = 16 and m = 25 are infeasible (1 − mρ_(det) = −3/5 and −3/2), whereas fixing the pooling-unit target ρ_(pool) is always feasible at the cost of a 1/m collapse in individual detector marginals. Second, normalising the partition function by block size, Z_norm = 1 + (1)/(m)∑_i=1^m w_i, is algebraically equivalent to shifting every detector bias by −ln m: it leaves background pooling probability invariant at w₀/(1 + w₀) but strictly lowers the lone-feature detection probability for every m ≥ 2, W > 0, and w₀ ≥ 0 by exactly (m − 1)W/((1 + W + (m − 1)w₀)(m + W + (m − 1)w₀)), recovering (m − 1)W/((m + W)(2m − 1 + W)) at w₀ = 1 and (m − 1)W/((1 + W)(m + W)) in the zero-background limit w₀ → 0⁺. Third, uniform weight scaling w_(i) ↦ cw_(i) (c > 0) leaves the defined ratio R_(sig)/R_(bg) = W/(mw₀) of lone-signal weight relative to the empty state over background pooling odds invariant, so no linear rescaling can improve that ratio, and every rescaling that suppresses background pooling (c < 1) also lowers the lone-feature detection probability cW/(1 + c(W + (m − 1)w₀)); by contrast, combining inverse temperature β > 1 with 1/m normalisation maintains P_(bg) = 1/2 only at unit background w₀ = 1 (for general w₀, P_(bg) moves from w₀/(1 + w₀) to w₀^(β)/(1 + w₀^(β))) while exceeding the unnormalised detector probability at w₀ = 1 whenever W > ((2m − 1)/m)^(1/(β − 1)) (for β = 2, W > (2m − 1)/m; at m = 25, W = 10, raising detection from 10/59 and 2/7 to 100/149). We give complete elementary proofs of all three theorems and confirm finite witnesses, negative controls, and exhaustive state-space checks (m = 4, 9) with a standalone pure-rational Python script using zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sparsity-targets-background-invariance-probabilistic-max-reproduction-1.0.2.zip | 424,284 | `c5b5aed0ee454d5ad3ec632bcadd204f0a225a96e43ea1698e72635a9c0ab8de` | [Zenodo](https://zenodo.org/records/25577807/files/sparsity-targets-background-invariance-probabilistic-max-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_sparsity-targets-background-invariance-probabilistic-max.pdf](Jung_2026_sparsity-targets-background-invariance-probabilistic-max.pdf) | 268,192 | `b63a7aa95777911309918f5058ec67d12b90f954fe1c1b9601af44922e1e5b68` | [Zenodo](https://zenodo.org/records/25577807/files/Jung_2026_sparsity-targets-background-invariance-probabilistic-max.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_maxpool_invariance.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_maxpool_invariance.py` (-ISB, -ISBO): `MAXPOOL_INVARIANCE_PASS checks=6/6 enum_m4=5/16_Z18_Zind576 enum_m9=10/512_Z47/2 det_m9_w0=1_Ppool=9/10 det_m16_denom=-3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25577807](https://doi.org/10.5281/zenodo.25577807) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25550573](https://doi.org/10.5281/zenodo.25550573) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25526164](https://doi.org/10.5281/zenodo.25526164) |

## Cite

```bibtex
@misc{jung25526163,
  author = {Jung, Henry Chan},
  title = {Sparsity Targets and Background Invariance in Probabilistic Max-Pooling},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25577807}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
