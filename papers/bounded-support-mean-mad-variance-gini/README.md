# Sharp Gini mean difference envelopes for three prescribed moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25803525](https://doi.org/10.5281/zenodo.25803525) · [All versions: 10.5281/zenodo.25322833](https://doi.org/10.5281/zenodo.25322833) · [Zenodo record](https://zenodo.org/records/25803525)

**Keywords:** Gini mean difference, mean-MAD-variance envelopes, quadratic-CDF certificate, unimodal separation, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine sharp upper envelopes, and a sharp-when-feasible lower bound, for the Gini Mean Difference (GMD) Δ(Y) = 𝔼[|Y − Y^(′)|] = 2∫₀¹F(x)(1 − F(x)) dx over all distributions Y ∈ [0, 1] sharing a prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²]. First, Jensen’s inequality gives the universal lower bound Δ(Y) ≥ d, sharp whenever a two-point law on [0, 1] is moment-feasible. Second, using the exact quadratic–CDF identity 2F(1 − F) = 2(F^(*))² + 2(1 − 2F^(*))F − 2(F − F^(*))², we prove a sharp two-regime upper envelope: for v≥(4)/(3)d^2 with interior reach h=(3v)/(2d)(μ,1-μ), Δ(Y)≤ 2d-(8d^3)/(9v), uniquely attained by p Unif[μ − h, μ + h] + (1 − p)δ_(μ) with p=(4d^2)/(3v); for d^2<v<(4)/(3)d^2 with h=d+√(3(v-d^2))(μ,1-μ), Δ(Y)≤ d+√((v-d^2)/3), uniquely attained by Unif([μ − h, μ − c] ∪ [μ + c, μ + h]) with c=d-√(3(v-d^2)), while at v = d² the two-atom law at μ ± d is unique with Δ = d (and the same two-regime envelope remains sharp on all of ℝ without support restriction; Corollary). Finally, restricting to μ-unimodal distributions via Khintchine’s representation Y = μ + U(T − μ) enforces v≥(4)/(3)d^2 and the universal bound Δ≥(4)/(3)d (with equality exactly for the two-reach laws ab = d(a + b), a + b = 3v/d; the symmetric case a = b is the uniform law). At (μ,d,v)=((1)/(2),(1)/(5),(1)/(16)), the unrestricted GMD interval is [(1)/(5),(322)/(1125)], the mode-centered unimodal maximum is (322)/(1125), the three-point mixing law in Proposition has GMD (17)/(60), and every mode-centered unimodal law in this class has GMD strictly greater than (4)/(15). In fact the unimodal minimum equals (17)/(60) (), so the lower-bound separation ratio equals (17)/(12) and the range compression factor equals (388)/(13).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bounded-support-mean-mad-variance-gini.pdf |  | `ea1437c06496aa7eabe038de70d5976c409e1898cff29f1ad44d386f06e05e3a` | [Zenodo](https://zenodo.org/records/25803525/files/Jung_2026_bounded-support-mean-mad-variance-gini.pdf?download=1) |
| bounded-support-mean-mad-variance-gini-reproduction-1.0.10.zip |  | `90ff189172a9e6e45d5fde80cee29b0bda3d028cb32bb8672282ebe9bc3d33ee` | [Zenodo](https://zenodo.org/records/25803525/files/bounded-support-mean-mad-variance-gini-reproduction-1.0.10.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_gini_gmd_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_gini_gmd_envelopes.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-31 | [10.5281/zenodo.25803525](https://doi.org/10.5281/zenodo.25803525) |
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25796174](https://doi.org/10.5281/zenodo.25796174) |
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25791614](https://doi.org/10.5281/zenodo.25791614) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25790414](https://doi.org/10.5281/zenodo.25790414) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25786136](https://doi.org/10.5281/zenodo.25786136) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25774575](https://doi.org/10.5281/zenodo.25774575) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25771203](https://doi.org/10.5281/zenodo.25771203) |
| 1.0.3 | 2026-12-21 | [10.5281/zenodo.25490366](https://doi.org/10.5281/zenodo.25490366) |
| 1.0.2 | 2026-12-20 | [10.5281/zenodo.25438855](https://doi.org/10.5281/zenodo.25438855) |

## Cite

```bibtex
@misc{jung25322833,
  author = {Jung, Henry Chan},
  title = {Sharp Gini mean difference envelopes for three prescribed moments},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25803525}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
