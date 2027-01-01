# Condorcet dimension at most three under fourteen candidate symmetries

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25533611](https://doi.org/10.5281/zenodo.25533611) · [All versions: 10.5281/zenodo.24705132](https://doi.org/10.5281/zenodo.24705132) · [Zenodo record](https://zenodo.org/records/25533611) · [한국어](README_KO.md)

**Keywords:** Condorcet dimension, ranked elections, permutation groups, Farkas certificates, two-seat committees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Charikar, Lassota, Ramakrishnan, Vetta, and Wang’s Conjecture 1 asks in particular whether three seats suffice in every ranked election. We prove that three seats suffice for elections on six to nine candidates invariant under any of fourteen specified permutation actions. Thirteen actions have individual rational opposition bounds below 1/2, and the fourteenth, two synchronized four-cycles on eight candidates (2 × ℤ₄), has sharp three-seat opposition bound 3/8, attained by an eight-voter profile whose best pair already has opposition 3/8. Separating three-seat opposition from two-seat sufficiency, we also settle the two-seat question for 2 × ℤ₄: every 2 × ℤ₄-invariant distribution admits a pair with opposition at most 1/2—proved directly without computer assistance from just two pair orbits, {0, 1} and {4, 6}—while an explicit eight-ballot 2 × ℤ₄-invariant profile gives every one of the 28 pairs opposition exactly 4/8 = 1/2. Consequently, no pair is 1/2-undominated in that profile, two seats do not suffice under 2 × ℤ₄, the sharp worst-case pair opposition is 1/2, and the worst-case Condorcet dimension under 2 × ℤ₄ is exactly three. Zilberstein, Martins, and Berker give unrestricted three-seat bounds through eight candidates, while Ramakrishnan and Wang exhibit an unrestricted election of dimension four.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ethos-lex-condorcet-symmetric-dim3.pdf |  | `d9bee44d68d2aa2b07b056bfa9b51fc3387d792a29c4b8f03b53c1561eda0c00` | [Zenodo](https://zenodo.org/records/25533611/files/Jung_2026_ethos-lex-condorcet-symmetric-dim3.pdf?download=1) |
| ethos-lex-condorcet-symmetric-dim3-reproduction-1.0.2.zip |  | `b8532014aec4c0dee004159683c44675a003e307442794052817d103f1cfd47c` | [Zenodo](https://zenodo.org/records/25533611/files/ethos-lex-condorcet-symmetric-dim3-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `generate_certs.py` (-IB, -IBO): `SAVED farkas_certs.json (13 groups) cleanly!`
- `replay_condorcet.py` (-IB, -IBO): `Every assignment has a nonnegative weighted opposition bound of 3/8`
- `verify_condorcet_certs.py` (-IB, -IBO): `CONTROLS PASS: POSCTRL Table 4 (6x6), POSCTRL Table 3 (15x15), NEGCTRL 3/3 tampers rejected (2.09s)`
- `verify_two_seat_fourcycles.py` (-IB, -IBO): `TWO_SEAT_FOURCYCLES_PASS pair_orbits=8 rows=42 ranking_orbits=10080 unique_cols=4422 cross_pairs=16 ex2_pairs=[(4, 28)] `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25533611](https://doi.org/10.5281/zenodo.25533611) |

## Cite

```bibtex
@misc{jung24705132,
  author = {Jung, Henry Chan},
  title = {Condorcet dimension at most three under fourteen candidate symmetries},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25533611}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
