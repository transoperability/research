# Sharper Exponential Lower Bound and Finite Thresholds for Proper Sample Compression

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25825004](https://doi.org/10.5281/zenodo.25825004) · [All versions: 10.5281/zenodo.25825003](https://doi.org/10.5281/zenodo.25825003) · [Zenodo record](https://zenodo.org/records/25825004)

**Keywords:** proper sample compression, VC dimension, exponential lower bound, laminar merge-split, Chernoff tail, 3-bin packing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Steve Hanneke and Amirreza Shaeiri proved that for sufficiently large VC dimension d, there exist binary concept classes requiring proper labeled sample compression schemes of size at least k = ⌈2^(d/50)⌉ (arXiv:2612.44200v1, December 28, 2026; prior posting hexagon:2612.09236, December 27, 2026; subjects stat.ML, cs.LG, math.CO, math.ST). Retaining their exact construction ℋ_(k, q) unchanged, we establish four exact refinements: (1) a tight Θ(Nlog N) smaller-half laminar merge-split bound on name-segment incidences (matching a sliding-window hypercube lower bound within factor 3 specifically for segment incidence); (2) a constant-free decoupled group-count bound N_grp(k,m) ≤ km^2(m-1) + m(3km+1+(3)/(2)H(km)) = O(km^3+km^2log(km)); (3) a non-accumulating 3-bin First-Fit packing dichotomy removing the round-k multiplier from Case 2; and (4) a pure-integer Chernoff lower tail yielding the asymptotic exponent c^(*) = 0.059555… > 1/17 (2.978× asymptotically) together with explicit finite thresholds d₀(c) = 570, 1040, 4460, 35520, 211500 for c = 1/50, 1/25, 1/20, 1/18, 1/17, respectively. Every d₀ is independent of the tag budget M, while in finite-domain part (ii) the alphabet size q > M(2s + 2)^(k − 1) depends explicitly on M. We separate the exact pure-integer BigInt certificate at d = 600, k = 4096 from the log2 numerical threshold scan for the remaining d₀.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharper-exponential-lower-bound-finite-thresholds-reproduction-1.0.0.zip |  | `c7c551eaea562630fddc856775eb6a99591b265a72b1dffb7b2460422418c7fb` | [Zenodo](https://zenodo.org/records/25825004/files/sharper-exponential-lower-bound-finite-thresholds-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sharper-exponential-lower-bound-finite-thresholds.pdf |  | `829469a3a91551089382cc314d7f55cbbb1fcd9c2f64ff3dc4e36ce03cba9268` | [Zenodo](https://zenodo.org/records/25825004/files/Jung_2026_sharper-exponential-lower-bound-finite-thresholds.pdf?download=1) |

## Machine check before release

- `verify_proper_compression_sharp.c` (-O0, -O3): `ALL_PASS_HS_2612_44200`
- `verify_proper_compression_sharp.lean`: `'ProperCompressionSharp.master_packaging_summary' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_proper_compression_sharp.py` (-ISB, -ISBO): `ALL_PASS_HS_2612_44200`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825004](https://doi.org/10.5281/zenodo.25825004) |

## Cite

```bibtex
@misc{jung25825003,
  author = {Jung, Henry Chan},
  title = {Sharper Exponential Lower Bound and Finite Thresholds for Proper Sample Compression},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825004}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
