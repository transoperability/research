# Ancilla-Free Controlled-Depth Bounds for Coherent Move-m Transversals: Hypercube Spanning Trees and Broadcast Doubling Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25700697](https://doi.org/10.5281/zenodo.25700697) · [All versions: 10.5281/zenodo.25405579](https://doi.org/10.5281/zenodo.25405579) · [Zenodo record](https://zenodo.org/records/25700697)

**Keywords:** quantum Fourier transform, Move-m transversal, hypercube routing, controlled depth, swap networks, wreath products, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Coherent coset-erasure subroutines for the symmetric-group and wreath-product quantum Fourier transforms require implementing a left transversal {r_(j): j ∈ {0, …, m − 1}} ⊂ S_(m) satisfying r_(j)(m − 1) = j (Move_(m)). While adjacent-transposition circuits are locked at total parallel depth ≥ m − 1 even under midpoint factorization (which lowers controlled depth to ⌈m/2⌉), relaxing adjacency raises the question of how tightly total depth, single-bit controlled depth, and gate count can be minimized without ancilla registers. We prove three exact statements. First, any parallel swap circuit whose controlled layers each depend on a single binary predicate satisfies the universal doubling lower bound D_(ctrl)^(bin)(m) ≥ ⌈log₂m⌉ over every finite routing graph H. Second, giving a source-(m − 1) version, with every layer controlled by a literal bit of j, of the ancilla-free swap network of Low, Kliuchnikov, and Schaeffer (which moves register x to position 0 in ⌈log₂N⌉ single-bit-controlled layers with N − 1 controlled swaps for every N): for every integer m ≥ 2, a trimmed MSB-to-LSB spanning tree of the hypercube Q_(⌈log₂m⌉) restricted to {0, …, m − 1} realizes an exact Move_(m) transversal with total depth ⌈log₂m⌉, binary-controlled depth ⌈log₂m⌉, and identically m − 1 controlled-SWAP gates—saturating all three lower bounds simultaneously (the total-depth bound d follows since the controlled layers, of which at least d are necessary, are a subset of all layers; separately ecc_(T)(s) = d for this tree). Third, compiling each bit-flip matching layer L_(t) (bit ℓ, k = 2^(ℓ)) into adjacent transpositions via an explicit k + 1-layer adjacent-swap schedule achieves exact parallel depth k + 1 for ℓ ≥ 1 (and 1 for ℓ = 0), yielding total parallel depth 2^(d) + d − 2 for d = ⌈log₂m⌉ ≥ 2 (and 1 for d = 1), which for m = 2^(d) ≥ 4 equals m + d − 2 and remains strictly greater than the direct path depth m − 1. This is the exact cost of compiling each matching layer as a permutation (both endpoint tokens must cross); requiring only the transversal condition r_(j)(s) = j costs depth k per layer and 2^(d) − 1 in total, matching m − 1 when m = 2^(d). Pure integer Python verification confirms the trimmed-tree construction for m = 2, …, 64 (505/505 checks including uniform polarity and non-empty layers, 2,079 target routes), and separately checks the doubling arithmetic, power-of-two cases (d = 1, …, 5), and the explicit endpoint-swap schedule for k ∈ {2, 4, 8, 16, 32, 64,128} (120/120 checks).

Open question. Here “adjacent expansion” means adjacent transpositions of positions in the linear ordering; compiling the same layers in the Young orthogonal basis, where adjacent transpositions act nontrivially on basis states, is the separate question of Open Question 2. Bounded-degree graphs and degree-3 constants: A complete binary tree (maximum degree 3, height H = ⌈log₂(m + 1)⌉ − 1) already admits total depth 2H with exactly m − 1 swap gates: at each depth t, two matching layers (left-child and …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ancilla-free-controlled-depth-bounds-coherent.pdf |  | `9f862c56d0e2c916c406ae13f112b9f80fec53c843757c17acc21c8be05b9c75` | [Zenodo](https://zenodo.org/records/25700697/files/Jung_2026_ancilla-free-controlled-depth-bounds-coherent.pdf?download=1) |
| ancilla-free-controlled-depth-bounds-coherent-reproduction-1.0.10.zip |  | `2958c84fb8431f2b6bc33587b559d99f0b7ecfcafa552f9fb42ad7b6ed993f1a` | [Zenodo](https://zenodo.org/records/25700697/files/ancilla-free-controlled-depth-bounds-coherent-reproduction-1.0.10.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq1.py` (-ISB, -ISBO): `MOVE_M_OQ1_END`
- `verify_self_w2_p01_oq1_allm.py` (-ISB, -ISBO): `MOVE_M_OQ1_ALLM_END`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-28 | [10.5281/zenodo.25700697](https://doi.org/10.5281/zenodo.25700697) |
| 1.0.9 | 2026-12-28 | [10.5281/zenodo.25699723](https://doi.org/10.5281/zenodo.25699723) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25698367](https://doi.org/10.5281/zenodo.25698367) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25693476](https://doi.org/10.5281/zenodo.25693476) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25687194](https://doi.org/10.5281/zenodo.25687194) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25680946](https://doi.org/10.5281/zenodo.25680946) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25676274](https://doi.org/10.5281/zenodo.25676274) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25669688](https://doi.org/10.5281/zenodo.25669688) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25656213](https://doi.org/10.5281/zenodo.25656213) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25502065](https://doi.org/10.5281/zenodo.25502065) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405580](https://doi.org/10.5281/zenodo.25405580) |

## Cite

```bibtex
@misc{jung25405579,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Controlled-Depth Bounds for Coherent Move-m Transversals: Hypercube Spanning Trees and Broadcast Doubling Bounds},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25700697}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
