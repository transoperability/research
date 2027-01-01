# Exact All-Height Quadratic Asymptotic Constant limd→∞ Tmax(d)/d^2 = 1/2 via Height-4 Sidon-Reflection Apéry Sets, Strict Dominance over Height-2 for All d ≥ 9, and All-K Fixed-Drop Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-26 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25649198](https://doi.org/10.5281/zenodo.25649198) · [All versions: 10.5281/zenodo.25472165](https://doi.org/10.5281/zenodo.25472165) · [Zenodo record](https://zenodo.org/records/25649198)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, Sidon sets, height-4 Apery sets, exact asymptotic constant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work on the type-dimension excess t(S) − e(S) of a numerical semigroup S at fixed Apéry drop d = d_(m)(S) established the unconditional height-2 ceiling ⌊(d² − 4d + 1)/3⌋ and the universal all-height ceiling T_(max)(d) ≤ C(d − 1, 2), leaving open whether arbitrary-height Apéry sets remain trapped at 1/3 or surpass the height-2 barrier toward 1/2. We settle this open question completely, proving that height-4 Apéry sets surpass the 1/3 barrier and achieve the exact universal constant 1/2 across all four extremal functions. The core mechanism is reflection-duality cancellation: placing the reflection closure X = X_(L) ∪ (σ − X_(L)) of a translated Sidon set X_(L) (plus σ/2 when d is odd) at height 1 and its sumset X + X at height 2 creates a matched pair-sum center C^(*) = 6m + σ under which every background matched residue outside (X + X) ∪ (σ − (X + X)) cancels identically between minimal generators and pseudo-Frobenius elements, leaving the full quadratic sumset excess. For every integer d ≥ 7 and every integer K ≥ 0, our multiplicity height-4 family ℋ₄(d, K) achieves t(S) - e(S) = ⌊ (d^2 - 6d + 6)/(2) ⌋,strictly dominating the unconditional height-2 ceiling ⌊(d² − 4d + 1)/3⌋ for every integer d ≥ 9 (beginning at d = 9 with 16 > 15 and d = 10 with 23 > 20) and supporting unbounded embedding-dimension lifting (e(S) and t(S) growing strictly without bound as K → ∞, by exact +2 per step on the initial window 0 ≤ K < σ − 3M_(X) − 6 for even d and 0 ≤ K < σ/2 − 2M_(X) − 6 for odd d, and by +1 or +2 per step for all K ≥ 0) at fixed d and fixed excess t(S) − e(S). Scale-5 non-multiplicity variants ℋ₄^(nm)(B_(q), K) (even d = 2q + 6 ≥ 12) and ℋ₄^(nm, odd)(B_(q), K) (odd d = 2q + 7 ≥ 11) with m = μ(S) + 1 ∈ MinGen (S) achieve t(S) − e(S) = (d² − 12d + 34)/2 and (d² − 12d + 33)/2, respectively, for all K ≥ 0. Combining these lower bounds with T_(max)(d) ≤ C(d − 1, 2) pins down the exact universal limit_d→∞ T_max^non-mult, mingen(d)d^2 = _d→∞ T_max^non-mult(d)d^2 = _d→∞ T_max^mingen(d)d^2 = _d→∞ T_max(d)d^2 = (1)/(2). All constructions, Apéry closures, exact rational dominance inequalities, 15 concrete multiplicity and non-multiplicity instances in default mode (25 under --full), uniqueness-bound checks, and four negative trap tests are verified with a standalone zero-floating-point Python script.

Open question. Tightening the linear O(d) term between ⌊(d² − 6d + 6)/2⌋ and C(d − 1, 2) − 1: Theorem (in the paper) achieves (1)/(2) d^2 - 3d + O(1), whereas the universal ceiling of [cited in the paper] is (1)/(2) d^2 - (3)/(2) d + O(1), leaving a linear gap of (3)/(2) d + O(1) (arising from the d − 2 minimal generators in X and the q reflection pairs summing to σ). Can height-4 or higher-height constructions close the linear coefficient from −3d toward -(3)/(2) d?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| breaking-1-3-height-2-barrier-reproduction-1.0.5.zip | 274,349 | `a9761f87a56be4364edc9f5b82b978ee9289eb73ddcd442ed16794ed6798108c` | [Zenodo](https://zenodo.org/records/25649198/files/breaking-1-3-height-2-barrier-reproduction-1.0.5.zip?download=1) |
| [Jung_2026_breaking-1-3-height-2-barrier.pdf](Jung_2026_breaking-1-3-height-2-barrier.pdf) | 221,507 | `6acd46d569b16519acc0a6cb44d4baf715421759f6170f31e63c1561c1d17ad3` | [Zenodo](https://zenodo.org/records/25649198/files/Jung_2026_breaking-1-3-height-2-barrier.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `make_fig_exacthalf.py`, `verify_exacthalf.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exacthalf.py` (-ISB, -ISBO): `TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25649198](https://doi.org/10.5281/zenodo.25649198) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25570923](https://doi.org/10.5281/zenodo.25570923) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25557636](https://doi.org/10.5281/zenodo.25557636) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546496](https://doi.org/10.5281/zenodo.25546496) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509139](https://doi.org/10.5281/zenodo.25509139) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472166](https://doi.org/10.5281/zenodo.25472166) |

## Cite

```bibtex
@misc{jung25472165,
  author = {Jung, Henry Chan},
  title = {Exact All-Height Quadratic Asymptotic Constant limd→∞ Tmax(d)/d^2 = 1/2 via Height-4 Sidon-Reflection Apéry Sets, Strict Dominance over Height-2 for All d ≥ 9, and All-K Fixed-Drop Lifting},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25649198}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
