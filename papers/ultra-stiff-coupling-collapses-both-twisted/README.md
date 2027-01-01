# Ultra-Stiff Coupling Collapses Both Twisted Seam Families in C12 Large-Grid 3D Morse Perfection

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25869837](https://doi.org/10.5281/zenodo.25869837) · [All versions: 10.5281/zenodo.25509302](https://doi.org/10.5281/zenodo.25509302) · [Zenodo record](https://zenodo.org/records/25869837)

**Keywords:** 3D mapping torus, C12 fiber, ultra-stiff coupling, phase diagram, half-twist, point inversion, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, Davis--Kahan certification

## Abstract

Does the half-twist dominance observed at stiff vertical coupling w_(z, base) = 10⁵ persist into the ultra-stiff coupling regime w_(z, base) = 10⁶ on large C₁₂ mapping tori? Across the three perturbed grids (6, 4), (7, 3), (7, 4) (873 nonconstant modes total), prior analyses established point-inversion dominance at w_(z, base) = 10⁴ (14 > 12 > 9) and half-twist dominance at w_(z, base) = 10⁵ (14 > 12 > 8). Extending the single-parameter sweep to w_(z, base) = 10⁶ reveals a non-monotonic three-phase transition: after an exploratory three-way tie (12 = 12 = 12) at w_(z, base) ∈ {13,000, 14,000} and a half-twist peak of 14 at the sampled points 3 × 10⁴, 5 × 10⁴, and 10⁵, the certified witness counts of both twisted seam families collapse numerically to 4/873 (0.46%) at w_(z, base) = 10⁶—half-twist [0, 2, 2] and point inversion [1, 1, 2], against 14 and 8 certified at 10⁵—while the untwisted torus keeps 12/873 certified witnesses ([4, 4, 4], 1.37%); an exploratory all-mode sweep finds no further perfect modes at 10⁶, so these certified lower bounds are also the exact totals numerically, pending an upper-bound certificate. Extending the exploratory sweep further shows that the 10⁶ drop is a local dip rather than an asymptotic state: after its peak, half-twist first falls below 12 in (10⁵, 1.5 × 10⁵] (sampled values), and the counts rebound to 12/8/6 at 2 × 10⁶ and 12/8/3 at 10⁷. All 20 witnesses at w_(z, base) = 10⁶ pass pure-integer scaled LDL^(⊤) inertia brackets with Neumann/Weyl residual bounds, exact Davis–Kahan inequalities, and 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both v and −v in dual-mode pathlib-only replay (evidence/verify.py).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ultra-stiff-coupling-collapses-both-twisted.pdf](Jung_2026_ultra-stiff-coupling-collapses-both-twisted.pdf) | 120,593 | `cbdd44fa8c163bffc9bfd4a306eae11719ce2ba955194eb93e5534a24b7b8217` | [Zenodo](https://zenodo.org/records/25869837/files/Jung_2026_ultra-stiff-coupling-collapses-both-twisted.pdf?download=1) |
| ultra-stiff-coupling-collapses-both-twisted-reproduction-1.0.4.zip | 225,012 | `796e768861b1bab7a15d226245f1e348b06702038a95c01d2ef1e262ebc56c1e` | [Zenodo](https://zenodo.org/records/25869837/files/ultra-stiff-coupling-collapses-both-twisted-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-ultra-stiff-collapse-1.0.4.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `exploratory_sweep.py` (-IB, -IBO): `wz=10000000 | untwisted=12 [4, 4, 4] | half_twist=8 [4, 2, 2] | point_inv=3 [0, 2, 1]`
- `verify.py` (-IB, -IBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25869837](https://doi.org/10.5281/zenodo.25869837) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25772360](https://doi.org/10.5281/zenodo.25772360) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25728969](https://doi.org/10.5281/zenodo.25728969) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25721726](https://doi.org/10.5281/zenodo.25721726) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25509303](https://doi.org/10.5281/zenodo.25509303) |

## Cite

```bibtex
@misc{jung25509302,
  author = {Jung, Henry Chan},
  title = {Ultra-Stiff Coupling Collapses Both Twisted Seam Families in C12 Large-Grid 3D Morse Perfection},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25869837}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
