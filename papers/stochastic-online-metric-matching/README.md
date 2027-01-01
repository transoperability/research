# Tighter Constants for Stochastic Online Metric Matching: Tree Metrics, Balanced Two-Point Lower Bound, and Refined Harmonic Summation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25652387](https://doi.org/10.5281/zenodo.25652387) · [All versions: 10.5281/zenodo.25614913](https://doi.org/10.5281/zenodo.25614913) · [Zenodo record](https://zenodo.org/records/25652387)

**Keywords:** online metric matching, stochastic algorithms, tree metrics, competitive ratio, harmonic summation, binomial identities, random walk, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study constants in the stochastic online metric matching framework of Bansal, Gollapudi, Jabbarzade, Panigrahi, Purohit, and Roghani (arXiv:2612.12210v1, 2026), where n servers are fixed and n requests arrive i.i.d. from a known distribution μ. First, on general metrics in the unchanged model, a refined harmonic summation of Corollary 11 and Lemma 12 of gives T_(n) ≤ (93/20) a_(n) = 4.65 a_(n) (improving 5), reducing the competitive ratios to 10.3 (Soar, from 11), 21.6 (Fair-Bias, from 23), and 42.2 (Empirical-Fair-Bias, from 45). Second, the capped equal-step envelope E(x) = min {1, inf_(m ≥ 1)(2/(1 + x/m))^(m)} satisfies ∫₀^(∞)E(x) dx ≈ 4.56204 (rational bracket 4.549 < ∫₀^(∞)E(x) dx < 4.575), suggesting (without yet proving for all n) that those two inequalities alone cannot yield a constant below roughly 4.56204; this is a limitation of the summation step rather than a lower bound for Soar or the problem. Third, on tree metrics (including lines, stars, and uniform metrics, but not all ℓ₁-embeddable metrics, as shown by the 4-cycle), the expected minimum matching cost decomposes additively over edges and satisfies a_(k + 1)/a_(k) ≥ (2k + 1)/(2k) with equality at p_(e) = 1/2, giving T_(n) < 2 a_(n) and hence a competitive ratio of at most 5 for Soar under arbitrary known μ. Fourth, on the balanced two-point metric (n = 2m servers split equally, p = 1/2), the Soar-to-OPT ratio tends to 1 + π/2 ≈ 2.57080, so Soar cannot beat 1 + π/2 on trees. Finally, we conjecture a factor-of-2-free single-sided bound (H_(k) − H_(j) + 1) c_(j) ≤ a_(k) (verified exactly only on small finite metrics). Exact rational Python and C verifiers (60/60, byte-identical), an independent exact checker (22/22, 7/7 mutations rejected), and a pure-Init Lean 4 file covering binomial identities, the closed-form T_(n) < 2b_(n) bound, and assumed-inequality ratio arithmetic accompany this note.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_stochastic-online-metric-matching.pdf |  | `5d039fe689586eda9a555419ef1199c3bd0ebff22a91b3e6d769bce026e0d8df` | [Zenodo](https://zenodo.org/records/25652387/files/Jung_2026_stochastic-online-metric-matching.pdf?download=1) |
| stochastic-online-metric-matching-reproduction-1.0.1.zip |  | `92000a0bfa179568f251ea1af9730537af07e4d2a9744deda63c029030975193` | [Zenodo](https://zenodo.org/records/25652387/files/stochastic-online-metric-matching-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `check_independent_metric.out`, `check_independent_metric.py`, `metric_matching.lean`, `out_c.txt`, `out_py.txt`, `out_py_opt.txt`, `paper.tex` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `metric_matching.lean`: `'BansalStochasticMatching.thm16_strict_improvement_hierarchy' does not depend on any axioms`
- `verify_metric_matching.c` (-O0, -O3): `VERIFY: 60/60 PASS_ALL FNV1A_64=5904822ca9bb6656`
- `check_independent_metric.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `verify_metric_matching.py` (-ISB, -ISBO): `VERIFY: 60/60 PASS_ALL FNV1A_64=5904822ca9bb6656`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652387](https://doi.org/10.5281/zenodo.25652387) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614914](https://doi.org/10.5281/zenodo.25614914) |

## Cite

```bibtex
@misc{jung25614913,
  author = {Jung, Henry Chan},
  title = {Tighter Constants for Stochastic Online Metric Matching: Tree Metrics, Balanced Two-Point Lower Bound, and Refined Harmonic Summation},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25652387}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
