# Non-Paley Quartic Codes and 30-Qudit Cyclic-Invariant Graph-State Perfect Tensors

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25821497](https://doi.org/10.5281/zenodo.25821497) · [All versions: 10.5281/zenodo.25821496](https://doi.org/10.5281/zenodo.25821496) · [Zenodo record](https://zenodo.org/records/25821497)

**Keywords:** holographic codes, graph states, perfect tensors, absolutely maximally entangled, quartic cosets, stabilizer codes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Arjun D. Shettigar and Sourin Das (Bigger Polygons, Better Holography: Qudit Error-Correcting Codes from Graph States, arXiv:2612.45393v1, December 28, 2026; quant-ph) characterize cyclic-permutation-invariant [[2m − 1, 1]]_(p) stabilizer codes arising from 2m-qudit graph states of prime dimension p and leave open both the persistence of empirical two-weight patterns beyond p = 11 and the existence of cyclic-permutation-invariant perfect tensors at higher 2m (notably 2m = 30). Relying on our companion paper (in preparation separately) for the two universal no-go laws (2m ≡ 0 (mod 4) and 3 ∣ (2m − 1)) and the Paley determinant factorization and obstruction spectra ℬ₅ = ∅, ℬ₁₃ = {2, 3}, ℬ₁₇ = {2, 3, 13, 19}, we establish two new results here. First, decomposing 𝔽₁₇^(×)/{±1} into quartic cosets yields non-Paley cyclic-invariant 18-qudit AME graph states at p = 17 (16 canonically distinct affine classes, 69,632 adjacency matrices) and at p = 19 (2 canonically distinct affine classes, 12,312 adjacency matrices, even though Paley fails at p = 19); general 8-parameter existence at p = 13 remains open. Second, we construct cyclic-permutation-invariant 30-qudit graph-state perfect tensors ([[29, 1, 15]]_(p)) compatible with {29, 4} holographic tilings—emphasizing that unconstrained AME(30, 29) states are already known via Reed–Solomon/MDS constructions, so novelty lies strictly in cyclic-permutation-invariant graph-state realizability for {29, 4} tilings. Two independent C99 implementations (pure-integer 64-bit Bareiss with a priori Hadamard minor bound and two-prime modular CRT) exhaustively verify all 95,640 AGL₁(𝔽₂₉) orbits covering every one of the C(29, 14) = 77,558,760 balanced bipartitions, yielding zero vanishing determinants, |ℬ₂₉| = 169, max ℬ₂₉ = 5,881, and smallest admissible prime p = 29 (22,736 states).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| non-paley-quartic-codes-30-qudit-reproduction-1.0.0.zip |  | `f63ddc59039b66443e015f3e5b7cb6988a6ba587d224c4c059a401a92110a306` | [Zenodo](https://zenodo.org/records/25821497/files/non-paley-quartic-codes-30-qudit-reproduction-1.0.0.zip?download=1) |
| Jung_2026_non-paley-quartic-codes-30-qudit.pdf |  | `84a1098ac0dc85334b8752ad8bbfb5ba83c0d9764d39a71db27eac71bdf825e9` | [Zenodo](https://zenodo.org/records/25821497/files/Jung_2026_non-paley-quartic-codes-30-qudit.pdf?download=1) |

## Machine check before release

- `HolographicPaleyAME.lean`: `'HolographicPaleyAME.thm20_mutant_contrast' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_holographic_paley_ame.c` (-O0, -O3): `SUMMARY checks=9 fails=0 neg_mode=0`
- `verify_holographic_paley_ame.py` (-ISB, -ISBO): `SUMMARY checks=9 fails=0 neg_mode=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821497](https://doi.org/10.5281/zenodo.25821497) |

## Cite

```bibtex
@misc{jung25821496,
  author = {Jung, Henry Chan},
  title = {Non-Paley Quartic Codes and 30-Qudit Cyclic-Invariant Graph-State Perfect Tensors},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821497}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
