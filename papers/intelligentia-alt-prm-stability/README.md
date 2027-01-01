# Half-angle and Jury identities for alternating predictive regret matching+

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-15 · Preprint · 17 pages

[Version DOI: 10.5281/zenodo.25243257](https://doi.org/10.5281/zenodo.25243257) · [All versions: 10.5281/zenodo.24704762](https://doi.org/10.5281/zenodo.24704762) · [Zenodo record](https://zenodo.org/records/25243257) · [한국어](README_KO.md)

**Keywords:** predictive regret matching, alternating self-play, Jury criterion, unit-circle roots, zero-sum games, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the alternating predictive regret matching+ update studied by Nguyen, Anagnostides, Zhang, and Sandholm [NAZS, Proposition 6.1 and §9.1], the fixed-support characteristic cubic has a positive half-angle residual for every positive prediction multiplier λ and half-angle param- eter. Writing k = 1 + 2λ and µ∗= 4/k2, the cubic is Schur stable on the real parameter interval 0 < µ < µ∗. At the flip gain µ∗, the sum of the outer coefficients of the reduced Jury row is (2 + 8λ)/k4 > 0, and the cubic factors as (z + 1)(z2 + dz + a0) with d = (1 −4λ −8λ2)/k2 and a0 = 4λ2/k2. For every λ > 0, both roots of the quadratic factor lie strictly inside the open unit disk, transitioning across λ = ( √ 2−1)/4 from two distinct negative real roots to a negative double root and then to a nonreal conjugate pair, while −1 is a simple root with Pz(−1) = 8λ/k > 0 and crossing derivative dz/dµ = −k3/(8λ) < 0 (excluding the degenerate λ = 0 case). The Lean 4 kernel checks the cleared integer identities and
Open question. Whether a multiplier λ > 1/2 and a finite two-player zero-sum game yield a trajectory from uniform play and zero shifted regrets for which the current-profile gap D(x(t), y(t)) fails to tend to zero remains open; convergence of the paired strategies to a single Nash equilibrium and bounded external regret are separate questions left outside this paper. Start from: verification/verify_threshold_cubic.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_alt-prm-stability.pdf](Jung_2026_alt-prm-stability.pdf) | 169,101 | `md5:1ad8df3378e01ca0cbe47cadca1e3eb4` | [Zenodo](https://zenodo.org/records/25243257/files/Jung_2026_alt-prm-stability.pdf?download=1) |
| alt-prm-stability-reproduction-1.0.4.zip | 202,511 | `md5:69b657224a0ebc3b8ff5f6c56a6c74a1` | [Zenodo](https://zenodo.org/records/25243257/files/alt-prm-stability-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-15 | [10.5281/zenodo.25243257](https://doi.org/10.5281/zenodo.25243257) |
| 1.0.3 | 2026-12-08 | [10.5281/zenodo.24976494](https://doi.org/10.5281/zenodo.24976494) |
| 1.0.2 | 2026-12-08 | [10.5281/zenodo.24942461](https://doi.org/10.5281/zenodo.24942461) |
| 1.0.1 | 2026-12-05 | [10.5281/zenodo.24836785](https://doi.org/10.5281/zenodo.24836785) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24704763](https://doi.org/10.5281/zenodo.24704763) |

## Cite

```bibtex
@misc{jung24704762,
  author = {Jung, Henry Chan},
  title = {Half-angle and Jury identities for alternating predictive regret matching+},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25243257}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
