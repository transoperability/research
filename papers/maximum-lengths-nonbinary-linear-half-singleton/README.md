# Maximum lengths of nonbinary linear half-Singleton insdel codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25865402](https://doi.org/10.5281/zenodo.25865402) · [All versions: 10.5281/zenodo.25835415](https://doi.org/10.5281/zenodo.25835415) · [Zenodo record](https://zenodo.org/records/25865402)

**Keywords:** insdel codes, half-Singleton bound, Reed-Solomon codes, coding theory, B2AGI, Transoperability, Theory of Transoperability, ToT, Reed--Solomon codes

## Abstract

We study the maximum lengths N_(q)(k) and N_(q)^(*)(k) of linear insertion–deletion (insdel) codes over finite fields 𝔽_(q) (q ≥ 3) attaining the half-Singleton bound and its strict variant. Starting from the MDS rigidity theorem of Qiu, Zhu, Li, and Ling (arXiv:2611.21275v1), every two-dimensional half-Singleton code of length at least six is a Reed–Solomon code, whereas length five admits a single non-Reed–Solomon repeated-symbol pattern. Isolating that pattern proves the all-q threshold N_(q)(2) ≥ 5 if and only if q ≥ 8 and settles N_(q)(2) for every prime power through q = 43 (with N_(q)(2) = 6 for 23 ≤ q ≤ 43). In the strict setting, a characteristic-free generator matrix G_(a) (certified symbolically over ℤ[a]) and exhaustive ternary search prove N_(q)^(*)(2) ≥ 6 if and only if q ≥ 4, while prefix-tree enumeration including zero columns settles N₄^(*)(2) = N₅^(*)(2) = 6. Finally, a universal shortening injection reduces half-Singleton codes of dimension k to strict codes of dimension k − 1, proving N₃(3) = N₄(3) = N₅(3) = 6 and demonstrating that shortening is non-surjective.

Open question. (1) What is the smallest prime power q₇^(*) with N_(q₇^(*))^(*)(2) ≥ 7 (known range 7 ≤ q₇^(*) ≤ 23)? (2) For k ≥ 3, which strict [n − 1, k − 1]_(q) codes lie in the image of shortening, and what is N₇(3)? Start here. Run python3 -I -S -B -W error verify_nonbinary_half_singleton.py to reproduce all base counts (42 strict over 𝔽₄, 126 strict over 𝔽₅, 0/42 and 0/126 lifts), then parameterize the canonical search function in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| maximum-lengths-nonbinary-linear-half-singleton-reproduction-1.0.2.zip | 124,639 | `2a69e16b3b841a7a74a105acff0291590596f8ead29adf3abc611c22661c41f1` | [Zenodo](https://zenodo.org/records/25865402/files/maximum-lengths-nonbinary-linear-half-singleton-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_maximum-lengths-nonbinary-linear-half-singleton.pdf](Jung_2026_maximum-lengths-nonbinary-linear-half-singleton.pdf) | 108,272 | `457da137783a962b34e480667e925f7eae105c0e31fce4acd85963dc034ee37c` | [Zenodo](https://zenodo.org/records/25865402/files/Jung_2026_maximum-lengths-nonbinary-linear-half-singleton.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `nonbinary-half-singleton-lengths-1.0.2.tex`, `verify_nonbinary_half_singleton.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonbinary_half_singleton.py` (-ISB, -ISBO): `NONBINARY_HALF_SINGLETON_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25865402](https://doi.org/10.5281/zenodo.25865402) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25842735](https://doi.org/10.5281/zenodo.25842735) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25835416](https://doi.org/10.5281/zenodo.25835416) |

## Cite

```bibtex
@misc{jung25835415,
  author = {Jung, Henry Chan},
  title = {Maximum lengths of nonbinary linear half-Singleton insdel codes},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865402}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
