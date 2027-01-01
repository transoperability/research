# Sharp 2m+1 Self-Calibration for Rational Stieltjes Responses

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.11 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25755928](https://doi.org/10.5281/zenodo.25755928) · [All versions: 10.5281/zenodo.25332257](https://doi.org/10.5281/zenodo.25332257) · [Zenodo record](https://zenodo.org/records/25755928)

**Keywords:** Stieltjes transform, atomic measure recovery, self-calibration, Hankel moment matrices, common offset bias, exact rational certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We consider recovering a positive atomic measure μ = ∑_i=1^r w_i δ_r_i supported on [L, U] with r ≤ m distinct atoms and total mass ∑_(i)w_(i) ≤ C < H, together with an unknown common additive command bias b^(*), from rational Stieltjes responses W_(μ)(z_(j) + b^(*)) = (H − (z_(j) + b^(*))S_(μ)(z_(j) + b^(*)))/(A + z_(j) + b^(*)) where S_(μ)(x) = ∑_(i)w_(i)/(x + r_(i)) and 0 < A < L < U. First, we prove that any 2m + 1 distinct admissible commands globally identify (b^(*), μ) for every m ≥ 0, closing the gap to the 2m lower bound under interior assumptions via alternating pole residues and a squared rational test with a global supporting line. Second, we turn this uniqueness theorem into a direct exact algorithm requiring no prior knowledge of the true mode count r: the rank of a transformed signed Hankel matrix yields r = rank H_(m)(T(−y)) − 1 before calibration, and a single nonzero polynomial D(b) of exact degree 2r + 1 isolates all candidate biases. Third, under mixed measurement noise (a, ρ) on the standard benchmark (A = 3, H = 30, C = 20, L = 5, U = 10, ρ = 1/100, a = 2633/178920), we obtain strictly distinct blackout ceilings for independent command shifts (d₁ ≈ 78.604, certified globally over all finite designs, anchor commands included) versus a shared additive bias (designs with all z_(j) > d_(b); exact threshold d₂ ∈ (115.705448,115.705449]), a +47.2% higher ceiling (d₂ − d₁ > 37.1). All discrete, rational, and Sturm root-count certificates are independently checked by a pure standard-library Python exact-arithmetic verifier.

Open question. Noisy Hankel rank stability and conditioning. Theorem (in the paper) requires exact population data. When observations carry mixed noise (a, ρ), how does the (r + 1)-st singular value of H_(m)(T(−ŷ)) scale with the minimum pole separation and mode weights, and what certified threshold separates true modes from noise?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-2m-1-self-calibration-bias.pdf |  | `ba18ad5b725e8dcf6016aa6f90961f1c2bff27790f4c9a16b82c2d11cc095e8e` | [Zenodo](https://zenodo.org/records/25755928/files/Jung_2026_sharp-2m-1-self-calibration-bias.pdf?download=1) |
| sharp-2m-1-self-calibration-bias-reproduction-1.0.11.zip |  | `0305740b1ce80eee39baef64de07c3dc775501fded5cb965b85b58d028054783` | [Zenodo](https://zenodo.org/records/25755928/files/sharp-2m-1-self-calibration-bias-reproduction-1.0.11.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_flag05_vita.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_flag05_vita.py` (-ISB, -ISBO): `PASS [4/4] ALL_PASS (common-bias-self-calibration PURE STDLIB)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.11 | 2026-12-29 | [10.5281/zenodo.25755928](https://doi.org/10.5281/zenodo.25755928) |
| 1.0.10 | 2026-12-29 | [10.5281/zenodo.25747972](https://doi.org/10.5281/zenodo.25747972) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25739918](https://doi.org/10.5281/zenodo.25739918) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25735909](https://doi.org/10.5281/zenodo.25735909) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25731879](https://doi.org/10.5281/zenodo.25731879) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25729576](https://doi.org/10.5281/zenodo.25729576) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25727264](https://doi.org/10.5281/zenodo.25727264) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25721181](https://doi.org/10.5281/zenodo.25721181) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25707746](https://doi.org/10.5281/zenodo.25707746) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25332258](https://doi.org/10.5281/zenodo.25332258) |

## Cite

```bibtex
@misc{jung25332257,
  author = {Jung, Henry Chan},
  title = {Sharp 2m+1 Self-Calibration for Rational Stieltjes Responses},
  year = {2026},
  version = {1.0.11},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25755928}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
