# An Ω(n/ε^(2/3)) Lower Bound for Distributed Estimation of Set-Disjointness via Balanced-Complement Tag Reduction

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25708019](https://doi.org/10.5281/zenodo.25708019) · [All versions: 10.5281/zenodo.25595178](https://doi.org/10.5281/zenodo.25595178) · [Zenodo record](https://zenodo.org/records/25708019)

**Keywords:** set-disjointness, distributed estimation, communication complexity, balanced-complement tags, gap-majority, discrepancy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In distributed estimation, Alice holds a distribution p over 𝒳 and Bob holds a distribution q over 𝒴, and the players wish to estimate 𝔼_(x ∼ p, y ∼ q)[f(x, y)] up to additive error ε with high probability using a two-way randomized protocol of complexity R_ε(f). Section 1.4 (bullet 1) of Gopalan, Meka, Raghavendra, Singhal, and Wigderson (arXiv:2511.21015v2) asks for the distributed estimation complexity of set-disjointness DISJ_(n), contrasting the multiplicative lower bound (n/√(ε)) implied by with the best known upper bound O(n/ε). We record a single headline corollary (): R_ε(DISJ_n) = (nε^2/3) for all ε ∈ [(1)/(250)· 2^-3⌊ n/4⌋/2, (1)/(250)].The proof embeds t independent instances of DISJ_(m) (m = n − 2⌈log₂t⌉) into DISJ_(n) using balanced-complement binary tags whose pairwise disjointness vanishes off the diagonal, turning 𝔼_(u ∼ p, v ∼ q)[DISJ_(n)(u, v)] into{1}{t^2}∑_{i=1}^t DISJ_m(x_i, y_i), where p is uniform on (x_(i), u(i)) and q is uniform on (y_(j), v(j)). Estimating this expectation to additive accuracy 0.004 t^(−3/2) decides the gap-majority problem (gap0.01{t}) on t copies, conditional on Theorem 1.3 and Theorem 6.2 of Sawettamalya and Yu (arXiv:2607.07396v1, FOCS 2026) over the balanced unique-disjointness distribution μ = 𝒟_(DISJ_(m)) of Definition 6.1 there (|x ∩ y| ≤ 1, sign convention flipped to match f^(±) = 2DISJ_(m) − 1). The correctness notion is inherited from (promise inputs drawn from μ^(t)). This improves the(n/{ε})baseline toward O(n/ε) without closing bullet 1. We also collect brief remarks separating proved finite facts from open problems: (i) a universal discrepancy lower bound Disc_(μ)(DISJ_(n)) ≥ 1/(2n + 1) (not globally tight over all distributions, since at n = 2 the exact minimum is 2/9 > 1/5 and numerically at n = 3 is ≈ 0.1538 > 1/7); (ii) a remark on general functions g; (iii) a weighted equality-sum protocol extending Corollary 3.3 of when nonzero weights satisfy w_(r) ≥ 1; and (iv) a remark recalling the known randomized complexity{}({n}) of SINK_(m) ∘ XOR from Chattopadhyay, Mande, and Sherif. All packaged Python and C verifiers check finite algebraic and combinatorial identities only (60/60 identical in Python and C; 18/18 independent checks with 5/5 mutations rejected).

Open question. Closing bullet 1: Determine whether R_ε(DISJ_n) is Ω(n/ε), Θ(n/ε^(2/3)), or an intermediate power of 1/ε.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| distributed-estimation-disj-reproduction-1.0.2.zip |  | `1a61a91e37fcdd89959e129a152365ff4018f7e596d8c20aca27c40aa14f442e` | [Zenodo](https://zenodo.org/records/25708019/files/distributed-estimation-disj-reproduction-1.0.2.zip?download=1) |
| Jung_2026_distributed-estimation-disj.pdf |  | `5a4daf17b5951e2326ee141aace3c6d01e5f1a707e6f15e4af14e5a2c641d701` | [Zenodo](https://zenodo.org/records/25708019/files/Jung_2026_distributed-estimation-disj.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DistributedEstimationFiniteCore.lean`: `'Wigderson251121015.thm16_parameter_budget_margin' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_distributed_estimation_finite_core.c` (-O0, -O3): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=77848640c29a47d2`
- `check_independent_distributed_estimation.py` (-ISB, -ISBO): `SUMMARY passed=18 total=18 mutate=0`
- `verify_distributed_estimation_finite_core.py` (-ISB, -ISBO): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=77848640c29a47d2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25708019](https://doi.org/10.5281/zenodo.25708019) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652172](https://doi.org/10.5281/zenodo.25652172) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25595179](https://doi.org/10.5281/zenodo.25595179) |

## Cite

```bibtex
@misc{jung25595178,
  author = {Jung, Henry Chan},
  title = {An Ω(n/ε^(2/3)) Lower Bound for Distributed Estimation of Set-Disjointness via Balanced-Complement Tag Reduction},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25708019}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
