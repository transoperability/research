# Cubic Splitting and Heptagonal Norms cos(pi/7) in Bilateral Walsh Submatrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25806815](https://doi.org/10.5281/zenodo.25806815) · [All versions: 10.5281/zenodo.25311884](https://doi.org/10.5281/zenodo.25311884) · [Zenodo record](https://zenodo.org/records/25806815)

**Keywords:** Walsh submatrices, cubic splitting, heptagonal norm, fixed-subgroup coset unions, quantum uncertainty, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-projection uncertainty framework for binary Walsh matrices W_(x, y) = 2^(−n/2)(−1)^(x ⋅ y) over 𝔽₂^(n), prior studies on affine coset unions (Concept DOI 10.5281/zenodo.24902505) established power-of-two spectra for single subgroup pairs (U, V), rational square-root spectra for unilateral multi-subgroup unions, and quadratic irrational squared singular values (^2(π/12)(√(3))) for bilateral two-coset unions on 𝔽₂³. Here we resolve what happens when the fixed-subgroup coset structure is dropped altogether. (Our witnesses are unions of pairs, each pair a coset of its own one-dimensional subgroup; since any pair {x, y} = x + ⟨x + y⟩, this imposes no restriction beyond cardinality, and none of the witnesses below is a union of cosets of a single fixed subgroup in the sense of.) First, by exhaustive exact classification of all C(8, 4)² = 4,900 four-element pairs (A, B) in 𝔽₂³ and full exhaustion over all 255² = 65,025 non-empty pairs (A, B) ⊆ 𝔽₂³ of every rectangular and square shape, we prove a quadratic barrier for squared singular values in 𝔽₂³: the 4 × 4 Gram matrices 8 M_(A, B)M_(A, B)^(*) realize five characteristic polynomials with norms in {1, cos (π/12), cos (π/8), cos (π/4)}, and across all 65,025 pairs every non-linear irreducible factor is one of four quadratics. Second, in 𝔽₂⁴, cubic splitting already appears at size 4 × 4 (entry-count minimal among all binary sign matrices), and a bilateral pair of 6-element subsets realizes the six-angle singular spectrum {cos (π/7), cos (π/5), cos (2π/7), cos (π/3), cos (2π/5), cos (3π/7)} with ∥M_(A, B)∥² = cos²(π/7) in the irreducible cubic field ℚ(cos (2π/7)) (discriminant 49). Moreover, the smallest binary sign matrix (hence Walsh submatrix in any dimension) whose integer Gram matrix carries the heptagonal cubic factor λ³ − 20λ² + 96λ − 64 has 24 entries, realized by a 4 × 6 pair in 𝔽₂⁴ (and its transpose). By contrast, across all 705,600 pairs of true fixed-subgroup three-coset 6-subsets of 𝔽₂⁴ (and all 19,600 fixed-subgroup two-coset 4-subsets), no irreducible cubic factor occurs; thus in 𝔽₂⁴ cubic splitting requires breaking the fixed-subgroup coset structure, while in every 𝔽₂^(n) with n ≥ 5 it also occurs for fixed-subgroup coset unions, with minimum entry count 64 when both sides are fixed-subgroup coset unions and 32 in the unilateral case (Proposition). Third, one-point puncturing of the 𝔽₂³ star witness either collapses the norm to 1/√(2) or shifts it to cos (π/8), while tensor lifting preserves the heptagonal spectrum in 𝔽₂^(4 + r) for all r ≥ 0. All identities are verified in pure integer arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cubic-splitting-heptagonal-norms-cos-pi.pdf |  | `bfc0d0b0a1129b969592e0d01fdda3a6fa74b5edf3de87bc073d88c9fa2847be` | [Zenodo](https://zenodo.org/records/25806815/files/Jung_2026_cubic-splitting-heptagonal-norms-cos-pi.pdf?download=1) |
| cubic-splitting-heptagonal-norms-cos-pi-reproduction-1.0.5.zip |  | `297b43222e228163f11096dadb2b132400580f6a6e25aff23530ae2526029611` | [Zenodo](https://zenodo.org/records/25806815/files/cubic-splitting-heptagonal-norms-cos-pi-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `WALSH_CUBIC_PASS ast_exact=PASS f2_3_classes=5 f2_3_all=65025 f2_3_cps=58 s3xb_deg_le2=1360 s4x5_no_hep=4096 f2_4_fix4=1`
- `verify_v104.py` (-ISB, -ISBO): `WALSH_V104_PASS ast_exact=PASS s3x7_ok=1 s3x7_cp=(1, -21, 112, -128) tab2_max_degs=1,1,2,2,2,1,1,1 f2_5_inv_ok=1 f2_5_cu`
- `verify_v105.py` (-ISB, -ISBO): `WALSH_V105_PASS ast_exact=PASS uni_32_ok=1 uni_32_cub_irred=1 c3x8_total=165 c3x8_cubic=24 script_sha16=bd4f60633cd39299`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25806815](https://doi.org/10.5281/zenodo.25806815) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25771995](https://doi.org/10.5281/zenodo.25771995) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25728358](https://doi.org/10.5281/zenodo.25728358) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25720548](https://doi.org/10.5281/zenodo.25720548) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654408](https://doi.org/10.5281/zenodo.25654408) |

## Cite

```bibtex
@misc{jung25311884,
  author = {Jung, Henry Chan},
  title = {Cubic Splitting and Heptagonal Norms cos(pi/7) in Bilateral Walsh Submatrices},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25806815}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
