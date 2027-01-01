# Explicit Fundamental Triangles of Determinant +-c, Unconditional Odd-Sum Non-Collinearity, and Complete Unshifted Single-Lift Classification for Two-Block Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25677886](https://doi.org/10.5281/zenodo.25677886) · [All versions: 10.5281/zenodo.25467992](https://doi.org/10.5281/zenodo.25467992) · [Zenodo record](https://zenodo.org/records/25677886)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, fundamental triangle, coupled second difference, full-rank realizability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The Coupled Positive-Negative Second-Difference Lemma reduced full-rank realizability in the complementary two-block diagonal regime (p = (d, d), d ≥ 4, 2 ≤ q₁ < 2c, S odd, u = ((S − 1)/2, (S + 1)/2), v = (1, c)) to finding three non-collinear lattice points in {0, …, d − 2} × {2, …, d} satisfying u₁a₁ + u₂a₂ = 2 + cb₂ (0 ≤ b₂ ≤ q₂), leaving Open Question 1 of: proving non-collinearity unconditionally for all d ≥ 4 whenever c ∤ u₁ and c ∤ u₂. We resolve this question completely without geometry-of-numbers estimates by exhibiting four explicit closed-form fundamental triangles (P₀, P₁, P₂) ⊂ [0, d − 2]² of exact determinant ±c (). Writing x:= a₁, y:= a₂ − 2, and r:= u₁ mod c ∈ {1, …, c − 2} (3 ≤ c ≤ d), the congruence simplifies to r(x + y + 2) + y ≡ 0 (mod c), and the explicit triples {(1, 0), (0, 2), (2, 1)} (c = 3), {(c − 2, 0), (c − 4, 1), (2, c − 2)} (r = 1, c ≥ 4), {(c − 2, 0), (c − 3, 2), (0, c − 4)} (r = c − 2, c ≥ 4), and {(c − 2, 0), (c − 3 − r, r), (r − 1, c − r)} (2 ≤ r ≤ c − 3) all lie in [0, d − 2]², satisfy 0 ≤ b₂ ≤ q₂ unconditionally, have |det (P₁ − P₀, P₂ − P₀)| = c, and already supply 0 < b₂(P₀) = u₁ < q₂. Combined with, this yields the Complete Unshifted Single-Lift Criterion (Corollary): for every d ≥ 4, s = 2, Q > 2d, gcd (Q, d) = gcd (q₂, d) = 1, the unshifted realization t = 0 attains full rank 4 and H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ unconditionally outside the two explicit divisibility loci (q₁ < 2c with S even and gcd (S/2, c) > 1, or S odd with c ∣ u₁ or c ∣ u₂). We further prove that t = 1 clears ℒ_(even) and the part of ℒ_(odd) with c ≥ 3 while preserving height ≤ ⌊Q/2⌋ (); for c = 2 and odd S no shift can clear the divisibility, since u₁^((t)) + u₂^((t)) = S is odd. A pure-rational verifier independently audits 845 closed-form fundamental triangles (d ∈ [4, 20]), 100 exact-rank odd-S cross-checks, and exact rank 4 at t = 1 on 168 locus partitions (155 of them cleared, 13 with c = 2 not clearable) with zero exceptions, plus a collinear-collapse falsification control at r = c − 1.

Open question. Unconditional full-rank proof on the t = 1 shifted loci ℒ_(even) ∪ ℒ_(odd) and Case B. Theorem (in the paper) proves that t = 1 clears ℒ_(even) and ℒ_(odd) for c ≥ 3 and preserves H ≤ ⌊Q/2⌋, and Suite 3 verifies full rank 4 at t = 1 on 168/168 instances (d ∈ [4, 12], 2d < Q ≤ 2d + 15) with zero exceptions. Can an analogous closed-form triangle for Δu ∈ {2, 3} (for q₁ ≥ 2Δu, plus direct modular packing for 2 ≤ q₁ < 2Δu) close the shifted loci unconditionally?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-fundamental-triangles-determinant-c-unconditional-reproduction-1.0.2.zip |  | `0e9a062f5bfb40c48f793a05d87e90fdd96e5a108a879412839c16c22f529788` | [Zenodo](https://zenodo.org/records/25677886/files/explicit-fundamental-triangles-determinant-c-unconditional-reproduction-1.0.2.zip?download=1) |
| Jung_2026_explicit-fundamental-triangles-determinant-c-unconditional.pdf |  | `a7c2d9271bad973a4ce3d399298dd6b7e897f68cc917a93104a0fc474c146e6e` | [Zenodo](https://zenodo.org/records/25677886/files/Jung_2026_explicit-fundamental-triangles-determinant-c-unconditional.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_noncollinear.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_noncollinear.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677886](https://doi.org/10.5281/zenodo.25677886) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25483743](https://doi.org/10.5281/zenodo.25483743) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467993](https://doi.org/10.5281/zenodo.25467993) |

## Cite

```bibtex
@misc{jung25467992,
  author = {Jung, Henry Chan},
  title = {Explicit Fundamental Triangles of Determinant +-c, Unconditional Odd-Sum Non-Collinearity, and Complete Unshifted Single-Lift Classification for Two-Block Diagonal Partitions on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677886}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
