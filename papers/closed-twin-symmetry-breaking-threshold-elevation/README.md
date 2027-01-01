# Closed-Twin Symmetry Breaking and Threshold Elevation in Seven-Vertex Combinatorial Threshold-Linear Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25301299](https://doi.org/10.5281/zenodo.25301299) · [All versions: 10.5281/zenodo.25301298](https://doi.org/10.5281/zenodo.25301298) · [Zenodo record](https://zenodo.org/records/25301299)

**Keywords:** combinatorial threshold-linear networks, closed-twin lift, symmetry breaking, Hurwitz stability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work on six-vertex combinatorial threshold-linear networks (CTLNs) under uniform external drive θ = θ₀1 identified three nonisomorphic noncliques M₁, M₂, M₃ admitting linearly asymptotically stable full-support equilibria, proved that M₁ and M₂ share an identical characteristic polynomial det (zI + A) and identical stability threshold q^(*)(M₁) = q^(*)(M₂) = 1 + u_(*) ∈ (29/25, 7/6), and left open how twin-vertex lifting to n = 7 alters stability and threshold bounds. We resolve the n = 6 → 7 twin-cloning problem completely under uniform drive. First, we prove a universal open- versus closed-twin dichotomy (): every open-twin lift G^(open)(k) introduces an exact eigenvalue ε(1 + u) > 0 in the full-support Jacobian and is unconditionally unstable for all graphs, vertices k, and legal parameters (u, t), whereas every closed-twin lift G^(closed)(k) forces x_(k) = x_(n), factors (z + 1) out of det (zI + A), reduces the equilibrium Cramer numerators to column-k-doubled n × n determinants, and preserves all Cramer numerators identically whenever column k of the missing-arc matrix N is zero. Second, we prove an exact isospectral symmetry breaking between M₁ and M₂ at k = 0 (): M₁^(closed)(0) admits no linearly stable full-support equilibrium for any legal (u, t) (partitioned analytically into u ∈ (0, 6/5], u ∈ [6/5, 8/5], and u ≥ 8/5 via shifted exact polynomials), whereas M₂^(closed)(0) preserves all six Cramer numerators and breaks the 7/6 barrier, achieving stability at (u, t) = (137/500, 10⁵) with q = 127, 400/100, 001 > 1.27 and bracketing u_(*)^(twin)(M₂, 0) ∈ (137/500, 11/40). Third, we establish a bounded-t stability island on M₃^(closed)(1) (): it is stable at (1/20, 40), (1/100, 100), and (1/100, 200) but loses Hurwitz stability (Δ₆ < 0) for large t, with t_(max)(1/100) ∈ (201.9135, 201.9226). All polynomial identities, positive witnesses, and negative controls are verified in exact rational arithmetic by a standalone pure-stdlib Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_closed-twin-symmetry-breaking-threshold-elevation.pdf](Jung_2026_closed-twin-symmetry-breaking-threshold-elevation.pdf) | 110,458 | `8f19abb3615e06689df0ea76ec262f095d52c661eb8f05b2cff67d0b64704a93` | [Zenodo](https://zenodo.org/records/25301299/files/Jung_2026_closed-twin-symmetry-breaking-threshold-elevation.pdf?download=1) |
| closed-twin-symmetry-breaking-threshold-elevation-reproduction-1.0.0.zip | 119,308 | `c20d560a9662460a91bfeec2d232aec9be8be17c67a61dd009850c796e4268bd` | [Zenodo](https://zenodo.org/records/25301299/files/closed-twin-symmetry-breaking-threshold-elevation-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CTLN_CLOSED_TWIN_PASS pos_controls=3 neg_controls=3 q_26=126000/100001 q_274=127400/100001 failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301299](https://doi.org/10.5281/zenodo.25301299) |

## Cite

```bibtex
@misc{jung25301298,
  author = {Jung, Henry Chan},
  title = {Closed-Twin Symmetry Breaking and Threshold Elevation in Seven-Vertex Combinatorial Threshold-Linear Networks},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25301299}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
