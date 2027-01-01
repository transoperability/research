# Two boundary cases of the Hu–Hwang–Wang conjecture in adaptive group testing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25531922](https://doi.org/10.5281/zenodo.25531922) · [All versions: 10.5281/zenodo.24582503](https://doi.org/10.5281/zenodo.24582503) · [Zenodo record](https://zenodo.org/records/25531922)

**Keywords:** group testing, adaptive group testing, Hu-Hwang-Wang conjecture, minimax, certificates, B2AGI, Transoperability, Theory of Transoperability, ToT, Hu--Hwang--Wang conjecture

## Abstract

In noiseless adaptive group testing with a known number of defectives, we give certificate-based arguments for the boundary values M(7, 21) = 20 and M(8, 24) = 23. The lower bounds reduce to four families in which two specified triples must each contain a defective. We derive the reduction from the original decision-tree model and Leu’s boundary theorem. The d = 7 certificates are in the light archive. The d = 8 lower bound also uses the external certificate streams in the companion inventory. Individual tests give the matching upper bounds. Inclusion–exclusion and Pascal’s identity show that overlapping the two triples at one element adds C(n − 6, r − 1) candidates (2,002 for (20, 6) and 12,376 for (23, 7)), though this count difference does not replace a separate lower-bound certificate.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_hhw-boundary-cases.pdf |  | `5f0193446726eed70ce08b24ca593c87b845b896050dacd9a2ff8001195b5fd4` | [Zenodo](https://zenodo.org/records/25531922/files/Jung_2026_hhw-boundary-cases.pdf?download=1) |
| hhw-boundary-cases-reproduction-1.0.3.zip |  | `623b17d24491f3c228f632db79a32de2baf676444a969c0df281e0d421c794e0` | [Zenodo](https://zenodo.org/records/25531922/files/hhw-boundary-cases-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `CLAIM_STATUS.md`, `LICENSE`, `README.md`, `REPLAY_NOTES.md`, `REPRODUCE.md`, `RUN_RECORD.md`, `SHA256SUMS`, `SOURCE_STATUS.md`, `TRUST_BASE.md`, `hhw7` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `consume_dag_v02.cpp` (-O0, -O3): `checked 100000/116093 refs=58057487`
- `stream_check_v02.cpp` (-O0, -O3): `PASS self-test n1=23 c1=50491 n2=23 c2=44933`
- `stream_check_v04.cpp` (-O0, -O3): `PASS self-test n1=23 c1=50491 n2=23 c2=44933`
- `HHWBoundary.lean`: `'HHWBoundary.hhw_root_counts_check' does not depend on any axioms`
- `verify_small_bases.cpp` (-O0, -O3): `PASS: three external numerical lower bounds`
- `archived_consume_v03.py` (-IB, -IBO): `PASS: verified 4 archived external stream consumption records (read-only)`
- `audit_external_leaves_v03.py` (-IB, -IBO): `Missing: U8_L9_k16_auto.json, U8_L72_k16_auto.json, U200_pos17_auto.json, U8_9pos17_auto.json`
- `check_448_parent.py` (-IB, -IBO): `PASS U448+: 138 cases after the capacity check; 578,465 labelled tests`
- `check_72_parent.py` (-IB, -IBO): `PASS U72-: 80 classes; 1,354,178 informative tests; strict inclusion in U192-`
- `check_dependencies.py` (-IB, -IBO): `PASS: dependency index, nine bundled proof entries, and two exact coordinate transports`
- `consume_v03.py` (-IB, -IBO): `PASS: verified 4 recorded external stream consumption records (read-only)`
- `portable_replay_v01.py` (-IB, -IBO): `{"status": "PASS", "outer_representatives": 223, "lower": {"roots": 2, "records": 11865, "edges": 45562, "regenerated_qu`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25531922](https://doi.org/10.5281/zenodo.25531922) |

## Cite

```bibtex
@misc{jung24582503,
  author = {Jung, Henry Chan},
  title = {Two boundary cases of the Hu–Hwang–Wang conjecture in adaptive group testing},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25531922}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
