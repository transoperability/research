# Family Dependence of Unlabeled Test-Time Adaptation and Single-Marginal Ceilings in Domain Shattering

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25643398](https://doi.org/10.5281/zenodo.25643398) · [All versions: 10.5281/zenodo.25616459](https://doi.org/10.5281/zenodo.25616459) · [Zenodo record](https://zenodo.org/records/25643398)

**Keywords:** domain generalization, domain shattering dimension, unlabeled test-time adaptation, fat-shattering dimension, proper versus improper learning, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Dwork, Hu, and Shao (arXiv:2506.16704v3, NeurIPS 2025) characterize the domain sample complexity of domain generalization up to constant and logarithmic factors via the domain shattering dimension gdim(ℋ, 𝒢, τ, α), and leave open, among the questions in Section 7, whether unlabeled samples from an unseen test domain can beat the Ω(gdim) lower bound (Question A, p. 20), and whether the gap between upper and lower bounds in both augmentation and error threshold τ^(′) versus τ can be narrowed (Question B, p. 19). We show that the answer to Question A depends strongly on the domain family through two contrasting constructions: when the anchor distribution is a point mass δ_((x₀, b₀)) with x₀ outside the supports of the shattered marginals and h(x₀) = b₀ for every h ∈ ℋ (the label-agreement condition of Footnote 3 of), a two-hypothesis proper switching rule reduces the labeled training-domain complexity to zero on {𝒟₀, 𝒟₁, …, 𝒟_(d), 𝒟₁^(′), …, 𝒟_(d)^(′)} using u = ⌈ln (1/γ)/ln (1/λ)⌉ unlabeled test samples; conversely, a marginal-matched family of point masses preserves an Ω((d + ln (1/δ))/n) error lower bound at the exact threshold τ even given full oracle access to the test marginal. On Question B, we provide partial structure: we record a τ-sharpened balanced-slice ceiling on single-marginal fibers (complementing the classical linear fat-shattering bound gdim < 1/α²), note a subadditive marginal-multiplicity lower bound of ⌊dα²⌋ + 1 distinct marginals, give a majority-vote witness matching the 1/α² ceiling up to constant factors, and present a three-region construction separating proper from improper learners at the exact threshold τ under pairwise companion augmentation (note that this separation does not close the affine-augmentation τ^(′) lower bound of Claim 4.5 of, which applies to improper learners as well). Full characterizations of both Question A and Question B remain open.

Open question. Both Question A and Question B remain open in full generality: there is no tight complexity measure characterizing test-time unlabeled domain adaptation across all families 𝒢, no tightening of the log²n factor in Theorem 4.1 of [cited in the paper], and the exact τ-exponent of sup_(ℋ, μ)gdim(ℋ, 𝒢_(μ), τ, α) as τ → 0 with α ≪ τ is open: Theorem (in the paper)(b) gives O(τ/α²), while no matching-order Ω(τ²/α²) lower construction is proved here. Note also that Theorem (in the paper) separates … Start here. Begin with the finite majority-vote fiber of Theorem (in the paper)(d) scaled by an anchor distribution of weight 1 − cτ, testing whether α-shattering scales as Θ(τ/α²) or Θ(τ²/α²) for d ≤ 15.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| family-dependence-unlabeled-test-time-adaptation-reproduction-1.0.2.zip | 192,446 | `e9dd24befe3a94aa81d04a777955fe469113ab59da60126b6c409fd4fb482bab` | [Zenodo](https://zenodo.org/records/25643398/files/family-dependence-unlabeled-test-time-adaptation-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_family-dependence-unlabeled-test-time-adaptation.pdf](Jung_2026_family-dependence-unlabeled-test-time-adaptation.pdf) | 151,691 | `47524d3fe9bf02a61cd6a075990ae15ceb2c02a1a08b53c9edaa9b63a0077248` | [Zenodo](https://zenodo.org/records/25643398/files/Jung_2026_family-dependence-unlabeled-test-time-adaptation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `domain-shattering-unlabeled-adaptation.tex`, `logs`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `dwork_2506_16704_domain_shattering_gaps.lean`: ` Quot.sound]`
- `verify_dwork_2506_16704.c` (-O0, -O3): `SUMMARY PASS=50 TOTAL=50 FNV1A_64=1bb57882a45c2e1e`
- `check_independent_domain_shattering.py` (-ISB, -ISBO): `RESULT PASS`
- `verify_dwork_2506_16704.py` (-ISB, -ISBO): `SUMMARY PASS=50 TOTAL=50 FNV1A_64=1bb57882a45c2e1e`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643398](https://doi.org/10.5281/zenodo.25643398) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631349](https://doi.org/10.5281/zenodo.25631349) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616460](https://doi.org/10.5281/zenodo.25616460) |

## Cite

```bibtex
@misc{jung25616459,
  author = {Jung, Henry Chan},
  title = {Family Dependence of Unlabeled Test-Time Adaptation and Single-Marginal Ceilings in Domain Shattering},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643398}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
