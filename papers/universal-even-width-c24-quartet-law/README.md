# Even-Width C24 Quartet Index Law on Half-Twisted Discrete Tori

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-02 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25875789](https://doi.org/10.5281/zenodo.25875789) · [All versions: 10.5281/zenodo.25510276](https://doi.org/10.5281/zenodo.25510276) · [Zenodo record](https://zenodo.org/records/25875789)

**Keywords:** discrete Morse theory, twisted torus, graph Laplacian, fiber bundle, exact integer verification, C24 quartet, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_24$ quartet

## Abstract

Earlier experiments on 12-layer half-twisted toroidal grids observed the same four-mode perfect C₂₄ quartet {12, 13, 14, 15} on both (6, 4) and (8, 3) at w_(z, base) = 10⁸. We show this is a coincidence of (1)/(2)mk=12: for even width m under half-twist gluing s_(m/2)(i, j) = (i + m/2 mod m, j), the fiber Laplacian splits into (1)/(2)mk disjoint C₂₄ cycles, placing the leading C₂₄ band at idx_0=(1)/(2)mk. An exact integer Gershgorin bound and Weyl’s inequality prove this band separation holds quantitatively at w_(z, base) = 10⁸ on all fifteen tested grids. In the uniform-weight idealization and to first order in modulation, (k_(x), k_(y)) = (±1, 0) yields a quartet at {idx₀, …, idx₀ + 3} with eigenvalue λ/w_(z, base) ≈ 4sin²(π/24) + (w̄_(h)/w_(z, base))4sin²(π/m) and E_(y)/E_(x) < 10⁻⁶ (certified grids). A pure-stdlib zero-float verifier certifies all 12 witnesses on (4, 3), (4, 4), and (6, 3) (n ∈ {144,192,216}) via Neumann-bounded LDL^(T) inertia brackets, scale-invariant Davis–Kahan transfer, and 3D cubical lower-star Morse counts (1, 3, 3, 1) for v and −v. Perfection is not proved for all even m, k; exploratory float64 checks find paired failures on (10, 4), (12, 4), (10, 5), (12, 5), (12, 6), and (16, 5) awaiting integer certification.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-even-width-c24-quartet-law-reproduction-1.0.4.zip | 167,993 | `b7b99dfcbf617f4130451790069d2a7e0de19ed051f8ed4841dca31a0cbffe98` | [Zenodo](https://zenodo.org/records/25875789/files/universal-even-width-c24-quartet-law-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_universal-even-width-c24-quartet-law.pdf](Jung_2026_universal-even-width-c24-quartet-law.pdf) | 120,419 | `f7d27b534525f97bcc9e1dca1e4f7d89d58dc572df590e71c28898c92b67c0d6` | [Zenodo](https://zenodo.org/records/25875789/files/Jung_2026_universal-even-width-c24-quartet-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-even-quartet-law-1.0.4.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `explore_table2.py` (-IB, -IBO): `(16,3) 576  24    71312.2    10897.6     10935.7  (1, 3, 3, 1),(1, 3, 3, 1),(1, 3, 3, 1),(1, 3, 3, 1) (3, 9, 9, 3)`
- `verify.py` (-IB, -IBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25875789](https://doi.org/10.5281/zenodo.25875789) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25776106](https://doi.org/10.5281/zenodo.25776106) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25739250](https://doi.org/10.5281/zenodo.25739250) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25697997](https://doi.org/10.5281/zenodo.25697997) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510277](https://doi.org/10.5281/zenodo.25510277) |

## Cite

```bibtex
@misc{jung25510276,
  author = {Jung, Henry Chan},
  title = {Even-Width C24 Quartet Index Law on Half-Twisted Discrete Tori},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875789}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
