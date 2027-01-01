# Passive-Bottleneck Absorption in Weighted Graph Burning: Closing the s > W' Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25642733](https://doi.org/10.5281/zenodo.25642733) · [All versions: 10.5281/zenodo.25642732](https://doi.org/10.5281/zenodo.25642732) · [Zenodo record](https://zenodo.org/records/25642733)

**Keywords:** graph burning, passive absorption, bottleneck isolation, star-caterpillar graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why does a naive path–radius isolation bound b_(w)(G) ≤ c_(r) + max {ρ, s + R_(p)} require s ≤ W^(′) to match the lower bound c_(r) + W^(′) on star-bush graphs? Building on vertex-weighted graph burning and related spider burning bounds, we show that heavy bottleneck vertices h ∈ S need not be ignited as direct sources when they can be passively absorbed by neighboring light centers: because propagation delay along an edge (r_(j), h) depends on w(r_(j)) rather than w(h), any h ∈ S within weighted distance ρ of a bounded-radius center r_(j) burns automatically by round c_(r) + ρ at zero source cost. Partitioning S = S_(abs) ⊔ S_(rem) yields b_(w)(G) ≤ c_(r) + max {ρ, |S_(rem)|+R_(p)}, tightening the bound on a 4-bottleneck star-caterpillar from 8 down to the exact burning number b_(w)(G) = 5 and giving a self-contained proof of the matching lower bound even when s > W^(′).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| passive-bottleneck-absorption-weighted-graph-burning-reproduction-1.0.0.zip |  | `ef7df868f22420d390e9f5a49d6060325562f6e17e297dda3205626e819e1f86` | [Zenodo](https://zenodo.org/records/25642733/files/passive-bottleneck-absorption-weighted-graph-burning-reproduction-1.0.0.zip?download=1) |
| Jung_2026_passive-bottleneck-absorption-weighted-graph-burning.pdf |  | `562676ab81362f6dfc6f02acbf37379da7c692833860f9c1062ecf0ad7646d8b` | [Zenodo](https://zenodo.org/records/25642733/files/Jung_2026_passive-bottleneck-absorption-weighted-graph-burning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 exact=5 large=3 neg=2 total=15`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25642733](https://doi.org/10.5281/zenodo.25642733) |

## Cite

```bibtex
@misc{jung25642732,
  author = {Jung, Henry Chan},
  title = {Passive-Bottleneck Absorption in Weighted Graph Burning: Closing the s > W' Gap},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642733}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
