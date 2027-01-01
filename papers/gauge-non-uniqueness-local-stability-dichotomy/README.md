# Gauge Non-Uniqueness and Transverse Stability Dichotomy in Bai–Wu–Yan Equation (5.2)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25812740](https://doi.org/10.5281/zenodo.25812740) · [All versions: 10.5281/zenodo.25790577](https://doi.org/10.5281/zenodo.25790577) · [Zenodo record](https://zenodo.org/records/25812740)

**Keywords:** Erdos longest cycle conjecture, distributional fixed-point equation, gauge symmetry, Krawczyk enclosure, Collatz-Wielandt spectral radius, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bai, Wu, and Yan (arXiv:2612.40658v1, 24 December 2026) prove Erdős’s 1975 conjecture on the asymptotic longest-cycle length ϕ(c) in G(n, c/n) and G(n, m), while noting in Section 5.3 that they use neither uniqueness nor integer-valuedness of solutions to their finite-K distributional fixed-point equation (5.2) on [−K, K]. Here we analyze the fixed-point structure of equation (5.2) itself—without re-proving or disputing their Theorem 1.2, since multiple solutions of (5.2) are fully compatible with uniqueness of ϕ(c). First, an infinite-dimensional gauge semigroup 𝒢 of non-decreasing odd 1-periodic-shift maps fixes ℤ and Z+(1)/(2) pointwise and commutes with the recursion operator T_(c, K); a half-integer retract reduces non-integer existence to the half-integer lattice, and strict interleaving yields an explicit three-orbit continuum _θ:θ∈[0,(1)/(2)] of exact distributional solutions of (5.2). Second, exact integer-interval Krawczyk verification certifies 8 fixed-point boxes (radius 10⁻⁷), strict interleaving at (c,K)=((5)/(2),3) and ((5)/(2),4), and opposite signs of ΔΨ = Ψ(X_(half)) − Ψ(X_(int)) for the functional (X)=(1)/(2)E[(X+X')_+] (negative at K = 3, positive at K = 4). Third, exact Collatz–Wielandt enclosures of the non-negative quotient Jacobian J_(diff)(c, K) certify transverse (half-integer splitting) stability, ρ(J_(diff)) < 1, at the four tested K = 2 points c ∈ {2.0, 2.5, 2.6, 3.0} and local instability of the fixed point, ρ(J_(diff)) > 1, at (c,K)=((5)/(2),3) and ((5)/(2),4).

Open question. Open questions. (1) Global K = 2 uniqueness and Lemma 5.2 bridge: Does sup_(c > 0)ρ(J_(diff)(c, 2)) < 1 hold globally (numerically the maximum is ≈ 0.988248 near c ≈ 2.59 on the grid c ∈ [0.10, 6.00], uncertified; the integer block satisfies ρ(A(c, 2)) ≲ 0.622337 on the same grid, so the transverse block is the only bottleneck) with a unique solution of (in the paper) at K = 2 for all c > 0? And can K3_HALF, K4_HALF, or any X_(θ) (θ∈(0,(1)/(2)]) arise as a subsequential limit X_(β) in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gauge-non-uniqueness-local-stability-dichotomy-reproduction-1.0.5.zip |  | `ac2ff43a5d81043178f18bf42fe7b25cdaeb38965db8afc6cf65a7c1eb098e6b` | [Zenodo](https://zenodo.org/records/25812740/files/gauge-non-uniqueness-local-stability-dichotomy-reproduction-1.0.5.zip?download=1) |
| Jung_2026_gauge-non-uniqueness-local-stability-dichotomy.pdf |  | `ea430403d9d42d7d853dd8ac9f517192131a8a08a8e34170262245a18b75fd24` | [Zenodo](https://zenodo.org/records/25812740/files/Jung_2026_gauge-non-uniqueness-local-stability-dichotomy.pdf?download=1) |

## Machine check before release

- `BaiWuYan52Dichotomy.lean`: `'BaiWuYan52Dichotomy.t16_k_inf_half_integer_closure' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_bai_wu_yan_52_dichotomy.c` (-O0, -O3): `ALL_4_PARTS_VERIFIED PASS`
- `verify_bai_wu_yan_52_dichotomy.py` (-ISB, -ISBO): `ALL_4_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25812740](https://doi.org/10.5281/zenodo.25812740) |
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25799297](https://doi.org/10.5281/zenodo.25799297) |
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25797933](https://doi.org/10.5281/zenodo.25797933) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25794477](https://doi.org/10.5281/zenodo.25794477) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25792298](https://doi.org/10.5281/zenodo.25792298) |
| 1.0.0 | 2026-12-30 | [10.5281/zenodo.25790578](https://doi.org/10.5281/zenodo.25790578) |

## Cite

```bibtex
@misc{jung25790577,
  author = {Jung, Henry Chan},
  title = {Gauge Non-Uniqueness and Transverse Stability Dichotomy in Bai–Wu–Yan Equation (5.2)},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25812740}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
