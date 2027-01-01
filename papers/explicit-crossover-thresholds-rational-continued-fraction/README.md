# Explicit Crossover Thresholds and Rational Continued-Fraction Brackets for Log-Rice Bias in X-ray Grating Interferometry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25610829](https://doi.org/10.5281/zenodo.25610829) · [All versions: 10.5281/zenodo.25583624](https://doi.org/10.5281/zenodo.25583624) · [Zenodo record](https://zenodo.org/records/25610829)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, explicit crossover thresholds, rational continued-fraction brackets, log-rice bias

## Abstract

In X-ray grating interferometry, Men et al. (arXiv:2612.37197v1) formulated a log-Rice bias model in which the single-scan logarithmic amplitude shift is (1)/(2)(0,x_j) = (1)/(2)E_1(x_j) (following earlier Rician log-amplitude derivations by Salvador et al. and Tristán-Vega et al. and extending second-order Taylor-bias analyses by Ji et al. and Wang et al.). Men et al. established the contrast-retention threshold SNR_1,s ≥ √(-2(1-_0)) (giving 1.177 at 50%, 3.035 at 99%, and a 6.64× photon-count ratio) and an implicit absolute-bias criterion involving Γ⁻¹(0, ⋅), noting only that “the higher of the two thresholds sets the minimum.” Here we work strictly within their high-SNR-reference log-Rice model (Eq. 9) and contribute three exact results. First, we derive the explicit crossover condition separating the contrast-limited and bias-limited regimes: contrast retention dominates if and only if 2δ − 1/N_(s) ≥ E₁(x₀) = (1 − η₀)F(x₀), where F(x) = e^(x)E₁(x), yielding δ_(cross)(99%, N_(s) = 800) ∈ (15397, 15404) × 10⁻⁷ (≈ 0.001540) and critical fringe visibilities V_(s, crit) ∈ (0.1998, 0.2001) at δ = 1/500 and (0.5784, 0.5786) at δ = 1/100. Second, using the classical Stieltjes continued fraction for E₁(x) (Abramowitz–Stegun 5.1.22 / DLMF §6.9), we certify explicit two-sided rational brackets from convergents k ≤ 6 with exact polynomial differential residuals (x, −1, 2x, −4, 12x, −36), replacing the unquantified O(e^(−x)/x) remainder estimate. Third, we certify rigorous rational digit windows for Men et al.’s benchmark quantities—SNR₅₀ ∈ (1.17741, 1.17742), SNR₉₉ ∈ (3.03485, 3.03486), exposure ratio ∈ (6.64385, 6.64386), and |b_p_1^Rice(99%)| = (1)/(2)E_1(100)∈(9147,9154)× 10^-7—and prove the universal unimodal Rice-to-DC bias ratio peak at the unique root x_(*) of e^(x)E₁(x) = 1, localized to (0.379, 0.519) via C₆/C₅ and independently refined to (0.4348, 0.4349) via power-series bounds. All finite arithmetic gates are verified by two independent pure-Fraction Python verifiers and an independent power-series checker (13/13 mutation and negative controls killed).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-crossover-thresholds-rational-continued-fraction-reproduction-1.0.1.zip | 155,803 | `efb6d76c40a80c267f426521a33240b73d822d758f8149ebafe5adb015f7cf19` | [Zenodo](https://zenodo.org/records/25610829/files/explicit-crossover-thresholds-rational-continued-fraction-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_explicit-crossover-thresholds-rational-continued-fraction.pdf](Jung_2026_explicit-crossover-thresholds-rational-continued-fraction.pdf) | 122,117 | `07da41841a2d96881163598953d921d48c3aac248948d6779d9de53fa7c1c0c0` | [Zenodo](https://zenodo.org/records/25610829/files/Jung_2026_explicit-crossover-thresholds-rational-continued-fraction.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LogRiceGrating.lean`: `'LogRiceGrating.thm4_unimodal_peak_and_critical_visibility' does not depend on any axioms`
- `check_independent_logrice.py` (-ISB, -ISBO): `SUMMARY ALL_PASS mutate=0`
- `verify_logrice_thresholds_a.py` (-ISB, -ISBO): `OVERALL_STATUS=PASS`
- `verify_logrice_thresholds_b.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 588d928b44925f76884eebcb23ca32cb865c7b712241f4726107c16ccbbb5d27`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610829](https://doi.org/10.5281/zenodo.25610829) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25583625](https://doi.org/10.5281/zenodo.25583625) |

## Cite

```bibtex
@misc{jung25583624,
  author = {Jung, Henry Chan},
  title = {Explicit Crossover Thresholds and Rational Continued-Fraction Brackets for Log-Rice Bias in X-ray Grating Interferometry},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25610829}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
