# Seat quotas and manipulation in Chamberlin–Courant approval voting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-26 · Preprint · 23 pages

[Version DOI: 10.5281/zenodo.25650287](https://doi.org/10.5281/zenodo.25650287) · [All versions: 10.5281/zenodo.24749612](https://doi.org/10.5281/zenodo.24749612) · [Zenodo record](https://zenodo.org/records/25650287) · [한국어](README_KO.md)

**Keywords:** party-approval elections, proportional representation, strategyproofness, Chamberlin--Courant approval voting, justified representation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the party-approval problem posed by Delemazure, Demeulemeester, Eberl, Israel and Lederer, quota-constrained Chamberlin–Courant approval voting with a fixed committee order prevents an unrepresented voter from gaining representation when the original winner stays feasible (Case 1), when a singleton report is for a party on the voter’s own ballot (Case 2a), or when a singleton report for a previously unapproved party raises its quota from zero to one (Case 2b). A rise from one to two (Case 2c) permits manipulation under specified tie-breakers with three seats, four parties and 18 or 24 voters. We isolate a sufficient condition for Case 1 protection—backward feasibility for gaining committees (BFG)—and map how far it extends across general representation axioms. For weak representation (WR) and justified representation (JR), constrained Chamberlin–Courant approval voting satisfies strategyproofness for unrepresented voters (SP-UV) unconditionally for all election sizes and every fixed committee order. By contrast, for proportional justified representation (PJR) and extended justified representation (EJR) in the party-approval adaptation of Section 2, SP-UV fails in both Case 2 (a six-voter separation from WPR) and Case 1 (a nine-voter BFG failure with strict coverage gain 9 > 8); both manipulations disappear under the unseated-witness weakening analogous to Brill and Peters’s PJR⁺/EJR⁺. Independent exact-integer Python verifiers check all committees, exhaustive small domains, the PJR⁺/EJR⁺ bridge, six further rules, and a 3,060-profile four-voter table; preserved baseline Lean 4 files record the fixed-order score argument, integer contradiction, and finite score bounds. Compatibility of WPR with SP-UV for arbitrary election sizes remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_anthropos-party-approval.pdf](Jung_2026_anthropos-party-approval.pdf) | 203,611 | `d83111905cd271aea084ee9da1e456ec8135b480b4cd93143007ed74cb5fd24c` | [Zenodo](https://zenodo.org/records/25650287/files/Jung_2026_anthropos-party-approval.pdf?download=1) |
| anthropos-party-approval-reproduction-1.0.6.zip | 249,235 | `9d62497632162ba01c86b43822b5bbb045e662ecfa99ec5538959deec01c0a13` | [Zenodo](https://zenodo.org/records/25650287/files/anthropos-party-approval-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PartyApprovalCase2a.lean`: `'PartyApprovalCase2a.case2a_strict_transfer_impossible' depends on axioms: [propext, Quot.sound]`
- `PartyApprovalWPR.lean`: `compiled, no output`
- `verify_general_rep_boundaries.py` (-ISB, -ISBO): `ALL GENERAL REPRESENTATION BOUNDARY CHECKS PASS (0 FAIL)`
- `verify_party_approval.py` (-ISB, -ISBO): `VERIFIED_OK_PARTY_APPROVAL positive_profiles=30300 refutations=8 pjr_2_4_4_profs=3060 negative_controls=2/2`
- `verify_pjr_plus_bridge.py` (-ISB, -ISBO): `PASS PJR_PLUS_BRIDGE profiles=3984 strict_pjr_sep=634 strict_ejr_sep=655 min_sep=OK prop7_6v=BLOCKED prop7_9v=REP_AT_A`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-26 | [10.5281/zenodo.25650287](https://doi.org/10.5281/zenodo.25650287) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25616790](https://doi.org/10.5281/zenodo.25616790) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25548192](https://doi.org/10.5281/zenodo.25548192) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25283207](https://doi.org/10.5281/zenodo.25283207) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25244427](https://doi.org/10.5281/zenodo.25244427) |

## Cite

```bibtex
@misc{jung24749612,
  author = {Jung, Henry Chan},
  title = {Seat quotas and manipulation in Chamberlin–Courant approval voting},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650287}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
