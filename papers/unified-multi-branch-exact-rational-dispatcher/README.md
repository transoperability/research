# A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25417826](https://doi.org/10.5281/zenodo.25417826) · [All versions: 10.5281/zenodo.25417825](https://doi.org/10.5281/zenodo.25417825) · [Zenodo record](https://zenodo.org/records/25417826)

**Keywords:** Mean-MAD-variance, third central moment, contact guards, semiconvergents, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Exact certification of bounded-support mean–MAD–variance third-moment envelopes relies on a delicate hierarchy of regime boundaries: the Cauchy–Schwarz floor v = d², the right-endpoint two-point cap v = v_(2pt)^(R), the kink-contact curve D = A², the edge quadratic P(v) = 0, and the left-support contact guard S_(L) > 0, D < S_(L)². Evaluating an interior formula outside its guarded domain—most notoriously when D > S_(L)² forces left-support clipping—silently invalidates the bound. Here we assemble the preceding radical-free bounds, contact guards, and continued-fraction certificates into a single total, mutually exclusive, exact rational dispatcher taking any triple (L, d, v) ∈ ℚ³ with full MAD d = 𝔼|X − μ|. We prove (i) exhaustive, pairwise-disjoint branch classification using purely polynomial rational comparisons, (ii) exact closed-form rational third central moments at both two-point boundaries (μ₃ = 0 at v = d² and μ₃ = 2R³d(R − d)/(2R − d)² at v = v_(2pt)^(R)), and (iii) emission of a verified minimum-denominator enclosing pair (ℓ^(*), u^(*)) ⊂ (A, U) on every point routed to CERTIFIED_RIGHT_INTERIOR. Across a 1,230-point exhaustive rational grid spanning five mean levels and six MAD ratios, the dispatcher classifies 1,230/1,230 points cleanly across five distinct regimes, certifies valid enclosing brackets on all 924/924 strict-interior points, and blocks all 13 left-clipped points without floating-point arithmetic or square roots.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf](Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf) | 147,685 | `5d147723697b9ea8cbeac629ec26e786459c51d9ecfcf208a6565d9a81c05db6` | [Zenodo](https://zenodo.org/records/25417826/files/Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf?download=1) |
| unified-multi-branch-exact-rational-dispatcher-reproduction-1.0.0.zip | 178,165 | `4eb4813c38b4e41be6a352ca36c54c3ca9f8d9073dbd5f1c706e2857e7345bb7` | [Zenodo](https://zenodo.org/records/25417826/files/unified-multi-branch-exact-rational-dispatcher-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_dispatcher.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_dispatcher.py` (-ISB, -ISBO): `SUMMARY PASSED=19 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25417826](https://doi.org/10.5281/zenodo.25417826) |

## Cite

```bibtex
@misc{jung25417825,
  author = {Jung, Henry Chan},
  title = {A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25417826}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
