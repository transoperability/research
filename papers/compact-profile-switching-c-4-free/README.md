# textbfCompact Profile Switching in C4-Free Graphs: Exact Degree-10 Certificates on G11,12 (c=7) and the Sharp Single-Hub Floor (cmin((1)),nmin((1)))=(10,14)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25449551](https://doi.org/10.5281/zenodo.25449551) · [All versions: 10.5281/zenodo.25449550](https://doi.org/10.5281/zenodo.25449550) · [Zenodo record](https://zenodo.org/records/25449551)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, profile switching, defect ratio unimodality, shifted-polynomial certificates, bicyclic graphs, leaf-color ambiguity

## Abstract

Prior work proved that a single unlabeled connected C₄-free tree can admit arbitrarily many pairwise non-isomorphic markings realizing arbitrarily many distinct globally strictly U-shaped defect-ratio profiles R_(G, A)(a) at â = 3, using explicit hub-and-pendant spine witnesses on n = 48 vertices at c = 40 (four profiles) and n = 23 vertices at c = 25 (two profiles). That construction left open a sharp minimization question: how small can the order n and uniform weight c be for a single connected C₄-free graph G to switch between two distinct globally strictly U-shaped profiles? We cut the smallest analytically certified profile-switching graph from n = 23, c = 25 down to an explicit bicyclic C₄-free graph G_(11, 12) on n = 11 vertices and e = 12 edges at c = 7. Exhaustive evaluation over all 2¹¹ − 2 = 2046 proper non-empty subsets A ⊂ V(G_(11, 12)) identifies exactly three globally strictly U-shaped markings at â = 3: two distinct profiles A₁ = {1, 2, 3, 4} with weighted degrees (4, 4, 7, 8) and A₂ = {1, 2, 4, 5} with weighted degrees (3, 4, 7, 8)—each certified globally on all of ℤ_(≥ 2) by an explicit monic degree-10 polynomial in u = a − 3 with strictly positive integer coefficients—plus a leaf-color duplicate A₃ = A₂ ∪ {7} sharing the exact profile of A₂. Thus G_(11, 12) exhibits simultaneous profile switching and leaf-color ambiguity. We further prove the exact C₄-free two-hub lower bound n ≥ d(h₁) + d(h₂) + 3 (making n = 11 sharp for the (4, 4, c, c + 1) class) and establish the exact sharp floor (c_(min)⁽¹⁾, n_(min)⁽¹⁾) = (10, 14) for single-hub switching (m_(i), c, c + 1), attained by a unicyclic C₄-free graph G_(14, 14) whose two profiles (6, 10, 11) and (7, 10, 11) are certified globally by monic degree-16 strictly positive polynomials.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_compact-profile-switching-c-4-free.pdf |  | `19d8168419f194d7a42235c0d2b3be072ce9a9736a7b9356e5f3a7b8fdbd7004` | [Zenodo](https://zenodo.org/records/25449551/files/Jung_2026_compact-profile-switching-c-4-free.pdf?download=1) |
| compact-profile-switching-c-4-free-reproduction-1.0.0.zip |  | `0a7132c85f37dcce00ac2e134f04f4860bcb79c85d0a392937817f269a395005` | [Zenodo](https://zenodo.org/records/25449551/files/compact-profile-switching-c-4-free-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h120.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h120.py` (-ISB, -ISBO): `SINGLE_HUB_FLOOR=(c=10,n=14) checks=416 errors=0 STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25449551](https://doi.org/10.5281/zenodo.25449551) |

## Cite

```bibtex
@misc{jung25449550,
  author = {Jung, Henry Chan},
  title = {textbfCompact Profile Switching in C4-Free Graphs: Exact Degree-10 Certificates on G11,12 (c=7) and the Sharp Single-Hub Floor (cmin((1)),nmin((1)))=(10,14)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25449551}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
