# Monotone cycles against alternating paths of orders three and four

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25628786](https://doi.org/10.5281/zenodo.25628786) · [All versions: 10.5281/zenodo.24789067](https://doi.org/10.5281/zenodo.24789067) · [Zenodo record](https://zenodo.org/records/25628786)

**Keywords:** Ordered Ramsey numbers, Monotone cycles, Alternating paths, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Conjecture 4.13 of Bašić, Damnjanović, Stevanović and Stošić—listed as open in Table 1 of Kucheriya, Petr and Yan—predicts the ordered Ramsey number R_ord(MC_k,AP_)=⌈(k-12)(-1)⌉ for all k ≥ 3 and ℓ ≥ 2. For the three small cases (k, ℓ) = (3, 3), (4, 3) and (3, 4), the exact values are 5, 7 and 8, respectively. Exhaustive branch-and-bound searches pair each lower-bound avoiding coloring at order N − 1 with an impossibility certificate at order N: on 4, 6 and 7 vertices there are exactly 7, 27 and 12 avoiding colorings, respectively, while at orders 5, 7 and 8 the search trees prune all completions after 142, 6,141 and 22,869 nodes. In particular, all 12 avoiding colorings for (3, 4) on 7 vertices have exactly 11 blue edges and 10 red edges, with one vertex of blue degree 4 (vertex 0 in 9 colorings, vertex 1 in 3) and six of blue degree 3; we include a hand-checkable triangle-free red complement proof for a canonical representative B_(3, 4). At path order three, Proposition gives a short self-contained direct proof of R_(ord)(MC_(k), AP₃) = 2k − 1 for every k ≥ 3 (a value that also follows from Theorems 4.18 and 4.24 of Bašić et al. via reversal and color swap, as noted by Gadagkar, and was proved by Gerloski and formalized in Lean by Wu). The finite searches below reproduce known entries of Bašić et al. and do not establish the general conjecture; the general upper bound for ℓ ≥ 4 and Conjecture 4.22 remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ordered-ramsey-mc-ap-reproduction-1.0.5.zip |  | `17fed47ac45ae4b8d2a40537a96f9a63260ceb0a483f54c1d587c86ec4ea6c4e` | [Zenodo](https://zenodo.org/records/25628786/files/ordered-ramsey-mc-ap-reproduction-1.0.5.zip?download=1) |
| Jung_2026_ordered-ramsey-mc-ap.pdf |  | `493e5bf7422ca55946a03a315afe5fcfaa786ca1d4c1da7c08d6697c5081cb3d` | [Zenodo](https://zenodo.org/records/25628786/files/Jung_2026_ordered-ramsey-mc-ap.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `OrderedRamseyMcAp.lean`: `'OrderedRamsey.conj413_odd_l_formula' depends on axioms: [propext, Quot.sound]`
- `verify_ordered_ramsey_mc_ap_20261203.py` (-ISB, -ISBO): `VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP checks=22 fails=0 k3_l3=5 k4_l3=7 k3_l4=8 lb_k3_6=OK`
- `verify_ordered_ramsey_mc_ap_v2.py` (-ISB, -ISBO): `VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP_V2 checks=36 fails=0 k3_l3=5 k4_l3=7 k3_l4=8 sols=7,27,12 ub_nodes=142,6141,22`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25628786](https://doi.org/10.5281/zenodo.25628786) |
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25601793](https://doi.org/10.5281/zenodo.25601793) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25547410](https://doi.org/10.5281/zenodo.25547410) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25229105](https://doi.org/10.5281/zenodo.25229105) |

## Cite

```bibtex
@misc{jung24789067,
  author = {Jung, Henry Chan},
  title = {Monotone cycles against alternating paths of orders three and four},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628786}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
