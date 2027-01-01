# Codimension Support Bounds and Delsarte Certificates for Linear Fixed Points

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25729041](https://doi.org/10.5281/zenodo.25729041) · [All versions: 10.5281/zenodo.25623669](https://doi.org/10.5281/zenodo.25623669) · [Zenodo record](https://zenodo.org/records/25729041)

**Keywords:** Boolean networks, linear fixed-point codes, oriented graphs, Delsarte linear programming, Krawtchouk polynomials, codimension support rank bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an oriented graph A on n vertices (no loops, no directed 2-cycles) with maximum out-degree Δ⁺(A) ≤ 2, the update rule f_(v)(x) = x_(u) + x_(w) if N⁺(v) = {u, w} and f_(v)(x) = 0 if d⁺(v) ≤ 1—where N⁺(v) lists the regulators of v, opposite to the arc convention of the interaction-graph literature—defines a binary linear fixed-point code C = ker_(𝔽₂)(H_(A)) ⊆ 𝔽₂^(n) of dimension k = log₂|Fix (A)|. Earlier work established a degree-3 Krawtchouk linear obstruction based on the Dual Weight-3 Packing Bound A₃(C^(⟂)) ≥ n₊, which eliminates (8, 4), (9, 4), (10, 5), (11, 5), and (12, 6) purely algebraically but reaches its boundary at (13, 6). In this paper we overcome that boundary by introducing two general mechanisms: (i) a General Codimension-c Support Rank Bound valid for every codimension c ≥ 2, proving that any nonzero codeword of weight w = n − c forces k ≤ max (c + ⌊(n − c)/4⌋, (c − 1) + ⌊(n − c)/3⌋) (equivalently min (⌈3w/4⌉, ⌈2w/3⌉ + 1) ≤ n − k), and (ii) a Multi-Degree Delsarte–Farkas Obstruction Theorem combining A₃(C^(⟂)) ≥ n₊ with non-negativity of higher dual weights A_(r)(C^(⟂)) ≥ 0 (r ≥ 2) via MacWilliams’ identity. Five explicit integer polynomial certificates—including the three-term certificate 3K₃ + K₅ + K₁₁ ≤ 12j − 75 at (13, 6) and the two-term certificate 15K₃ + 6K₅ ≤ 28j − 132 at (14, 7)—directly eliminate all dimensions k ≥ k₀ for (n, k₀) ∈ {(13, 6), (14, 7), (15, 7), (16, 8), (17, 9)} without relying on an external half-order ceiling; each certificate was discovered by linear programming and is verified in exact integer arithmetic (the four smaller ones by hand and the (17, 9) certificate via the bundled verifier), with no computer search in the proof of these five cases. Paired with the explicit witnesses E₁₃, F₇ ⊔ F₇, and F₇ ⊔ F₇ ⊔ K₁, this determines Fix_(max)^(lin)(13) = 32, Fix_(max)^(lin)(14) = 64, and Fix_(max)^(lin)(15) = 64 (the last two forming a further extremal plateau), while proving Fix_(max)^(lin)(16) ≤ 128 < 256 and Fix_(max)^(lin)(17) ≤ 256 < 512. An exhaustive computer search further shows that (12, 5) is not realizable, so Fix_(max)^(lin)(12) = 16 and exact extremal values are now settled for all n ≤ 15.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| general-codimension-c-support-rank-bounds-reproduction-1.0.5.zip |  | `e12279c2bb6a37f376117ca0fdc4f9542030b360ae3f2a330310faef6230cb98` | [Zenodo](https://zenodo.org/records/25729041/files/general-codimension-c-support-rank-bounds-reproduction-1.0.5.zip?download=1) |
| Jung_2026_general-codimension-c-support-rank-bounds.pdf |  | `878a9c27ddf119085689222937c46242eb07e054e4b477a5f068e0b3f2002699` | [Zenodo](https://zenodo.org/records/25729041/files/Jung_2026_general-codimension-c-support-rank-bounds.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `REPRODUCE.md`, `SHA256SUMS`, `manifest.json`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_12_5_exhaustive.c` (-O0, -O3): `}`
- `verify_delsarte_farkas.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25729041](https://doi.org/10.5281/zenodo.25729041) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25722754](https://doi.org/10.5281/zenodo.25722754) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25685572](https://doi.org/10.5281/zenodo.25685572) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25671292](https://doi.org/10.5281/zenodo.25671292) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655107](https://doi.org/10.5281/zenodo.25655107) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623670](https://doi.org/10.5281/zenodo.25623670) |

## Cite

```bibtex
@misc{jung25623669,
  author = {Jung, Henry Chan},
  title = {Codimension Support Bounds and Delsarte Certificates for Linear Fixed Points},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25729041}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
