# Universal Simultaneous Maximizer for the Convex-Derivative Cone Under Fixed Support, MAD, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25445791](https://doi.org/10.5281/zenodo.25445791) · [All versions: 10.5281/zenodo.25437616](https://doi.org/10.5281/zenodo.25437616) · [Zenodo record](https://zenodo.org/records/25445791)

**Keywords:** convex derivative cone, simultaneous maximizer, mean absolute deviation, four-point impossibility, dual admissibility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier papers established an order-independent O(1) rational phase diagram and simultaneous three-point maximizer Y_(s, M, d, v)^(*) for all even central moments 𝔼[Y^(2k)] (k ≥ 2) under fixed asymmetric support [−s, M] (0 < s < M, s + M = 1), 𝔼Y = 0, 𝔼|Y| = d ∈ (0, 2sM), and 𝔼Y² = v. Here we remove the polynomial assumption completely and extend every theorem to the entire convex-derivative cone 𝒢_(inc):= {g ∈ C²([0, M]): g^(″) is strictly increasing on (0, M)}—requiring neither even integer exponents nor convexity of g^(″), nor even convexity or non-negativity of g itself. By Rolle’s theorem and Cauchy’s mean value theorem, every g ∈ 𝒢_(inc) satisfies the exact master interval g^(″)(u) < 2a₂(r, u) < g^(″)(r) (0 < u < r ≤ M), yielding a 3-line proof of four-point impossibility, a 4-line strict-convexity proof of regime (B) admissibility via sh_-'(s)=(x_B^2-s^2)[(1)/(2)g''(c)-a_2(M,x_B)]<0, and a 2-line proof of regimes (S), (C), and (Z). Thus Y_(s, M, d, v)^(*) simultaneously maximizes 𝔼[g(|Y|)] across every fractional moment |Y|^(p) (p > 2), cosh (|Y|), and non-convex functions such as |Y|³ − Y². Exact pure-rational verification passes 6/6 checks (24/24 master intervals, 6/6 impossibility gaps, 288/288 primal–dual certificates).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-simultaneous-maximizer-convex-derivative-cone-reproduction-1.0.1.zip | 196,996 | `12e5cf2b5fe1c142b09e68a289b8c388f515953093d3016a82fc6234ff2137a3` | [Zenodo](https://zenodo.org/records/25445791/files/universal-simultaneous-maximizer-convex-derivative-cone-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_universal-simultaneous-maximizer-convex-derivative-cone.pdf](Jung_2026_universal-simultaneous-maximizer-convex-derivative-cone.pdf) | 162,958 | `64f29240df65ef4921e27bdf007a6a7c0883e587cfc1c5870a1f78fa493f29ea` | [Zenodo](https://zenodo.org/records/25445791/files/Jung_2026_universal-simultaneous-maximizer-convex-derivative-cone.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_mmv_convex_deriv_cone.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_convex_deriv_cone.py` (-ISB, -ISBO): `WIT_exp_t5: B=4875931/102900000 S=780239/12478125 C=990733/12862500 Z=23941/300000`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25445791](https://doi.org/10.5281/zenodo.25445791) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25437617](https://doi.org/10.5281/zenodo.25437617) |

## Cite

```bibtex
@misc{jung25437616,
  author = {Jung, Henry Chan},
  title = {Universal Simultaneous Maximizer for the Convex-Derivative Cone Under Fixed Support, MAD, and Variance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445791}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
