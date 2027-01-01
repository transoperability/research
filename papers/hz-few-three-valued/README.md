# Polynomial-Time ε-Equilibria and Rational Exact Equilibrium Existence for Hylland–Zeckhauser Markets with Few Three-Valued Buyers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25596087](https://doi.org/10.5281/zenodo.25596087) · [All versions: 10.5281/zenodo.25596086](https://doi.org/10.5281/zenodo.25596086) · [Zenodo record](https://zenodo.org/records/25596087)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, polynomial-time ε-equilibria, rational exact equilibrium existence, hylland–zeckhauser markets

## Abstract

Panageas, Shein, Taherijam, and Vazirani (arXiv:2610.35848v2, 3 November 2026; v1, 26 October 2026) prove that computing a normalized additive ε-equilibrium in Hylland–Zeckhauser (HZ) markets with three-valued utilities {0, a, 1} is PPAD-hard when all N buyers may use all three values, while the bi-valued case (k = 0) is polynomial-time solvable. Their Section 7 open problem asks whether, when only k buyers use all three values in {0, a, 1} and all remaining buyers use at most two, a normalized additive ε-equilibrium can be computed in time polynomial in N and 1/ε for every fixed k. We answer this first question affirmatively (): via a submodular price-floor reduction and grid rounding over the 2k threshold parameters of the k three-valued buyers, a normalized additive ε-equilibrium can be computed in time (O(k))^(2k) ε^(−2k − 1) poly(N). This is consistent with PPAD-hardness: at ε = ε^(*)/N the running time is N^(O(k)), whereas the hardness construction requires k = N. The stronger goal f(k) poly(N, 1/ε) remains open. For k = 1, we establish an existence result (): every k = 1 market has a rational exact equilibrium of the form p^(min)(L(q)). Not all equilibria need be rational or unique, as illustrated by a 4 × 4 witness having a continuum of exact equilibria with every p₃ ∈ [2/3, 1]. All companion Python and C verifiers check finite instances and identities only (60/60 identical in Python and C; 11/11 independent checks with 5/5 mutations rejected).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_hz-few-three-valued.pdf](Jung_2026_hz-few-three-valued.pdf) | 112,535 | `a7f308b12dcc425275649a0207e908290f29f4da89e1cfd33a3fcbdf15b5171c` | [Zenodo](https://zenodo.org/records/25596087/files/Jung_2026_hz-few-three-valued.pdf?download=1) |
| hz-few-three-valued-reproduction-1.0.0.zip | 146,456 | `15b41227b25cd40070aa1b329de7d23ef319650b2707ca36b06876201cf01363` | [Zenodo](https://zenodo.org/records/25596087/files/hz-few-three-valued-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `VaziraniHZFewThreeValued.lean`: `'VaziraniHZFewThreeValued.thm16_k2_cubic_no_rational_root' does not depend on any axioms`
- `verify_hz_few_three_valued_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_hz.py` (-ISB, -ISBO): `STATUS=PASS`
- `verify_hz_few_three_valued.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25596087](https://doi.org/10.5281/zenodo.25596087) |

## Cite

```bibtex
@misc{jung25596086,
  author = {Jung, Henry Chan},
  title = {Polynomial-Time ε-Equilibria and Rational Exact Equilibrium Existence for Hylland–Zeckhauser Markets with Few Three-Valued Buyers},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25596087}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
