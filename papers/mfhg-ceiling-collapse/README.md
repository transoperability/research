# Strongly popular partitions in modified fractional hedonic games have blocks of at most three agents

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25231369](https://doi.org/10.5281/zenodo.25231369) · [All versions: 10.5281/zenodo.24770301](https://doi.org/10.5281/zenodo.24770301) · [Zenodo record](https://zenodo.org/records/25231369)

**Keywords:** modified fractional hedonic games, strong popularity, graph factors, ordered abelian groups, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why can no block of four agents survive every majority challenge in a modified fractional hedonic game? Pairing complementary splits bounds the sum of vote margins, for weights in any linearly ordered abelian group. For symmetric weights in {-1,0,1} we characterize existence by the unique partition of the nonisolated positive graph into edges and triangles, with a separate condition on isolated vertices.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_mfhg-ceiling-collapse.pdf](Jung_2026_mfhg-ceiling-collapse.pdf) | 130,935 | `deb4073c230c07b3702309db644f7d0aabf1c2425bafa3cd4ed7d3969d5b8f9b` | [Zenodo](https://zenodo.org/records/25231369/files/Jung_2026_mfhg-ceiling-collapse.pdf?download=1) |
| mfhg-ceiling-collapse-reproduction-1.0.3.zip | 163,211 | `e42593a3332c4da3d38224fa69f1e3add0a3c83d30d125e7b398b174240a7ad5` | [Zenodo](https://zenodo.org/records/25231369/files/mfhg-ceiling-collapse-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MfhgCeilingCollapse.lean`: `'MfhgCeiling.int_no_grand_sp_ge_4' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_mfhg_ceiling.py` (-ISB, -ISBO): `MFHG_CEILING_VERIFIED id_trials=80 sym01_graphs=1255 sym_signed=759 dir01_n4=4096 positive_checks=4/4 boundary_checks=4/`
- `verify_ordered_group_scope.py` (-ISB, -ISBO): `PASS: verify_ordered_group_scope (mod5_rivals=14 min_margin=2 int_worst=-2 z2_bipart=7 z2_sum=4 triple_margin=0 floats=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25231369](https://doi.org/10.5281/zenodo.25231369) |

## Cite

```bibtex
@misc{jung24770301,
  author = {Jung, Henry Chan},
  title = {Strongly popular partitions in modified fractional hedonic games have blocks of at most three agents},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25231369}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
