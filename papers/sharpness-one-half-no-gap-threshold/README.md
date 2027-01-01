# Sharpness of the One-Half No-Gap Threshold on Maximal Abelian Graph Covers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25863150](https://doi.org/10.5281/zenodo.25863150) · [All versions: 10.5281/zenodo.25863149](https://doi.org/10.5281/zenodo.25863149) · [Zenodo record](https://zenodo.org/records/25863150)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, maximal abelian cover, spectral gaps, random-walk Laplacian, unitary connections

## Abstract

Berkolaiko, Borgnia, and Faust (The maximal abelian cover of a graph has the largest spectrum and, often, no gaps, arXiv:2612.49153v1) proved that for the weighted random-walk operator P_(w) on the maximal abelian cover G^(ab) of a finite connected positively weighted graph (G, w), every unitary U(d)-connection satisfies spec(P_(w)(U)) ⊆ spec(P_(w)^(ab)) (Theorem B), and if every directed edge satisfies p(v, e) = w_(e)/D_(w)(v) ≤ 1/2, then spec(P_(w)^(ab)) = [−1, 1] has no spectral gaps (Theorem A). We establish six closed-form results extending the sharpness analysis of Theorem A in (whose Section 2 already proves sharpness via the SSH chain and symmetric dumbbell). First, a vertex-weighted, edge-dependent U(2)-lift criterion generalizes their polygon-closure proof. Second, on the loopless weighted triangle C₃(W, 1, 1) (W > 0), exact cubic factorization at cos k = ±1 shows that gaps vanish if and only if W = 1 (p_(max) = 1/2), with exact gap width |W − 1|/(W + 1) otherwise, giving a loopless simple-graph family exhibiting the same 1/2 sharpness. Third, on the asymmetric dumbbell D(a, b, W) (whose symmetric case a = b is the example of), gaps vanish if and only if p₀ + p₁ ≤ 1 ⇔ W² ≤ 4ab, allowing p_(max) → 1 with no gaps; as a corollary, the supremum of p_(max) over gap-free loopless graphs with β₁ = 2 is 1. Fourth, on symmetric k-stars S_(k)(a, c) (k ≥ 2), gaps vanish if and only if 2p_(a) + kp_(c) ≤ 2, strictly separating from the naive edgewise bound p_(a) + p_(c) ≤ 1 for every k ≥ 3 (yielding infinite counterexample families with p_(a) + p_(c) = 1 for all k ≥ 3 and strict p_(a) + p_(c) < 1 for all k ≥ 4). Fifth, attaching heavy loop-leaves (u_(i), a_(i), W_(i)) to distinct vertices v_(i) of any base graph satisfying Theorem A gives exterior coverage [−1, −p_(max)] ∪ [p_(max), 1], and adding dedicated self-loops b_(i) > 0 with W_(i)² ≤ 4a_(i)b_(i) restores spec(P_(w)^(ab)) = [−1, 1] even as p_(u_(i)) → 1. Sixth, for any finite weighted tree with self-loops (n ≥ 2 vertices), monotonicity of the Floquet matrix gives spec(P_(w)^(ab)) = ⋃_(j)[−μ_(n + 1 − j), μ_(j)], yielding a finite eigenvalue condition for gap-freeness. All algebraic identities and finite grids in Theorems– (2,153 exact integer witness checks) are verified by the bundled pure-integer Python script, while Theorem B, 2D polygon closure, Floquet Weyl monotonicity, and remain analytical.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharpness-one-half-no-gap-threshold.pdf](Jung_2026_sharpness-one-half-no-gap-threshold.pdf) | 106,244 | `cff3a7c79d9fa02af5d6033e38fcd2b77dd97826b52d6a22f43f2a066a5f7a0d` | [Zenodo](https://zenodo.org/records/25863150/files/Jung_2026_sharpness-one-half-no-gap-threshold.pdf?download=1) |
| sharpness-one-half-no-gap-threshold-reproduction-1.0.0.zip | 119,113 | `60f316add3f4fb99114efb3a38b2184500bd2d78f8547b4903eebe1d89789665` | [Zenodo](https://zenodo.org/records/25863150/files/sharpness-one-half-no-gap-threshold-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `abelian-gaps-1.0.0.tex`, `verify_abelian_gaps.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_abelian_gaps.py` (-ISB, -ISBO): `PASS_ALL: Berkolaiko 2612.49153 Abelian Cover Gaps Exact Integer Verified`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25863150](https://doi.org/10.5281/zenodo.25863150) |

## Cite

```bibtex
@misc{jung25863149,
  author = {Jung, Henry Chan},
  title = {Sharpness of the One-Half No-Gap Threshold on Maximal Abelian Graph Covers},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25863150}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
