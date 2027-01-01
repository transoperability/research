# Ancilla-Free Controlled-Depth Bounds for Coherent textttMovem Transversals on Hypercube Routing Graphs A Technical Note on Open Question 1 of textttnonabelian-wreath-qft

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25502065](https://doi.org/10.5281/zenodo.25502065) · [All versions: 10.5281/zenodo.25405579](https://doi.org/10.5281/zenodo.25405579) · [Zenodo record](https://zenodo.org/records/25502065)

**Keywords:** quantum Fourier transform, Move\_m transversal, hypercube routing, controlled depth, swap networks, wreath products, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

Coherent coset-erasure subroutines for the symmetric-group and wreath-product quantum Fourier transforms require implementing a left transversal {r_(j): j ∈ {0, …, m − 1}} ⊂ S_(m) satisfying r_(j)(m − 1) = j (Move_(m)). While adjacent-transposition circuits are locked at total parallel depth ≥ m − 1 even under midpoint factorization (which lowers controlled depth to ⌊m/2⌋), relaxing adjacency raises the question of how tightly total depth, single-bit controlled depth, and gate count can be minimized without ancilla registers. We prove three exact statements. First, any parallel swap circuit whose controlled layers each depend on a single binary control bit satisfies the universal doubling lower bound D_(ctrl)^(bin)(m) ≥ ⌈log₂m⌉ over every finite routing graph H. Second, for every integer m ≥ 2 (not merely powers of two), a trimmed MSB-to-LSB spanning tree of the hypercube Q_(⌈log₂m⌉) restricted to {0, …, m − 1} realizes an exact Move_(m) transversal with total depth ⌈log₂m⌉, binary-controlled depth ⌈log₂m⌉, and identically m − 1 controlled-SWAP gates—saturating both lower bounds and the minimum edge count simultaneously. Third, for m = 2^(d), naively expanding each bit-flip edge (u, u ⊕ 2^(ℓ)) into adjacent transpositions yields total depth 2(m − 1) − d, strictly worse than the direct adjacent path (m − 1) for all d ≥ 2; for general m ≥ 2 the same expansion costs ∑_=0^d-1(2^+1-1) = 2^d+1 - 2 - d with d = ⌈log₂m⌉, which is again strictly larger than m − 1 for all d ≥ 2, isolating the exact obstruction separating abstract register routing from local Young-basis compilation. Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all bounds across m = 2, …, 64 (379/379 checks, 2,079/2,079 target routes, dual-mode zero diff, and negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ancilla-free-controlled-depth-bounds-coherent.pdf](Jung_2026_ancilla-free-controlled-depth-bounds-coherent.pdf) | 88,372 | `37980727f66899f6b1ab4a7bdfb769c347a7a83769b73053f1af2c20f98d3fe3` | [Zenodo](https://zenodo.org/records/25502065/files/Jung_2026_ancilla-free-controlled-depth-bounds-coherent.pdf?download=1) |
| ancilla-free-controlled-depth-bounds-coherent-reproduction-1.0.1.zip | 97,504 | `55adcdb0c68dd08e39da3202e8cfb7f1945cdeb80004064926e6712bf9625143` | [Zenodo](https://zenodo.org/records/25502065/files/ancilla-free-controlled-depth-bounds-coherent-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq1.py` (-ISB, -ISBO): `SELF_W2_P01_OQ1_END`
- `verify_self_w2_p01_oq1_allm.py` (-ISB, -ISBO): `SELF_W2_P01_OQ1_ALLM_END`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25502065](https://doi.org/10.5281/zenodo.25502065) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405580](https://doi.org/10.5281/zenodo.25405580) |

## Cite

```bibtex
@misc{jung25405579,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Controlled-Depth Bounds for Coherent textttMovem Transversals on Hypercube Routing Graphs A Technical Note on Open Question 1 of textttnonabelian-wreath-qft},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25502065}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
