# Soft rounding raises the Brown–Spencer lower bound for the Gale–Berlekamp switching game

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-24 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25601734](https://doi.org/10.5281/zenodo.25601734) · [All versions: 10.5281/zenodo.24748766](https://doi.org/10.5281/zenodo.24748766) · [Zenodo record](https://zenodo.org/records/25601734) · [한국어](README_KO.md)

**Keywords:** Gale--Berlekamp switching game, unbalancing lights, sign matrices, randomized rounding, Stein's method, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an n × n sign matrix A let G(A) = max_(x, y ∈ {±1}^(n))x^(⊤)Ay and G_(n) = min_(A)G(A). Brown and Spencer showed in 1971 that G_n≥(√(2/π)-o(1)) n^3/2, and this constant √(2/π)=0.79788… is the lower bound restated in the recent works listed. We prove that for every n ≥ 4000 and every sign matrix A, G(A)≥(0.8036158195-50/ n) n^3/2, and that liminf_(n → ∞)G_(n)/n^(3/2) ≥ 0.8036158526. The proof keeps the random row switches of Brown and Spencer, chooses the column switches by independent rounding with clipped linear means instead of signs, and then lets the rows respond. A normal approximation that is uniform in the matrix, joint convexity of ψ(a, s) = 𝔼|a + sZ|, and a Hermite bound on the fluctuation of the conditional variance give the constant ψ(μ(t), σ(t)) for a clipping threshold t. Matrices with strongly correlated columns are handled separately with Sheppard’s formula. The numerical constants are certified by rational interval arithmetic, and selected algebraic steps and integer comparisons are checked in Lean 4; Monte Carlo runs on particular boards are reported as observations and are not used in the proof. The asymptotic gap [0.8036, 1] remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mathematica-berlekamp-asymptotic-lower-bound.pdf |  | `eea05fafb4d6a4b19c0d1f42c43bc48818d3bcb0bb0af5f40b4688636bc2166a` | [Zenodo](https://zenodo.org/records/25601734/files/Jung_2026_mathematica-berlekamp-asymptotic-lower-bound.pdf?download=1) |
| mathematica-berlekamp-asymptotic-lower-bound-reproduction-1.0.4.zip |  | `9a4f9bedb1c2fdf84f1ca56e7cb4800d739cd46e05a0742589d88627ed6fd080` | [Zenodo](https://zenodo.org/records/25601734/files/mathematica-berlekamp-asymptotic-lower-bound-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `inputs`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BerlekampAsymptoticLower.lean`: `'BerlekampAsymptoticLower.rate_c_eff_lt_50_n4000' does not depend on any axioms`
- `observe_soft_rounding.py` (-IB, -IBO): `mc random 256: one-step 0.9510 (se 0.0028) after one column response 1.1068  trials=200`
- `verify_berlekamp_finite_asymptotic_v2.py` (-IB, -IBO): `BERLEKAMP_V2_PASS checks=17 fails=0 c_hi=49.67780 err3_hi=4.9909 err4_hi=32.6870 n_cross=76125625`
- `verify_berlekamp_lb_20261202.py` (-IB, -IBO): `BERLEKAMP_LB_PASS checks=7 fails=0 bs71_hi=0.7978845608 psi_opt_lo=0.8036158526 gain_lo=+0.0057312918 c_eff_hi=49.6778 p`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25601734](https://doi.org/10.5281/zenodo.25601734) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25546749](https://doi.org/10.5281/zenodo.25546749) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25525325](https://doi.org/10.5281/zenodo.25525325) |

## Cite

```bibtex
@misc{jung24748766,
  author = {Jung, Henry Chan},
  title = {Soft rounding raises the Brown–Spencer lower bound for the Gale–Berlekamp switching game},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25601734}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
