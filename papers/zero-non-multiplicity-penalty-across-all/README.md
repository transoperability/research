# Zero Non-Multiplicity Penalty for Numerical Semigroup Type–Dimension Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25720665](https://doi.org/10.5281/zenodo.25720665) · [All versions: 10.5281/zenodo.25472888](https://doi.org/10.5281/zenodo.25472888) · [Zenodo record](https://zenodo.org/records/25720665)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, zero non-multiplicity penalty, numerical semigroup type–dimension bounds, zero non-multiplicity penalty for numerical semigroup type dimension bounds

## Abstract

For a numerical semigroup S ⊆ ℕ with embedding dimension e(S), type t(S), and a minimal generator m ∈ MinGen (S), let d = d_(m)(S) = m − max_(C)N_(m)(C) be the Apéry symmetry drop, where N_(m)(C) counts ordered pairs (u, v) ∈ Ap (S, m)² summing to C. Previous work established the universal sharp ceiling T_(max)^(mingen)(d) = d − 2 for 1 ≤ d ≤ 4 and ⌊(d² − 4d + 2)/2⌋ for d ≥ 5, realized across all d ≥ 1 in the multiplicity lane (m = μ(S)), while non-multiplicity minimal generators (μ(S) < m ∈ MinGen (S)) were known only to achieve ⌊(d − 6)²/2⌋ at height 3 for d ≥ 6 and d − 2 for 1 ≤ d ≤ 5. We prove that the non-multiplicity constraint imposes zero penalty for every symmetry drop d ≥ 1. For every odd d = 2q + 1 ≥ 5 we construct an explicit height-5 boundary-buffered Sidon family 𝒩₅^(odd)(B_(q), K) (K ≥ 0) with μ(S) = m − 1 < m ∈ MinGen (S), unique center C^(*) = 6m, runner-up gap Δ = 4q + 8, and exact excess t(S) − e(S) = (d² − 4d + 1)/2. For every even d = 2q + 2 ≥ 6 we construct a height-4 self-buffering Sidon family 𝒩₄^(even)(B_(q), K) (K ≥ 0) with μ(S) = m − 1 < m ∈ MinGen (S), unique center C^(*) = 6m − 1, runner-up gap Δ = 4q + 6, and exact excess t(S) − e(S) = (d² − 4d + 2)/2. Together with explicit verified witnesses for every low drop 1 ≤ d ≤ 4 in both lanes, this yields the unconditional grand unification T_(max)^(non-mult, mingen)(d) = T_(max)^(mult)(d) = T_(max)^(mingen)(d) for every integer d ≥ 1, improving the prior height-3 non-multiplicity lower bound by exactly +4d − 17 for all d ≥ 6.

Open question. Height-3 threshold in the non-multiplicity lane. The original question of whether height 4 suffices for all odd d ≥ 5 in the non-multiplicity lane has since been resolved affirmatively by [cited in the paper] via a midpoint-buffered height-4 family at center C^(*) = 6m − 1. It remains open whether height 3 can ever attain T^(*)(d) in the non-multiplicity lane (μ(S) < m ∈ MinGen (S)) for any d ≥ 6, or whether height 4 is strictly minimal for all d ≥ 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-non-multiplicity-penalty-across-all-reproduction-1.0.3.zip |  | `bccbe775199a152c3ec405349cbde873d572723302326fdffb7f6f963a589054` | [Zenodo](https://zenodo.org/records/25720665/files/zero-non-multiplicity-penalty-across-all-reproduction-1.0.3.zip?download=1) |
| Jung_2026_zero-non-multiplicity-penalty-across-all.pdf |  | `5305f28faba52b901f2fe8abd8a79fe03bf68de843b3ec1dc874d3b45a1d686a` | [Zenodo](https://zenodo.org/records/25720665/files/Jung_2026_zero-non-multiplicity-penalty-across-all.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_nmzero.py`, `verify_nmzero.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nmzero.py` (-ISB, -ISBO): `ALL CHECKS PASSED (0 errors, exact rational/integer arithmetic).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25720665](https://doi.org/10.5281/zenodo.25720665) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677811](https://doi.org/10.5281/zenodo.25677811) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25479852](https://doi.org/10.5281/zenodo.25479852) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472889](https://doi.org/10.5281/zenodo.25472889) |

## Cite

```bibtex
@misc{jung25472888,
  author = {Jung, Henry Chan},
  title = {Zero Non-Multiplicity Penalty for Numerical Semigroup Type–Dimension Bounds},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25720665}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
