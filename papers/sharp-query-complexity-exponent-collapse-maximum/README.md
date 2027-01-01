# Sharper Query Bounds and Exponent Collapse for Maximum Boolean Influence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25858472](https://doi.org/10.5281/zenodo.25858472) · [All versions: 10.5281/zenodo.25844782](https://doi.org/10.5281/zenodo.25844782) · [Zenodo record](https://zenodo.org/records/25858472)

**Keywords:** Boolean functions, maximum influence, property testing, Fourier analysis, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bao, De, and Kannan (arXiv:2612.48966v1) initiate the query-complexity study of testing and estimating the maximum coordinate influence MaxInf(f) of a Boolean function f: {−1, 1}^(n) → {−1, 1}. We prove five sharpenings across their estimation, adaptive-testing, priority-partition, and Fourier-identity components, with the approximate-oracle coupling and the lower-bound transfer stated as explicit conditional interfaces. First, a degree-free termwise Bernoulli proof and a single paired Bernstein estimator with optimized bias–variance split (ρ = 1 − δ/(3s)) collapse per-oracle noise-based estimation sample complexity from O(s²δ⁻⁸log (1/ε)) down to ⌈C(δ, δ/s) sδ⁻³ln (2/ε)⌉ with C(δ, δ/s) ≤ 121/10 (dropping to ≤ 7.18 for δ ≤ 1/10 and 27/4 as δ → 0), while reducing the coordinate-oracle degree from 8s/δ² to ⌈2s/δ⌉ and proving a conditional approximate-oracle coupling interface across both heavy and light (MaxInf(f) < δ) regimes. Second, under exact signed-dictator access g = σx_(i), coordinate hashing into B = 2^(m) ≥ max {1, 2s/δ} buckets (0 queries if s ≤ δ/2) eliminates the s/δ³ factor altogether, estimating Inf_(i)(f) to error δ with probability ≥ 1 − ε in N = ⌈2δ⁻²ln (2/ε)⌉ trials using 2N queries to f and (m + 1)N queries to g; moreover, fixing a single hash decoded once reduces the total g-query count to ⌈log₂(4s/(δε))⌉ + 1 with 2⌈2δ⁻²ln (4/ε)⌉ queries to f (Proposition). Third, skip-free optional stopping removes the undershoot penalty in the group-resampling random walk, giving a self-contained adaptive tester over all integers 4 ≤ k ≤ n with global step budget 320 n/(kη) (and 230 n/(kη) for k ≥ 16). Fourth, decoupling priority width from block count in the priority-partition coordinate-allocation constraint (2)/(s)+(2)/(2^w)≤(1)/(K) cuts the coordinate requirement strictly for all L ≥ 3 (reaching exact integer optima on L ∈ {3, 4, 5, 6, 8, 10}) and halves it asymptotically toward 4Klog₂K + O(Klog log K). Fifth, exact Fourier deficit identities refine Lemma 3.1 of with necessary and sufficient equality conditions on both sides, alongside a tight integer low-degree truncation bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-query-complexity-exponent-collapse-maximum.pdf](Jung_2026_sharp-query-complexity-exponent-collapse-maximum.pdf) | 168,389 | `b27650ad6cc0e248afc58c0e65f06886ed24725088c2c1bd61deca83218b2438` | [Zenodo](https://zenodo.org/records/25858472/files/Jung_2026_sharp-query-complexity-exponent-collapse-maximum.pdf?download=1) |
| sharp-query-complexity-exponent-collapse-maximum-reproduction-1.0.3.zip | 194,554 | `d6bef07dc0cf963cd5c57187b08f6d817b040bfcf85d86bf8b30051a84f8b5d2` | [Zenodo](https://zenodo.org/records/25858472/files/sharp-query-complexity-exponent-collapse-maximum-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_bao_de_kannan_2612_48966_max_influence.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bao_de_kannan_2612_48966_max_influence.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_MAX_INFLUENCE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25858472](https://doi.org/10.5281/zenodo.25858472) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25856485](https://doi.org/10.5281/zenodo.25856485) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25853872](https://doi.org/10.5281/zenodo.25853872) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25844783](https://doi.org/10.5281/zenodo.25844783) |

## Cite

```bibtex
@misc{jung25844782,
  author = {Jung, Henry Chan},
  title = {Sharper Query Bounds and Exponent Collapse for Maximum Boolean Influence},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858472}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
