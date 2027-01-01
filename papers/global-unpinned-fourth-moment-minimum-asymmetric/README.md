# Global Unpinned Fourth-Moment Minimum on Asymmetric Supports [-L, M] and Its C1 Phase Transition

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25698924](https://doi.org/10.5281/zenodo.25698924) · [All versions: 10.5281/zenodo.25466550](https://doi.org/10.5281/zenodo.25466550) · [Zenodo record](https://zenodo.org/records/25698924)

**Keywords:** fourth-moment bounds, Markov-Krein duality, asymmetric support, phase transition, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Removing the pinned atom-mass constraint p_(L) = d/(2L) from asymmetric fourth-moment minimization, we determine the exact global minimum of 𝔼_(μ)[X⁴] over all zero-mean probability measures μ supported on [−L, ∞) (and hence on [−L, M] for 0 < d < L < M) with prescribed first absolute moment d = 𝔼[|X|] and second moment v = 𝔼[X²] ∈ [d², v_(hi)]. Using piecewise-quartic dual polynomials with vanishing x³ term in the basis {1, x₊, x₋, x²}, we prove an exact two-regime formula: in the balanced regime d² ≤ v ≤ Ld, the minimum is the unconstrained value v³/d² attained uniquely by the symmetric three-point law μ₃^(sym) on {−v/d, 0, v/d}; in the lower-saturated regime Ld < v ≤ v_(hi), the minimum is v³/d² + 3v(v − Ld)²/d² attained uniquely by μ₃^(L) on {−L, 0, 2v/d − L}. The two branches meet in a C¹ phase transition at v = Ld where the second derivative jumps from 6L/d to 12L/d. This unnormalized penalty-form restatement builds on our normalized clamp formula (doi:10.5281/zenodo.25429946), and Theorem 2 extends the exact same extremal laws, C¹ transition, and curvature doubling to every even moment 𝔼|X|^(2m) (m ≥ 2).

Open question. Exact asymmetric upper-bound regimes (S)/(B)/(C) for sup 𝔼_(μ)[X⁴] on [−L, M] with prescribed (d, v) were derived in [cited in the paper]; what remains open is a closed-form phase-boundary description separating those regimes in (L, M, d, v), the extension of the upper-bound envelope to higher even moments 𝔼|X|^(2m) (m ≥ 3), and quantitative stability bounds converting the deficit 𝔼_(μ)[X⁴] − K₄^(min) = 𝔼_(μ)[P] into distance to the unique extremal law.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_global-unpinned-fourth-moment-minimum-asymmetric.pdf |  | `cd881c345d44e298fb517b68ee876df28c57db74f96e8312cbb6da2bb541b197` | [Zenodo](https://zenodo.org/records/25698924/files/Jung_2026_global-unpinned-fourth-moment-minimum-asymmetric.pdf?download=1) |
| global-unpinned-fourth-moment-minimum-asymmetric-reproduction-1.0.3.zip |  | `1ecc56a1c21e35c76eb88fcba60db0c381d01b569f9f562bfb63bc9416dd90c2` | [Zenodo](https://zenodo.org/records/25698924/files/global-unpinned-fourth-moment-minimum-asymmetric-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_global_asym_min.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_global_asym_min.py` (-ISB, -ISBO): `SUMMARY=7/7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25698924](https://doi.org/10.5281/zenodo.25698924) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677207](https://doi.org/10.5281/zenodo.25677207) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25480514](https://doi.org/10.5281/zenodo.25480514) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466551](https://doi.org/10.5281/zenodo.25466551) |

## Cite

```bibtex
@misc{jung25466550,
  author = {Jung, Henry Chan},
  title = {Global Unpinned Fourth-Moment Minimum on Asymmetric Supports [-L, M] and Its C1 Phase Transition},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25698924}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
