# Thirty-one images at arbitrarily weak coupling in two-plane gravitational lensing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-28 · Preprint · 17 pages

[Version DOI: 10.5281/zenodo.25710361](https://doi.org/10.5281/zenodo.25710361) · [All versions: 10.5281/zenodo.25710360](https://doi.org/10.5281/zenodo.25710360) · [Zenodo record](https://zenodo.org/records/25710361)

**Keywords:** gravitational lensing, multiplane point-mass lenses, weak coupling, fold bifurcation, image counting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Consider two lens planes with two positive point masses each. Write c=√(1-β) in symmetric ray coordinates. Let Δ₁, Δ₂ denote the two within-plane separations. We prove a uniform upper bound of 31 nondegenerate images when the mass coefficients in each plane are bounded in units of its own squared separation and cmax (Δ₁/Δ₂, Δ₂/Δ₁) is sufficiently small. The targets, directions and mass ratios are unrestricted. A noncollinear family attains 31 for every sufficiently small c > 0. Its limiting equations produce 12 + 12 + 4 + 3 simple solutions, with the two sets of twelve certified by rational sign changes. The upper bound follows by constructing a nonphysical pair in a complex intersection of length 33. A separate integer interval certificate locates the family’s first fold at c_(*) = 0.00744574375583050527789…. The count is 31 below the fold, 30 distinct images at the fold, and 29 immediately above. A signed square of the half-separation tracks the two colliding images into the nonphysical locus. At two rational couplings 10⁻²³ apart, a direct check of all 33 complex solutions recovers both counts. The maximum at unrestricted coupling remains open.

Open question. Global non-collinear maximum (31 or 33?; continuing Perry [cited in the paper], An [cited in the paper], and Besevic [cited in the paper]). At unrestricted coupling c ∈ (0, 1), does any non-collinear two-plane (2, 2) lens attain 33 (or 32) regular images, or does 31 remain the global maximum?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_thirty-one-images-weak-coupling.pdf |  | `b63e04867b26030c7592df4827b665a3f6298bafdf3ef661192216629195e0bf` | [Zenodo](https://zenodo.org/records/25710361/files/Jung_2026_thirty-one-images-weak-coupling.pdf?download=1) |
| thirty-one-images-weak-coupling-reproduction-1.0.0.zip |  | `b1890e3b39ee2bbbc7f95bc2967a69941d8579da2b483cac39de86cacc074769` | [Zenodo](https://zenodo.org/records/25710361/files/thirty-one-images-weak-coupling-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `exact.py` (-ISB, -ISBO): `31 distinct regular images on 0 < c <= 1/140; indices 5,15,11. PASS`
- `fold_exact.py` (-ISB, -ISBO): `unique transition in (0.00744574375583050527789, 0.00744574375583050527790) PASS`
- `full.py` (-ISB, -ISBO): `66 original complex root boxes PASS`
- `limit.py` (-ISB, -ISBO): `twelve distinct simple real roots, admissible fibers PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-28 | [10.5281/zenodo.25710361](https://doi.org/10.5281/zenodo.25710361) |

## Cite

```bibtex
@misc{jung25710360,
  author = {Jung, Henry Chan},
  title = {Thirty-one images at arbitrarily weak coupling in two-plane gravitational lensing},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25710361}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
