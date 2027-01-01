# Sharp Even Central Moment Ranges and Simultaneous Extremal Attainment Under Prescribed Mean and Mean Absolute Deviation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25515422](https://doi.org/10.5281/zenodo.25515422) · [All versions: 10.5281/zenodo.25515421](https://doi.org/10.5281/zenodo.25515421) · [Zenodo record](https://zenodo.org/records/25515422)

**Keywords:** moment problem, even central moments, mean absolute deviation, Jensen inequality, extremal law, B2AGI, Transoperability, Theory of Transoperability, ToT, Jensen

## Abstract

Earlier work resolved the sharp upper bound and sign-lock threshold for all odd central moments μ_(2k + 1)(Y) = 𝔼[Y^(2k + 1)] (k ≥ 1) of a centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with prescribed mean absolute deviation d = 𝔼|Y| ∈ (0, 2LR], leaving open whether an analogous exact attainment structure governs centered even moments μ_(2k)(Y) = 𝔼[Y^(2k)]. We answer this completely in closed form. For every integer k ≥ 1 and every d ∈ (0, 2LR], the sharp upper bound is M_2k^max(L,d)=(d)/(2)(L^2k-1+R^2k-1), attained simultaneously for all k ≥ 1 by the three-point law π_L,d=(d)/(2L)δ_-L+(1-(d)/(2LR))δ_0+(d)/(2R)δ_R. Writing S = min (L, R), the sharp lower bound is piecewise: M_(2k)^(min)(L, d) = d^(2k) for d ≤ S, attained simultaneously for all k ≥ 1 by the symmetric two-point law σ_d=(1)/(2)δ_-d+(1)/(2)δ_d, and M_2k^min(L,d)=(d)/(2)(S^2k-1+u^2k-1) with u=(dS)/(2S-d) for d > S, attained simultaneously for all k ≥ 1 by the exact two-point law _S,d=(1-(d)/(2S))δ_u+(d)/(2S)δ_-S (or its sign reflection when R < L). Remarkably, ν_(S, d) is the exact same extremal law that achieves the odd moment ceiling in the preceding study. For k = 1 these bounds recover the feasible variance trapezoid 𝒯_(L), while for d > S and every k ≥ 1 the naive Jensen floor d^(2k) is strictly suboptimal. At the maximal MAD d = 2LR, upper and lower bounds coincide across all k ≥ 1 on the unique two-point boundary law Rδ_(−L) + Lδ_(R). All identities, strict gaps, monotonicity, and uniqueness properties are certified by a pure exact-rational verifier using only fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-even-central-moment-ranges-simultaneous-reproduction-1.0.0.zip |  | `5922d6f1bf338a251f76bbc531c483af75eb98c13632cbcae96465ec171fb870` | [Zenodo](https://zenodo.org/records/25515422/files/sharp-even-central-moment-ranges-simultaneous-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sharp-even-central-moment-ranges-simultaneous.pdf |  | `9c1392a2ae9a4dc17eb47f50ddcc9c02d770ee0d134e8eac7684b787b02e820f` | [Zenodo](https://zenodo.org/records/25515422/files/Jung_2026_sharp-even-central-moment-ranges-simultaneous.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_even_moment_range.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_even_moment_range.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25515422](https://doi.org/10.5281/zenodo.25515422) |

## Cite

```bibtex
@misc{jung25515421,
  author = {Jung, Henry Chan},
  title = {Sharp Even Central Moment Ranges and Simultaneous Extremal Attainment Under Prescribed Mean and Mean Absolute Deviation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25515422}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
