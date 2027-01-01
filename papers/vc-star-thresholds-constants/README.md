# Conditional Constants and Generalized Potentials for Shattering, Stars, and Thresholds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25630917](https://doi.org/10.5281/zenodo.25630917) · [All versions: 10.5281/zenodo.25615661](https://doi.org/10.5281/zenodo.25615661) · [Zenodo record](https://zenodo.org/records/25630917)

**Keywords:** VC dimension, star number, threshold dimension, generalized potential, Erdos-Hajnal, eluder dimension, exact arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Hanneke and Shaeiri (arXiv:2612.37345v1, 2026) proved that every finite concept class ℋ satisfies |ℋ| ≤ (2 + 𝔰(ℋ) + 𝔱(ℋ))^(961 VC(ℋ)) (their Theorem 1 with the constant C = 961 from Section 2.4), noting on p. 6 that the exponent cannot be smaller than 2d and asking for the best constant. We first prove a corrected generalized potential selection lemma for R_(w, α)(F) = |F|/Z_(w)(F)^(α) (α = m/(m − 1) > 1) using the slope condition p^((m − 1)/m) + (1 − p)^((m − 1)/m) ≥ 1 + cp (p ∈ [0, 1/2]), equivalently (1 + c/2)^(m) ≤ 2, which reduces the exponent in their weighted-shattering packing bound (Proposition 19) from 3d to (1 + δ)d for any δ = 1/(m − 1) > 0. We then record an arithmetic parameter tuple which, if a four-way join with loss factor 293/250 and the corresponding candidate-selection step can be carried out with the stated losses, would improve 961 to 110 (and tighten Theorem 6 to M(q) ≤ (3q − 1)^(110(q − 1)), Corollary 4’s eluder constant c = 1/(3C) from 1/2883 to 1/330, and Theorem 7’s bounded-VC Erdős–Hajnal exponent to 1/(23max (1, D)) for n ≥ 2 and 1/(20max (1, D)) asymptotically); the combinatorial assembly is not proved here, and the unconditional gap remains [2d, 961d]. We also record that their Littlestone bound (Theorem 3) is attained exactly at star number 𝔰 = 2 by threshold classes with 2^(L + 1) − 1 concepts. Companion Python and ISO C99 scripts reproduce the same arithmetic digest (453c8bc7f38400df), and an Init-only Lean 4 file checks 14 integer arithmetic inequalities (not a full formalization of C = 110).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_vc-star-thresholds-constants.pdf](Jung_2026_vc-star-thresholds-constants.pdf) | 120,562 | `d843e046fc7becf8ffe6cb42c7bf52259820a4da3e11481242f616897eceb7bc` | [Zenodo](https://zenodo.org/records/25630917/files/Jung_2026_vc-star-thresholds-constants.pdf?download=1) |
| vc-star-thresholds-constants-reproduction-1.0.1.zip | 153,618 | `256c41c4c9d6660f885d13d50477f264cd6bf4646384b94129c5196d9bf9c2e5` | [Zenodo](https://zenodo.org/records/25630917/files/vc-star-thresholds-constants-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `check77.py`, `paper.tex`, `verify_hanneke_shaeiri_vc_star_eh_20261223.c`, `verify_hanneke_shaeiri_vc_star_eh_20261223.lean`, `verify_hanneke_shaeiri_vc_star_eh_20261223.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hanneke_shaeiri_vc_star_eh_20261223.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_hanneke_shaeiri_vc_star_eh_20261223.lean`: `'HannekeShaeiriSharp2026.thm12_littlestone_boundary_exact' depends on axioms: [propext, Quot.sound]`
- `check77.py` (-ISB, -ISBO): `(d) grid max 1.17156164 (4-2sqrt2= 1.1715728752538097 ) <= 293/250: True`
- `verify_hanneke_shaeiri_vc_star_eh_20261223.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25630917](https://doi.org/10.5281/zenodo.25630917) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615662](https://doi.org/10.5281/zenodo.25615662) |

## Cite

```bibtex
@misc{jung25615661,
  author = {Jung, Henry Chan},
  title = {Conditional Constants and Generalized Potentials for Shattering, Stars, and Thresholds},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25630917}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
