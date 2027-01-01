# Herzog Syzygy-Box Completeness, Monotone Lattice Walks, and Full Palindromic Set Equality for Non-Symmetric 3-Generator Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25450159](https://doi.org/10.5281/zenodo.25450159) · [All versions: 10.5281/zenodo.25449947](https://doi.org/10.5281/zenodo.25449947) · [Zenodo record](https://zenodo.org/records/25450159)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, herzog syzygy-box completeness, monotone lattice walks, full palindromic set equality

## Abstract

We establish an exact, coordinate-wise sharp characterization of positive-coordinate box-capped sumsets S_V(a):= · v: v ∈ _i=0^2 [1, V_i] for every non-symmetric (equivalently, non-complete-intersection) 3-generator numerical semigroup S = ⟨a₀, a₁, a₂⟩, moving beyond arithmetic and almost arithmetic progressions to arbitrary minimal 3-generator triples. By Herzog’s minimal-presentation theorem, S is governed by three unique minimal syzygy vectors T₀ = (−c₀, r₀₁, r₀₂), T₁ = (r₁₀, −c₁, r₁₂), and T₂ = (r₂₀, r₂₁, −c₂) with c_(i) ≥ 2, r_(ij) ≥ 1, and T₀ + T₁ + T₂ = 0, whose 2 × 2 minors recover (a₀, a₁, a₂) and certify that {T₀, T₁} is a primitive ℤ-basis of ker_(ℤ)(a). We prove the Herzog Syzygy-Box Completeness Theorem: whenever V₀ ≥ c₀, V₁ ≥ c₁, and V₂ ≥ c₂, the box-capped sumset satisfies the full palindromic set equality S_(V)(a) = S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) across all integers—including sporadic elements outside the Frobenius window—and in particular the entire palindromic Frobenius window I_(V)^(pal)(a) = [g₊(a) + 1, Σ_(V)(a) − g_(F)(a) − 1] is hole-free. The proof is purely constructive via a Monotone Herzog Syzygy Walk from any v ∈ ℱ₊(N) to a box witness guided by a dual upper-bounded point u ∈ ℱ_(≤ V)(N): along the unique nonnegative two-generator decomposition u − v = αT_(i) + βT_(j), the third coordinate increases monotonically inside [1, V_(k)] while greedy steps preserve positivity and cannot stall. Conversely, on every boundary face V_(i) = c_(i) − 1 with V_(j) ≥ r_(ij) + 1, V_(k) ≥ r_(ik) + 1 (in particular V = c − e_(i)), the explicit threshold integer N_(i):= c_(i)a_(i) + a_(j) + a_(k) lies in S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) S_(V)(a), proving coordinate-wise sharpness on all three faces. Finally, we certify full-rank Lorentz cut-cone lifts (det M ≠ 0 via fraction-free Bareiss) and three-face chamber extinction and revival for genuinely non-arithmetic, non-complete-intersection 3-generator profiles.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| herzog-syzygy-box-completeness-monotone-lattice-reproduction-1.0.1.zip |  | `7d7b922ab3b907ca602c29bfd804c0f3794966d3bdf9abbfdac6814b415f91e1` | [Zenodo](https://zenodo.org/records/25450159/files/herzog-syzygy-box-completeness-monotone-lattice-reproduction-1.0.1.zip?download=1) |
| Jung_2026_herzog-syzygy-box-completeness-monotone-lattice.pdf |  | `f4a6d7a446b7a3fb0b1d60a7c06eac09b3e24d5cdf64ec46307c2312da71baa5` | [Zenodo](https://zenodo.org/records/25450159/files/Jung_2026_herzog-syzygy-box-completeness-monotone-lattice.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_herzogbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_herzogbox_frob.py` (-ISB, -ISBO): `ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25450159](https://doi.org/10.5281/zenodo.25450159) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25449948](https://doi.org/10.5281/zenodo.25449948) |

## Cite

```bibtex
@misc{jung25449947,
  author = {Jung, Henry Chan},
  title = {Herzog Syzygy-Box Completeness, Monotone Lattice Walks, and Full Palindromic Set Equality for Non-Symmetric 3-Generator Numerical Semigroups},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25450159}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
