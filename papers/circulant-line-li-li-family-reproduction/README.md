# The Circulant-Line Family Behind the Fifteen-Vertex Li–Li Counterexample: Exact Routing Threshold, Unique 22/23 Bound Optimum, and Fixed-Code Minimality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25618386](https://doi.org/10.5281/zenodo.25618386) · [All versions: 10.5281/zenodo.25613847](https://doi.org/10.5281/zenodo.25613847) · [Zenodo record](https://zenodo.org/records/25618386)

**Keywords:** Li-Li Conjecture, Multiple-Unicast Network Coding, Circulant-Line Graphs, Fractional Routing, Multicommodity Flow, B2AGI, Transoperability, Theory of Transoperability, ToT, Li--Li Conjecture

## Abstract

The Li–Li (2004) and Harvey–Kleinberg–Lehman (2004) multiple-unicast conjecture was disproved in October 2026 by Braverman and He (182 vertices) and by Zhang, Li, and Li (165 vertices), and in December 2026 Zhang, Li, and Li exhibited a 15-vertex counterexample with routing rate 27/28 and coding rate approaching 1, explicitly leaving minimality open. Here we lift their isolated 15-vertex instance into the infinite circulant-line family G_(m) (m ≥ 3) on N = 3m vertices with step set D_(m) = (1, m − 1, m + 1), comprising 7m − 1 unit-capacity undirected edges and 2m + 1 unit-demand unicasts, and analyze it for the fixed code M_(ZLL). First, for every m ≥ 5, non-negative edge prices p(1) = 1 and p(m − 1) = p(m + 1) = m − 3 exploit a parity obstruction on odd-span long demands to prove the closed-form routing upper bound r_(route)(G_(m)) ≤ P(m)/S(m) = (4m² − 9m − 1)/(4m² − 7m − 9) < 1, with S(m) − P(m) = 2(m − 4) > 0. Second, the exact algebraic identity 23P(m) − 22S(m) = (m − 7)(4m − 25) ≥ 0 holds for all integers m ≥ 5 with unique equality at m = 7 (N = 21, D₇ = (1, 6, 8)), yielding r_(route)(G₇) ≤ 22/23 < 27/28. Tightness is certified separately by explicit pure-integer multicommodity path-flow certificates: r_(route)(G₃) = 1 (15 paths, denominator 3), r_(route)(G₄) = 1 (9 edge-disjoint integral paths), r_(route)(G₅) = 27/28 (44 paths, denominator 560), r_(route)(G₆) = 89/93 (53 paths, denominator 930), and r_(route)(G₇) = 22/23 (62 paths, denominator 828). Thus m = 5 (N = 15) is the sharp phase-transition threshold within {G_(m)}, and G₇ uniquely minimizes the family routing bound (exact tightness for m ≥ 8 remains open). Third, an exhaustive pure-integer scan over all 3C(N − 1, 3) inequivalent ordered step triples under the fixed translation-invariant 𝔽₃ transfer code M_(ZLL) finds exactly six monomial hits (all with transfer matrix T = I_(K)) for 4 ≤ N ≤ 14 (3,003 instances), all admitting exact rate-1 fractional routing flows, and a single monomial hit {1, 4, 6} (distinguished step 4) at N = 15 (1,092 instances). Consequently, (N = 15, D = (1, 4, 6)) is the unique minimal counterexample for the fixed code M_(ZLL) in the three-step circulant-line family; other codes, fields, step counts, general non-circulant graphs with N < 15, and the 24-vertex six-terminal instance remain open. All certificates are verified by a standalone, read-only pure-rational Python script (evidence/verify_circulant_li_li.py).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_circulant-line-li-li-family-reproduction.pdf |  | `92d1cf3179131bafee6aa619617eedba516e751f2e2118c29f39783e500a0f3f` | [Zenodo](https://zenodo.org/records/25618386/files/Jung_2026_circulant-line-li-li-family-reproduction.pdf?download=1) |
| circulant-line-li-li-family-reproduction-reproduction-1.0.1.zip |  | `6fdc388cd6d8183545c90a177ad8b84ecce5902c9ef1b35a01429b4be739e748` | [Zenodo](https://zenodo.org/records/25618386/files/circulant-line-li-li-family-reproduction-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_circulant_li_li.py` (-ISB, -ISBO): `SHA256: 72a05c8294c08140bbf4115b2103cfa215a0bc2f15a61a85afe776947b7979ea`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618386](https://doi.org/10.5281/zenodo.25618386) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613848](https://doi.org/10.5281/zenodo.25613848) |

## Cite

```bibtex
@misc{jung25613847,
  author = {Jung, Henry Chan},
  title = {The Circulant-Line Family Behind the Fifteen-Vertex Li–Li Counterexample: Exact Routing Threshold, Unique 22/23 Bound Optimum, and Fixed-Code Minimality},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618386}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
