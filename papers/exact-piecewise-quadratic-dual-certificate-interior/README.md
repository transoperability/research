# Exact Piecewise-Quadratic Dual Certificate for the Interior Two-Atom Envelope on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25406155](https://doi.org/10.5281/zenodo.25406155) · [All versions: 10.5281/zenodo.25406154](https://doi.org/10.5281/zenodo.25406154) · [Zenodo record](https://zenodo.org/records/25406155)

**Keywords:** Markov moment problem, mean-MAD-variance, third central moment, dual polynomial multiplier, two-atom law, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Between the Cauchy–Schwarz variance floor v = d² and the p_(R) = 0 boundary curve v_(edge)(d) of the interior–right three-point family, the global upper third-central-moment envelope on [0, 1] under fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ| > 0, and variance v = Var(X) > 0 is attained by the interior two-atom law {μ − a, μ + b} (0 < a < μ, 0 < b < 1 − μ, b > a) with ab = v, a + b = 2v/d, and μ_3^2pt = 2v√(v^2/d^2 - v). We supply the missing exact piecewise-quadratic dual certificate ϕ_(2pt)(y) = c₀ + c₁y + c₂|y|+c₃y² whose slack factors identically as S_2pt(y) = φ_2pt(y) - y^3 = cases (y - b)^2(r_+ - y), & y ∈ [0, R],[2pt] (y + a)^2(r_- - y), & y ∈ [-L, 0], cases r_+ = (2a^2)/(b-a), r_- = (2b^2)/(b-a),with L = μ, R = 1 − μ. Nonnegativity holds on [−L, R] if and only if r₊ ≥ R, equivalently a ≥ R(t − 1)/2 (t = b/a > 1), joining identically to the interior–right dual ϕ_(ir) at r₊ = R. Moreover, when μ > 1/3 andd ≥ {2}{3}(1-μ), r₊ ≥ R persists all the way to b = R, explaining why the interior two-atom law joins directly to the kink-contact branch without entering ϕ_(ir). All identities, four exact rational witnesses, one negative control, and the Cauchy–Schwarz floor are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-piecewise-quadratic-dual-certificate-interior.pdf |  | `32ed7ac83b130fda348e254bbf3a8264eff4fc839e2a78c576c29e363a75a7cd` | [Zenodo](https://zenodo.org/records/25406155/files/Jung_2026_exact-piecewise-quadratic-dual-certificate-interior.pdf?download=1) |
| exact-piecewise-quadratic-dual-certificate-interior-reproduction-1.0.0.zip |  | `3695b469379506529c0b7861e8cacd334dcadc789eaa8e4f720ab17c240f4e4f` | [Zenodo](https://zenodo.org/records/25406155/files/exact-piecewise-quadratic-dual-certificate-interior-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_interior_2pt_dual.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_interior_2pt_dual.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406155](https://doi.org/10.5281/zenodo.25406155) |

## Cite

```bibtex
@misc{jung25406154,
  author = {Jung, Henry Chan},
  title = {Exact Piecewise-Quadratic Dual Certificate for the Interior Two-Atom Envelope on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406155}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
