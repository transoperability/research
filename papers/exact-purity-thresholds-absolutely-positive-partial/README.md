# Exact Purity Thresholds for Absolutely Positive Partial Transpose Bipartite States Across All Local Dimensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-18 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25367702](https://doi.org/10.5281/zenodo.25367702) · [All versions: 10.5281/zenodo.25325165](https://doi.org/10.5281/zenodo.25325165) · [Zenodo record](https://zenodo.org/records/25367702)

**Keywords:** absolute PPT states, purity maximization, bipartite quantum states, exact rational certification, linear matrix inequalities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Which dimensions force the central spectrum to be the unique purity maximizer among absolutely PPT states from then on? Tran (2026, arXiv:2611.01492v1) proved a sufficient range (Theorem A) and showed why a comparison of two natural candidates can fail, already refuting both branches of the earlier maximum-purity conjecture of Ahiable, Kothakonda, and Winter (2026, arXiv:2608.03390v2, Conjecture 6.7) for every m ≥ 10 at n = 4m − 2 and 4m (Theorem B). We study the least eventual threshold n₀(m) asked as an unnumbered question in Section 8 (p. 33) of Tran (2026, arXiv:2611.01492v1). At m = 10, those two candidates cross at n = 40, yet a third spectrum still wins there (consistent with Tran’s Theorem B, which supplies prior lower-bound evidence at (10, 40) though not eventual optimality from 41). Four components are integrated: (I) exact rational crossover certificates in small dimensions yielding n₀(3) = 9, n₀(4) = 14, n₀(5) = 19, n₀(6) = 23, n₀(7) = 27, n₀(8) = 31, and n₀(9) = 35; (II) identification of the transition at m = 10 (n₀(10) = 41) together with the asymptotic barrier limsup_(m → ∞)n₀(m)/m² ≤ 1/4; (III) an explicit counterexample refuting a naive linear bound ∑_i=1^4 u_i ≤ 3 and its replacement by a sound Abel telescoping bound closing all m ≥ 54 (m₀ = 29); and (IV) the piecewise exact formula n₀(m) = ⌊(m² + 5m + 9)/4⌋ + 1 for 11 ≤ m ≤ 24 and n₀(m) = ⌊(m² + 5m + 7)/4⌋ + 1 for m ≥ 25, whose first modulo-4 divergence occurs at m = 27 (218 versus 219). An appendix records exact leaf-count compression of the underlying decision trees from 9,741 leaves to 5,881 and then to 2,157 leaves (1,956 excluding m = 3). All numerical identities in the accompanying verification archive are checked in pure standard-library Python using exact integer and rational arithmetic, accompanied by five adversarial negative controls. Keywords: absolute PPT states; purity maximization; bipartite quantum states; exact rational certification; linear matrix inequalities.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-purity-thresholds-absolutely-positive-partial-reproduction-1.0.2.zip | 112,025 | `9d0bfdeda236e732a464b7980473a679b534c276e955d274c0d24fe9ff7c0848` | [Zenodo](https://zenodo.org/records/25367702/files/exact-purity-thresholds-absolutely-positive-partial-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_exact-purity-thresholds-absolutely-positive-partial.pdf](Jung_2026_exact-purity-thresholds-absolutely-positive-partial.pdf) | 97,648 | `07534e293686f1515b2c9129ed3bdf52cddb0d2258e52ca4b98b9021cfb64db9` | [Zenodo](https://zenodo.org/records/25367702/files/Jung_2026_exact-purity-thresholds-absolutely-positive-partial.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `NEGATIVE_CONTROLS_REJECTED: 5 / 5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-18 | [10.5281/zenodo.25367702](https://doi.org/10.5281/zenodo.25367702) |
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25336256](https://doi.org/10.5281/zenodo.25336256) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25325166](https://doi.org/10.5281/zenodo.25325166) |

## Cite

```bibtex
@misc{jung25325165,
  author = {Jung, Henry Chan},
  title = {Exact Purity Thresholds for Absolutely Positive Partial Transpose Bipartite States Across All Local Dimensions},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25367702}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
