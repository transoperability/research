# Contact-Margin Weighted Spinal Overhang: Exact Scaling Law and Defeating Finite-Block Collapse

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25634861](https://doi.org/10.5281/zenodo.25634861) · [All versions: 10.5281/zenodo.25315083](https://doi.org/10.5281/zenodo.25315083) · [Zenodo record](https://zenodo.org/records/25634861)

**Keywords:** spinal overhang, contact margin, weighted block stacking, finite-block collapse, geometric taper, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under a contact safety margin δ ∈ [0, 1/2), the total overhang S = ∑_k=1^N δ_k (where δ_(k):= x_(k) − x_(k + 1) ≥ 0 is the step overhang of block k past block k + 1) of a weighted one-on-one (spinal) stack m = (m₁, …, m_(N)) ∈ ℝ_(> 0)^(N) satisfies the exact multiplicative scaling law S(m; δ) = (1 - 2δ) S(m; 0) = ((1)/(2) - δ)∑_k=1^N m_k / M_k, attained uniquely by the tipping steps δ_k(m; δ) = ((1)/(2) - δ) m_k / M_k. Requiring these overhang-maximizing steps to satisfy a floor δ_k ≥ ε ∈ (0, (1)/(2) - δ), uniform stacks qualify if and only if N ≤ ⌊ (1 - 2δ)/(2ε) ⌋ and linear gradients (m_(k) = k) qualify if and only if N ≤ ⌊ (1 - 2δ)/(ε) ⌋ - 1. If instead the steps may be chosen freely subject to δ_(k) ≥ ε (giving up maximal overhang), the sharp feasibility cutoffs are ⌊ (1 - 2δ)/(ε) ⌋ - 1 for uniform stacks and ⌊ (3(1 - 2δ))/(2ε) ⌋ - 2 for linear gradients. Geometric tapers (m_(k) = q^(k − 1), q > 1) with q ≥ (1 - 2δ)/(1 - 2δ - 2ε) work for every N ≥ 1, and this threshold is sharp in both senses: below it, inf_(k)δ_(k) < ε and feasibility fails at sufficiently large k; at it, inf_(k)δ_(k) = ε while δ_(k) > ε for every finite k. Exact rational thresholds across N ∈ {20, …, 32} at δ = 1/1000 are verified by an independent pure-rational script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| contact-margin-weighted-spinal-overhang-exact-reproduction-1.0.2.zip | 114,513 | `298fd7fe041cc0f74fd76a698f86186694ca77b573aa0c2814eb96bd7aa24f15` | [Zenodo](https://zenodo.org/records/25634861/files/contact-margin-weighted-spinal-overhang-exact-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_contact-margin-weighted-spinal-overhang-exact.pdf](Jung_2026_contact-margin-weighted-spinal-overhang-exact.pdf) | 102,612 | `75292b3cf60a022fc1f9a1101146a87d382fae442248961b392206680f565a7f` | [Zenodo](https://zenodo.org/records/25634861/files/Jung_2026_contact-margin-weighted-spinal-overhang-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `MARGIN_WEIGHTED_PASS thm1=144 thm2=12 thm2p=4 thm3=4 dual=144 tab1=30 neg_ctrl=6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25634861](https://doi.org/10.5281/zenodo.25634861) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25549344](https://doi.org/10.5281/zenodo.25549344) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25315084](https://doi.org/10.5281/zenodo.25315084) |

## Cite

```bibtex
@misc{jung25315083,
  author = {Jung, Henry Chan},
  title = {Contact-Margin Weighted Spinal Overhang: Exact Scaling Law and Defeating Finite-Block Collapse},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25634861}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
