# Global Unpinned Fourth-Moment Maximum on Asymmetric Supports [-L, M] via Piecewise-Quartic Duality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25618424](https://doi.org/10.5281/zenodo.25618424) · [All versions: 10.5281/zenodo.25466564](https://doi.org/10.5281/zenodo.25466564) · [Zenodo record](https://zenodo.org/records/25618424)

**Keywords:** fourth-moment bounds, Markov-Krein duality, asymmetric support, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Removing both endpoint-pinning constraints on [−L, M] (0 < L < M), we establish the exact global maximum of 𝔼_(μ)[X⁴] over all zero-mean probability measures μ supported on [−L, M] with prescribed first absolute moment d = 𝔼[|X|] ∈ (0, d_(harm)(L, M)) and second moment v = 𝔼[X²] ∈ [v_(R), v_(hi)]. Using a piecewise-quartic dual polynomial S_(max)(x) ≤ 0 in the basis {1, x₊, x₋, x²} with zero x³ term, we prove that 𝔼_(μ)[X⁴] ≤ 𝔼_(μ₋)[X⁴] with equality if and only if μ = μ₋ on {−L, −a, M}, where a = 2M(v_(hi) − v)/D. The proof reduces to an elementary closed-form positivity certificate for a normalized strictly convex cubic P(t). Combining this upper bound with our unpinned lower bound yields the complete global sandwich 𝔼_(μ₃^(L))[X⁴] ≤ 𝔼_(μ)[X⁴] ≤ 𝔼_(μ₋)[X⁴] on the overlap regime max (Ld, v_(R)) < v < v_(hi).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_global-unpinned-fourth-moment-maximum-asymmetric.pdf |  | `36d0abd34ff8e1a735e65d62d44c7558c009ca90b7b09af742f628b12a3cf668` | [Zenodo](https://zenodo.org/records/25618424/files/Jung_2026_global-unpinned-fourth-moment-maximum-asymmetric.pdf?download=1) |
| global-unpinned-fourth-moment-maximum-asymmetric-reproduction-1.0.4.zip |  | `9e06adb50f4ca7eee3c5eb61ff71bde78d260893d863115cec95367567a54f03` | [Zenodo](https://zenodo.org/records/25618424/files/global-unpinned-fourth-moment-maximum-asymmetric-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_global_asym_max.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_global_asym_max.py` (-ISB, -ISBO): `SUMMARY=7/7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25618424](https://doi.org/10.5281/zenodo.25618424) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25558514](https://doi.org/10.5281/zenodo.25558514) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546657](https://doi.org/10.5281/zenodo.25546657) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511043](https://doi.org/10.5281/zenodo.25511043) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466565](https://doi.org/10.5281/zenodo.25466565) |

## Cite

```bibtex
@misc{jung25466564,
  author = {Jung, Henry Chan},
  title = {Global Unpinned Fourth-Moment Maximum on Asymmetric Supports [-L, M] via Piecewise-Quartic Duality},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618424}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
