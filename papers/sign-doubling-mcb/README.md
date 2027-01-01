# Sign-Doubling Balance Lemma and Balanced-Clique Minimum Clique Bicoloring

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25771166](https://doi.org/10.5281/zenodo.25771166) · [All versions: 10.5281/zenodo.25771165](https://doi.org/10.5281/zenodo.25771165) · [Zenodo record](https://zenodo.org/records/25771166)

**Keywords:** minimum clique bicoloring, balanced matrix, balanced-clique graph, strongly chordal graph, k-sun integrality gap, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Hamada, Okada, Ono, and Otachi (arXiv:2612.40412v1, 2026) investigate Minimum Clique Bicoloring (MCB), posed as a promise problem on 2-clique-colorable graphs, proving polynomial-time solvability on graphs with totally unimodular (TU) clique-incidence matrices (Theorem 24) and highlighting strongly chordal graphs as a central remaining case. Note that the strongly chordal case itself was already addressed via nested elimination in the public repository record the-omega-institute/trureturing-requests issue #3533 (referencing Research #391, December 25, 2026). This paper establishes a distinct, strictly broader polyhedral framework: (1) a four-line Sign-Doubling Balance Lemma showing that a 0-1 matrix A is balanced if and only if M = C(A, −A) is a balanced {0, ±1} matrix in the sense of Truemper (1982) and Conforti–Cornuéjols (1995); (2) promise-free polynomial-time weighted MCB via LP integrality on all balanced-clique graphs with polynomially enumerable maximal cliques (including all balanced-clique chordal graphs, and hence both strongly chordal graphs and all even 2t-suns, which are not strongly chordal); (3) exact minimal separation witnesses G₇ (minimal non-TU strongly chordal graph, n = 7, det B₄ = 2) and S_(2, 2) (minimal strongly chordal graph with MCB > MCT, n = 6); and (4) an exact infinite-family k-sun integrality gap dichotomy (gap = 1 + 1/k for odd k ≥ 3, gap = 1 for even k ≥ 4). All algebraic certificates are verified by independent zero-float pure-integer Python and ISO C99 programs yielding byte-identical output.

Open question. Does Weighted MCB on balanced-clique chordal graphs (beyond strongly chordal graphs, where nested elimination fails due to even suns) admit a direct combinatorial polynomial-time algorithm bypassing general LP solvers?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sign-doubling-mcb.pdf |  | `185b77cc55dabf7d1262f654c8726dcc6e893028105dc79465111b2ff2f28d59` | [Zenodo](https://zenodo.org/records/25771166/files/Jung_2026_sign-doubling-mcb.pdf?download=1) |
| sign-doubling-mcb-reproduction-1.0.1.zip |  | `2c60365b60354db020d4e03eb6a2d852c16c6b3442e856bfa1fcc016a66f4715` | [Zenodo](https://zenodo.org/records/25771166/files/sign-doubling-mcb-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `sign_doubling_mcb_certificates.lean`: `'HamadaOtachiMCB237.thm16_negative_control_g7_boundary_violations' does not depend on any axioms`
- `verify_sign_doubling_mcb_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_sign_doubling_mcb.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25771166](https://doi.org/10.5281/zenodo.25771166) |

## Cite

```bibtex
@misc{jung25771165,
  author = {Jung, Henry Chan},
  title = {Sign-Doubling Balance Lemma and Balanced-Clique Minimum Clique Bicoloring},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25771166}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
