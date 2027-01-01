# Family Dependence of Unlabeled Test-Time Adaptation and Single-Marginal Ceilings in Domain Shattering

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.13 · 2026-12-30 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25766446](https://doi.org/10.5281/zenodo.25766446) · [All versions: 10.5281/zenodo.25616459](https://doi.org/10.5281/zenodo.25616459) · [Zenodo record](https://zenodo.org/records/25766446)

**Keywords:** domain generalization, domain shattering dimension, unlabeled test-time adaptation, fat-shattering dimension, proper versus improper learning, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\medskip

## Abstract

Dwork, Hu, and Shao (arXiv:2506.16704v3, NeurIPS 2025) characterize the domain sample complexity of domain generalization up to constant and logarithmic factors via the domain shattering dimension gdim(ℋ, 𝒢, τ, α), and leave open, among the questions in Section 7, whether unlabeled samples from an unseen test domain can beat the Ω(gdim) lower bound (Question A, p. 20), and whether the gap between upper and lower bounds in both augmentation and error threshold τ^(′) versus τ can be narrowed (Question B, p. 19). We show that the answer to Question A depends strongly on the domain family through two contrasting constructions: when the anchor distribution is a point mass δ_((x₀, b₀)) with x₀ outside the supports of the shattered marginals and h(x₀) = b₀ for every h ∈ ℋ (the label-agreement condition of Footnote 3 of), a two-hypothesis proper switching rule reduces the labeled training-domain complexity to zero on {𝒟₀, 𝒟₁, …, 𝒟_(d), 𝒟₁^(′), …, 𝒟_(d)^(′)} using u = ⌈ln (1/γ)/ln (1/λ)⌉ unlabeled test samples; conversely, a marginal-matched family of point masses preserves an Ω((d + ln (1/δ))/n) error lower bound at the exact threshold τ even given full oracle access to the test marginal, its minimax expected error is exactly (d)/(2(n+1))((n)/(n+1))^n for d ≤ n + 1 and 12(1-1/d)^n for d ≥ n + 1 (the two expressions agree at d = n + 1), so the coefficient 1/(2e) of d/n is sharp for expected error, and the optimal free mass q^(⋆) in the high-probability bound is completely determined for every δ > 0. On Question B, we provide partial structure: we record a τ-sharpened balanced-slice ceiling on single-marginal fibers (complementing the classical linear fat-shattering bound gdim < 1/α²), note a subadditive marginal-multiplicity lower bound of ⌊dα²⌋ + 1 distinct marginals, give a majority-vote witness matching the 1/α² ceiling up to constant factors, settle the single-marginal order as sup_(ℋ, μ)gdim(ℋ, 𝒢_(μ), τ, α) = Θ(τ²/α²) for α ≤ τ/2 (between τ²/(2α²) and 18τ²/α²; the asymptotic constant lies in [8/π, min {16, 4(1 − τ)/τ, 2/(πτ²)}] and equals 8/π at τ = 1/2), and present a three-region construction separating proper from improper learners at the exact threshold τ under pairwise companion augmentation (note that this separation does not close the affine-augmentation τ^(′) lower bound of Claim 4.5 of, which applies to improper learners as well). Full characterizations of both Question A and Question B remain open.

Open question. Both Question A and Question B remain open in full generality: there is no tight complexity measure characterizing test-time unlabeled domain adaptation across all families 𝒢, no tightening of the log²n factor in Theorem 4.1 of [cited in the paper], and the sharp asymptotic constant in sup_(ℋ, μ)gdim(ℋ, 𝒢_(μ), τ, α), measured in units of τ²/α² as α → 0, is not determined here for τ < 1/2. At τ = 1/2 it is 8/π, i.e. sup ∼ 2/(πα²): the lower bound is the witness of Theorem (in the paper)(ii), and … Start here. Starting from the diluted majority-vote witness of Theorem (in the paper)(ii), for τ < 1/2, test whether non-uniform anchor weights or asymmetric label biases push the lower constant above 8/π toward min {16, 4(1 − τ)/τ, 2/(πτ²)}, noting …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_family-dependence-unlabeled-test-time-adaptation.pdf |  | `92aaa17c0b3edc7876f62a6be777d92eeac2ec98f2c96c79e0c27e2c114c7a70` | [Zenodo](https://zenodo.org/records/25766446/files/Jung_2026_family-dependence-unlabeled-test-time-adaptation.pdf?download=1) |
| family-dependence-unlabeled-test-time-adaptation-reproduction-1.0.13.zip |  | `c58f5d09e812591dc7a601bb4c85c590e0c5ae20c224ac1a2f20d6824e3fb265` | [Zenodo](https://zenodo.org/records/25766446/files/family-dependence-unlabeled-test-time-adaptation-reproduction-1.0.13.zip?download=1) |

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
| 1.0.13 | 2026-12-30 | [10.5281/zenodo.25766446](https://doi.org/10.5281/zenodo.25766446) |
| 1.0.12 | 2026-12-29 | [10.5281/zenodo.25754409](https://doi.org/10.5281/zenodo.25754409) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25746298](https://doi.org/10.5281/zenodo.25746298) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25740119](https://doi.org/10.5281/zenodo.25740119) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25736204](https://doi.org/10.5281/zenodo.25736204) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25721429](https://doi.org/10.5281/zenodo.25721429) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25705565](https://doi.org/10.5281/zenodo.25705565) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25664245](https://doi.org/10.5281/zenodo.25664245) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643398](https://doi.org/10.5281/zenodo.25643398) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631349](https://doi.org/10.5281/zenodo.25631349) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616460](https://doi.org/10.5281/zenodo.25616460) |

## Cite

```bibtex
@misc{jung25616459,
  author = {Jung, Henry Chan},
  title = {Family Dependence of Unlabeled Test-Time Adaptation and Single-Marginal Ceilings in Domain Shattering},
  year = {2026},
  version = {1.0.13},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25766446}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
