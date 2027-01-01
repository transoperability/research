# Nonbinary deletion-ball intersections exceeding Zhu's binary substitution

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-24 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25602700](https://doi.org/10.5281/zenodo.25602700) · [All versions: 10.5281/zenodo.24706677](https://doi.org/10.5281/zenodo.24706677) · [Zenodo record](https://zenodo.org/records/25602700) · [한국어](README_KO.md)

**Keywords:** deletion balls, sequence reconstruction, common subsequences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the nonbinary deletion-ball problem in F. Zhu’s Open Question 1 (Section 5), three ternary words of length seven share 18 outputs after three deletions and three quaternary words of length eight share 44 after four deletions. The corresponding values obtained by substituting nonbinary single-ball maxima in Zhu’s binary formula are 16 and 32. For Question 2, the exact maximum for three ternary words of length nine at pairwise deletion distance at least two is 47 shared outputs after four deletions. Exhaustive symmetry-reduced bitset search in Python further establishes the exact length-nine ternary maxima N₃(9, 1, 3, 4) = 61, N₃(9, 1, 4, 4) = 57, N₃(9, 2, 3, 3) = 15, and N₃(9, 2, 3, 5) = 55. Direct enumeration in Python checks the displayed intersections and distance conditions. The Lean 4 kernel checks binomial identities and inequalities associated with splitting an intersection by the initial symbol of its outputs. Zhu’s Theorem 1 determines the binary maximum for ℓ distinct words of length at least t + ℓ − 1, where t is the number of deletions. The general ternary maximum for four deletions and closed-form formulas for the distance-constrained maxima remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_informatica-nq-zhu.pdf](Jung_2026_informatica-nq-zhu.pdf) | 126,335 | `c1413c64c2a46d2e89591aa5deecc320f3026f426889845332e1ab251e541348` | [Zenodo](https://zenodo.org/records/25602700/files/Jung_2026_informatica-nq-zhu.pdf?download=1) |
| informatica-nq-zhu-reproduction-1.0.6.zip | 172,613 | `96ccc6119e23ae5c8ceca5db3f6d37173f2f6c9a99c0ea41f9d7bd739170be0d` | [Zenodo](https://zenodo.org/records/25602700/files/informatica-nq-zhu-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ZhuNqBounds.lean`: `'q4_t3_closed_form' depends on axioms: [propext, Quot.sound]`
- `ZhuNqGeneralBounds.lean`: `'q4_t4_case_b_02' depends on axioms: [propext, Quot.sound]`
- `zhu_census_q4_n8.c` (-O0, -O3): `q=4 d=1 l=3 n=8 t=4 : exact N=   44 | wit=01230123,01230132,01230213`
- `zhu_exact_explorer.c` (-O0, -O3): `q=3 d=2 l=3 n=8 t=5 : exact N=   26 | wit=01201201,01210210,10201210`
- `verify_nq_zhu.py` (-ISB, -ISBO): `ALL CHECKS PASS (0 FAIL) -> ZHU Q1+Q2 N_q(n,d,l,t) M3_q REFUTING D2->Dq + t=2,3 EXACT PROOFS VERIFIED`
- `verify_nq_zhu_v2.py` (-ISB, -ISBO): `ALL CHECKS PASS (0 FAIL) -> ZHU Q1+Q2 N_q(n,d,l,t) M3_q REFUTING D2->Dq + t=2,3 ALL-q EXACT PROOFS VERIFIED`
- `verify_nq_zhu_v3.py` (-ISB, -ISBO): `ALL CHECKS PASS (0 FAIL) -> ZHU Q1+Q2 finite cells + arithmetic identities for general t (q>=t+1), q=4 t=4, q=3 t=3; gen`
- `verify_zhu_census.py` (-ISB, -ISBO): `CENSUS VERIFIED: 9 recorded maxima + (4, 1, 3, 8, 4) witness N=44 (maximality by C census).`
- `verify_zhu_n9_exact.py` (-ISB, -ISBO): `EXACT N_3(9,2,3,4) = 47; 11560 pairs, 8289 satisfy the third distance test.`
- `verify_zhu_n9_exact_ext.py` (-ISB, -ISBO): `ALL 4 N=9 EXACT CHECKS PASS (0 FAIL)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-24 | [10.5281/zenodo.25602700](https://doi.org/10.5281/zenodo.25602700) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25552214](https://doi.org/10.5281/zenodo.25552214) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25548239](https://doi.org/10.5281/zenodo.25548239) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25290676](https://doi.org/10.5281/zenodo.25290676) |

## Cite

```bibtex
@misc{jung24706677,
  author = {Jung, Henry Chan},
  title = {Nonbinary deletion-ball intersections exceeding Zhu's binary substitution},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602700}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
