# Reversal-shift symmetry and palindromic returns for rich-word projections onto even alphabets

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-27 · Preprint · 28 pages

[Version DOI: 10.5281/zenodo.25668629](https://doi.org/10.5281/zenodo.25668629) · [All versions: 10.5281/zenodo.24748840](https://doi.org/10.5281/zenodo.24748840) · [Zenodo record](https://zenodo.org/records/25668629) · [한국어](README_KO.md)

**Keywords:** combinatorics on words, palindromic richness, repetition thresholds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the rich-word projection problem posed by Dvořáková, Mol and Pelantová, one recursion reproduces their binary and quaternary projection tables and defines candidate morphisms π_(d) on every even alphabet d = 2k ≥ 2 by reversing words and shifting letters by half the alphabet size. Uniformly for every even d = 2k ≥ 2, we prove that the non-marker tails obey the doubling palindromic recurrence P_(n) = P_(n − 1) S(p_(n − 1)) P_(n − 1), that π_(d) belongs to P_(ret) with marker 0 (hence is injective and 0-synchronized), that the reversal-shift symmetry S(π_(d)(φ_(m)^(n)(L))) = π_(d)(φ_(m)^(n + s)(0)) holds for all n ≥ 0, and that the language of z_(d) = π_(d)(u_(2d − 1)) is closed under both reversal R and S with exactly two distinct S-fixed factors of every positive even length 2t ≥ 2. Uniformly for every even d = 2k ≥ 4, we classify all 7k − 6 nonempty zero-free bispecial factors and all 3d − 2 empty-factor bigrams, establishing both ordinary richness and G-richness of z_(d) for every even d ≥ 2 via. Toward the critical exponent, we prove uniformly for every even d = 2k ≥ 4 that every non-marker block P_(n) (0 ≤ n ≤ d − 1) is (2⁺)-power-free, so every nonempty zero-free factor of z_(d) has repetition exponent at most 2 < E^(*)(u_(2d − 1)) and every return word u to any zero-free bispecial factor w satisfies |u| ≥ |w|. We also prove the length-row annihilation h^(T)(M^(s)(M − 2I) − I) = 0, exact matrix correspondence for a_(t), b_(t) (t ≥ 0), half-periodicity g_(s + i) = g_(i), half-period minimum g₀ = (5 ⋅ 3^(d − 1) + 9)/(12(3^(d − 1) − 1)) ≤ 6/13 (attained at i = 0 and i = s), the all-index scalar residual bound |z_(n)| < 5/12 < g₀ ≤ g_(i) (n ≥ 0), single-zero exclusion for repetitions exceeding 2, 0-synchronized bispecial reduction to u_(2d − 1), the shift b_(n + s) − b_(n) = a_(n), and exact lengths |w_(n)| = a_(n) + b_(n) − g_(n mod s) and shortest return-word lengths a_(n) for the initial 0-containing bispecial family {w_(n), S(w_(n))}_(0 ≤ n ≤ s), yielding exponents strictly below E^(*)(u_(2d − 1)). Completing the return-word comparison across all remaining 0-containing bispecial factors for E(z_(d)) = E^(*)(u_(2d − 1)) (d ≥ 6 even) and the odd-alphabet projection problem from seven letters onward remain open. For five letters, Wu gives a projection π(u₉) that is rich with E = E^(*)(u₉), and Correia claims a five-letter rich word with E = 35/17 < E^(*)(u₉), which would refute the lower bound in Conjecture 1.1 at d = 5; both records are pre-review, and we do not rely on them. Finite checks in exact integer and rational arithmetic are summarized.

Open question. Critical exponent for even d ≥ 6. With ordinary richness and G-richness now proved uniformly for all even d ≥ 2 by Theorem (in the paper) and Corollary (in the paper), proving E(z_(d)) = E^(*)(u_(2d − 1)) for even d ≥ 6 remains open. Theorem (in the paper) and Corollary (in the paper) establish |z_(n)| < 5/12 < g₀ ≤ g_(i) uniformly for all even d ≥ 4 and all n ≥ 0, and our finite checks cover prefixes W_(d) at d = 4, 6, 8 (periods p ≤ 300), Theorem (in the paper) settles all zero-free factors …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lingua-rich-even-projections-reproduction-1.0.10.zip |  | `65b1059bb7ca6f5de8cddc4b77958aa3929e82a951ceba2f3f739f35e85fb60c` | [Zenodo](https://zenodo.org/records/25668629/files/lingua-rich-even-projections-reproduction-1.0.10.zip?download=1) |
| Jung_2026_lingua-rich-even-projections.pdf |  | `61c91ecf3172b768621ab9815b96b170964301db81b47a1efb11fe0a37ed8a95` | [Zenodo](https://zenodo.org/records/25668629/files/Jung_2026_lingua-rich-even-projections.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rich_even_20261215.py` (-ISB, -ISBO): `LINGUA_RICH_EVEN_PASS checks=123 fails=0 even_d=2,4..20 matrix_d=4..12 prop74_d=4..10 prefix_d=4,6,8 baseline=2 countere`
- `verify_uniform_0_bispecial_v108.py` (-ISB, -ISBO): `UNIFORM_0_BISPECIAL_V108_PASS checks=3402 fails=0 even_d=4..20 exact_w_d=4,6 neg_controls=2`
- `verify_uniform_initial_residual_v105.py` (-ISB, -ISBO): `UNIFORM_RESIDUAL_V105_PASS checks=120 fails=0 even_d=4..40 induction_d=4..8_horizon=4s counterexamples=3`
- `verify_uniform_richness_v106.py` (-ISB, -ISBO): `UNIFORM_RICHNESS_V106_PASS checks=540 fails=0 even_d=4..20 bruteforce_d=4,6,8 counterexamples=3`
- `verify_uniform_zerofree_exponent_v107.py` (-ISB, -ISBO): `UNIFORM_ZEROFREE_EXPONENT_V107_PASS checks=114 fails=0 even_d_lengths=4..20 exhaustive_d=4,6,8 threshold_violation_check`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25668629](https://doi.org/10.5281/zenodo.25668629) |
| 1.0.9 | 2026-12-26 | [10.5281/zenodo.25640675](https://doi.org/10.5281/zenodo.25640675) |
| 1.0.8 | 2026-12-25 | [10.5281/zenodo.25627005](https://doi.org/10.5281/zenodo.25627005) |

## Cite

```bibtex
@misc{jung24748840,
  author = {Jung, Henry Chan},
  title = {Reversal-shift symmetry and palindromic returns for rich-word projections onto even alphabets},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668629}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
