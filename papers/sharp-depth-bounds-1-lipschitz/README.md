# Sharp three-point depth bounds for 1-Lipschitz neural networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25868360](https://doi.org/10.5281/zenodo.25868360) · [All versions: 10.5281/zenodo.25868359](https://doi.org/10.5281/zenodo.25868359) · [Zenodo record](https://zenodo.org/records/25868360)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, 1-Lipschitz neural networks, certified robustness, depth bounds, ReLU, MaxMin, GroupSort

## Abstract

Huang (arXiv:2612.49038v1, 2026) established depth bounds for spectral-norm-constrained 1-Lipschitz neural networks, proving a three-point bound f(x)-(1)/(2)(f(p)+f(q))≤ r1-(1-θ)/(L+2) with equality shown for θ ≤ π/2, an exact ReLU error on |x| governed by T_(L), a bounded-class certified-radius ceiling √((L+1)/(L+2)), and an Ω(log (1/ε)) lower bound for curved or cornered decision boundaries. We close three gaps left open in that framework. First, for all depths L ≥ 1 and all angles θ ∈ [0, π] (endpoints included), we determine the exact three-point supremum M_(L)(θ) () over arbitrary-width networks with spectral-norm-1 weight matrices and elementwise 1-Lipschitz non-decreasing activations, proving zero-gap primal attainment on the algebraic schedule and verified numerically on the tested 72-pair rational-tangent grid (L = 1, …, 8), with exact antipodal collapse M_(L)(π) = T_(L). Second, we give width-2 zero-bias orthogonal MaxMin constructions of depth Θ(log (R/ε)) for all corners/wedges W_(θ) (θ ∈ (0, π) {π/2}), and MaxMin constructions with biases of depth O(log (R/ε)) for d-dimensional rounded hyperboxes/capsules (in the sense of(3)), separating MaxMin depth 6 from ReLU depth ≥ 352 on a right-angle corner at R = 1, ε = 10⁻³. Third, substituting M_(L)(π) = T_(L) sharpens the bounded-class certified-radius ceiling for centrally symmetric regions, amplifying the robustness deficit 1 − |f(x)|/|g(x)| by exact 2.7247× at L = 1 and strictly more than 3× for every L ≥ 2, approaching 4× as L → ∞. Non-constant-curvature boundaries such as ellipses remain open.

Open question. (1) Ellipses (continuing Huang [cited in the paper]): Can arbitrary-width MaxMin networks approximate the signed distance function of a non-circular ellipse x₁²/a² + x₂²/b² = 1 (a > b) to error ε in depth O(log (1/ε)), or does non-constant curvature force a super-logarithmic lower bound? (2) Asymmetric d-simplices: For a d-simplex whose incenter has d + 1 equidistant nearest boundary points at pairwise angle θ_(d) = arccos (−1/d), does the simultaneous (d + 1)-point constraint strictly improve upon √(M_L((-1/d)))? Start here. Run the integer verifier from the package root on the base three-point grid: python3 -I -S -B -W error verification/verify_huang___lipschitz_depth.py

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-depth-bounds-1-lipschitz-reproduction-1.0.1.zip | 140,558 | `7c87ea422bfe1daa16017ae9b69b86c72dd217a879c262d9401adab555755797` | [Zenodo](https://zenodo.org/records/25868360/files/sharp-depth-bounds-1-lipschitz-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_sharp-depth-bounds-1-lipschitz.pdf](Jung_2026_sharp-depth-bounds-1-lipschitz.pdf) | 112,622 | `a57708a0a5834b73d79d1a7223120670ccedb27da6f073b279ced0bb8fd32985` | [Zenodo](https://zenodo.org/records/25868360/files/Jung_2026_sharp-depth-bounds-1-lipschitz.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `huang_2612_49038_lipschitz_depth_formal.lean`: `'Huang261249038LipschitzDepth.thm_22_concrete_bounded_benchmarks' does not depend on any axioms`
- `verify_huang_2612_49038_lipschitz_depth.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_huang_2612_49038_lipschitz_depth.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25868360](https://doi.org/10.5281/zenodo.25868360) |

## Cite

```bibtex
@misc{jung25868359,
  author = {Jung, Henry Chan},
  title = {Sharp three-point depth bounds for 1-Lipschitz neural networks},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25868360}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
