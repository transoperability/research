# Exact Dyadic Exponent Lattice Theory for Transversal CSS Z-Rotations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25826475](https://doi.org/10.5281/zenodo.25826475) · [All versions: 10.5281/zenodo.25826474](https://doi.org/10.5281/zenodo.25826474) · [Zenodo record](https://zenodo.org/records/25826475)

**Keywords:** quantum error correction, CSS codes, transversal gates, dyadic rotations, integer lattices, Clifford hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Reddy and Kashyap (arXiv:2612.42545v1, 2026) showed that physical dyadic Z-rotations in (π)/(2^p)Z^n (p = k₁ − 2) suffice to transversally realize every realizable logical diagonal gate in a binary CSS code with d_(Z) ≥ 2, and asked in §VII how to determine the smallest sufficient p. Using the difference lattice M(C₁, C₂) = span_(ℤ){x, 2(u * x): u ∈ C₁, x ∈ C₂} and C₁^(ℤ) = span_(ℤ)(C₁), we prove exact criteria for both logical realization (p_(log)^(*)) and strict physical angles (p_(phys)^(*)) together with a saturation-defect sandwich (Theorem 1), derive a Fourier-free monomial support-isolation bound implying p_(phys)^(*) ≤ max {0, w − 2} for constant-weight qLDPC codes (Theorem 2), and establish unbounded separations p_(grp)^(*) ≪ p_(log)^(*) ≪ p_(phys)^(*) ≪ k₁ − 2 along appended simplex codes (Theorem 3).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-dyadic-exponent-lattice-theory-transversal-reproduction-1.0.0.zip |  | `0fa9b6b251be63d43d98072ff342075dec9bb95cb6e867ce9415880ccf96afae` | [Zenodo](https://zenodo.org/records/25826475/files/exact-dyadic-exponent-lattice-theory-transversal-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-dyadic-exponent-lattice-theory-transversal.pdf |  | `8a98513f5d1bc6106b7b4d9ca7220fbc59e6822bc448f8c948ec499233532273` | [Zenodo](https://zenodo.org/records/25826475/files/Jung_2026_exact-dyadic-exponent-lattice-theory-transversal.pdf?download=1) |

## Machine check before release

- `CSSDyadicExponentLattice.lean`: `'CSSDyadicExponentLattice.dz_ge_2_necessary' depends on axioms: [propext, Quot.sound]`
- `verify_css_dyadic_exponent_lattice.c` (-O0, -O3): `ALL_5_MODULES_PASS: CSS_DYADIC_LATTICE_2612_42545`
- `verify_css_dyadic_exponent_lattice.py` (-ISB, -ISBO): `ALL_5_MODULES_PASS: CSS_DYADIC_LATTICE_2612_42545`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826475](https://doi.org/10.5281/zenodo.25826475) |

## Cite

```bibtex
@misc{jung25826474,
  author = {Jung, Henry Chan},
  title = {Exact Dyadic Exponent Lattice Theory for Transversal CSS Z-Rotations},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826475}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
