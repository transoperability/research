# Deterministic (1 - epsilon) * 58/125 Approximation for Maximum Pseudolinear and Rectilinear Crossing Numbers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25864628](https://doi.org/10.5281/zenodo.25864628) · [All versions: 10.5281/zenodo.25848941](https://doi.org/10.5281/zenodo.25848941) · [Zenodo record](https://zenodo.org/records/25864628)

**Keywords:** maximum crossing number, pseudolinear crossing number, rectilinear crossing number, convex drawing, oriented matroids, Goemans-Williamson, derandomization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present a three-tier deterministic polynomial-time hierarchy of convex-drawing approximation algorithms for the maximum pseudolinear crossing number max pcr(G) (and simultaneously max rcr(G) and max ccr(G), where max ccr(G) ≤ max rcr(G) ≤ max pcr(G)) on all simple unweighted graphs G. Building on Bald’s deterministic polynomial-time 11/25 = 0.44 algorithm, whose proof gives up to (7)/(15)α_GW + (1)/(30)-ε ≈ 0.4433 (arXiv:2612.47140v1), we prove four structural ingredients: (i) a 5-point oriented matroid star-edge exclusion inequality giving the degree-weighted hub-crossing bound ∑_(u ∈ U_(h))deg_(F)(u) cr_(D)(hu, F) ≤ 2C(p, 2) − ∑_(v ∈ V(F))C(deg_(F)(v), 2) < p²; (ii) exact uncut-hub complementarity replacing Bald’s -(1)/(12)u^2 loss by -(1)/(12)max(0,u-x)^2; (iii) a zero-loss threshold reduction for arbitrary hub profiles together with an s-elimination identity yielding exact monotonicity in both the cap κ and the cut M; and (iv) five certified positive-slope affine minorants of g()=(1)/(π)(1-2) coupled with 2-core and 3-core peeling (with explicit triangle contraction of odd cycles). Together with exact O(n) handling of sparse finite-edge graphs (m < m₀ with n ≫ m) and deterministic derandomization of signed Max-2-LIN(2) via linearized pessimistic estimators composed with 4-block circular ordering, this yields for every ε > 0 deterministic worst-case ratios (1 − ε)β with β ∈ {5/11, 91/200} (Tier 1), β ∈ {23/50, 6/13} (Tier 2), and β ∈ {463/1000, 58/125 = 0.464} (Tier 3). All combinatorial and box-certification inequalities are checked in exact integer arithmetic by verify_convex_crossing_approx.py.

Open question. Breaking 0.476 toward 1/2. In the zero-hub regime (x = y = z = 0), the exact Goemans–Williamson curve reaches 0.475928 near M/p ≈ 0.948. Can combining 2-cut GW with a 3-arc Max-3-Cut SDP or stronger near-bipartite SDP rounding push deterministic convex drawings above 0.48 or toward 1/2?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| deterministic-58-125-approximation-maximum-pseudolinear-reproduction-1.0.3.zip | 203,356 | `5a6609dd4cfef0b158465a591128a0786add68a5d8535954c388bd568391e34e` | [Zenodo](https://zenodo.org/records/25864628/files/deterministic-58-125-approximation-maximum-pseudolinear-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_deterministic-58-125-approximation-maximum-pseudolinear.pdf](Jung_2026_deterministic-58-125-approximation-maximum-pseudolinear.pdf) | 181,418 | `db2c0f45c0727b8c44b818123d5f8f3c2b043e5a9d17d9bc1289c330a110eeae` | [Zenodo](https://zenodo.org/records/25864628/files/Jung_2026_deterministic-58-125-approximation-maximum-pseudolinear.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_convex_crossing_approx.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_convex_crossing_approx.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25864628](https://doi.org/10.5281/zenodo.25864628) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25848942](https://doi.org/10.5281/zenodo.25848942) |

## Cite

```bibtex
@misc{jung25848941,
  author = {Jung, Henry Chan},
  title = {Deterministic (1 - epsilon) * 58/125 Approximation for Maximum Pseudolinear and Rectilinear Crossing Numbers},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25864628}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
