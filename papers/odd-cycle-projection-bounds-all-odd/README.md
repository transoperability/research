# Odd-Cycle Projection Bounds in All Odd Dimensions: Perron-Frobenius Barriers for Codimension-Two Bodies and Exact-Two Rigidity for Flat Bodies

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25404637](https://doi.org/10.5281/zenodo.25404637) · [All versions: 10.5281/zenodo.25404636](https://doi.org/10.5281/zenodo.25404636) · [Zenodo record](https://zenodo.org/records/25404637)

**Keywords:** codimension-two projection volumes, Lorentzian polynomials, odd cycles, Perron-Frobenius theorem, cut cone, metric cone, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every odd dimension n = 2k + 1 ≥ 5 and every compact convex set K ⊂ ℝ^(n) with strictly positive codimension-two coordinate projection volumes P_(ij)(K) = vol_(n − 2)(π_(ij)(K)) (i ≠ j ∈ ℤ_(n)), set E_(i)(P):= P_(i, i + 1) and D_(i)(P):= P_(i, i + k), and define the n positive-diagonal-congruence-invariant odd-cycle ratios T_i^(n)(P):= E_i(P) _s=2^k D_i+s(P)_r=0^k-1 D_i-r(P) (i ∈ Z_n).Without any symmetry, polyhedrality, or locality assumptions, we establish a sharp, universal three-tier dimensional phase ladder governing min_(i ∈ ℤ_(n))T_(i)^((n))(K) across all odd dimensions n = 2k + 1 ≥ 5:2 ((π)/(n)) < 2 < (2(π/n))/(2(π/n) - 1). First, every compact convex set K ⊂ ℝ^(n) of dimension dim K = n − 2 satisfies min_(i)T_(i)^((n))(K) ≤ 2cos (π/n) via an orthogonal-complement Jacobian identity, odd-cycle diagonal normalization to an SL₂(ℝ) recurrence, and the Perron–Frobenius theorem on the path graph P_(n − 1), with equality if and only if the entire matrix P(K) is positively diagonally congruent to the regular n-gon bivector matrix. Second, every matrix in the positive diagonal-congruence orbit ℳ_(n)⁺⁺ of the metric cone MET_(n)⁺⁺—and in particular every flat compact convex set K ⊂ ℝ^(n) (dim K ≤ n − 1)—satisfies the global bound min_(i)T_(i)^((n))(P) ≤ 2, with equality forcing E_(i) = 2 and D_(i) = 1 after diagonal scaling via a universal rank-(n − 1) circulant kernel argument. Third, we classify all zero-surplus cuts on ℤ_(n) as cuts with no isolated vertices in step-k cyclic order, prove their exact Lucas-number count Z(n) = (L_(n) + 2cos (πn/3) − 2)/2 (5, 14, 36, 99,260, …), exhibit explicit sharp flat extremals for every k ≥ 2, and explain why n = 5 is the unique odd dimension with single-orbit cut rigidity whereas n ≥ 7 admits inequivalent flat extremal families. Fourth, we prove that the explicit rational matrix C_(n)(2 + k⁻²) lies in int (ℒ_(n)⁺⁺) ℳ_(n)⁺⁺ for every k ≥ 2, and show that even in n = 5 a full-dimensional circulant parallelotope achieves T_(i)⁽⁵⁾ = 17779/10659 > 5/3 > φ. All identities, rank checks, cut enumerations, Lorentzian inertias, and witnesses are certified by a standalone pure-rational Python verifier with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| odd-cycle-projection-bounds-all-odd-reproduction-1.0.0.zip |  | `0c9bbdb4aa47a2362b070c8b16accc61d14efbe9f4f00c1880bac04278bc7f1b` | [Zenodo](https://zenodo.org/records/25404637/files/odd-cycle-projection-bounds-all-odd-reproduction-1.0.0.zip?download=1) |
| Jung_2026_odd-cycle-projection-bounds-all-odd.pdf |  | `4f4b35ee4d3d26753d0dbfdac8db150cbfcdd9ef6463b116b7aced83e6e2f359` | [Zenodo](https://zenodo.org/records/25404637/files/Jung_2026_odd-cycle-projection-bounds-all-odd.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_oddcycle_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404637](https://doi.org/10.5281/zenodo.25404637) |

## Cite

```bibtex
@misc{jung25404636,
  author = {Jung, Henry Chan},
  title = {Odd-Cycle Projection Bounds in All Odd Dimensions: Perron-Frobenius Barriers for Codimension-Two Bodies and Exact-Two Rigidity for Flat Bodies},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404637}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
