# Deletion identities and pair covers for the weighted crossing quotient of majority-closed domains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-19 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25394375](https://doi.org/10.5281/zenodo.25394375) · [All versions: 10.5281/zenodo.25000844](https://doi.org/10.5281/zenodo.25000844) · [Zenodo record](https://zenodo.org/records/25394375) · [한국어](README_KO.md)

**Keywords:** Condorcet domains, majority-closed domains, median graphs, crossing graph, social choice, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a majority-closed family of rankings, cliques in a graph of tied comparisons count the distinct rankings after deleting any number of alternatives. A pair outside a clique’s loss set covers at most one of its blocks. On nine alternatives the one- and two-deletion counts satisfy a linear inequality with right side 10|D|, and summing the nonnegative quadratic loss over the empty clique, single-block cliques, and low-weight crossing edges bounds the exact deletion slack Δ₉(D) = 10N − 4S₈ + S₇ + ∑_(K)R₂(K) below by 10 + 10b₀ + 6b₁ + 3b₂ + e ≥ 10 + 3⌈log₂N⌉, which forces Δ₉(D) ≥ 37 whenever N ≥ 493. We compare every term against the actual slack 528 of Fishburn’s 488-order alternating domain and give small product witnesses attaining equality. We also give block bounds for domains defined by never-position rules. An exact enumeration of 931,995 labelled five-alternative domains constructed by one rule per triple and containing at least 12 orders finds zero pair-cover overlaps. The maximum size of a Condorcet domain on nine alternatives remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-condorcet-weighted-crossing-quotient.pdf](Jung_2026_ethos-lex-condorcet-weighted-crossing-quotient.pdf) | 130,229 | `18b818db6e1621572a555ba66fa0fa20e09a4351a888878b45b672c506a7decd` | [Zenodo](https://zenodo.org/records/25394375/files/Jung_2026_ethos-lex-condorcet-weighted-crossing-quotient.pdf?download=1) |
| ethos-lex-condorcet-weighted-crossing-quotient-reproduction-1.0.2.zip | 160,513 | `5bdfc7fa3539ad6594d7d1128a3ef66c9d675550539baafbac2e7c724bd76ba3` | [Zenodo](https://zenodo.org/records/25394375/files/ethos-lex-condorcet-weighted-crossing-quotient-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DeletionSlack.lean`: `'deletion_slack_empty_clique' depends on axioms: [propext, Quot.sound]`
- `check_n5_r2_overlap.cpp` (-O0, -O3): `n=5 (sz>=12): checked=931995 domains, cliques=12448800, r2_overlaps=0`
- `verify_v14_never_middle_components.py` (-ISB, -ISBO): `OVERALL PASS              : True`
- `verify_nine.py` (-ISB, -ISBO): `N=488 S8=1960 S7=3488 singleton_blocks=36 residual=0 lhs=4352 rhs=4880`
- `verify_nine_slack.py` (-ISB, -ISBO): `NINE_SLACK_PASS fishburn488(delta9=528,block_edge=118,log=37,b2=36,e=0) wA(eq=16) wB(eq=20,e=1) wC(delta9=40,w_edge=39,b`
- `verify_v14_weighted_quotient.py` (-ISB, -ISBO): `OVERALL PASS              : True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-19 | [10.5281/zenodo.25394375](https://doi.org/10.5281/zenodo.25394375) |
| 1.0.1 | 2026-12-16 | [10.5281/zenodo.25252445](https://doi.org/10.5281/zenodo.25252445) |

## Cite

```bibtex
@misc{jung25000844,
  author = {Jung, Henry Chan},
  title = {Deletion identities and pair covers for the weighted crossing quotient of majority-closed domains},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25394375}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
