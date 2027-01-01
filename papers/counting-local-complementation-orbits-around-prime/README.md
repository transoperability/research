# Counting Local-Complementation Orbits Around Prime Leaves of Strong Split Trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25616542](https://doi.org/10.5281/zenodo.25616542) · [All versions: 10.5281/zenodo.25616541](https://doi.org/10.5281/zenodo.25616541) · [Zenodo record](https://zenodo.org/records/25616542)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, counting local-complementation orbits around prime leaves, strong split trees, local complementation, strong split tree

## Abstract

Haller, Moessner, and Claeys (arXiv:2612.29324v1, Section VIII) classified the local-complementation (LC) orbits of labeled distance-hereditary (DH) graphs via a junction parity bit ν_(b) on the strong split tree (SST), obtaining 2^(β) orbits for an SST with β junctions (Thm VI.1), and asked how the orbits of a prime quotient bag interact with surrounding non-prime nodes once ν_(b) breaks down. We prove a closed-form counting law () when the SST contains at least one star/clique node and every prime bag P is a leaf attached through a single marker m_(P). Writing H_(P) ≤ S₃ = GL₂(𝔽₂) for the group of local maps at m_(P) extending to a symmetry of P’s isotropic space, and setting (k_(P), q_(P)) = (3, 3), (2, 1), (1, 1), (1, 0) for |H_(P)| = 1, 2, 3, 6, the number of LC orbits for a fixed labeled SST and fixed LC classes of its prime leaves is N = ∏_(occupied v) ∏_(P ∼ v)k_(P) ⋅ ∏_(junction b)(∏_(P ∼ b)k_(P) + ∏_(P ∼ b)q_(P)). The proof is elementary (and not found in a limited search of arXiv and Zenodo on 2026-12-25): on every internal edge between two star/clique nodes, the GHZ phase-flip group ⟨τ⟩ × ⟨τ⟩ acts freely and transitively on the four non-merging gluing maps S₃ {I, τ}, forcing all Burnside fixed-point terms to vanish unless every internal edge carries the identity and decoupling the tree into independent local factors. The formula recovers 2^(β) when no prime bags occur, yields [S₃: H_(P)] ∈ {6, 3, 2, 1} for one prime leaf at a junction (showing why naive doubling 2k_(P) fails when |H_(P)| ∈ {2, 6}), and gives 18 orbits for two C₅ leaves at one junction; it agrees with exhaustive orbit enumeration across 16 prime-leaf configurations up to n = 14 (772,464 graphs). We also verify that ν_(b) remains constant on LC orbits for junctions without prime neighbors, and record two secondary DH results following: unlabeled LC equivalence via node-colored SST isomorphism (giving 1, 2, 3, 8, 15, 42,104,304,870 orbits for n = 3, …, 11) and an O(n²) tree dynamic program for minimum-edge representatives. Adjacent prime bags and multi-marker prime bags are not covered.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| counting-local-complementation-orbits-around-prime-reproduction-1.0.0.zip | 282,207 | `c025db59e5027fa7653b23163ef5bfd25d0eab8c7de2a38503d32c871e89df87` | [Zenodo](https://zenodo.org/records/25616542/files/counting-local-complementation-orbits-around-prime-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_counting-local-complementation-orbits-around-prime.pdf](Jung_2026_counting-local-complementation-orbits-around-prime.pdf) | 185,233 | `bb66b913ef7fed059da10999be0a61be21cd1fc61309969e873eaf1b61212ed4` | [Zenodo](https://zenodo.org/records/25616542/files/Jung_2026_counting-local-complementation-orbits-around-prime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `dh_orbits_aux.lean`: `'HallerMoessnerClaeys2612.thm16_small_n_unlabeled_and_n6_separation' does not depend on any axioms`
- `verify_dh_orbits.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_lcprime.py` (-ISB, -ISBO): `RESULT PASS`
- `verify_dh_orbits.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616542](https://doi.org/10.5281/zenodo.25616542) |

## Cite

```bibtex
@misc{jung25616541,
  author = {Jung, Henry Chan},
  title = {Counting Local-Complementation Orbits Around Prime Leaves of Strong Split Trees},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616542}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
