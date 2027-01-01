# Exact Deficit Laws from Optimal Operating Points in Rotary Catalysis, Slip-Coupled Bioenergetics, and Heterogeneous Cristae Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25639401](https://doi.org/10.5281/zenodo.25639401) · [All versions: 10.5281/zenodo.25621089](https://doi.org/10.5281/zenodo.25621089) · [Zenodo record](https://zenodo.org/records/25639401)

**Keywords:** ATP synthase, Na+/K+-ATPase, binding-change mechanism, slip-coupled efficiency, Hermite moment bounds, B2AGI, Transoperability, Theory of Transoperability, ToT, $\mathrmNa^+/\mathrmK^+$-ATPase

## Abstract

How much turnover, thermodynamic efficiency, or catalytic output is lost when a bioenergetic enzyme departs from its optimal operating point? Grounded in the mechanisms of F₁F_(o)-ATP synthase and Na⁺/K⁺-ATPase established by Boyer, Abrahams et al., and Skou, we derive four self-contained algebraic deficit laws with strictly positive denominators and explicit equality conditions. First, for a three-state rotary cycle under the King–Altman Matrix-Tree formulation, restricting reverse rates to zero (r₁ = r₂ = r₃ = 0) under a fixed forward rate budget S = k₁ + k₂ + k₃ > 0 yields a positively weighted sum-of-squares bottleneck deficit (S/9) − J_(uni) = ∑_(cyc)k_(i)(k_(i + 1) − k_(i + 2))²/[9(k₁k₂ + k₂k₃ + k₃k₁)] ≥ 0, vanishing iff k₁ = k₂ = k₃. Second, in linear-response slip-coupled conversion with rationalized Kedem–Caplan parameter r > 1 (σ = 1/(r² − 1)), the efficiency deficit obeys D(x)(η_(max) − η(x)) = (x − x_(η)^(*))² with D(x) = 1 + σ − x > σ > 0 and x_(η)^(*) = r/(r + 1), and maximum-efficiency operation incurs an exact relative power drop 1 − P_(out)(x_(η)^(*))/P_(max) = η_(max)². Third and fourth—preserved as distinct model results without forced unification—we derive the electrogenic stall threshold v_(stall) from the cycle free-energy sign under explicit voltage and Q_(ATP) conventions and decompose the saturated rate deficit of a two-substrate competitive pump into ion-ratio antagonism and sub-saturation terms, and derive rational Hermite moment bounds 2/7 ≤ 𝔼[w/(6 + w)] ≤ 23/80 < 5/17 on [1, 4] with mean 5/2 and variance 3/4, proving a mean-field overestimate of at least 9/1360. All identities are proved over ℝ and cross-checked over ℚ across 729 rotary triples, 780 efficiency pairs, 81 pump cases, and 13 Hermite grid points; no wet-lab or molecular-dynamics data are included.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bioenergetic-rotary-pump-bounds.pdf |  | `904625013a73e4b9659d1c4f5d351413def73d6f86d6ea5806b157f5089ec0ba` | [Zenodo](https://zenodo.org/records/25639401/files/Jung_2026_bioenergetic-rotary-pump-bounds.pdf?download=1) |
| bioenergetic-rotary-pump-bounds-reproduction-1.0.1.zip |  | `c3b591c05f5aed9e0725d4c22f487e3ac4592ea1c65a6e2235ca315ce13ad75c` | [Zenodo](https://zenodo.org/records/25639401/files/bioenergetic-rotary-pump-bounds-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SOURCE_SHA256=a60ede83989b6cdc9953b81e83dce0639ddca440144527a243be3f9f31914255`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25639401](https://doi.org/10.5281/zenodo.25639401) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621090](https://doi.org/10.5281/zenodo.25621090) |

## Cite

```bibtex
@misc{jung25621089,
  author = {Jung, Henry Chan},
  title = {Exact Deficit Laws from Optimal Operating Points in Rotary Catalysis, Slip-Coupled Bioenergetics, and Heterogeneous Cristae Envelopes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639401}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
