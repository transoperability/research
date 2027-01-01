# How Closely Can 29 Images Agree Across a Gravitational Fold?

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25770803](https://doi.org/10.5281/zenodo.25770803) · [All versions: 10.5281/zenodo.25722490](https://doi.org/10.5281/zenodo.25722490) · [Zenodo record](https://zenodo.org/records/25770803)

**Keywords:** two-plane gravitational lensing, fold caustic, decimal agreement, Galois group, Ridout's theorem, exact interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two sources separated by 10⁻¹⁵⁰ in a fixed two-plane lens have 31 and 29 physical images. The 29 shared positions agree under rounding to 147 decimal places, and their signed magnifications to 145. For this fixed lens, we prove that the number of common decimal places divided by the number of source digits tends to one, at the first fold and at each of the twelve positive folds on the same track. At each of twelve transverse folds the residual degree-31 polynomial has Galois group S₃₁ over the field of the critical height. This removes rational rounding coincidences and permits an application of Ridout’s theorem. The two additional images approach one another while their combined absolute magnification tends to infinity.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_how-closely-can-29-images-agree.pdf |  | `70d9f9b3d54e645ca5efd7b0924bfe4460448394c26cfa0e0e80297e4599a1f6` | [Zenodo](https://zenodo.org/records/25770803/files/Jung_2026_how-closely-can-29-images-agree.pdf?download=1) |
| how-closely-can-29-images-agree-reproduction-1.0.1.zip |  | `42b641d47f2008065b2cbc923993e5a983ae038c007b55541b01dd4317d9a6be` | [Zenodo](https://zenodo.org/records/25770803/files/how-closely-can-29-images-agree-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `check.py` (-IB, -IBO): `two projections 2 11 PASS`
- `direct.py` (-IB, -IBO): `h=x+kv -2 side 1 degree 33 simple, real roots 29`
- `disks.py`: `compiled, no output`
- `example.py` (-IB, -IBO): `150 36476443157309650580494919492103923877431539954608601707442668213303224877824038912007210374141749138800173152054040`
- `proof.py` (-IB, -IBO): `PASS`
- `rays.py`: `compiled, no output`
- `rows.py` (-IB, -IBO): `t plus  0.00036476443157309650580494919492103923877431539954608601707442668213303224877824038912007210374141749138800173`
- `verify.py` (-IB, -IBO): `h=x+kv -2 side 1 degree 33 simple, real roots 29`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25770803](https://doi.org/10.5281/zenodo.25770803) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25722491](https://doi.org/10.5281/zenodo.25722491) |

## Cite

```bibtex
@misc{jung25722490,
  author = {Jung, Henry Chan},
  title = {How Closely Can 29 Images Agree Across a Gravitational Fold?},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25770803}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
