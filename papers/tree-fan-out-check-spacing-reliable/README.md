# Tree fan-out and check spacing for reliable multicast under independent and common-shock losses

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25612976](https://doi.org/10.5281/zenodo.25612976) · [All versions: 10.5281/zenodo.25523843](https://doi.org/10.5281/zenodo.25523843) · [Zenodo record](https://zenodo.org/records/25612976)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, tree fan-out, check spacing, reliable multicast under independent, reliable multicast

## Abstract

We determine exact optimal pairs of tree fan-out k ∈ {2, …, N} and integer check spacing D ≥ 0 (D = 0 uncoded) in a synchronous reliable multicast cost model with N = 1024 receivers, fan-out overhead factor 1 + k/20, per-child round loss probability q(D) = (1 + 9(7/9)^(D))/100, and linear slot cost s ≥ 0. In each round, a share ρ ∈ [0, 1] of the loss probability occurs as a common shock affecting all pending children simultaneously, while remaining losses are independent across children. Using exact rational arithmetic over all surviving candidate lines after exact pruning (84 lines covering D ≤ 20 and minimal fan-outs per tree depth), we prove that under independent losses (ρ = 0), (D, k) = (3, 6) is the unique global optimum precisely for L < s < U with L ∈ (0.045711516979, 0.045711516980) and U ∈ (0.053872513343, 0.053872513344), achieving cost 7.731944932878… at s = 0.05. Introducing common shocks shifts both the optimal pair at s = 0.05 and its exact interval: (2, 6) at ρ = 1/4, (3, 11) at ρ = 1/2, and (2, 11) at ρ = 3/4. Under fully common shocks (ρ = 1), we prove analytically that (0, 11) (cost 31/6) is the unique global optimum for all s > 1/45, tying only with (1, 11) at s = 1/45. Among the five tested shares, (3, 6) is optimal for some s ≥ 0 only at ρ = 0. No claim is made for a continuous range of ρ.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tree-fan-out-check-spacing-reliable-reproduction-1.0.3.zip |  | `ba7bade1c38691d16f7557b01e9754bc30f408ae0394723d4e981daec51ead16` | [Zenodo](https://zenodo.org/records/25612976/files/tree-fan-out-check-spacing-reliable-reproduction-1.0.3.zip?download=1) |
| Jung_2026_tree-fan-out-check-spacing-reliable.pdf |  | `1b250e37b26ec5b2be6e1c33dfa13f7e9e1c231fa3faa8fe5aa270f2a8a5b560` | [Zenodo](https://zenodo.org/records/25612976/files/Jung_2026_tree-fan-out-check-spacing-reliable.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_five_share_exclusion.py` (-ISB, -ISBO): `FIVE_SHARE_EXCLUSION_PASS`
- `verify_multicast_tree.py` (-ISB, -ISBO): `MULTICAST_TREE_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25612976](https://doi.org/10.5281/zenodo.25612976) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25551952](https://doi.org/10.5281/zenodo.25551952) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25544949](https://doi.org/10.5281/zenodo.25544949) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25523844](https://doi.org/10.5281/zenodo.25523844) |

## Cite

```bibtex
@misc{jung25523843,
  author = {Jung, Henry Chan},
  title = {Tree fan-out and check spacing for reliable multicast under independent and common-shock losses},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25612976}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
