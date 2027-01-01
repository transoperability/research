# Exact-d Singleton-Basis Determinants, Small-Q Large-Block Certificates, the Complete All-Q Diagonal Strict-Floor Theorem, and the Exact Global Constant c* = 3/5 on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25467516](https://doi.org/10.5281/zenodo.25467516) · [All versions: 10.5281/zenodo.25467515](https://doi.org/10.5281/zenodo.25467515) · [Zenodo record](https://zenodo.org/records/25467516)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, small-Q regime, global constant 3/5, strict-floor theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The All-s Diagonal Strict-Floor Theorem proved H^(*)(d, d; q₁, …, q_(s)) ≤ ⌊Q/2⌋ for every d ≥ 4, s ≥ 2, and Q = ∑_j=1^s q_j > 2d, leaving only the small-Q finite-sum regime (Q ≤ 2d) to determine the global height-ratio constant across all two-positive diagonal partitions (Open Question 1 of). Here we resolve the entire small-Q regime unconditionally via two explicit determinant mechanisms: (i) an Exact-d Singleton-Basis Determinant Theorem () certifying exact determinant |det Φ| = 2Q_(I)(d − Q_(I))(d − 1)²∏_(j ≠ k)(q_(j) − 1) > 0 at height H = d whenever q_(k) = d and 2 ≤ Q_(I):= Q − d ≤ d − 1; and (ii) a Small-Q Large-Block Four-Orbit Determinant Theorem () certifying |det Φ| = 2u₁u₂c²(d − c)²(Q_(rest) − 1) > 0 whenever q_(s) > d and S = (cq_(s) + Q_(rest))/d ≥ d + 2. Together with S = 1 weight-doubling (2v_(i) + 2v_(k) ≤ d) and the multi-block lift framework, these yield H^(*)(d, d; q₁, …, q_(s)) ≤ d for every d ≥ 2, every s ≥ 2, and every Q ≤ 2d (, sharp for every d ≥ 3 at (d, d; d − 1, d)). Combining all regimes establishes the Complete All-Q Diagonal Strict-Floor Theorem (H^(*)(d, d; q) ≤ ⌊max (2d, Q)/2⌋ for all d ≥ 4, s ≥ 2, all Q) and proves that the exact global symmetric height-ratio constant across all d ≥ 2, s ≥ 2, q ∈ ℤ_(≥ 2)^(s) is c^* = max H^*(d, d; q)/max(2d, Q) = (3)/(5), attained uniquely at (2, 2; 2, 3) (Corollary). A pure-rational verifier audits 3,428 small-Q partitions with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-d-singleton-basis-determinants-small-reproduction-1.0.0.zip |  | `b8ed13e8ea1b870abf51510dabd88b22a597f2e0c0ab22e7f6cde12ea701614c` | [Zenodo](https://zenodo.org/records/25467516/files/exact-d-singleton-basis-determinants-small-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-d-singleton-basis-determinants-small.pdf |  | `00cde90a4b025da68985aa15c2b96a417c1b67cd82d610694bdd9e62aa5797c9` | [Zenodo](https://zenodo.org/records/25467516/files/Jung_2026_exact-d-singleton-basis-determinants-small.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_smallqconst.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_smallqconst.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467516](https://doi.org/10.5281/zenodo.25467516) |

## Cite

```bibtex
@misc{jung25467515,
  author = {Jung, Henry Chan},
  title = {Exact-d Singleton-Basis Determinants, Small-Q Large-Block Certificates, the Complete All-Q Diagonal Strict-Floor Theorem, and the Exact Global Constant c* = 3/5 on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467516}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
