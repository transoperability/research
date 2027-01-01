# Cyclic Non-Resolvability for All q >= 3 and Order-25 1/5-ACFU Classification

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25873063](https://doi.org/10.5281/zenodo.25873063) · [All versions: 10.5281/zenodo.25421516](https://doi.org/10.5281/zenodo.25421516) · [Zenodo record](https://zenodo.org/records/25873063)

**Keywords:** almost collision-flat universal hashing, group-difference arrays, Sidon sets, relative difference sets, parallel classes, order 25, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Extending our 9 × 9 and 16 × 16 studies of group-difference 1/q-almost collision-flat universal (ACFU) arrays (Concept DOI 10.5281/zenodo.24864452), we give an elementary proof of cyclic non-resolvability valid for every integer q ≥ 3, record the classical parabolic construction over odd prime-power fields, and complete the exhaustive block, orbit, and partition classification across both groups of order 25. A four-line telescoping-sum congruence proves, without character theory, that ℤ/q²ℤ admits zero K_(q)-resolvable Sidon-q blocks for every q ≥ 3 (sharp at q = 2), forcing every 1/q-ACFU partition of ℤ/q²ℤ to be purely K_(q)-free. At order 25, exhaustive enumeration establishes a sharp dichotomy: ℤ/25ℤ admits 1,500 Sidon-5 blocks (3 affine orbits of size 500, 0 resolvable) and 8,640,000 ordered 1/5-ACFU partitions (all K₅-free), whereas (ℤ/5ℤ)² admits 600 Sidon-5 blocks (a single AGL(2, 5) orbit, every block omitting an order-5 subgroup) and 1,454,400 ordered 1/5-ACFU partitions (all 5K₅-resolvable layerwise; of the 12,120 unordered partitions, 120 are translate families and 12,000 have five pairwise distinct omitted subgroups).

Open question. The telescoping argument of Theorem (in the paper) applies verbatim to every abelian group G of order q² (q ≥ 3) with a subgroup H of order q and cyclic quotient G/H = ⟨g + H⟩: a (q, q, q, 1) relative difference set with forbidden subgroup H forces qg + ∑_(h ∈ H)h = 0. Here ∑_(h ∈ H)h equals the involution t if H has exactly one involution and 0 otherwise, so the argument excludes such a set exactly when qg ≠ t, respectively qg ≠ 0 (neither condition depends on the choice of g). For odd q, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-cyclic-non-resolvability-all-q-reproduction-1.0.1.zip | 104,780 | `6951e6e3b7cd1e70d193af03e7e74c941d7bb3e384a9398b2f5df836b2db6088` | [Zenodo](https://zenodo.org/records/25873063/files/universal-cyclic-non-resolvability-all-q-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_universal-cyclic-non-resolvability-all-q.pdf](Jung_2026_universal-cyclic-non-resolvability-all-q.pdf) | 90,919 | `71198e3f642d271103ce7219b24490f1d37ddc648c0e291263a412b2cd7033a9` | [Zenodo](https://zenodo.org/records/25873063/files/Jung_2026_universal-cyclic-non-resolvability-all-q.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ORDER25_ACFU_PASS ast=(0, 0, 0, 0, 0, 0) cyc=23 gf9=9 z25_blk=1500 z25_res=0 z25_orbits=3 z25_m30=30 z25_part=8640000 z5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25873063](https://doi.org/10.5281/zenodo.25873063) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421517](https://doi.org/10.5281/zenodo.25421517) |

## Cite

```bibtex
@misc{jung25421516,
  author = {Jung, Henry Chan},
  title = {Cyclic Non-Resolvability for All q >= 3 and Order-25 1/5-ACFU Classification},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25873063}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
