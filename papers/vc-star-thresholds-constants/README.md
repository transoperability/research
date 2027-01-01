# An Unconditional Exponent 256 for the Hanneke–Shaeiri Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25695460](https://doi.org/10.5281/zenodo.25695460) · [All versions: 10.5281/zenodo.25615661](https://doi.org/10.5281/zenodo.25615661) · [Zenodo record](https://zenodo.org/records/25695460)

**Keywords:** VC dimension, star number, threshold dimension, generalized potential, Erdos-Hajnal, eluder dimension, exact arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, Erd\Hos--Hajnal

## Abstract

Hanneke and Shaeiri (arXiv:2612.37345v2, 2026) proved that every finite concept class ℋ satisfies |ℋ| ≤ (1 + 𝔰(ℋ) + 𝔱(ℋ))^(961 VC(ℋ)) (their Theorem 1 with the constant C = 961 from Section 2.4), noting on p. 6 that the exponent cannot be smaller than 2d and asking for the best constant. We first prove a generalized potential selection lemma for R_(w, α)(F) = |F|/Z_(w)(F)^(α) (α = m/(m − 1) > 1) using the slope condition p^((m − 1)/m) + (1 − p)^((m − 1)/m) ≥ 1 + cp (p ∈ [0, 1/2]), equivalently (1 + c/2)^(m) ≤ 2, which reduces the exponent in their weighted-shattering packing bound (Proposition 19) from 3d to (1 + δ)d for any δ = 1/(m − 1) > 0, at the cost of a base growing like 1/(δε) since the certified slope satisfies c ≤ 2(2^(1/m) − 1) ≈ 2ln 2/m. Unconditionally, inserting the generalized potential into the assembly of (their Lemmas 13–14 and Section 2.4, with m = 8, c = 9/50, k = 2, diameter budget 23d, and reweighting factor 768) gives C = 384 with the original doubling count, and tightening the doubling threshold from N/8 to N/20 (certified by 33²⁰ < 2¹⁰¹ and 19⁵⁰ ≥ 2¹⁷ ⋅ 15⁵⁰) further improves 961 to C = 256, tightening Theorem 6 to M(q) ≤ (3q − 2)^(256(q − 1)) and Corollary 4’s eluder constant to c = 1/512, so the unconditional gap is [2d, 256d]. We then record an arithmetic parameter tuple which, if a four-way join with loss factor 293/250 and the corresponding candidate-selection step can be carried out with the stated losses, would further improve 256 to 116 (and tighten Theorem 6 to M(q) ≤ (3q − 2)^(116(q − 1)), Corollary 4’s eluder constant to 1/232, and Theorem 7’s bounded-VC Erdős–Hajnal exponent to 1/(23max (1, D)) for n ≥ 2 and 1/(20max (1, D)) asymptotically); the four-way combinatorial assembly is not proved here, and the conditional target 116 is measured from 256. We also record that their Littlestone bound (Theorem 3) is attained exactly at star number 𝔰 = 2 for every L ≥ 1 by threshold classes with 2^(L + 1) − 1 concepts. Companion Python and ISO C99 scripts reproduce the same arithmetic digest (463c56940956e411), and an Init-only Lean 4 file checks the arithmetic certificates from Version 1.0.2 (not a full formalization of C = 116).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_vc-star-thresholds-constants.pdf |  | `eff8ec8c8dc5123f99f6a8605aecf9724179a433fb39eb27b770dc5e91536c9e` | [Zenodo](https://zenodo.org/records/25695460/files/Jung_2026_vc-star-thresholds-constants.pdf?download=1) |
| vc-star-thresholds-constants-reproduction-1.0.6.zip |  | `8db363d5c936c2e8d38f8f66884a15538e59c44d3abede65478481d1b87e094d` | [Zenodo](https://zenodo.org/records/25695460/files/vc-star-thresholds-constants-reproduction-1.0.6.zip?download=1) |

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
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25695460](https://doi.org/10.5281/zenodo.25695460) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25681731](https://doi.org/10.5281/zenodo.25681731) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25676177](https://doi.org/10.5281/zenodo.25676177) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25666933](https://doi.org/10.5281/zenodo.25666933) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25630917](https://doi.org/10.5281/zenodo.25630917) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615662](https://doi.org/10.5281/zenodo.25615662) |

## Cite

```bibtex
@misc{jung25615661,
  author = {Jung, Henry Chan},
  title = {An Unconditional Exponent 256 for the Hanneke–Shaeiri Bound},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25695460}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
