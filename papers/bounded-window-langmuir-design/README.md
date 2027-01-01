# Shot Noise, Bounded Windows, and Budget-Inversion Crossovers in Coalescing Multi-Site Langmuir Optimal Designs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-15 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25225499](https://doi.org/10.5281/zenodo.25225499) · [All versions: 10.5281/zenodo.25225498](https://doi.org/10.5281/zenodo.25225498) · [Zenodo record](https://zenodo.org/records/25225499)

**Keywords:** Langmuir isotherm, binomial shot noise, bounded-window design, Chebyshev nodes, budget inversion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a Langmuir model with nearly coincident affinities, how should a measurement budget be split between probe concentrations? For the limiting information criterion under binomial counting noise, the optimal design gives each of the Chebyshev nodes the same weight. For two sites and a bounded symmetric window we derive distinct transition points for constant variance and counting noise. Both designs tend to the same 1:2:1 allocation as the window narrows. The comparison concerns fixed designs in the coalescence limit.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-window-langmuir-design-reproduction-1.0.0.zip | 420,389 | `456fa5fb897af3951218e4bc5bc99ad6583c4c7022301a73dafce6c03df9f7ad` | [Zenodo](https://zenodo.org/records/25225499/files/bounded-window-langmuir-design-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_bounded-window-langmuir-design.pdf](Jung_2026_bounded-window-langmuir-design.pdf) | 142,158 | `511cda0885ede030ed53253aa89952954edf2518870c8bfa54664af4bde7dcfd` | [Zenodo](https://zenodo.org/records/25225499/files/Jung_2026_bounded-window-langmuir-design.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `figures`, `shot_noise_bounded_window_langmuir_1.0.0.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_shot_noise_bounded_window.py` (-ISB, -ISBO): `ALL GATES PASSED: 10/10 (source checks passed)`
- `generate_fig1_bounded_window.py` (-IB, -IBO): `Figure 1 generated successfully.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-15 | [10.5281/zenodo.25225499](https://doi.org/10.5281/zenodo.25225499) |

## Cite

```bibtex
@misc{jung25225498,
  author = {Jung, Henry Chan},
  title = {Shot Noise, Bounded Windows, and Budget-Inversion Crossovers in Coalescing Multi-Site Langmuir Optimal Designs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25225499}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
