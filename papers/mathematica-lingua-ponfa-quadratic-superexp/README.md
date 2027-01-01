# For every s>=3, s+1 binary partially ordered automata with s states meet in a finite language of s^Theta(s) words

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-14 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25171437](https://doi.org/10.5281/zenodo.25171437) · [All versions: 10.5281/zenodo.25022757](https://doi.org/10.5281/zenodo.25022757) · [Zenodo record](https://zenodo.org/records/25171437)

**Keywords:** partially ordered automata, nondeterministic finite automata, intersection of regular languages, finite languages, language generation in the limit, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How many words can survive when several infinite languages have a finite intersection? For each integer s ≥ 3 we give s + 1 binary partially ordered nondeterministic automata with s states each. One automaton fixes the number of separators. Each remaining automaton bounds a single block, so the number of common words is a product of independent block counts. The intersection contains s^Θ(s) words, with longest word of length floor((3s² − 2s − 4)/4). For s = 7 this gives 43,200 words of maximum length 32. We compare the construction with the product-depth bound in Butoi and Cotterell and provide two exact Python checks.
Open question. Theorems (in the paper) and (in the paper) together pin down L(2, s) = 2(s − 1) exactly and establish ℓ(s) ≤ L(s + 1, s) ≤ s² − 1 together with s^(Θ(s)) = P(s) ≤ N(s + 1, s) ≤ 2^(s²) − 1. We leave four questions unanswered. First, does the following limit exist, and if so, what is its value: lim_(s → ∞)L(s + 1, s)/s² ∈ [3/4, 1]? Second, what is the true asymptotic order of log₂N(s + 1, s) between Θ(slog s) and O(s²)? Third, can some other family with fewer than s + 1 factors reach the count …

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf](Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf) | 118,428 | `md5:81035c1ddabb620867b164bec00c3694` | [Zenodo](https://zenodo.org/records/25171437/files/Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf?download=1) |
| mathematica-lingua-ponfa-quadratic-superexp-reproduction-1.0.3.zip | 138,357 | `md5:1b8b335a627ff032b2c5eb6931b2efc1` | [Zenodo](https://zenodo.org/records/25171437/files/mathematica-lingua-ponfa-quadratic-superexp-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-14 | [10.5281/zenodo.25171437](https://doi.org/10.5281/zenodo.25171437) |
| 1.0.2 | 2026-12-11 | [10.5281/zenodo.25079402](https://doi.org/10.5281/zenodo.25079402) |
| 1.0.1 | 2026-12-11 | [10.5281/zenodo.25065279](https://doi.org/10.5281/zenodo.25065279) |
| 1.0.0 | 2026-12-10 | [10.5281/zenodo.25022759](https://doi.org/10.5281/zenodo.25022759) |

## Cite

```bibtex
@misc{jung25022757,
  author = {Jung, Henry Chan},
  title = {For every s>=3, s+1 binary partially ordered automata with s states meet in a finite language of s^Theta(s) words},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25171437}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
