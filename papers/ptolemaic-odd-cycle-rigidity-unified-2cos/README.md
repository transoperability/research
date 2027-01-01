# Ptolemaic Odd-Cycle Rigidity and the Universal Parallelotope Escape

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25719011](https://doi.org/10.5281/zenodo.25719011) · [All versions: 10.5281/zenodo.25404733](https://doi.org/10.5281/zenodo.25404733) · [Zenodo record](https://zenodo.org/records/25719011)

**Keywords:** projection areas, Ptolemaic metric, Lorentzian matrix, ellipsoid, parallelotope, zonotope, odd cycle, Perron-Frobenius, B2AGI, Transoperability, Theory of Transoperability, ToT, Perron--Frobenius

## Abstract

For every odd integer n = 2k + 1 ≥ 5, consider the diagonally scale-invariant odd-cycle ratio T_i^(n)(P):= E_i (_s=2^k D_i+s) / (_r=0^k-1 D_i-r) of a hollow nonnegative symmetric matrix P = (P_(ij)), where E_(i) = P_(i, i + 1) and D_(i) = P_(i, i + k) (indices modulo n). Companion work on the complementary (n − 2)-volume projection matrix established min_(i)T_(i)^((n)) ≤ 2cos (π/n) for codimension-two bodies and min_(i)T_(i)^((n)) ≤ 2 for flat bodies and metrics, while exhibiting a single 5-dimensional parallelotope exceeding 2cos (π/5). For the 2-dimensional projection-area matrix P_(ij)(K):= Area (π_(ij)(K)) studied here, the rank-two bivector class consists of two-dimensional convex bodies (dim K = 2), and metrics obey min_(i)T_(i)^((n))(P) ≤ 2. Here we uncover the unifying structural principle behind the 2cos (π/n) barrier and prove that parallelotopes shatter it in every odd dimension. First, using only Ptolemy’s four-point inequality and the Perron–Frobenius eigenvector of a k × k path-with-loop adjacency matrix, we prove in ten lines that every Ptolemaic matrix P ∈ 𝒫_(n)^(Ptol) satisfies min_(i)T_(i)^((n))(P) ≤ 2cos (π/n), with equality if and only if P = DR_(n)D for the regular n-gon chord matrix R_(n). Second, via the Minkowski light-cone factorization and the Veronese rank-one embedding X_(i) = u_(i)u_(i)^(T) ∈ Sym_(n)(ℝ), we show that every hollow Lorentzian-squared matrix H^(∘1/2) (H ∈ ℒ_(n)⁺⁺) and the projection-area matrix P(E) of every ellipsoid E ⊂ ℝ^(n) of arbitrary dimension 2 ≤ dim E ≤ n with P_(i, i + k)(E) > 0 lie in 𝒫_(n)^(Ptol), obeying min_(i)T_(i)^((n))(P(E)) ≤ 2cos (π/n) with equality if and only if dim E = 2 and P(E) = DR_(n)D, and strict inequality whenever dim E ≥ 3 (rank-two rigidity); squaring immediately determines the exact Lorentzian maximum max_(H ∈ ℒ_(n)⁺⁺)min_(i)T_(i)^((n))(H) = 4cos²(π/n), attained uniquely up to positive diagonal congruence by R_(n)^(∘2). Third, we construct an explicit nonsingular family of full-dimensional n-parallelotopes Z_(n)(ε) ⊂ ℝ^(n) for all k ≥ 2 whose invariant converges to 2 - (2)/(k(k+1)) > 2(π/n) and admits an exact rational closed form at ε = 1/(100k²) strictly exceeding 2cos (π/n) for every k ≥ 2, certifying that n-parallelotopes universally escape the Ptolemaic, ellipsoidal, and Lorentzian-squared cones in every odd dimension. All finite rational witnesses, exact Veronese identities, and inertia signatures are independently certified in pure rational arithmetic. Keywords: projection areas, Ptolemaic metric, Lorentzian matrix, ellipsoid, parallelotope, zonotope, odd cycle, Perron–Frobenius, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Exact parallelotope and zonotope supremum. For n = 5, Remark 5.2 of [cited in the paper] attains 17779/10659 ≈ 1.66798 > 5/3, slightly above the Gini limit 5/3 of Theorem (in the paper). What is the exact supremum of min_(i)T_(i)^((n))(P(Z)) over all n-dimensional parallelotopes (and over all n-dimensional zonotopes)? In particular, is it strictly below 2 for every n = 2k + 1, or can general zonotopes approach 2?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ptolemaic-odd-cycle-rigidity-unified-2cos-reproduction-1.0.4.zip |  | `5d19db39afcaa57350dc23db6c1024590ae8e5829d1563fb46a763a8162819e7` | [Zenodo](https://zenodo.org/records/25719011/files/ptolemaic-odd-cycle-rigidity-unified-2cos-reproduction-1.0.4.zip?download=1) |
| Jung_2026_ptolemaic-odd-cycle-rigidity-unified-2cos.pdf |  | `b97405ecbd20329d3fd331e549f5364f7c70be205051d502606b1fffe8cf72cc` | [Zenodo](https://zenodo.org/records/25719011/files/Jung_2026_ptolemaic-odd-cycle-rigidity-unified-2cos.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ptolemy_rigidity.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25719011](https://doi.org/10.5281/zenodo.25719011) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25674056](https://doi.org/10.5281/zenodo.25674056) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546543](https://doi.org/10.5281/zenodo.25546543) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510320](https://doi.org/10.5281/zenodo.25510320) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404734](https://doi.org/10.5281/zenodo.25404734) |

## Cite

```bibtex
@misc{jung25404733,
  author = {Jung, Henry Chan},
  title = {Ptolemaic Odd-Cycle Rigidity and the Universal Parallelotope Escape},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25719011}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
