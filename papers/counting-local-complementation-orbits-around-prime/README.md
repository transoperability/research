# Counting Local-Complementation Orbits Around Prime Leaves of Strong Split Trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25798860](https://doi.org/10.5281/zenodo.25798860) · [All versions: 10.5281/zenodo.25616541](https://doi.org/10.5281/zenodo.25616541) · [Zenodo record](https://zenodo.org/records/25798860)

**Keywords:** local complementation, graph states, strong split tree, distance-hereditary graphs, prime bags, Burnside lemma, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Haller, Moessner, and Claeys (arXiv:2612.29324v1, Section VIII) classified the local-complementation (LC) orbits of labeled distance-hereditary (DH) graphs via a junction parity bit ν_(b) on the strong split tree (SST), obtaining 2^(β) orbits for an SST with β junctions (Thm VI.1), and asked how the orbits of a prime quotient bag interact with surrounding non-prime nodes once ν_(b) breaks down. We prove a closed-form counting law () when the SST contains at least one star/clique node and every prime bag P is a leaf attached through a single marker m_(P). Writing H_(P) ≤ S₃ = GL₂(𝔽₂) for the group of local maps at m_(P) extending to a symmetry of P’s isotropic space, and setting (k_(P), q_(P)) = (3, 3), (2, 1), (1, 1), (1, 0) for |H_(P)| = 1, 2, 3, 6, the number of LC orbits for a fixed labeled SST and fixed LC classes of its prime leaves is N = ∏_(occupied v) ∏_(P ∼ v)k_(P) ⋅ ∏_(junction b)(∏_(P ∼ b)k_(P) + ∏_(P ∼ b)q_(P)). The proof is elementary (and not found in a limited search of arXiv and Zenodo on 2026-12-25): on every internal edge between two star/clique nodes, the GHZ phase-flip group ⟨τ⟩ × ⟨τ⟩ acts freely and transitively on the four non-merging gluing maps S₃ {I, τ}, forcing all Burnside fixed-point terms to vanish unless every internal edge carries the identity and decoupling the tree into independent local factors. The formula recovers 2^(β) when no prime bags occur, yields [S₃: H_(P)] ∈ {6, 3, 2, 1} for one prime leaf at a junction (showing why naive doubling 2k_(P) fails when |H_(P)| ∈ {2, 6}), and gives 18 orbits for two C₅ leaves at one junction; it agrees with exhaustive orbit enumeration across 16 prime-leaf configurations up to n = 14 (772,464 graphs). The same internal-edge decoupling extends to multi-marker prime bags whose neighbors are all degenerate (Proposition, verified across 50 abstract coset models up to degree 3 and 4 graph-level 2-marker C₅ configurations up to 15,840 graphs), and explains uniform versus non-uniform orbit sizes via stabilizer subgroups (Remark). We also prove that ν_(b) remains constant on LC orbits for junctions without prime neighbors, and record two secondary DH results following: unlabeled LC equivalence via node-colored SST isomorphism (giving 1, 2, 3, 8, 15, 42,104,304,870 orbits for n = 3, …, 11) and an O(n²) tree dynamic program for minimum-edge representatives. Moreover, dropping the non-adjacency hypothesis while keeping at least one degenerate node, each connected cluster C of adjacent prime bags packages into its orbit space X_(C), yielding both a verbatim cluster Burnside law and an explicit conjugacy-centralizer Burnside formula over 𝒜 × ∏_(P)H_(P) (Proposition, verified across 60 abstract adjacent-prime models and graph-level LC enumeration of C₅–C₅–occ(2) at n = 9, 69,696 graphs, 18 orbits); computing cluster parameters (s_(C), f_(C)) without enumerating X_(C) remains open.

Open question. Closed forms for prime-cluster parameters. Proposition (in the paper) reduces arbitrary adjacent prime clusters to the orbit space X_(C) and the conjugacy-centralizer Burnside sum (in the paper). Can the cluster invariants (s_(C), f_(C)) for a chain or tree of adjacent prime bags be computed in closed form directly from the individual marker groups H_(P) (e.g., from double-coset H_(P₁) ∖ S₃/H_(P₂) conjugacy-class data) without enumerating X_(C)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| counting-local-complementation-orbits-around-prime-reproduction-1.0.2.zip |  | `e8d39f8582c3b2ae9b60567ea9fda1d345b64d92209314c786f1b0a79cc86179` | [Zenodo](https://zenodo.org/records/25798860/files/counting-local-complementation-orbits-around-prime-reproduction-1.0.2.zip?download=1) |
| Jung_2026_counting-local-complementation-orbits-around-prime.pdf |  | `5183ba080f39967217b7666556dac74257f0983872a85e1a929d5aec4392eb1a` | [Zenodo](https://zenodo.org/records/25798860/files/Jung_2026_counting-local-complementation-orbits-around-prime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `dh_orbits_aux.lean`: `'HallerMoessnerClaeys2612.thm16_small_n_unlabeled_and_n6_separation' does not depend on any axioms`
- `verify_dh_orbits.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_lcprime.py` (-ISB, -ISBO): `RESULT PASS`
- `verify_adjacent_prime_clusters.py` (-ISB, -ISBO): `SUMMARY | passed=62 failed=0`
- `verify_dh_orbits.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `verify_multimarker_prime.py` (-ISB, -ISBO): `SUMMARY | passed=64 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25798860](https://doi.org/10.5281/zenodo.25798860) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652505](https://doi.org/10.5281/zenodo.25652505) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616542](https://doi.org/10.5281/zenodo.25616542) |

## Cite

```bibtex
@misc{jung25616541,
  author = {Jung, Henry Chan},
  title = {Counting Local-Complementation Orbits Around Prime Leaves of Strong Split Trees},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25798860}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
