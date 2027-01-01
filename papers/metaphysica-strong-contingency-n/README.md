# Universal irreflexive reductions, exact labelled enumeration, unified generating functions, and frame-class separation for strong-contingency logic

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25659224](https://doi.org/10.5281/zenodo.25659224) · [All versions: 10.5281/zenodo.25065147](https://doi.org/10.5281/zenodo.25065147) · [Zenodo record](https://zenodo.org/records/25659224)

**Keywords:** modal logic, strong contingency, Kripke frames, irreflexive reduction, labelled enumeration, exponential generating functions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Jie Fan’s logic of strong contingency, a formula is judged at a world solely by its truth values at the successors distinct from that world, so every Kripke frame validates the same formulas as its irreflexive reduction R^(−T) = R Δ_(W). Prior version v1.0.1 (doi:10.5281/zenodo.25078992) established finite counts on n ≤ 4 worlds and lower bounds at n = 5, leaving the general statements for arbitrary sets of worlds, the n = 5 equalities, frame soundness, and the trivial-sink dichotomy unproved. We prove all four families of general results. First, for an arbitrary (finite or infinite) set W, we prove K4^(−T) = KD4^(−T) = S4^(−T) = WT_(ir) (bijecting onto preorders via reflexive closure), KB5^(−T) = S5^(−T) = Eq_(ir), and a canonical, unique source-and-clique decomposition yielding K45^(−T) = KD45^(−T) and K5^(−T) = KD5^(−T) together with exact bijections KD45(W) ≅ K45^(−T)(W) and KD5(W) ≅ K5^(−T)(W). Second, for every n ≥ 1, this proves exact labelled counts |S5_(n)^(−T)| = B_(n), |K45_(n)^(−T)| = F₄₅(n), and |K5_(n)^(−T)| = F₅(n)—settling n = 5 at 552 and 1,962 both analytically and by lossless branch-and-bound enumeration of all 3,163 Euclidean relations—and yields unified connected-component exponential generating functions exp (e^(x) − 1), exp (e^(2x) − e^(x)), and (∑_b≥ 1(x^b)/(b!)e^(2^b-1)x), pure-integer recurrences, and exact fiber-size binomial transforms |K5_n|=∑_j=0^nC(n,j)F_5(j) and |K45_n|=∑_j=0^nC(n,j)F_45(j). Third, we prove universal frame soundness of six guarded schemata on arbitrary frames, unconditionally establishing the strict independence of A5_(3cell) from Log (K4) + A5_(eucl) and the complete six-logic strict inclusion lattice. Fourth, we prove the trivial-sink dichotomy for maximal consistent sets of any normal-guarded extension containing A5_(3cell). A zero-float, zero-division pure-integer Python script independently checks all finite enumerations, recurrences, and separating witnesses.

Open question. Hilbert-style strong completeness: Combining Theorem (in the paper) with canonical-frame completions to establish strong completeness of explicit Hilbert systems for Log (K4), Log (K5), Log (K45), and Log (S5) (and comparing them verbatim with the full text of [cited in the paper]) remains open here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| metaphysica-strong-contingency-n-reproduction-1.0.2.zip |  | `2921640720553c00e2822f65f02e58d24d8cb2903cef94a95532bbd3e8c4f8a4` | [Zenodo](https://zenodo.org/records/25659224/files/metaphysica-strong-contingency-n-reproduction-1.0.2.zip?download=1) |
| Jung_2026_metaphysica-strong-contingency-n.pdf |  | `3faac3f81810a568e96d1cf124b881328e59054594523259552d826dcd267699` | [Zenodo](https://zenodo.org/records/25659224/files/Jung_2026_metaphysica-strong-contingency-n.pdf?download=1) |

## Machine check before release

- `verify_strong_contingency.py` (-ISB, -ISBO): `STRONG_CONTINGENCY_PASS pos=9/9 neg=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25659224](https://doi.org/10.5281/zenodo.25659224) |
| 1.0.1 | 2026-12-12 | [10.5281/zenodo.25078992](https://doi.org/10.5281/zenodo.25078992) |

## Cite

```bibtex
@misc{jung25065147,
  author = {Jung, Henry Chan},
  title = {Universal irreflexive reductions, exact labelled enumeration, unified generating functions, and frame-class separation for strong-contingency logic},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25659224}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
