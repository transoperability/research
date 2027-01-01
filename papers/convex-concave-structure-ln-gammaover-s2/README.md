# Convex-Concave Criterion for Global Uniqueness of the Boundary-Locking Crossing, with Numerical Evidence for ln gammaover(s2)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25861035](https://doi.org/10.5281/zenodo.25861035) · [All versions: 10.5281/zenodo.25479167](https://doi.org/10.5281/zenodo.25479167) · [Zenodo record](https://zenodo.org/records/25861035)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, convex-concave criterion, global uniqueness, boundary-locking crossing, stretched-exponential scaling

## Abstract

In the stretched-exponential peak variance family, the mixed-regime boundary-locking exponent gap obeys the exact logarithmic-derivative identity Δγ(m₀) = γ_(mono)(m₀) − γ_(over)(m₀) = −L^(′)(s), where L(s) = ln γ_(over)(s²) and s = √(m_0). Earlier work localized a sign reversal near m_(cross) ≈ 34.325 and a trough of Δγ near m_(min) ≈ 70.800, leaving global unimodality of γ_(over)(m₀) open. We analyze the second derivative L^(″)(s) in the square-root coordinate s = √(m_0) and prove a conditional criterion: if L^(″)(s) changes sign once, from positive to negative, at an inflection point s_(min), then the crossing s_(cross) < s_(min) and the gap trough s_(min) are globally unique and γ_(over)(m₀) is strictly unimodal. The single sign change itself is at present supported by the high-precision profile below and the rational node witnesses of Section 4; a rigorous interval enclosure is left as the remaining step (Section 5). At the left endpoint m₀ = 2 (s = √(2)), exact implicit differentiation closes L'(√(2)) < 0 without numerical root finding. Term-by-term differentiation of the asymptotic expansion yields L''(s) = -2s^-3 + s^-4 - 14s^-5 - (163)/(9)s^-6 + O(s^-7), matching 60-digit evaluations to five significant digits at s = 50 (m₀ = 2500). Numerically, across [√(2), 22] the computed L^(″)(s) decreases across a single observed zero at s_(min) ≈ 8.414283 (m_(min) ≈ 70.800161), with L^(″)(s_(cross)) ≈ +0.010999 > 0. Pure-rational verification confirms the exact m = 2 anchor, the derivative coefficients, asymptotic tail concavity of the four-term truncation, sign-reversal nodes s ∈ {2, 5, 6, 8, 10} with explicit error bounds, and a discrete secant-curvature sign change witnessing both convex and concave points.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_convex-concave-structure-ln-gammaover-s2.pdf](Jung_2026_convex-concave-structure-ln-gammaover-s2.pdf) | 284,948 | `ef0e282ed16928c055ec44741c8b25699a44038cb08b06add16ca1dc3681d380` | [Zenodo](https://zenodo.org/records/25861035/files/Jung_2026_convex-concave-structure-ln-gammaover-s2.pdf?download=1) |
| convex-concave-structure-ln-gammaover-s2-reproduction-1.0.1.zip | 464,804 | `143bd115cd606fb08e3f27258aa2130348a43000e2a912c0173c0af98d213ebd` | [Zenodo](https://zenodo.org/records/25861035/files/convex-concave-structure-ln-gammaover-s2-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_unimodality_convexity.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_unimodality_convexity.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25861035](https://doi.org/10.5281/zenodo.25861035) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25479168](https://doi.org/10.5281/zenodo.25479168) |

## Cite

```bibtex
@misc{jung25479167,
  author = {Jung, Henry Chan},
  title = {Convex-Concave Criterion for Global Uniqueness of the Boundary-Locking Crossing, with Numerical Evidence for ln gammaover(s2)},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25861035}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
