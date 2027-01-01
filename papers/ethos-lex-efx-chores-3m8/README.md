# A certificate proof of EFX existence for three agents and eight chores

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.24985034](https://doi.org/10.5281/zenodo.24985034) · [All versions: 10.5281/zenodo.24792930](https://doi.org/10.5281/zenodo.24792930) · [Zenodo record](https://zenodo.org/records/24985034) · [한국어](README_KO.md)

**Keywords:** fair division, chore allocation, EFX, Lean 4, Farkas certificates, DRAT, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Zhang's Theorem 2 establishes that eight chores with nonnegative additive costs admit an allocation that is envy-free up to any chore (EFX) among three agents. We give a certificate proof of the disjoint-cheapest case by covering the cost orders with refinements of 1,029 pairs of ranking prefixes. The Lean 4 kernel checks structural lemmas for the reduction and encoding. At each terminal prefix, exact rational Farkas certificates justify the arithmetic clauses, and drat-trim verifies a Boolean refutation. Kobayashi, Mahara and Sakamoto proved existence for at most twice as many chores as agents, and Zhang resolved the disjoint-cheapest case for eight chores using Z3 and cvc5. A greedy selection of Farkas clauses for this prefix construction at nine chores has not been carried through, and this paper proves the eight-chore case only.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-efx-chores-3m8.pdf](Jung_2026_ethos-lex-efx-chores-3m8.pdf) | 112,169 | `md5:3dbe4b76ad23470a02634fb9b751733e` | [Zenodo](https://zenodo.org/records/24985034/files/Jung_2026_ethos-lex-efx-chores-3m8.pdf?download=1) |
| ethos-lex-efx-chores-3m8-1.0.2.zip | 105,407,709 | `md5:7b9dafbd76b7449d6cb641da40067186` | [Zenodo](https://zenodo.org/records/24985034/files/ethos-lex-efx-chores-3m8-1.0.2.zip?download=1) |

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24985034](https://doi.org/10.5281/zenodo.24985034) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24940587](https://doi.org/10.5281/zenodo.24940587) |
| 1.0.0 | 2026-12-04 | [10.5281/zenodo.24792931](https://doi.org/10.5281/zenodo.24792931) |

## Cite

```bibtex
@misc{jung24792930,
  author = {Jung, Henry Chan},
  title = {A certificate proof of EFX existence for three agents and eight chores},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24985034}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
