# Recursive teaching in VC dimension two: lowering the upper bound from six to five

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25533279](https://doi.org/10.5281/zenodo.25533279) · [All versions: 10.5281/zenodo.24704008](https://doi.org/10.5281/zenodo.24704008) · [Zenodo record](https://zenodo.org/records/25533279)

**Keywords:** recursive teaching dimension, VC dimension, teaching sets, parity obstruction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chen, Cheng, and Tang give the upper bound 6 for the recursive teaching dimension of finite binary concept classes of VC dimension two, while Warmuth’s class gives the lower bound 3. Here we prove the universal upper bound RTD (C) ≤ 5 for every finite class C with VCD (C) ≤ 2 (). The drop from six to five rests on a hand-verifiable parity obstruction (and): choosing a smallest nonempty four-label fibre A and a smallest one-coordinate subfibre B forces a triple of coordinates whose pairs are shattered by A, with each pair pattern coloured by the unique opposite side that misses it. Normalising a missing triple pattern to 000 forces the three unit vectors 100,010,001 to take three distinct uniform pair colours, assigning the fourth colour to 11 on every pair; every weight-two triple therefore uses three distinct pair colours and is excluded, leaving only the four odd-weight words {001,010,100,111}, on which fixing one coordinate leaves only two patterns instead of four. The optimal bound among 3, 4, 5 remains open. The direct proof is self-contained and independent of the accompanying 13,824-assignment parity enumeration and conditional Lean 4 files.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rtd-vcd2-le5-reproduction-1.0.3.zip |  | `5f9dcf46ef2272bc68e664cc9998424ac8b8f1f4fce4dee58c04db6ff9a63e7a` | [Zenodo](https://zenodo.org/records/25533279/files/rtd-vcd2-le5-reproduction-1.0.3.zip?download=1) |
| Jung_2026_rtd-vcd2-le5.pdf |  | `cd622b25004998bb40e4c119f28560006214f1f55a615ec351b9fb9cc02d5782` | [Zenodo](https://zenodo.org/records/25533279/files/Jung_2026_rtd-vcd2-le5.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ParityCollapse.lean`: `ParityCollapse.lean:108:8: warning: declaration uses 'sorry'`
- `TwinFront.lean`: `'TwinFront.descend_of_twin_free' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `control_no_side.py` (-ISB, -ISBO): `[((0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0)), ((0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0,`
- `locus_16row_control.py` (-ISB, -ISBO): `A patterns all odd parity, 000 absent: True`
- `parity_exact_locus_audit.py` (-ISB, -ISBO): `exact-only=0 all-equal-subset-only=0`
- `parity_exact_structure.py` (-ISB, -ISBO): `per-pair colour-vector multiset: Counter({(0, 1, 2, 3): 3, (1, 0, 2, 3): 3, (2, 0, 1, 3): 3, (0, 1, 3, 2): 3, (1, 0, 3, `
- `triangle_parity.py` (-ISB, -ISBO): `[((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25533279](https://doi.org/10.5281/zenodo.25533279) |

## Cite

```bibtex
@misc{jung24704008,
  author = {Jung, Henry Chan},
  title = {Recursive teaching in VC dimension two: lowering the upper bound from six to five},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25533279}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
