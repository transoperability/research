# Box-Constrained Third-Moment Bounds for Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25789092](https://doi.org/10.5281/zenodo.25789092) · [All versions: 10.5281/zenodo.25314022](https://doi.org/10.5281/zenodo.25314022) · [Zenodo record](https://zenodo.org/records/25789092)

**Keywords:** binary linear codes, linear fixed-point codes, third-moment barrier, box constraint, Fano sharpness, integer-lattice majorant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k ≥ 3 (whose parity-check columns are distinct and nonzero because d_(min)(C) ≥ 3), length w < n ≤ 2^(r) − 1, and dual weight count t = A_(w)(C^(⟂)) satisfies the exact sum-free simplex third-moment identity ∑_(x ≠ 0)a_(x)³ = t²(t + 3)2^(r − 3). While the unconstrained ℓ₃ ≤ ℓ₂ variance bound V^(3/2) analytically excludes [12, 6, ≥ 3] from the linear fixed-point class ℒ₃, it leaves [14, 7, ≥ 3] open by a single unit (A₃(C^(⟂)) ≤ 15 vs. n = 14) and fails to achieve equality on the Fano [7, 3, 4] code. Here we exploit the natural box constraint 0 ≤ a_(x) ≤ t via the non-negativity identity (y − α)²(t − y) ≥ 0, deriving a concave-quadratic cubic-variance bound ∑_i=1^L y_i^3 ≤ S_1^3/L^2 + (t + 2μ_0)V - V^2/(L(t - μ_0)) that is sharp as a function of (μ₀, V) alone, with equality iff y_(i) is two-valued on {μ₀ − V/(L(t − μ₀)), t}. Applying this bound separately to the column set S and its complement S̄ reveals a parameter-invariant cancellation of the two quadratic denominators: (n − w) + (m − (2^(r − 1) − w)) = 2^(r − 1) − 1. The combined upper bound U(V_(S)) is therefore a strictly concave quadratic in the variance split V_(S) ∈ [0, V_(tot)], yielding a square-root-free, pure-integer three-regime polynomial barrier. We prove that this barrier is exact on the Fano [7, 3, 4] code (attaining 64,538,880 = 64,538,880 with a_(x) = 3 on S and a_(x) ∈ {4, 7} on S̄), and at (r, n, w) = (7, 14, 3) it excludes every t ∈ {14, …, 20}, proving A₃(C^(⟂)) ≤ 13 < 14 and analytically excluding [14, 7, ≥ 3] from ℒ₃. Consequently, every [n, k, ≥ 3] binary linear code with rate k/n ≥ 1/2 and length 4 ≤ n ≤ 15 (an unbroken range closing the n = 14 gap), as well as every strictly above-half-rate code with 4 ≤ n ≤ 16 and [18, 10, ≥ 3], is analytically excluded from ℒ₃, and across w ∈ {3, 5, 7} and r = 4, …, 10 every odd-locality bound is tightened or matched relative to the V^(3/2) third-moment barrier—strictly improving for r ≥ 8 at w = 7 and for most cells with r ≥ 5 at w = 3, 5;. In addition, pairing the first- and second-moment identities with integer-lattice quadratic majorants on both S and S̄ excludes t = 18 at [17, 9, ≥ 3] (217,548 < 217,728), sharpening that boundary to A₃(C^(⟂)) ≤ 17, while an explicit integer count vector at t = 17 satisfies all three moment identities with equality (184,960 = 184,960), proving that integrality plus the first three moments alone cannot exclude t = 17. The same two-block majorants lower the half-rate A₃ bounds across r = 4, …, 9 to 4, 5, 8, 12, 19, 32—in particular sharpening [14, 7, ≥ 3] to A₃ ≤ 12 and closing [16, 8, ≥ 3] at t = 20 via an integer penalty gap (P ≥ 16, yielding 294,392 < 294,400 and A₃(C^(⟂)) ≤ 19). All identities, sharpness certificates, three-tier tables, and integer-lattice certificates are verified by a standalone, pure-integer, read-only Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_box-constrained-third-moment-bounds-binary.pdf |  | `876f62f696a6f78b73abdb5d25d9bc20f392189e2832184a1df9415df4ad4040` | [Zenodo](https://zenodo.org/records/25789092/files/Jung_2026_box-constrained-third-moment-bounds-binary.pdf?download=1) |
| box-constrained-third-moment-bounds-binary-reproduction-1.0.6.zip |  | `004893c497eec6d6db26dfa4ac461b4b33f0133fd461997819f660f1962770ed` | [Zenodo](https://zenodo.org/records/25789092/files/box-constrained-third-moment-bounds-binary-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_box_third_moment.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_box_third_moment.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25789092](https://doi.org/10.5281/zenodo.25789092) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25781668](https://doi.org/10.5281/zenodo.25781668) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25772847](https://doi.org/10.5281/zenodo.25772847) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25762168](https://doi.org/10.5281/zenodo.25762168) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648375](https://doi.org/10.5281/zenodo.25648375) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547970](https://doi.org/10.5281/zenodo.25547970) |

## Cite

```bibtex
@misc{jung25314022,
  author = {Jung, Henry Chan},
  title = {Box-Constrained Third-Moment Bounds for Binary Linear Fixed-Point Codes},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25789092}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
