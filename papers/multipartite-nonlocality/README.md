# Exact hypercube-orientation bounds and optimality for multipartite nonlocal XOR boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25872233](https://doi.org/10.5281/zenodo.25872233) · [All versions: 10.5281/zenodo.25857068](https://doi.org/10.5281/zenodo.25857068) · [Zenodo record](https://zenodo.org/records/25872233)

**Keywords:** multipartite nonlocality, nonlocal XOR box, Svetlichny bipartition, linear programming duality, Boolean influence, B2AGI, Transoperability, Theory of Transoperability, ToT, \\

## Abstract

We determine exact bounded-error nonadaptive simulation limits for n-partite nonlocal XOR boxes f: {0, 1}^(n) → {0, 1} under mixtures of Svetlichny (n − k, k) bipartitions, addressing two open questions of Amer, Gilani, Høyer, and Rashid (arXiv:2612.48802v1). Writing ϵ_(K)(f) for the least worst-input error over mixtures of bipartitions with smaller part size in K and arbitrary deterministic strategies, we first partition all 256 three-bit Boolean functions under K = {1} into three exact classes (ϵ = 0, 3/16, 1/4) determined by coordinate influences. Second, we prove ϵ_(K)(Q_(n)) = 1/4 for every symmetric quadratic box Q_(n)(x) = C(|x|,2) mod 2 and all n ≥ 2 via parity decomposition and a CHSH-type mixture. Third, we prove dual feasibility of an explicit (n − 1, 1) distribution for AND_(n) (n ≥ 3) and an exact factored gap Δ(n, k) = (2^(k − 1) − 1)(2^(n − k) − 2(n − k)) for the symmetric strategy S_(k)^(*) (n ≥ 4, 2 ≤ k ≤ n − 2). Fourth, exact rational LP duals and explicit random-split primals certify optimal values of ϵ_(K) for AND₄, AND₅, MAJ₆ = TH_(6, 3), TH_(6, 5), and TH_(8, 7), complemented by balanced (m, m) primals of error 1/4 for TH_(2m, 2m − 1) and AND_(2m) (m ≥ 1). All finite checks run in pure integer arithmetic.

Open question. What are closed-form formulas for ϵ_(K)(AND_(n)) and ϵ_(K)(TH_(n, t)) under general split-size sets K, and how far does the Δ(n, k) factorization determine the boundary?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multipartite-nonlocality-reproduction-1.0.3.zip | 136,067 | `3abf92fbcca4118e469a6778cef02bcca9edf54eaf0048fc09d3f59a53920f3b` | [Zenodo](https://zenodo.org/records/25872233/files/multipartite-nonlocality-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_multipartite-nonlocality.pdf](Jung_2026_multipartite-nonlocality.pdf) | 123,558 | `273f0cf422477f17b73258d77bc081a208c8942aa648eceee0d4eec9cabb17fe` | [Zenodo](https://zenodo.org/records/25872233/files/Jung_2026_multipartite-nonlocality.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_nonlocality.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonlocality.py` (-ISB, -ISBO): `PASS_ALL: Hoyer 2612.48802 Multipartite Nonlocality Verified`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25872233](https://doi.org/10.5281/zenodo.25872233) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25868878](https://doi.org/10.5281/zenodo.25868878) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858858](https://doi.org/10.5281/zenodo.25858858) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25857069](https://doi.org/10.5281/zenodo.25857069) |

## Cite

```bibtex
@misc{jung25857068,
  author = {Jung, Henry Chan},
  title = {Exact hypercube-orientation bounds and optimality for multipartite nonlocal XOR boxes},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25872233}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
