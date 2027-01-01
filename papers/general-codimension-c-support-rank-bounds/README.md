# General Codimension-c Support Rank Bounds, Multi-Degree Delsarte–Farkas Certificates, and Exact Linear Fixed-Point Extremal Values at Orders Thirteen Through Fifteen

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25623670](https://doi.org/10.5281/zenodo.25623670) · [All versions: 10.5281/zenodo.25623669](https://doi.org/10.5281/zenodo.25623669) · [Zenodo record](https://zenodo.org/records/25623670)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Boolean networks, Delsarte linear programming, Krawtchouk polynomials

## Abstract

For an oriented graph A on n vertices with maximum out-degree Δ⁺(A) ≤ 2, the linear Boolean update rule over 𝔽₂ defines a binary linear fixed-point code C = ker_(𝔽₂)(H_(A)) ⊆ 𝔽₂^(n) of dimension k = log₂|Fix (A)|. Earlier work established a degree-3 Krawtchouk linear obstruction based on the Dual Weight-3 Packing Bound A₃(C^(⟂)) ≥ n₊, which eliminates (8, 4) through (12, 6) purely algebraically but reaches its boundary at (13, 6). In this paper we break through that boundary by introducing two general mechanisms: (i) a General Codimension-c Support Rank Bound valid for every codimension c ≥ 2, proving that any codeword of weight w = n − c forces k ≤ max (c + ⌊(n − c)/4⌋, (c − 1) + ⌊(n − c)/3⌋) (equivalently min (⌈3w/4⌉, ⌈2w/3⌉ + 1) ≤ n − k), and (ii) a Multi-Degree Delsarte–Farkas Obstruction Theorem combining A₃(C^(⟂)) ≥ n₊ with non-negativity of higher dual weights A_(r)(C^(⟂)) ≥ 0 (r ≥ 2) via MacWilliams’ identity. Four explicit integer polynomial certificates—including the three-term certificate 3K₃ + K₅ + K₁₁ ≤ 12j − 75 at (13, 6) and the two-term certificate 15K₃ + 6K₅ ≤ 28j − 132 at (14, 7)—eliminate (13, 6), (14, 7), (15, 7), and (16, 8) with zero computer search. Paired with the explicit witnesses E₁₃, F₇ ⊔ F₇, and F₇ ⊔ F₇ ⊔ K₁, this determines three new exact extremal values Fix_(max)^(lin)(13) = 32, Fix_(max)^(lin)(14) = 64, and the third extremal plateau Fix_(max)^(lin)(15) = 64, while proving Fix_(max)^(lin)(16) ≤ 128 < 256.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| general-codimension-c-support-rank-bounds-reproduction-1.0.0.zip | 116,800 | `a6a97187ebc2c2bb464b89ff1bd85b777a21e814c104b0dbcaa3f563ac2365f2` | [Zenodo](https://zenodo.org/records/25623670/files/general-codimension-c-support-rank-bounds-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_general-codimension-c-support-rank-bounds.pdf](Jung_2026_general-codimension-c-support-rank-bounds.pdf) | 106,769 | `8ef2903abfe7ab42a7c72abf6583a1964de85d708482ebf1933a09c8b154692a` | [Zenodo](https://zenodo.org/records/25623670/files/Jung_2026_general-codimension-c-support-rank-bounds.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `REPRODUCE.md`, `SHA256SUMS`, `manifest.json`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_delsarte_farkas.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623670](https://doi.org/10.5281/zenodo.25623670) |

## Cite

```bibtex
@misc{jung25623669,
  author = {Jung, Henry Chan},
  title = {General Codimension-c Support Rank Bounds, Multi-Degree Delsarte–Farkas Certificates, and Exact Linear Fixed-Point Extremal Values at Orders Thirteen Through Fifteen},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623670}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
