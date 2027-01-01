# Half-Line Moment Envelopes and the Endpoint-Collapse Dichotomy

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25602196](https://doi.org/10.5281/zenodo.25602196) · [All versions: 10.5281/zenodo.25301368](https://doi.org/10.5281/zenodo.25301368) · [Zenodo record](https://zenodo.org/records/25602196)

**Keywords:** Stieltjes moment problem, truncated moment problem, principal representation, Gauss-Radau quadrature, Gauss-Lobatto quadrature, half-line bounds, B2AGI, Transoperability, Theory of Transoperability, ToT, Gauss--Radau quadrature, Gauss--Lobatto quadrature

## Abstract

On a bounded interval [0, M], prescribing the first three or four moments yields symmetric two-sided extremal laws: 3-node Gauss–Lobatto versus 2-node Gaussian for f⁽⁴⁾ ≥ 0, and 3-node Right versus Left Gauss–Radau for f⁽⁵⁾ ≥ 0 (baseline Concept DOI 10.5281/zenodo.24898672). This note removes the finite upper-endpoint hypothesis X ≤ M and studies the unbounded half-line [0, ∞). We prove an exact endpoint-collapse dichotomy: the left-anchored lower envelopes (2-node Gaussian for f⁽⁴⁾ ≥ 0 and 3-node Left Gauss–Radau for f⁽⁵⁾ ≥ 0) survive unchanged and remain globally sharp on [0, ∞), whereas both right-endpoint upper envelopes collapse to +∞ whenever f(x)/x^(n) → +∞ and the governing Stieltjes Hankel determinant is strictly positive (V_(L) = m₁m₃ − m₂² > 0 for n = 3; H₂ = det (m_(i + j))_(0 ≤ i, j ≤ 2) > 0 for n = 4). We derive the asymptotic escape coefficients w_(M)M³ → V_(L)/m₁ and w_(M)M⁴ → H₂/V (V = m₂ − m₁²), prove the deficit identity m₄ − E₄ = H₂/V, and classify the degenerate boundaries (V = 0, V_(L) = 0, and H₂ = 0) where uniqueness persists on [0, ∞). The algebraic identities, monomial lower bounds, and finite-M escape scaling are checked in pure rational arithmetic on 210 finite test laws.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_half-line-moment-envelopes-endpoint-collapse.pdf](Jung_2026_half-line-moment-envelopes-endpoint-collapse.pdf) | 97,150 | `b45c4b690d41e59251f7ec0b74d15a44ff69909b1b5ab87f23d728e3f83ca66f` | [Zenodo](https://zenodo.org/records/25602196/files/Jung_2026_half-line-moment-envelopes-endpoint-collapse.pdf?download=1) |
| half-line-moment-envelopes-endpoint-collapse-reproduction-1.0.2.zip | 108,722 | `a387701869211617b2b2f384e8d0abb828c44f57ad9d288ec02bf4a9adf428e8` | [Zenodo](https://zenodo.org/records/25602196/files/half-line-moment-envelopes-endpoint-collapse-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `HALF_LINE_DICHOTOMY_PASS laws=210 lower4=1260 lower5=1050 asymp3=171 asymp4=105 pinned3=39 pinned4=105 neg_ctrl=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25602196](https://doi.org/10.5281/zenodo.25602196) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548282](https://doi.org/10.5281/zenodo.25548282) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301369](https://doi.org/10.5281/zenodo.25301369) |

## Cite

```bibtex
@misc{jung25301368,
  author = {Jung, Henry Chan},
  title = {Half-Line Moment Envelopes and the Endpoint-Collapse Dichotomy},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602196}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
