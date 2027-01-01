# Dot-Product Dimension and Universal Targets for Signed Planar Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25845718](https://doi.org/10.5281/zenodo.25845718) · [All versions: 10.5281/zenodo.25819882](https://doi.org/10.5281/zenodo.25819882) · [Zenodo record](https://zenodo.org/records/25845718)

**Keywords:** signed planar graphs, two-edge-coloured graphs, inversion diameter, dot-product dimension, K33-minor-free graphs, B2AGI, Transoperability, Theory of Transoperability, ToT, $K_3, 3$-minor-free graphs

## Abstract

Building on Cyril Pujol’s universal target Ŝ₁₆ for signed planar and K₅-minor-free graphs (arXiv:2612.41257v1), we analyze the 𝔽₂ dot-product dimension inv (⋅) of double switch graphs and construct a 7-bit universal target for K_(3, 3)-minor-free graphs. First, for every loopless, twin-free signed complete graph Ĝ of order n ≥ 2, we prove inv (DS(Ĝ)) ≥ ⌈log₂n⌉ + 2 (n ≤ 2^(k − 2)), certifying that Pujol’s order 16 is maximal at dimension 6 among loopless, twin-free complete targets (excluding looped targets such as Ŝ^(∘)). Second, the ten weight-3 representatives of Ŝ₁₆ induce Ŝ₁₀ (negative graph the Petersen graph); the remaining six representatives have weights 1 and 5, and edges between the two parts (and within the six) carry both signs, so Ŝ₁₆ is not a disjoint union. Using the Section 4 argument of Bensmail et al. (2020), we state and verify both directions of the equivalence χ_(s)(𝒫) ≤ 10 ⇔ χ_(s)(K₅-minor-free) ≤ 10 via Ŝ₁₀ (the conjecture itself remains open). Third, switching Ŝ₁₆ and Ŝ₁₀ on the negative neighbourhood of a vertex yields diamond-free negative graphs KG(6, 2) and the 3 × 3 rook graph K₃▫K₃, producing exact pigeonhole obstructions omitting 2/7 and 4/7 signed K₅ classes, respectively. Fourth, invoking Wagner’s (1937) ≤ 2-clique-sum decomposition for K_(3, 3)-minor-free graphs, we define a 32-vertex target T̂₃₂⁻ and its 60-regular spanning subgraph L₆₄⁻ ⊂ DS(T̂₃₂⁻) in Q₇, proving χ_(s)(K_(3, 3)-minor-free) ≤ 32, χ₂(K_(3, 3)-minor-free) ≤ 64, and diam_(inv)(K_(3, 3)-minor-free) ∈ {6, 7}. Finally, we recall the apex bound diam_(inv)(G) ≤ diam_(inv)(G − v) + 1 of Havet, Hörsch and Rambaud and present an 8-bit dot-product factorization of the classical symplectic regular two-graph Σ̂₃₆ as a parameter benchmark. All finite checks are reproduced exactly by a standalone pure-Python verifier with zero external dependencies.

Open question. Pinning diam_(inv)(K_(3, 3)-minor-free) ∈ {6, 7}. Does a non-double-switch homomorphism into Q₆ achieve exact inversion diameter 6, or does a 2-clique-sum of planar graphs and K₅⁻ force 7?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_dot-product-dimension-universal-targets-signed.pdf |  | `09d013479537ea8535cca6bea62d2c37c884f9c3fe4a6377521498b8255cd00b` | [Zenodo](https://zenodo.org/records/25845718/files/Jung_2026_dot-product-dimension-universal-targets-signed.pdf?download=1) |
| dot-product-dimension-universal-targets-signed-reproduction-1.0.2.zip |  | `60376f8c9749a7afc8d1301a16df2e910dfed99dd982daa33f49f73a1f04d175` | [Zenodo](https://zenodo.org/records/25845718/files/dot-product-dimension-universal-targets-signed-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_signed_planar_targets.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25845718](https://doi.org/10.5281/zenodo.25845718) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25832762](https://doi.org/10.5281/zenodo.25832762) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819883](https://doi.org/10.5281/zenodo.25819883) |

## Cite

```bibtex
@misc{jung25819882,
  author = {Jung, Henry Chan},
  title = {Dot-Product Dimension and Universal Targets for Signed Planar Graphs},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25845718}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
