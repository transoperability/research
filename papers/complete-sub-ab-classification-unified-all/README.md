# Complete Sub-ab Classification and Unified All-x Gap Law for Arbitrary Coprime Pairs (a, b)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25419902](https://doi.org/10.5281/zenodo.25419902) · [All versions: 10.5281/zenodo.25419901](https://doi.org/10.5281/zenodo.25419901) · [Zenodo record](https://zenodo.org/records/25419902)

**Keywords:** Frobenius problem, Apery set, Sylvester duality, optimality gap, box coverage, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

In multi-representation Apéry envelope minimization for a numerical semigroup S = ⟨a₀, …, a_(k − 1)⟩ with fixed pivot p ∈ {0, …, k − 1}, the forced coordinatewise lower bound satisfies M_(lb)^((p)) ≤ M_(env)^((p, *)) with optimality gap gap^((p)) = M_(env)^((p, *)) − M_(lb)^((p)) ≥ 0. For a coprime pair 2 ≤ a < b with Frobenius number F = ab − a − b, previous work closed the entire upper half-line x ≥ ab for ⟨x, a, b⟩ at pivot p = 0 via gap_(a, b)(x) = min {t ∈ ⟨a, b⟩: t − (x − ab) ∈ ⟨a, b⟩}. Here we resolve the remaining sub-ab regime 2 ≤ x < ab (x ∉ {a, b}) unconditionally: whenever x ∉ ⟨a, b⟩ or x is a pure multiple ua or vb, every element of Ap(⟨x, a, b⟩; x) has a unique representation in ⟨a, b⟩ and hence gap_(a, b)(x) = 0; whenever x = ua + vb with u, v ≥ 1 (unique since x < ab), we have m^(lb) = (0, b − 1, a − 1), M_(lb)⁽⁰⁾ = ab + F, and gap_(a, b)(x) = min (ua, vb). Combining both regimes yields a single three-branch closed-form law covering all integers x ≥ 2 (x ∉ {a, b}). A pure-integer dual-mode verifier checks all 77 sub-ab points across six base pairs and the full (4, 5) profile on [2, 31] {4, 5} with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-sub-ab-classification-unified-all-reproduction-1.0.0.zip |  | `fa293bf46c3ed6ea1c5e775467a5cd8b17920eb14fcb6a62e862845e50a791e7` | [Zenodo](https://zenodo.org/records/25419902/files/complete-sub-ab-classification-unified-all-reproduction-1.0.0.zip?download=1) |
| Jung_2026_complete-sub-ab-classification-unified-all.pdf |  | `e8d050204090cc533db422a3c43167bfff9bc4d44daba16c30ee28d9ab841999` | [Zenodo](https://zenodo.org/records/25419902/files/Jung_2026_complete-sub-ab-classification-unified-all.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq40.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0 SUB_POINTS=77 ZERO_PTS=49 POS_PTS=28`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419902](https://doi.org/10.5281/zenodo.25419902) |

## Cite

```bibtex
@misc{jung25419901,
  author = {Jung, Henry Chan},
  title = {Complete Sub-ab Classification and Unified All-x Gap Law for Arbitrary Coprime Pairs (a, b)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25419902}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
