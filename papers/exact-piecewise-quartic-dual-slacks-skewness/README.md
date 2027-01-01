# Exact Piecewise-Quartic Dual Slacks and Skewness-Constrained Fourth-Moment Maximality on the Asymmetric Three-Point Branch

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466692](https://doi.org/10.5281/zenodo.25466692) · [All versions: 10.5281/zenodo.25466691](https://doi.org/10.5281/zenodo.25466691) · [Zenodo record](https://zenodo.org/records/25466692)

**Keywords:** moment problem, fourth moment, kurtosis, skewness, Hermite duality, Chebyshev-Markov slack, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On the bounded zero-mean four-moment fiber 𝒫(M, d, v, γ) of random variables X supported on [−M, M] (M > 0) with fixed mean absolute deviation d = 𝔼[|X|], variance v = 𝔼[X²], and signed third moment γ = 𝔼[X³], global fourth-moment bounds are unattainable once |γ| > γ_(crit)(M, d, v). We derive the exact closed-form piecewise-quartic dual slack Ψ₄(t) − t⁴ for the asymmetric three-point law Y = {−a: p₁, x: p₂, M: p₃} (0 < a < x < M) in terms of D(M, a, x):= 2a² − M(x − a). Whenever D ≠ 0, the Hermite dual parameter simplifies by cancelling (a + x) identically to r(M, a, x) = a²(2M + x + 3a)/D, factoring Ψ₄(t) − t⁴ = (M − t)(t − x)²(t + r) for t ≥ 0 and (u − a)²(−u² + Cu + B) for t = −u ≤ 0, with B = Mx²(2M + x + 3a)/D and C = r − M − 2x − 2a. Using concavity of −u² + Cu + B, we give an elementary one-line proof that Ψ₄(t) ≥ t⁴ holds globally on [−M, M] if and only if D > 0. Combined with the singleton moment-fiber slack at D = 0 and an explicit four-atom perturbation at D < 0, Y maximizes 𝔼[X⁴] (and kurtosis 𝔼[X⁴]/v²) over 𝒫(M, d, v, γ) if and only if D ≥ 0. At (M,a,x)=(1,(3)/(10),(49)/(100)) (D=-(1)/(100)<0), we exhibit an exact same-moment four-atom competitor increasing 𝔼[X⁴] by (164332443987)/(298100000000000)>0 while _4(0)=-(7325451)/(1000000)<0. All identities and witnesses are verified in pure exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-piecewise-quartic-dual-slacks-skewness-reproduction-1.0.0.zip |  | `210517068a8372a8d63e97505a75e039381385aaf7a879a14c7383904f1644f6` | [Zenodo](https://zenodo.org/records/25466692/files/exact-piecewise-quartic-dual-slacks-skewness-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-piecewise-quartic-dual-slacks-skewness.pdf |  | `cd01f283c4057ba882586a75c69192ccf3a7dfa7f58c88a726b7017f86e598c6` | [Zenodo](https://zenodo.org/records/25466692/files/Jung_2026_exact-piecewise-quartic-dual-slacks-skewness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_fiber.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_fiber.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466692](https://doi.org/10.5281/zenodo.25466692) |

## Cite

```bibtex
@misc{jung25466691,
  author = {Jung, Henry Chan},
  title = {Exact Piecewise-Quartic Dual Slacks and Skewness-Constrained Fourth-Moment Maximality on the Asymmetric Three-Point Branch},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466692}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
