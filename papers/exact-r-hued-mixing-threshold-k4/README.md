# The Exact r-Hued Mixing Threshold for K4-Minor-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25865360](https://doi.org/10.5281/zenodo.25865360) · [All versions: 10.5281/zenodo.25865359](https://doi.org/10.5281/zenodo.25865359) · [Zenodo record](https://zenodo.org/records/25865360)

**Keywords:** r-hued coloring, graph reconfiguration, K4-minor-free graphs, treewidth, mixing threshold, degeneracy, B2AGI, Transoperability, Theory of Transoperability, ToT, $r$-hued coloring, $K_4$-minor-free graphs

## Abstract

We study the (k, r)-coloring reconfiguration graph R_(k)^(r)(G) and its mixing threshold m_(r)(ℱ) = sup_(G ∈ ℱ)m_(r)(G) across K₄-minor-free graphs 𝒦 = 𝒯₂ and graphs of treewidth at most t (𝒯_(t)), answering Part A of Open Problem (1) of L. Liu and B. Wu (arXiv:2612.46373v1, Section 5, December 29, 2026). First, we give a complete negative resolution of Open Problem (1), Part A: for every integer ν ≥ 1 (r = 2ν + 1 ≥ 3), the explicit K₄-minor-free graph G₆^(**)(ν) on 6(ν + 1) vertices and 12ν + 3 edges admits a frozen (3ν + 3, 2ν + 1)-coloring with zero valid single-vertex recolorings, making R_(⌊3r/2⌋ + 2)^(r)(G₆^(**)(ν)) disconnected. Together with the upper bound of Theorem 1.5, this establishes m_(r)(𝒦) = ⌊3r/2⌋ + 3 = χ_(r)(𝒦) + 2 for every odd r ≥ 5 (and reproduces m₃(𝒦) = 7 at ν = 1), proving exact parity alternation of m_(r)(𝒦) − χ_(r)(𝒦) between +1 (even r ≥ 4) and +2 (odd r ≥ 5). Second, the explicit family T_(t, q) (r = tq) forces witness auxiliary degeneracy at least (2t − 1)q − 1. We leave open whether the coefficient of r in m_(r)(𝒯_(t)) ≤ tr + 2 can be lowered.

Open question. (i) The Question in Section 3: whether every witness auxiliary graph Q(G, J) of every G ∈ 𝒯_(t) (t ≥ 3) is ((t − 1)r + t)-degenerate, and more generally whether the coefficient of r in m_(r)(𝒯_(t)) ≤ tr + 2 can be lowered. (ii) Open Problem (2) of [cited in the paper] (noting that Liu and Wu already show after Corollary 4.5 of [cited in the paper] that for r ≥ 3 and G ∈ 𝒯_(t) the quadratic diameter bound holds whenever k ≥ (t + 1)r + 1). Start here. Run python3 -I -B verify_liu_wu_2612_46373_rhued.py and inspect the ν = 1, 2 frozen graphs G₆^(**)(1), G₆^(**)(2) and the G₄^(**)(2) contrast.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-r-hued-mixing-threshold-k4-reproduction-1.0.0.zip | 132,564 | `7a4089509e0c5cfa1d92cd17690f4f2f9613b1df17f1f5eb2c88360593b0ee1e` | [Zenodo](https://zenodo.org/records/25865360/files/exact-r-hued-mixing-threshold-k4-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-r-hued-mixing-threshold-k4.pdf](Jung_2026_exact-r-hued-mixing-threshold-k4.pdf) | 114,211 | `c4ee973f5cf684246a5cd698bc1ba7509087fc143690a772178b4dcb1866fd63` | [Zenodo](https://zenodo.org/records/25865360/files/Jung_2026_exact-r-hued-mixing-threshold-k4.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_liu_wu_2612_46373_rhued.c`, `verify_liu_wu_2612_46373_rhued.lean`, `verify_liu_wu_2612_46373_rhued.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_liu_wu_2612_46373_rhued.c` (-O0, -O3): `LIU_WU_2612_46373_ALL_PASS`
- `verify_liu_wu_2612_46373_rhued.lean`: `'LiuWuRHued.thm_24_cycle6_vs_cycle4' depends on axioms: [propext, Quot.sound]`
- `verify_liu_wu_2612_46373_rhued.py` (-ISB, -ISBO): `LIU_WU_2612_46373_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25865360](https://doi.org/10.5281/zenodo.25865360) |

## Cite

```bibtex
@misc{jung25865359,
  author = {Jung, Henry Chan},
  title = {The Exact r-Hued Mixing Threshold for K4-Minor-Free Graphs},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865360}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
