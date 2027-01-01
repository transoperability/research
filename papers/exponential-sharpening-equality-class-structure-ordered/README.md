# Exponential Sharpening and Equality-Class Structure for Ordered Majority

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25832380](https://doi.org/10.5281/zenodo.25832380) · [All versions: 10.5281/zenodo.25832379](https://doi.org/10.5281/zenodo.25832379) · [Zenodo record](https://zenodo.org/records/25832380)

**Keywords:** Ordered Majority, Query Complexity, Decision Trees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Buraczewski and Gawrychowski (arXiv:2612.45931v1) proved that every randomized Las Vegas algorithm for Ordered Majority uses at least n − 2n^(3/4) three-way comparisons in expectation. We compress the additive deficit exponentially from 2n^(3/4) to (1)/(2)log_2 n + O(1): on the balanced binary layer, every leaf certifying majority must isolate a single equality class of size ⌊n/2⌋ + 1 with at least n − 1 − r queries and 2^(r) consistent completions, so Jensen’s inequality yields E[Q] > n - 1 - (1)/(2)log_2 n for odd n ≥ 3 and > n - (3)/(2) - (1)/(2)log_2 n for even n ≥ 4. The same counting principle extends to tilted-Bernoulli t-majority (⌊n/2⌋ < t ≤ n − 1), closes the uniform binary model at (√(n)), separates the true equality-class model from its relaxed surrogate, and characterizes deterministic transcripts via weighted poset antichains. The limit left open is whether the remaining (1)/(2)log_2 n gap between the balanced-layer lower bound and the n − 2 + o(1) Binary-Tree Pairing upper bound can be closed to O(1) on binary inputs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exponential-sharpening-equality-class-structure-ordered-reproduction-1.0.0.zip |  | `2a72f6fab9bd6a075e4a07e9e9bcdd617e2e173aaa0d710c9e1ca687359d4a78` | [Zenodo](https://zenodo.org/records/25832380/files/exponential-sharpening-equality-class-structure-ordered-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exponential-sharpening-equality-class-structure-ordered.pdf |  | `ac58da2f8b6916f513d02fb03a236d653543c7f99183241671bd0da152433625` | [Zenodo](https://zenodo.org/records/25832380/files/Jung_2026_exponential-sharpening-equality-class-structure-ordered.pdf?download=1) |

## Machine check before release

- `verify_ordered_majority_bounds.py` (-ISB, -ISBO): `ALL_ORDERED_MAJORITY_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25832380](https://doi.org/10.5281/zenodo.25832380) |

## Cite

```bibtex
@misc{jung25832379,
  author = {Jung, Henry Chan},
  title = {Exponential Sharpening and Equality-Class Structure for Ordered Majority},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25832380}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
