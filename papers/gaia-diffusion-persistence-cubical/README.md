# Corner-vanishing eigenvectors and signed persistence on cubical grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-17 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25314412](https://doi.org/10.5281/zenodo.25314412) · [All versions: 10.5281/zenodo.24780883](https://doi.org/10.5281/zenodo.24780883) · [Zenodo record](https://zenodo.org/records/25314412) · [한국어](README_KO.md)

**Keywords:** cubical persistent homology, heat diffusion, graph Laplacians, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the cubical heat-diffusion questions posed by Pineda Montoya, Gallego González, Porras Barrera and Rúa Muñoz in Section 8, items (i) and (ii), we characterize corner-vanishing eigenmodes at uniform weights. Extending the one-sensor obstruction of their Proposition 5.5, we prove that the unit-weight Laplacian L₀ admits a nonzero corner-vanishing eigenvector if and only if L₀ has a repeated eigenvalue, give explicit corner-vanishing modes in two integer divisibility families (2 ∣ m, 2 ∣ k at eigenvalue 2; 3 ∣ m, 2 ∣ k at eigenvalue 3) and an infinite golden-ratio resonance family (5 ∣ m, 3 ∣ k at eigenvalues (5±√(5))/2), classify all seven Table 1 rectangles (5 × 4 and 7 × 3 simple, the remaining five repeated), and prove analytically that whenever gcd (m, 30) = 1 (or gcd (k, 30) = 1), L₀ has simple spectrum if and only if gcd (m, k) = 1 (whereas 5 × 3 fails because small primes in {2, 3, 5} divide each side, violating the 7-roughness hypothesis). The eight unchanged integer declarations in CubicalDiffusion_v2.lean (checked by Lean 4.35.0 in version 1.0.1) cover only the integer extrema, tensor identity, two integer divisibility families, short-side order, and 3 × 2 Freudenthal identities; the real-algebraic, Faddeev–LeVerrier, and cyclotomic results are proved analytically and checked by pure-integer and exact rational Python 3 scripts. Exact rational tests also establish spectral nonresonance for seven explicit weightings within 1% of uniform and exclude two-sided perfection for each of their 133 nonconstant modes in both filtrations. Pineda Montoya et al. already establish simple 5 × 4 uniform spectrum and accumulation of identification regions at uniform weights in Corollary 6.39; whether such regions accumulate at uniform weights on every nonsquare rectangle with shorter side at least three remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gaia-diffusion-persistence-cubical-reproduction-1.0.2.zip | 240,518 | `713274ab7b9a832883c1f02331ea2bda48e2149c5e1d588a29d626e0311f8f1e` | [Zenodo](https://zenodo.org/records/25314412/files/gaia-diffusion-persistence-cubical-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_gaia-diffusion-persistence-cubical.pdf](Jung_2026_gaia-diffusion-persistence-cubical.pdf) | 163,061 | `f021f35e2073b3b55f9231db50e8612662dd41bb9b7f4a232b9a5355155ee3e5` | [Zenodo](https://zenodo.org/records/25314412/files/Jung_2026_gaia-diffusion-persistence-cubical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CubicalDiffusion.lean`: `'CubicalDiffusion.width_three_interior_peak_exists' depends on axioms: [propext, Quot.sound]`
- `CubicalDiffusion_v2.lean`: `'CubicalDiffusion.freudenthal_3x2_obstruction' does not depend on any axioms`
- `verify_cubical_persistence_20261203.py` (-ISB, -ISBO): `VERIFIED_GAIA_CUBICAL checks=13 fails=0 grids=7 modes=133 deg_fam=OK baseline_checks=1 rejection_checks=4`
- `verify_cubical_persistence_v2.py` (-ISB, -ISBO): `VERIFIED_GAIA_CUBICAL checks=17 fails=0 grids=7 modes=133 iso_one_to_one=True deg_fam=OK golden_fam=OK uniform_simplicit`
- `verify_cyclotomic_simple_spectrum.py` (-ISB, -ISBO): `CYCLOTOMIC_SPECTRUM_PASS prime_checks=174 table_checks=7 common_divisor_checks=48 composite_rough_checks=45 negative_con`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-17 | [10.5281/zenodo.25314412](https://doi.org/10.5281/zenodo.25314412) |

## Cite

```bibtex
@misc{jung24780883,
  author = {Jung, Henry Chan},
  title = {Corner-vanishing eigenvectors and signed persistence on cubical grids},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25314412}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
