# Exact All-n Quaternion and Klein-Four Multi-Entropy and No-Holographicity of Bulk Magic in the [[5,1,3]] HaPPY Code

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25406577](https://doi.org/10.5281/zenodo.25406577) · [All versions: 10.5281/zenodo.25406576](https://doi.org/10.5281/zenodo.25406576) · [Zenodo record](https://zenodo.org/records/25406577)

**Keywords:** HaPPY code, multi-entropy, non-stabilizer magic, replica parity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Akella (arXiv:2510.08520v1, 9 October 2025, Section 5) asked whether injecting non-stabilizer bulk magic into the [ [5, 1, 3] ] HaPPY pentagon code can restore the holographic tripartite inequality (1)/(2)S^(R)(A:B) + S(C) ≥ S^(3)(A:B:C), and whether the n → 1 analytic continuation of the replica partition function 𝒵_(n)⁽³⁾ behaves cleanly beyond stabilizer states. We solve both questions in exact closed form for every pure bulk qubit state |ϕ⟩ ∈ ℂℙ¹ with Bloch vector (r_(x), r_(y), r_(z)) (p_(i) = r_(i)², p_(x) + p_(y) + p_(z) = 1) under the (2, 1, 2) tripartition. Because the three weight-3 logical Pauli representatives restricted to A = {0, 1} mutually commute, ρ_(AB) is exactly classical–quantum and the 2^(n) × 2^(n) replica transfer matrix collapses to rank ≤ 4 for every integer n ≥ 1. Its 4 × 4 Gram matrix is a pure quaternion matrix for odd n and a Klein-four circulant for even n, yielding an exact polynomial closed form for 𝒵_(n)⁽³⁾(|ϕ_(L)⟩) at all n ≥ 1. From this we prove: (i) S_(n)⁽³⁾(|ϕ_(L)⟩) ≥ 2n + 1 for all n ≥ 2 with equality iff |ϕ⟩ is a stabilizer state; (ii) along the unique globally nonnegative odd-n branch, S_(odd)⁽³⁾(|ϕ_(L)⟩) = 3 identically, so no single-qubit bulk magic state (including |T⟩ and |F⟩) can restore the holographic inequality (M_odd ≤ -(1)/(2) + (1)/(4)log_2 3 ≈ -0.103759 < 0); and (iii) the quaternion factor (±i)^(n) = (−1)^(n/2) triggers a mod-4 replica-parity split making the n → 1 limit non-unique even where both branches are strictly positive and normalized to 1 (certified over ℚ at Pythagorean Bloch vectors (2/7, 3/7, 6/7) and (4/9, 4/9, 7/9)). Every algebraic identity is backed by an exact ℚ[i] standard-library Python verifier (4/4 checks, zero floating-point operations) and a companion pure-Init Lean 4 formalization (7/7 constructive theorems, zero sorryAx, externally certified). No prior all-n closed-form proof was found in arXiv, OpenAlex, or Zenodo (searched 18 December 2026; Google Scholar and MathSciNet were not searched).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_happy513-quaternion-multientropy.pdf |  | `1768f5be05283a11eef98ccb606e8a0cd0962551ec4350b3a62542d73954791f` | [Zenodo](https://zenodo.org/records/25406577/files/Jung_2026_happy513-quaternion-multientropy.pdf?download=1) |
| happy513-quaternion-multientropy-reproduction-1.0.0.zip |  | `460e12f9aa36a6bae51349aa97f42ef123a028abdae3125dbbb9239f6cce8802` | [Zenodo](https://zenodo.org/records/25406577/files/happy513-quaternion-multientropy-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Happy513BulkMagicQuaternionMultiEntropyAddendum.lean`: `'Happy513QuaternionMultiEntropy.exact_holography_and_mod4_separation_certs' does not depend on any axioms`
- `verify_happy513_bulk_magic_quaternion_multi_entropy_addendum.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: 4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406577](https://doi.org/10.5281/zenodo.25406577) |

## Cite

```bibtex
@misc{jung25406576,
  author = {Jung, Henry Chan},
  title = {Exact All-n Quaternion and Klein-Four Multi-Entropy and No-Holographicity of Bulk Magic in the [[5,1,3]] HaPPY Code},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406577}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
