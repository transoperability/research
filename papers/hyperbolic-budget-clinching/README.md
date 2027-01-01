# Hyperbolic Budget Clinching: Finite-n Factors, a Sharper Lower Bound, and a Single-Item Bound for All Mechanisms

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25621264](https://doi.org/10.5281/zenodo.25621264) · [All versions: 10.5281/zenodo.25621263](https://doi.org/10.5281/zenodo.25621263) · [Zenodo record](https://zenodo.org/records/25621264)

**Keywords:** budgeted position auctions, hyperbolic budget clinching, approximation ratio, linear programming, interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ha (arXiv:2612.39433v1) introduced hyperbolic budget clinching H_(f^(*)) for position auctions with a common public budget B, proving an approximation ratio of at most e/(e − 1) against the envy-free benchmark EFO^(W), showing that f^(*) uniquely maximizes a relaxed bound Φ, and exhibiting an instance showing H_(f^(*)) cannot beat 1.56998…. We record four scoped results verified rigorously by exact rational and interval arithmetic in verification/check_independent_hbc.py: (1) a finite-n prefix-average sharpening of Lemma 2.1 yielding upper-bound ratios (1 − 1/e + (e − 2)/(ne))⁻¹ for f^(*) and γ_(n)/(1 − e^(−γ_(n))) with γ_(n) = 1 − 1/n for the tuned density f_(n)^(*) (optimal for the relaxed bound Φ_(γ) only); (2) an improved lower bound showing H_(f^(*)) cannot beat 1.570963 (at c = 0.4705, versus c = 1/2 in Proposition 3.2); (3) a single-item linear-programming lower bound showing that for any n ≥ 2, every IC, IR, BR single-item mechanism has ratio at least 1.1018501 against EFO^(W) (which does not extend to all position environments, since VCG achieves ratio 1 at w = (1, 1)); and (4) a conditional remark on an 8-curve family giving ratio at least 3000000/1951613 ≈ 1.537190 for unit-mean virtual-budget distributions (and certified not to exceed 1.537252). Clinching outcomes for the instance families are hand derivations; the bundled verifier checks arithmetic and LP dual certificates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| hyperbolic-budget-clinching-reproduction-1.0.0.zip | 93,676 | `3e2fc0f66deb9352a22f3636177403dd4db84c7fae0340a77e46d2e4735405f3` | [Zenodo](https://zenodo.org/records/25621264/files/hyperbolic-budget-clinching-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_hyperbolic-budget-clinching.pdf](Jung_2026_hyperbolic-budget-clinching.pdf) | 78,608 | `4769206410f6015a25d9b641837e4ab339da9d98a98e23252874641d00dd32e3` | [Zenodo](https://zenodo.org/records/25621264/files/Jung_2026_hyperbolic-budget-clinching.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `hyperbolic-budget-clinching-1.0.0.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_independent_hbc.py` (-ISB, -ISBO): `SUMMARY checks=17 unexpected=0 MUT=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621264](https://doi.org/10.5281/zenodo.25621264) |

## Cite

```bibtex
@misc{jung25621263,
  author = {Jung, Henry Chan},
  title = {Hyperbolic Budget Clinching: Finite-n Factors, a Sharper Lower Bound, and a Single-Item Bound for All Mechanisms},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25621264}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
