# Two-Trap Partition Loss on Finite Metric Trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.4 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25794071](https://doi.org/10.5281/zenodo.25794071) · [All versions: 10.5281/zenodo.25618938](https://doi.org/10.5281/zenodo.25618938) · [Zenodo record](https://zenodo.org/records/25794071)

**Keywords:** booby trap game, metric trees, partition loss, star graphs, packing-covering duality, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We continue the study of the two-trap and k-trap booby trap game on finite metric trees introduced by Lidbetter and Lin and posed as an open question by Rostami (arXiv:2612.38048v1, §7): with two traps, how large can the loss from restricting the attacker to a single connected partition be on a tree? First, for equal-arm metric stars S_(m) with unit-length rewards, we close Rostami’s Proposition 7 to the exact value V₂(S₆) = 10/87 (against V_(part, 2)(S₆) = 1/9, ratio 29/30), prove zero partition loss on S₃ (V_(part, 2)(S₃) = V₂(S₃) = 1/8), establish strict-loss lower bounds on S₄ (V₂(S₄) ≥ 3292719/26120000 > 1/8, optimal hooked parameter δ^* = (-9+4√(6))/15 giving (21-6√(6))/50 ≈ 0.126061) and S₅ (V₂(S₅) ≥ 32592/270625 > 3/25, optimal δ^* = (5√(3)-8)/22 giving (156-48√(3))/605 ≈ 0.120432), and prove that for m ≥ 7, V_(part, 2)(S_(m))/V₂(S_(m)) ≥ 2m(m − 3)/((m − 1)(2m − 3)) → 1 (and merging three arms gives 3m(m − 4)/((m − 1)(3m − 8))), strictly exceeding 29/30 for every m ≥ 18. Second, on the pure-length metric tree T_(3, 2)(ε) with bridge length ε > 0, we give a complete proof of the partition upper bound R_(j) ≤ 2/3 + 3ε for all j ≥ 3, prove that the limiting values as ε → 0⁺ are V_(part, 2) → 1/9 and V₂ → 19/162 (ratio 18/19), and prove the finite-ε inequality V_2(T_3,2(ε))/V_part,2(T_3,2(ε)) ≥ (19)/(18)(1-ε) > 30/29 for every ε ∈ (0, 11/551). Third, we establish universal multi-trap lower bounds on every finite metric tree: V_(part, k)(T, ν) ≥ V_(k)(T, ν)/(k + 1) for arbitrary nonnegative Borel reward measures ν and every k ≥ 1 (hence ratio ≥ 1/(k + 1) whenever V_(k)(T, ν) > 0), sharpened for length rewards to V_(part, k)(T)/V_(k)(T) ≥ (1 − ku_(k))/(k − (k² − 1)u_(k)) with u_(k) = k^(k)/(k + 1)^(k + 1), giving V_(part, 2)(T)/V₂(T) ≥ 19/42 for two traps. Key idea. On a tree with two traps, a single connected partition loses exactly 1/30 on S₆, nothing on S₃, and a fraction vanishing as m → ∞ on equal stars, reaches ratio 18/19 in the short-bridge limit of T_(3, 2)(ε), and always retains at least 19/42 of the optimal length-reward value via bottom-up greedy peeling. Keywords: booby trap game, metric trees, partition loss, star graphs, packing–covering duality, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT. Version note: Version 1.1.4 tightens the arbitrary-measure upper bracket via the weighted claw (504/533), adds the r-arm merging asymptotic 1 − 4/m^(3/2) and exact V_(part, 2)(S_(m)) formula, states the hooked-family optima inside(2), rounds the T_(3, 2) cubic maxima as upper bounds, and adds a negative-control mode to the verifier of record (see CHANGELOG.md for prior revisions).

Open question. Tightness of the two-trap partition ratio: Theorems (in the paper) and (in the paper) bracket inf_(T)V_(part, 2)(T)/V₂(T) inside [19/42, 18/19] for pure-length metric trees (and inside [1/3,504/533] for arbitrary Borel reward measures ν with V₂(T, ν) > 0, by the weighted claw of Section (in the paper)). Can a finite metric tree achieve V_(part, 2)(T)/V₂(T) < 18/19, and does inf_(T)V_(part, k)(T)/V_(k)(T) stay bounded away from 0 as k → ∞ or decay as Θ(1/k)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-trap-trees-reproduction-1.1.4.zip |  | `f80ebd546ce85169e370477f70471c1572dcdd64ecb904af662a3dbf7a73fc56` | [Zenodo](https://zenodo.org/records/25794071/files/two-trap-trees-reproduction-1.1.4.zip?download=1) |
| Jung_2026_two-trap-trees.pdf |  | `643047677c825205b71e719dc1351cc79677389afc92b8dafb695ef537ebb152` | [Zenodo](https://zenodo.org/records/25794071/files/Jung_2026_two-trap-trees.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BoobyTrapTwoTraps.lean`: `'BoobyTrapTwoTraps.T18_complete_open_question2_bracket' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_rostami_2612_38048.c` (-O0, -O3): `STATUS=PASS_ALL PASSED=60/60 NEG=0 MUT=0 FNV1A_64=f439e7beabef45f7`
- `check_two_trap_independent.py` (-ISB, -ISBO): `37/37 checks passed`
- `verify_rostami_2612_38048.py` (-ISB, -ISBO): `STATUS=PASS_ALL PASSED=60/60 NEG=0 MUT=0 FNV1A_64=f439e7beabef45f7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.4 | 2026-12-30 | [10.5281/zenodo.25794071](https://doi.org/10.5281/zenodo.25794071) |
| 1.1.3 | 2026-12-30 | [10.5281/zenodo.25776561](https://doi.org/10.5281/zenodo.25776561) |
| 1.1.2 | 2026-12-27 | [10.5281/zenodo.25672334](https://doi.org/10.5281/zenodo.25672334) |
| 1.1.1 | 2026-12-27 | [10.5281/zenodo.25660518](https://doi.org/10.5281/zenodo.25660518) |
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25628286](https://doi.org/10.5281/zenodo.25628286) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618939](https://doi.org/10.5281/zenodo.25618939) |

## Cite

```bibtex
@misc{jung25618938,
  author = {Jung, Henry Chan},
  title = {Two-Trap Partition Loss on Finite Metric Trees},
  year = {2026},
  version = {1.1.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25794071}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
