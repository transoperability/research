# One point past the partition Sharp Erdős matching bounds for five-sets

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.9 · 2026-12-23 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25562908](https://doi.org/10.5281/zenodo.25562908) · [All versions: 10.5281/zenodo.25082788](https://doi.org/10.5281/zenodo.25082788) · [Zenodo record](https://zenodo.org/records/25562908)

**Keywords:** Erdos matching conjecture, covering number, extremal set theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Erdős proposed two extremal constructions for families with no four pairwise disjoint members. For five-element sets, the winner changes between 20 and 21 points: the complete family on 19 points gives way to all sets meeting a fixed triple. We determine the maximum and all extremal families, including the range 21 ≤ n ≤ 31 between Kleitman’s partition bound and Frankl’s general theorem. If no triple meets every member, as in Frankl and Kupavskii’s stability conjecture, the maximum is 11,628 at 20 and 21 points, 13,776 at 22, and C(n, 5) − C(n − 3, 5) − C(n − 8, 4) + 1 from 23 on. The complete family on 19 points is the only extremal type at 20 and 21 in this second problem. A slice argument transfers the ordinary matching bound from 21 points, and weighted partitions on 20 points give the covering bounds below the large-n theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| five-uniform-matching-reproduction-1.1.9.zip | 724,595 | `e76f3aca9ebcc1526a04036414008afdbe4fd66c1a51abf29f063065718907e7` | [Zenodo](https://zenodo.org/records/25562908/files/five-uniform-matching-reproduction-1.1.9.zip?download=1) |
| [Jung_2026_five-uniform-matching.pdf](Jung_2026_five-uniform-matching.pdf) | 131,844 | `5c67f8811f48c6ad06f377cc75f722f53aecaee72ae944184006a3a6193b23c4` | [Zenodo](https://zenodo.org/records/25562908/files/Jung_2026_five-uniform-matching.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Flagship0225Sortie339.lean`: `compiled, no output`
- `check_partitions.cpp` (-O0, -O3): `PARTITION_REPLAY_PASS unit=7 unit_records=46952 weighted=237 weighted_records=4856 four_cover_21=25`
- `generate_weighted.cpp`: `compiled, no output`
- `check_certificate.py` (-ISB, -ISBO): `EXACT_EQUALITY_CERT_PASS n=21 rank=5 quota=4 forced=248 bound=11780 witnesses=7000`
- `candidates.py` (-ISB, -ISBO): `H_swap nu<=3 (3-part cert): True tau>=4: True`
- `delta715.py` (-ISB, -ISBO): `p=78 O_p(715)=-235  need=+236`
- `delta715_argmin.py` (-ISB, -ISBO): `p=78 scan=-235 at (q=58,x=715,e=1) m=774 | O[m]=2145 at (n=10,gg=8,t1=2921,t2=2925) | D[q]=2380 K[m]=3060`
- `delta715_defs.py`: `compiled, no output`
- `extension_test.py` (-ISB, -ISBO): `swap works: 0 non-E works: 0`
- `k836_check.py` (-ISB, -ISBO): `1197+364 > 1364 ? True | 1364-1197 = 167 < 364 ? True`
- `ladder_verify.py` (-ISB, -ISBO): `non-E b'=1 |X'cap E|=0 X'=[8, 9, 10, 11, 12] (d,t)=(1366, 1366)`
- `ladder_verify2.py` (-ISB, -ISBO): `cover-change S'={8,9,10},b'=8,X'=E (d,t)= (9471, 9471)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.9 | 2026-12-23 | [10.5281/zenodo.25562908](https://doi.org/10.5281/zenodo.25562908) |
| 1.1.8 | 2026-12-23 | [10.5281/zenodo.25554795](https://doi.org/10.5281/zenodo.25554795) |
| 1.1.7 | 2026-12-23 | [10.5281/zenodo.25546790](https://doi.org/10.5281/zenodo.25546790) |
| 1.1.6 | 2026-12-22 | [10.5281/zenodo.25523577](https://doi.org/10.5281/zenodo.25523577) |
| 1.1.5 | 2026-12-18 | [10.5281/zenodo.25379450](https://doi.org/10.5281/zenodo.25379450) |
| 1.1.4 | 2026-12-18 | [10.5281/zenodo.25372331](https://doi.org/10.5281/zenodo.25372331) |
| 1.1.3 | 2026-12-18 | [10.5281/zenodo.25367531](https://doi.org/10.5281/zenodo.25367531) |
| 1.1.2 | 2026-12-18 | [10.5281/zenodo.25365244](https://doi.org/10.5281/zenodo.25365244) |
| 1.1.1 | 2026-12-18 | [10.5281/zenodo.25339489](https://doi.org/10.5281/zenodo.25339489) |
| 1.1.0 | 2026-12-17 | [10.5281/zenodo.25325834](https://doi.org/10.5281/zenodo.25325834) |

## Cite

```bibtex
@misc{jung25082788,
  author = {Jung, Henry Chan},
  title = {One point past the partition Sharp Erdős matching bounds for five-sets},
  year = {2026},
  version = {1.1.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25562908}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
