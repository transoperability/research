# Bounded-Support Mean–MAD–Variance Gini Mean Difference Envelopes: Exact Quadratic–CDF Certificates, Unimodal Separation, and the 4d^2/(3v) Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25490366](https://doi.org/10.5281/zenodo.25490366) · [All versions: 10.5281/zenodo.25322833](https://doi.org/10.5281/zenodo.25322833) · [Zenodo record](https://zenodo.org/records/25490366)

**Keywords:** Gini mean difference, mean-MAD-variance envelopes, quadratic-CDF certificate, unimodal separation, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine sharp lower and upper envelopes for the Gini Mean Difference (GMD) Δ(Y) = 𝔼[|Y − Y^(′)|] = 2∫₀¹F(x)(1 − F(x)) dx over all distributions Y ∈ [0, 1] sharing a prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²]. First, Jensen’s inequality gives the universal lower bound Δ(Y) ≥ d, sharp whenever a two-point law on [0, 1] is moment-feasible. Second, using the exact quadratic–CDF identity 2F(1 − F) = 2(F^(*))² + 2(1 − 2F^(*))F − 2(F − F^(*))², we prove a sharp two-regime upper envelope: for v≥(4)/(3)d^2 with interior reach h=(3v)/(2d)(μ,1-μ), Δ(Y)≤ 2d-(8d^3)/(9v), uniquely attained by p Unif[μ − h, μ + h] + (1 − p)δ_(μ) with p=(4d^2)/(3v); for d^2<v<(4)/(3)d^2 with h=d+√(3(v-d^2))(μ,1-μ), Δ(Y)≤ d+√((v-d^2)/3), uniquely attained by Unif([μ − h, μ − c] ∪ [μ + c, μ + h]) with c=d-√(3(v-d^2)), while at v = d² the two-atom law at μ ± d is unique with Δ = d. Finally, restricting to μ-unimodal distributions via Khintchine’s representation Y = μ + U(T − μ) enforces v≥(4)/(3)d^2 and the universal bound Δ≥(4)/(3)d (attained by the uniform law, and more generally by the two-reach laws ab = d(a + b), a + b = 3v/d). At (μ,d,v)=((1)/(2),(1)/(5),(1)/(16)), the unrestricted GMD interval is [(1)/(5),(322)/(1125)], the mode-centered unimodal maximum is (322)/(1125), the three-point mixing law in Proposition has GMD (17)/(60), and every mode-centered unimodal law in this class has GMD strictly greater than (4)/(15). Thus the unimodal minimum lies in ((4)/(15),(17)/(60)], the lower-bound separation ratio lies in ((4)/(3),(17)/(12)], and the range compression factor lies in ((97)/(22),(388)/(13)].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-gini-reproduction-1.0.3.zip | 139,782 | `6caf6807b9694479bcb03cd2e2585fe1e65878e0728274fb1b4f88d2301703bd` | [Zenodo](https://zenodo.org/records/25490366/files/bounded-support-mean-mad-variance-gini-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_bounded-support-mean-mad-variance-gini.pdf](Jung_2026_bounded-support-mean-mad-variance-gini.pdf) | 128,424 | `72e35fc9ca027214a617d5bfa51425ff45b677782024c16ba1b15341fbb66e9e` | [Zenodo](https://zenodo.org/records/25490366/files/Jung_2026_bounded-support-mean-mad-variance-gini.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_gini_gmd_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_gini_gmd_envelopes.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-21 | [10.5281/zenodo.25490366](https://doi.org/10.5281/zenodo.25490366) |
| 1.0.2 | 2026-12-20 | [10.5281/zenodo.25438855](https://doi.org/10.5281/zenodo.25438855) |
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25322834](https://doi.org/10.5281/zenodo.25322834) |

## Cite

```bibtex
@misc{jung25322833,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Gini Mean Difference Envelopes: Exact Quadratic–CDF Certificates, Unimodal Separation, and the 4d^2/(3v) Threshold},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25490366}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
