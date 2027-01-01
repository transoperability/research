# Minimum Re-Anchoring Budget Staircase and Permutation–Hamming Duality in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25623617](https://doi.org/10.5281/zenodo.25623617) · [All versions: 10.5281/zenodo.25623616](https://doi.org/10.5281/zenodo.25623616) · [Zenodo record](https://zenodo.org/records/25623617)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, Hamming duality, minimum re-anchoring budget staircase

## Abstract

In multi-re-anchored weighted graph burning, the functional M_(π)^((q))(k) counts the minimum unabsorbed vertices achievable by replacing at most q coordinates of the heuristic prefix 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) and optimizing over S_(c_(r) + k). Rather than fixing q in advance, we invert the problem by introducing the minimum re-anchoring budget q^(*)(k):= min {q ∈ {0, …, c_(r) + k}: M_(π)^((q))(k) = 0} (with q^(*)(k):= ∞ when b_(w)(G) > c_(r) + k). We prove three exact structural theorems: (i) Threshold–Budget Duality, q^(*)(k) < ∞ if and only if b_(w)(G) ≤ c_(r) + k; (ii) Permutation–Hamming Duality, q^(*)(k) equals the minimum multiset-matching Hamming distance from 𝒜(k) to the set of valid (c_(r) + k)-round burning schedules; and (iii) Monotonicity, q^(*)(k + 1) ≤ q^(*)(k) for all k ≥ 0. Pure-integer dual-solver verification constructs a 10-vertex integer-weighted graph (b_(w)(G) = 3, c_(r) = 2) realizing the strict descending staircase q^(*)(0) = ∞, q^(*)(1) = 3 > q^(*)(2) = 2 > q^(*)(3) = 1 > q^(*)(4) = 0.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_minimum-re-anchoring-budget-staircase-permutation.pdf](Jung_2026_minimum-re-anchoring-budget-staircase-permutation.pdf) | 87,660 | `57cf7c763c613fbe2bad6349b29e78264cfad193a38d5ff5def8a05f298ef6b0` | [Zenodo](https://zenodo.org/records/25623617/files/Jung_2026_minimum-re-anchoring-budget-staircase-permutation.pdf?download=1) |
| minimum-re-anchoring-budget-staircase-permutation-reproduction-1.0.0.zip | 94,656 | `6171af140c2dd2efc7521d798bd33423e658bb21cbc6a57f3c745788185b8861` | [Zenodo](https://zenodo.org/records/25623617/files/minimum-re-anchoring-budget-staircase-permutation-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623617](https://doi.org/10.5281/zenodo.25623617) |

## Cite

```bibtex
@misc{jung25623616,
  author = {Jung, Henry Chan},
  title = {Minimum Re-Anchoring Budget Staircase and Permutation–Hamming Duality in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623617}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
