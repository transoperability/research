# Exact Piecewise-Quadratic Farkas Certificate and Complete Variance-Floor Closure on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25407179](https://doi.org/10.5281/zenodo.25407179) · [All versions: 10.5281/zenodo.25407178](https://doi.org/10.5281/zenodo.25407178) · [Zenodo record](https://zenodo.org/records/25407179)

**Keywords:** mean-MAD-variance, variance floor, Farkas certificate, bounded support, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ| ∈ (0, 2μ(1 − μ)], and variance v = Var(X) on [0, 1] (with L = μ and R = 1 − μ), the Cauchy–Schwarz floor v ≥ d² is tight whenever d ≤ min (L, R). When d > R (possible iff μ > 1/2), the kink-contact threshold v_(2pt)^(R)(μ, d) = R²d/(2R − d) lies strictly above d², leaving a narrow strip [d², v_(2pt)^(R)) outside the interior two-atom and interior–right parametrizations. We prove that this entire strip is strictly infeasible via an explicit piecewise-quadratic Farkas certificate η_(R)(y) = c₀ + c₁y + c₂|y|+y² ≥ 0 on [−L, R] satisfying 𝔼[η_(R)(Y)] = v − v_(2pt)^(R) < 0. By reflection X ↦ 1 − X, this establishes the exact bounded-support variance floor v_(min)(μ, d) = max {d², v_(2pt)^(L), v_(2pt)^(R)} and certifies that the kink-contact branch covers every feasible variance when d > R, completing the upper-envelope regime classification across the entire feasible (μ, d, v) polytope on [0, 1]. All identities, witnesses, reflection checks, and a negative control are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-piecewise-quadratic-farkas-certificate-complete-reproduction-1.0.0.zip |  | `e597022f2184a43fadd58413e42bdcbfe6c1c5243188a77069d0ed21b8d77671` | [Zenodo](https://zenodo.org/records/25407179/files/exact-piecewise-quadratic-farkas-certificate-complete-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-piecewise-quadratic-farkas-certificate-complete.pdf |  | `641530320a35ed55e201d0d8a99e31265dd206d53f1928d7a0b31d91ef0c5985` | [Zenodo](https://zenodo.org/records/25407179/files/Jung_2026_exact-piecewise-quadratic-farkas-certificate-complete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_high_d_farkas.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_high_d_farkas.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25407179](https://doi.org/10.5281/zenodo.25407179) |

## Cite

```bibtex
@misc{jung25407178,
  author = {Jung, Henry Chan},
  title = {Exact Piecewise-Quadratic Farkas Certificate and Complete Variance-Floor Closure on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25407179}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
