# Centroid branch majorization and the twenty-nine-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25833398](https://doi.org/10.5281/zenodo.25833398) · [All versions: 10.5281/zenodo.25411755](https://doi.org/10.5281/zenodo.25411755) · [Zenodo record](https://zenodo.org/records/25833398)

**Keywords:** tree transmissions, hitting time asymmetry, centroid branches, weak majorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The partial-sum conjecture of Tamura, Palacios, and Petojević was proved for every admissible k by Xie, TrureTuring, and He, with equality cases determined by Schubr; in particular, D₂₉(T) ≤ D₂₉(P_(n)) holds for every tree order n ≥ 58 with equality only for the path P_(n). This note presents a centroid-branch-majorization proof for n ≥ 980 at k = 29, with a tail scan for 166 ≤ n ≤ 979 and a reported (not re-executed) exhaustive log for 58 ≤ n ≤ 165. Extending the centroid branch majorization framework from k = 3, we establish the parity-split twenty-nine-vertex path lower bounds L(P_(2m)) = L(P_(2m + 1)) = 2030 (D₂₉(P_(2m)) = 29m² − 421m and D₂₉(P_(2m + 1)) = 29m² − 392m − 196), show via exact DP that the lower-bound threshold n = 115 is sharp (min L = 2028 < 2030 at n = 114 versus 2030 at n = 115,116), and analyze the small-order decoupling breakdown across 58 ≤ n ≤ 114 via a disjointness-coupled (d, c₁) branching-depth bound. In the bundled exhaustive script exhaustive_search_dk29.py (not re-executed by the fast certificate script), discrete concavity of F_(k)(s) together with a prefix-pruned partition search over 58 ≤ n ≤ 165 is reported to leave 6,599 tight off-path configurations (last tight order n = 156), closing 3,786 by decoupled DP, 804 by disjoint branch DP, and 2,009 by coupled (d, c₁) refinement (1,951,221 checks, 0 failures; including 1,506 tight three-branch size configurations and two explicit three-arm spiders). The separate tail scan verify_tail__979.py checks 166 ≤ n ≤ 979 (0 tight configurations, 1,835,888 checks, worst margin −14,034), and the fast certificate verify_hta_dk29.py checks the path benchmark, the two-branch identity for 58 ≤ n ≤ 165, and two three-arm spider controls with a fail-closed CLI.

Open question. Determine whether the centroid-plus-scan argument can be parameterized uniformly in k without case splitting across k. Separately, explain in closed form why the upper-bound allocation already matches the path value at orders far below n = 980 (for example, around n = 69–97). Start here. Inspect the two-branch identity and n = 114–116 threshold by running python3 -I -B verification/verify_hta_dk29.py from the package directory.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk29-reproduction-1.0.6.zip |  | `811b7cd1d4dccbd2a74d4a21c45317b6cab7c8e619b870d8eea41ce28a0132ef` | [Zenodo](https://zenodo.org/records/25833398/files/mathematica-hta-tti-conj-dk29-reproduction-1.0.6.zip?download=1) |
| Jung_2026_mathematica-hta-tti-conj-dk29.pdf |  | `71ce6f1fc50cb23db68dec551e556bc70f1a95dd153d5a2142b14a47cddad31e` | [Zenodo](https://zenodo.org/records/25833398/files/Jung_2026_mathematica-hta-tti-conj-dk29.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `exhaustive_search_dk29.py` (-ISB, -ISBO): `SUMMARY: checks=1951221 pruned=754917 leaves=16892 tight=6599 worst_margin=-1 rooted=1842 spiders=1506 fails=0 PASS`
- `verify_hta_dk29.py` (-ISB, -ISBO): `FAST_CERT_DK29_PASS checks=3361 neg_controls=4 ast_violations=0 d29_P58=12180 spider_margins=(-56,-1360) expected_txt=st`
- `verify_mono_dp.py` (-ISB, -ISBO): `MONO_DP_PASS n114=2028 n115=2030 n116=2030 min_comb_115_116=2030`
- `verify_tail_166_979.py` (-ISB, -ISBO): `TAIL_166_979_PASS checks=1835888 pruned=14121486 leaves=1688 tight=0 worst_margin=-14034 ast_violations=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25833398](https://doi.org/10.5281/zenodo.25833398) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25732066](https://doi.org/10.5281/zenodo.25732066) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25729949](https://doi.org/10.5281/zenodo.25729949) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25724382](https://doi.org/10.5281/zenodo.25724382) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25656458](https://doi.org/10.5281/zenodo.25656458) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509572](https://doi.org/10.5281/zenodo.25509572) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25411756](https://doi.org/10.5281/zenodo.25411756) |

## Cite

```bibtex
@misc{jung25411755,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the twenty-nine-term transmission gap in trees},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833398}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
