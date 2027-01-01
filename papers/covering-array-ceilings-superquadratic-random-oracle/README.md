# Covering-Array Ceilings for Superquadratic Random-Oracle Quantum Speedups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25856644](https://doi.org/10.5281/zenodo.25856644) · [All versions: 10.5281/zenodo.25814198](https://doi.org/10.5281/zenodo.25814198) · [Zenodo record](https://zenodo.org/records/25856644)

**Keywords:** quantum query complexity, random oracle model, covering arrays, dual adversary method, binomial moments, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Andrew M. Childs and Amin Shiraz Gilani (arXiv:2612.41299v1, 2026) proved a superquadratic average-case quantum speedup Ω(T^(2 + δ)) in the random oracle model via recursively composed OR_(n)(1_(C)) gates, noting an unverified estimate δ = 4 × 10⁻⁵ from GPT Astra 6.3. We do not resolve the global optimal simulation exponent (their Open Question 1); instead, we perform an engine-internal adjudication of the Lemma 3.3 plus Lemmas 3.6–3.7 bounding framework. First, Cauchy–Schwarz balancing of Lemma 3.3’s dual adversary vectors minimizes (a² + b²)(4/a² + E/b²) at (2+√(E))^2, halving the floor from 8 to 4 and dropping ℓ_(min) from 12 to 6, alongside exact uniform binomial moments 𝔼_(d ≥ 1)[(m − 2d)²/d] = 277/105, 79304/26775, 12185/4158 at m = 6, 8, 10. Second, using the Katona–Kleitman–Spencer covering-array bound (k ≤ C(N − 1, ⌈N/2⌉) for strength-2 binary covering arrays), an exhaustive finite scan plus analytic tail forces δ < 2.5 × 10⁻⁵ (CS-balanced, supremum bound 2.4904 × 10⁻⁵ at t = 8, M = 1,152) and δ < 2 × 10⁻⁶ (unoptimized, supremum bound 1.0233 × 10⁻⁶ at t = 13, M = 40,960) conservatively inside this engine, ruling out δ = 4 × 10⁻⁵ there. Third, Rao’s bound excludes exact orthogonal arrays for all ℓ ≥ 6, m ≥ ℓ inside this engine. Fourth, exact rational Chernoff certificates at (ℓ, m, M) = (9,600,000, 41,400) certify δ_(CS) ≥ 6.89 × 10⁻⁷. Fifth, explicit finite-block (m = 6) dual solutions have average costs AND₆ = 1517/630 and ALL-EQUAL₆ = 1507/310, and satisfy the mismatch identity d₀₁ − d₁₀ = wt(y) − m/2. Standalone verification reproduces every reported check identically under -I -B and -O -I -B and rejects all four negative controls.

Open question. Open: (1) Can replacing the outer OR_(n) gate (or proving an adaptive classical sensitivity shift (ℓ + c)/(2ln 2) with c ≥ 1) lift the certified random-oracle exponent past 4 × 10⁻⁵? (2) Does the optimal average-case dual adversary SDP cost of approximate constant-weight codes approach 4 as m → ∞ with M/m → 0, or can asymmetric codebooks beat 4? Start here: Run python3 -I -B verify_random_oracle_ceiling.py in the top-level directory to reproduce all rows in Table (in the paper).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| covering-array-ceilings-superquadratic-random-oracle-reproduction-1.0.1.zip | 169,954 | `80a9a3c8241f56be265b2d1759cf0170a86d37269b6e66eb99bae03d85b3cdbe` | [Zenodo](https://zenodo.org/records/25856644/files/covering-array-ceilings-superquadratic-random-oracle-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_covering-array-ceilings-superquadratic-random-oracle.pdf](Jung_2026_covering-array-ceilings-superquadratic-random-oracle.pdf) | 151,636 | `984e82a25b77304de07643cb42b8f014a4a342ac6bdb38297687f7b31d31b39a` | [Zenodo](https://zenodo.org/records/25856644/files/Jung_2026_covering-array-ceilings-superquadratic-random-oracle.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify_random_oracle_ceiling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_random_oracle_ceiling.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25856644](https://doi.org/10.5281/zenodo.25856644) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25814199](https://doi.org/10.5281/zenodo.25814199) |

## Cite

```bibtex
@misc{jung25814198,
  author = {Jung, Henry Chan},
  title = {Covering-Array Ceilings for Superquadratic Random-Oracle Quantum Speedups},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856644}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
