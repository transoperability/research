# Universal Even-Moment Lower Envelope on Asymmetric Supports [-L, M]: Exact Piecewise-Polynomial Duality, C1 Curvature Doubling, and the High-Density Variance Floor

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25469410](https://doi.org/10.5281/zenodo.25469410) · [All versions: 10.5281/zenodo.25469409](https://doi.org/10.5281/zenodo.25469409) · [Zenodo record](https://zenodo.org/records/25469410)

**Keywords:** moment problem, asymmetric support, even moments, sixth moment, piecewise-polynomial duality, phase transition, curvature doubling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let 0 < L < M, 0 < d < d_harm(L,M):= (2LM)/(L+M), and let 𝒫(L, M, d, v) denote the class of Borel probability measures μ supported on [−L, M] satisfying 𝔼_(μ)[X] = 0, 𝔼_(μ)[|X|] = d, and 𝔼_(μ)[X²] = v. We determine the exact global minimum K_(2k)^(min)(L, M, d, v):= inf_(μ ∈ 𝒫(L, M, d, v))𝔼_(μ)[X^(2k)] simultaneously for every integer k ≥ 2 and every feasible variance v, together with the unique extremal laws and explicit piecewise-polynomial dual certificates. Two regimes emerge depending on the location of d relative to the tighter cutoff L. When 0 < d < L, the feasible variance interval is [d², v_(hi)] with v_hi = (d(L+M))/(2): on [d², Ld] the unique minimizer is the symmetric three-point law on {−v/d, 0, v/d} giving K_(2k)^(min) = v^(2k − 1)/d^(2k − 2), while on [Ld, v_(hi)] it pins at the tighter boundary −L with support {−L, 0, r}, r = (2v)/(d) - L, giving K_2k^min = (d)/(2)(L^2k-1 + r^2k-1). At v = Ld, every order k ≥ 2 undergoes a universal C¹ phase transition whose second derivative jumps by the exact factor 2. When L ≤ d < d_(harm)(L, M), Cauchy–Schwarz on the half-lines forces a strictly elevated variance floor v_sat = (L^2 d)/(2L - d) = d^2 + (d(d-L)^2)/(2L-d): the class 𝒫(L, M, d, v) is empty on [d², v_(sat)), and on [v_(sat), v_(hi)] the pinned three-point law is uniquely optimal across all k ≥ 2. Every identity, dual slack factorization, and phase-transition law is certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-even-moment-lower-envelope-asymmetric-reproduction-1.0.0.zip |  | `a30d85b2fe538695bd6e2fa73f8ddcf3695a4352d02975851f46000359a7a363` | [Zenodo](https://zenodo.org/records/25469410/files/universal-even-moment-lower-envelope-asymmetric-reproduction-1.0.0.zip?download=1) |
| Jung_2026_universal-even-moment-lower-envelope-asymmetric.pdf |  | `f81163ecd3b40ae67e44fa81583fcdcb99b2d20d9a4443982fd07290c5f7995f` | [Zenodo](https://zenodo.org/records/25469410/files/Jung_2026_universal-even-moment-lower-envelope-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_universal_even_lower.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_universal_even_lower.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469410](https://doi.org/10.5281/zenodo.25469410) |

## Cite

```bibtex
@misc{jung25469409,
  author = {Jung, Henry Chan},
  title = {Universal Even-Moment Lower Envelope on Asymmetric Supports [-L, M]: Exact Piecewise-Polynomial Duality, C1 Curvature Doubling, and the High-Density Variance Floor},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469410}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
