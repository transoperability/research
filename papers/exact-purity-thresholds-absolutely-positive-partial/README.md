# Purity Thresholds and Lower-Bound Witnesses for Absolutely PPT Bipartite States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2027-01-01 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25843040](https://doi.org/10.5281/zenodo.25843040) · [All versions: 10.5281/zenodo.25325165](https://doi.org/10.5281/zenodo.25325165) · [Zenodo record](https://zenodo.org/records/25843040)

**Keywords:** absolute PPT states, purity maximization, bipartite quantum states, exact rational certification, linear matrix inequalities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Tran (2026, arXiv:2611.01492v1, Theorem A) showed that the central spectrum eventually maximizes purity among absolutely PPT states and asked, in Section 8 (p. 33) of that paper, from which dimension this holds. We assemble the candidate piecewise threshold formula n₀(m) across every local dimension m ≥ 3, certify its lower-bound side in exact integer arithmetic inside the accompanying archive, and explicitly separate what is independently verified here from upper-bound uniqueness results established in cited literature or not reproduced in this archive (). Specifically: (I) exact rational crossover identities recover n₀(3) = 9 (Tran 2026a), n₀(4) = 14 (Zenodo 25233763), and the linear crossovers 19, 23, 27, 31, 35 for m = 5, …, 9 (upper-bound uniqueness for 4 ≤ m ≤ 10 is independently established by Correia 2026, Theorem 3); (II) at m = 10, Tran’s Theorem B proves n₀(10) ≥ 41 (exact margin 395/6,849,723,276 at (10, 40)) and n₀(m) ≥ 4m + 1 for all m ≥ 10, while 111 exact integer witnesses from Tran’s Proposition 4.3 certify the stated values as lower bounds on n₀(m) for all 10 ≤ m ≤ 120; (III) the bridging (11 ≤ m ≤ 53) and Abel-telescoping (m ≥ 54) upper-bound uniqueness proofs are not reproduced or independently verifiable from this archive, so the piecewise values n₀(m) = ⌊(m² + 5m + 9)/4⌋ + 1 (11 ≤ m ≤ 24) and ⌊(m² + 5m + 7)/4⌋ + 1 (m ≥ 25) are certified here as exact lower bounds (10 ≤ m ≤ 120), while uniqueness above n₀(m) on 11 ≤ m ≤ 63 remains unverified within this record (for m ≥ 64 see Zhang–Cui 2026, and for sufficiently large m see Zhang 2026 and Correia 2026, Theorem 4). We also classify the modulo-4 difference between the +9 and +7 formulas (it equals 1 iff m ≡ 0, 3 (mod 4), explaining why m = 25, 26 agree and the first divergence occurs at m = 27: 218 versus 219). An appendix records summary leaf counts for the m = 3, …, 9 decision-tree compression (9,741 → 5,881 → 2,157 leaves).

Open question. Sub-threshold maximizers (n < n₀(m)). For 4 ≤ m ≤ 10 the sub-threshold maximizers are known (Correia [cited in the paper], Theorem 3); for m ≥ 11 and n < n₀(m) the global maximizer remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-purity-thresholds-absolutely-positive-partial-reproduction-1.0.7.zip |  | `03feeefab9a6167d69e09302088aedf7709bd26a697c3024c9018cafec56e030` | [Zenodo](https://zenodo.org/records/25843040/files/exact-purity-thresholds-absolutely-positive-partial-reproduction-1.0.7.zip?download=1) |
| Jung_2026_exact-purity-thresholds-absolutely-positive-partial.pdf |  | `fb44ef1012c7b2c875991898f6e31efe0359e0aee28cf6fd038edf9d0356f9cf` | [Zenodo](https://zenodo.org/records/25843040/files/Jung_2026_exact-purity-thresholds-absolutely-positive-partial.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `NEGATIVE_CONTROLS_REJECTED: 6 / 6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2027-01-01 | [10.5281/zenodo.25843040](https://doi.org/10.5281/zenodo.25843040) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25732431](https://doi.org/10.5281/zenodo.25732431) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25720445](https://doi.org/10.5281/zenodo.25720445) |

## Cite

```bibtex
@misc{jung25325165,
  author = {Jung, Henry Chan},
  title = {Purity Thresholds and Lower-Bound Witnesses for Absolutely PPT Bipartite States},
  year = {2027},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25843040}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
