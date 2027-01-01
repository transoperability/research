# An Order-Independent Rational Phase Diagram and Simultaneous Extremal Law for All Even Central Moments Under Fixed MAD and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25437431](https://doi.org/10.5281/zenodo.25437431) · [All versions: 10.5281/zenodo.25437430](https://doi.org/10.5281/zenodo.25437430) · [Zenodo record](https://zenodo.org/records/25437431)

**Keywords:** even central moments, phase diagram, simultaneous maximizer, mean absolute deviation, dual admissibility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work proved universal four-point impossibility and discriminant-free global dual admissibility for all even central moments U_(2k)(s, M, d, v) = sup {𝔼[Y^(2k)]: Y ∈ [−s, M], 𝔼Y = 0, 𝔼|Y| = d, 𝔼Y² = v} (0 < s < M, s + M = 1, k ≥ 2), leaving open whether the rational phase-boundary curves separating regimes (B), (S), and (C) depend on k. Here we prove a strictly stronger result: the entire four-regime phase diagram, every regime boundary, every optimal support point, and every probability weight are completely independent of k for all integers k ≥ 2. Specifically, on 0 < d < 2sM, the exact landmarks v_(low) = d − sM, v_(high) = M²d/(2M − d), and v_(max) = d/2 satisfy v_(low) < v_(high) < v_(max) with exact factorizations, while d² − (d − sM) = (s − d)(M − d) proves regime (B) is empty whenever d ≤ s and non-empty whenever s < d < 2sM. Consequently, a single explicit three-point law Y_(s, M, d, v)^(*) computable in O(1) rational arithmetic simultaneously maximizes 𝔼[Y^(2k)] for every even order 2k ∈ {4, 6, 8, …}, certified by exact piecewise-quadratic dual majorants across all four regimes (B), (S), (C), and (Z). Exact pure-rational verification passes 11/11 checks and certifies 240/240 primal–dual instances across k ∈ {2, 3, 4, 5}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| order-independent-rational-phase-diagram-simultaneous-reproduction-1.0.0.zip |  | `e7455d85e52319cfa30524eafb8614905a620b1c4fe5ff7b31d5460c8e1dff8b` | [Zenodo](https://zenodo.org/records/25437431/files/order-independent-rational-phase-diagram-simultaneous-reproduction-1.0.0.zip?download=1) |
| Jung_2026_order-independent-rational-phase-diagram-simultaneous.pdf |  | `cc5fc3ca22fa56eae86034396a8f695d0ec34e4bbfd5c9bf18d2313d9d6dfa02` | [Zenodo](https://zenodo.org/records/25437431/files/Jung_2026_order-independent-rational-phase-diagram-simultaneous.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_mmv_universal_phase.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_universal_phase.py` (-ISB, -ISBO): `WIT_Z: v=1/8 law=[(-1/5:5/8),(0:7/32),(4/5:5/32)] U4=13/200 U6=41/1000 U8=3277/125000 U10=52429/3125000`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25437431](https://doi.org/10.5281/zenodo.25437431) |

## Cite

```bibtex
@misc{jung25437430,
  author = {Jung, Henry Chan},
  title = {An Order-Independent Rational Phase Diagram and Simultaneous Extremal Law for All Even Central Moments Under Fixed MAD and Variance},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25437431}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
