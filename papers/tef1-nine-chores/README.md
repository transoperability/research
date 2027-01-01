# Nine chores are necessary for TEF1 nonexistence and unbounded approximation with three agents

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-14 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25193486](https://doi.org/10.5281/zenodo.25193486) · [All versions: 10.5281/zenodo.24704657](https://doi.org/10.5281/zenodo.24704657) · [Zenodo record](https://zenodo.org/records/25193486)

**Keywords:** temporal fair division, indivisible chores, TEF1, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How soon can fairness fail as indivisible chores arrive one at a time? For three agents with strictly positive additive costs and a known sequence, both thresholds asked about by Nicholas Teh are nine chores. We reduce the search for counterexamples through eight chores to linear real arithmetic. Z3 reports all five reduced formulas unsatisfiable. At nine chores the optimal factor can be arbitrarily large across instances. For Teh’s fixed Table 3 matrix, exact enumeration gives an optimum of 11/10, attained by three assignments. The archive includes the solver inputs, an independent check of their encoding and exact finite enumerations. The solver verdicts have no separate proof objects.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_tef1-nine-chores.pdf](Jung_2026_tef1-nine-chores.pdf) | 110,359 | `e5ac7a9e7bbd22a589e6958cfabbae0dfe5599bf0be286916ce5128b7f6124e5` | [Zenodo](https://zenodo.org/records/25193486/files/Jung_2026_tef1-nine-chores.pdf?download=1) |
| tef1-nine-chores-reproduction-1.0.2.zip | 398,327 | `34be3673a030d967ada83e988de27cc99c2f89881a2f83685f282a2c891fccce` | [Zenodo](https://zenodo.org/records/25193486/files/tef1-nine-chores-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verification/check_tef1_inputs.py` (-IB, -IBO): `m=8: Z3 QF_LRA unsat`
- `verification/verify_tef1_threshold.py --witnesses` (-IB, -IBO): `TEF1_WITNESS_AND_M4_TO_M7_PASS`
- `verification/verify_tef1_threshold.py --cert certificates/tef1_n3_m8_qflra.smt2` (-IB, -IBO): `TEF1_CERT_PASS cert=certificates/tef1_n3_m8_qflra.smt2 unsat_verified=True`
- `verification/verify_table3_alpha.py` (-IB, -IBO): `TEF1_TABLE3_ALPHA_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-14 | [10.5281/zenodo.25193486](https://doi.org/10.5281/zenodo.25193486) |

## Cite

```bibtex
@misc{jung24704657,
  author = {Jung, Henry Chan},
  title = {Nine chores are necessary for TEF1 nonexistence and unbounded approximation with three agents},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25193486}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
