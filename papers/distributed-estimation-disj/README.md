# An Ω(n/ε^(2/3)) Lower Bound for Distributed Estimation of Set-Disjointness via Balanced-Complement Tag Reduction

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25595179](https://doi.org/10.5281/zenodo.25595179) · [All versions: 10.5281/zenodo.25595178](https://doi.org/10.5281/zenodo.25595178) · [Zenodo record](https://zenodo.org/records/25595179)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, n/ε^, lower bound, distributed estimation

## Abstract

In distributed estimation, Alice holds x ∈ 𝒳 and Bob holds a distribution 𝒟 over 𝒴, and the players wish to estimate 𝔼_(y ∼ 𝒟)[f(x, y)] up to additive error ε with high probability using a two-way randomized protocol of complexity R_ε(f). Section 1.4 (bullet 1) of Gopalan, Meka, Raghavendra, Singhal, and Wigderson (arXiv:2511.21015v2, FOCS 2026) asks for the distributed estimation complexity of set-disjointness DISJ_(n), contrasting the multiplicative lower bound (n/√(ε)) implied by with the best known upper bound O(n/ε). We record a single headline corollary (): R_ε(DISJ_n) = (nε^2/3) for all ε ≥ (1)/(250)· 2^-3⌊ n/4⌋/2.The proof embeds t independent instances of DISJ_(m) (m = n − 2⌈log₂t⌉) into DISJ_(n) using balanced-complement binary tags whose pairwise disjointness vanishes off the diagonal, turning 𝔼_(y ∼ 𝒟)[DISJ_(n)(u, v)] into{1}{t^2}∑_{i=1}^t DISJ_m(x_i, y_i). Estimating this expectation to additive accuracy 0.004 t^(−3/2) decides the gap-majority problem on t copies, to which Theorem 1.3 and Theorem 6.2 of Sawettamalya and Yu (arXiv:2607.07396v1, an unrefereed preprint) apply directly. The correctness notion is inherited from that preprint (promise inputs drawn from a product distribution μ^(t)). This improves the(n/{ε}) baseline toward O(n/ε) without closing bullet 1. We also collect brief remarks separating proved finite facts from open problems: (i) a cited folklore discrepancy bound Disc_(μ)(DISJ_(n)) ≥ 1/(2n + 1) (not globally tight over all distributions, since at n = 2 the exact minimum is 2/9 > 1/5); (ii) a note on general functions g relative to bullet 2; (iii) a weighted equality-sum protocol extending Corollary 3.3 of; and (iv) a partial remark on SINK_(m) ∘ XOR relative to bullet 4, crediting the equality-sum form to Chattopadhyay, Mande, and Sherif. All packaged Python and C verifiers check finite algebraic and combinatorial identities only (60/60 identical in Python and C; 18/18 independent checks with 5/5 mutations rejected).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_distributed-estimation-disj.pdf](Jung_2026_distributed-estimation-disj.pdf) | 124,697 | `9b80f8677cdbbc61acced8144af1986ba1dfaf44ff71c25b5b989d17429be9ed` | [Zenodo](https://zenodo.org/records/25595179/files/Jung_2026_distributed-estimation-disj.pdf?download=1) |
| distributed-estimation-disj-reproduction-1.0.0.zip | 155,623 | `1f6db1ab4673fc01f1e5ee1fe61e51cf4f1edc04f9ecbf9fd23582d4b6c2eb3e` | [Zenodo](https://zenodo.org/records/25595179/files/distributed-estimation-disj-reproduction-1.0.0.zip?download=1) |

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
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25595179](https://doi.org/10.5281/zenodo.25595179) |

## Cite

```bibtex
@misc{jung25595178,
  author = {Jung, Henry Chan},
  title = {An Ω(n/ε^(2/3)) Lower Bound for Distributed Estimation of Set-Disjointness via Balanced-Complement Tag Reduction},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25595179}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
