# The two-node quartic and a three-node budget reversal under correlated shocks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25236982](https://doi.org/10.5281/zenodo.25236982) · [All versions: 10.5281/zenodo.24784761](https://doi.org/10.5281/zenodo.24784761) · [Zenodo record](https://zenodo.org/records/25236982)

**Keywords:** budget monotonicity, correlated shocks, network intervention, strategic substitutes, Stieltjes matrix, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a three-node path with correlated shocks, increasing the protection budget can decrease optimal protection at an endpoint. For Stieltjes volatility matrices a lattice argument proves componentwise monotonicity.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| protection-correlated-shocks-reproduction-1.0.2.zip | 145,172 | `12181f23c59e85248873b64119c84a27d335d5fc161bfdd7690f10f5a8c2c643` | [Zenodo](https://zenodo.org/records/25236982/files/protection-correlated-shocks-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_protection-correlated-shocks.pdf](Jung_2026_protection-correlated-shocks.pdf) | 127,118 | `ff18d6e555f7cfd8d8a081c2683acc9d432aad320a6bbdf6decde3a8372dc54d` | [Zenodo](https://zenodo.org/records/25236982/files/Jung_2026_protection-correlated-shocks.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `HANDOFF.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CorrelatedShocksMonotonicity.lean`: `'inv_sq_midpoint_strict_convex' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_stieltjes_and_sensitivity.py` (-ISB, -ISBO): `VERIFIED_STIELTJES_AND_SENSITIVITY (-O IMMUNE): checks=24/24 path_dz1_b1_pos=True path_dz1_b2_neg=True stieltjes_full_mo`
- `verify_correlated_shocks_20261203.py` (-ISB, -ISBO): `VERIFIED_OIKOS_CORRELATED_SHOCKS checks=20 fails=0 rho_sq=89/100 b1=9049/900 b2=331/25 z1_drop=19/10->9/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25236982](https://doi.org/10.5281/zenodo.25236982) |

## Cite

```bibtex
@misc{jung24784761,
  author = {Jung, Henry Chan},
  title = {The two-node quartic and a three-node budget reversal under correlated shocks},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25236982}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
