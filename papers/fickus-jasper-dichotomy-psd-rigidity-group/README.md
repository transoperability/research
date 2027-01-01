# Fickus–Jasper Dichotomy and PSD Rigidity for Group Divisible ETFs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25867816](https://doi.org/10.5281/zenodo.25867816) · [All versions: 10.5281/zenodo.25822149](https://doi.org/10.5281/zenodo.25822149) · [Zenodo record](https://zenodo.org/records/25867816)

**Keywords:** equiangular tight frames, group divisible designs, Fickus-Jasper conjecture, affine planes, Hadamard matrices, resolvable BIBDs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Zhang and Cao (arXiv:2612.40311v1, 2026) built complex equiangular tight frames ETF(d(k, u), N(k, u)) from T_(k)-GDD((k − 2)^(u)) designs (Construction 2.1), noted that Theorem 1.1(i) (α ≥ 2) disproves Fickus and Jasper’s Conjecture 5.1, flagged T₇-GDD(5¹⁵) → ETF(165,616) as the first open odd-k > 3 real-ETF case, and built a standalone complex ETF(66,352) from a resolvable (28, 4, 1)-BIBD (§3). We prove that whenever a T_(k)-GDD((k − 2)^(u)) exists (odd k ≥ 5, odd u ≥ k), the resulting ETF violates Fickus–Jasper Conjecture 5.1 if and only if u ≢ 1 (mod k); for admissible parameters without a known design this is a parameter-level dichotomy, not yet a counterexample. We also deduce an affine-plane/Bruck–Ryser obstruction showing why u = 15 is the smallest admissible u not excluded at k = 7, isolate the region k ≡ 3 (mod 4), u ≡ 3 (mod 8) (u ≥ 11) where Sustik–Tropp passes while Construction 2.1’s Hadamard route is unavailable, and prove that within §3’s lifting model for resolvable (v, k, 1)-BIBDs (g = 1) with replication gap t = r − s ≥ 2, Welch equality and complex PSD rigidity uniquely force (t, k) = (2, 4), i.e. ETF(66,352).

Open question. (1) Theorem 4 excludes t = 1 (affine planes), where the PSD obstruction vanishes and c₂ = 1 + (k + 1)s/k relates to Steiner-type liftings; it also excludes g ≥ 2 resolvable k-GDDs and non-uniform liftings. (2) Inside the region k ≡ 3 (mod 4), admissible u ≡ 3 (mod 8) (u ≥ 11), it remains open whether the Hadamard matrix can be replaced by a real conference matrix, and the existence of a real ETF by any construction remains open in general (it is settled positively at (k, u) = (3, 19)). (3) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_fickus-jasper-dichotomy-psd-rigidity-group.pdf](Jung_2026_fickus-jasper-dichotomy-psd-rigidity-group.pdf) | 112,266 | `222a9bd0237eb1f475682051697c7015faabb048450173d60bdf6d999b1fa7d1` | [Zenodo](https://zenodo.org/records/25867816/files/Jung_2026_fickus-jasper-dichotomy-psd-rigidity-group.pdf?download=1) |
| fickus-jasper-dichotomy-psd-rigidity-group-reproduction-1.0.2.zip | 137,118 | `0e121abfd423da9247aa6d0db2db8f35300411b585f6c9f0a3d3c5ff8295f552` | [Zenodo](https://zenodo.org/records/25867816/files/fickus-jasper-dichotomy-psd-rigidity-group-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `MANIFEST.json`, `README.md`, `SHA256SUMS`, `ZHANG_CAO_2612_40311_TK_GDD_ETF_RIGIDITY_AND_FICKUS_JASPER_DICHOTOMY.lean`, `tk-gdd-etf-rigidity.tex`, `verify_zhang_cao_2612_40311.py`, `verify_zhang_cao_2612_40311_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ZHANG_CAO_2612_40311_TK_GDD_ETF_RIGIDITY_AND_FICKUS_JASPER_DICHOTOMY.lean`: `'TkGddEtfRigidity.thm16_etf_66_352_classification' depends on axioms: [propext]`
- `verify_zhang_cao_2612_40311_c99.c` (-O0, -O3): `PASS_ALL`
- `verify_zhang_cao_2612_40311.py` (-ISB, -ISBO): `PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25867816](https://doi.org/10.5281/zenodo.25867816) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25832216](https://doi.org/10.5281/zenodo.25832216) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822150](https://doi.org/10.5281/zenodo.25822150) |

## Cite

```bibtex
@misc{jung25822149,
  author = {Jung, Henry Chan},
  title = {Fickus–Jasper Dichotomy and PSD Rigidity for Group Divisible ETFs},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867816}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
