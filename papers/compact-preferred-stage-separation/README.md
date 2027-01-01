# Compact preferred and stage signatures separate from stable signatures at every order from ten

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25227398](https://doi.org/10.5281/zenodo.25227398) · [All versions: 10.5281/zenodo.24784762](https://doi.org/10.5281/zenodo.24784762) · [Zenodo record](https://zenodo.org/records/25227398)

**Keywords:** abstract argumentation, compact signatures, preferred semantics, stage semantics, stable realizability, minimum stable completion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every order from ten onward, seven extensions can form both a compact preferred family and a compact stage family but cannot form the exact stable family. Preserving all seven forces an eighth. This revision counts the labeled frameworks that preserve the seven extensions and shows that a single additional extension suffices at every such order. The order-ten count is 177,192,271,872.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| compact-preferred-stage-separation-reproduction-1.0.2.zip | 195,653 | `95b0327eceaceb6b0105eed6c23dc2dc05cd4f5a07c1b4be7d03ff2a115a0dcc` | [Zenodo](https://zenodo.org/records/25227398/files/compact-preferred-stage-separation-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_compact-preferred-stage-separation.pdf](Jung_2026_compact-preferred-stage-separation.pdf) | 152,823 | `028e07d0e21631d44cb5f1fb6d89164a03492a3ed44feb9d55947dc8d23bdca2` | [Zenodo](https://zenodo.org/records/25227398/files/Jung_2026_compact-preferred-stage-separation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CompactAFBeyond.lean`: `'CompactAFBeyond.no_one_blocker_iff_subset_canonical_stb' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `CompactAFSec62Inf.lean`: `'CompactAFSec62Inf.sigExt_not_stb_realizable' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_compact_af_sec62_inf.py` (-ISB, -ISBO): `COMPACT_AF_SEC62_INF_VERIFIED lifted_orders=5 lrat_proofs=2 lrat_steps=6 positive_cases=2/2 negative_checks=4/4`
- `verify_stable_completion_and_counts.py` (-ISB, -ISBO): `STABLE_COMPLETION_VERIFIED N_S10=177192271872 cf_S10=42 stb_HS10=8 excl_S10=34/34 drop02_S10=10 N_S10_prime=4292352000 s`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25227398](https://doi.org/10.5281/zenodo.25227398) |

## Cite

```bibtex
@misc{jung24784762,
  author = {Jung, Henry Chan},
  title = {Compact preferred and stage signatures separate from stable signatures at every order from ten},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25227398}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
