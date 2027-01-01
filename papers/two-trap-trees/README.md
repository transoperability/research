# Two Traps on Trees: Exact Values for S3 and S6, Bounds for S4, S5, and T3,2(ε), and Universal Multi-Trap Partition Guarantees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.0 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25628286](https://doi.org/10.5281/zenodo.25628286) · [All versions: 10.5281/zenodo.25618938](https://doi.org/10.5281/zenodo.25618938) · [Zenodo record](https://zenodo.org/records/25628286)

**Keywords:** booby trap game, metric trees, partition loss, star graphs, packing-covering duality, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We continue the study of the two-trap and k-trap booby trap game on finite metric trees introduced by Lidbetter and Lin and posed as an open question by Rostami (arXiv:2612.38048v1, §7, p. 35): with two traps, how large can the loss from restricting the attacker to a single connected partition be on a tree? First, for equal-arm metric stars S_(m) with unit-length rewards, we close Rostami’s Proposition 7 (p. 34) to the exact value V₂(S₆) = 10/87 (against V_(part, 2)(S₆) = 1/9, ratio 29/30), prove zero partition loss on S₃ (V_(part, 2)(S₃) = V₂(S₃) = 1/8), establish strict-loss lower bounds on S₄ (V₂(S₄) ≥ 1311/10400 > 1/8) and S₅ (V₂(S₅) ≥ 1368/11375 > 3/25, with an independent grid LP giving 2288/19025), and prove that V_(part, 2)(S_(m))/V₂(S_(m)) ≥ 2m(m − 3)/((m − 1)(2m − 3)) → 1, strictly exceeding 29/30 for every m ≥ 20. Second, on the pure-length metric tree T_(3, 2)(ε) with bridge length ε > 0, we prove that the limiting values as ε → 0⁺ are V_(part, 2) → 1/9 and V₂ → 19/162 (ratio 18/19), and certify the finite-ε inequality V₂(T_(3, 2)(ε))/V_(part, 2)(T_(3, 2)(ε)) > 30/29 for every ε ∈ (0, 11/2430). Third, we establish universal multi-trap lower bounds on every finite metric tree: V_(part, k)(T, ν)/V_(k)(T, ν) ≥ 1/(k + 1) for arbitrary nonnegative Borel reward measures ν and every k ≥ 1, sharpened for length rewards to (1 − ku_(k))/(k − (k² − 1)u_(k)) with u_(k) = k^(k)/(k + 1)^(k + 1), giving V_(part, 2)(T)/V₂(T) ≥ 19/42 for two traps (far from tight; no counterexample found on 502 random weighted trees). Correction history: Version 1.1.0 corrects two statements of Version 1.0.0 (doi:10.5281/zenodo.25618939); and.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-trap-trees-reproduction-1.1.0.zip | 165,289 | `820264eed82415f9eb522ff910e0aa40d34878f5a877c9ab6ec80a2ee8379de0` | [Zenodo](https://zenodo.org/records/25628286/files/two-trap-trees-reproduction-1.1.0.zip?download=1) |
| [Jung_2026_two-trap-trees.pdf](Jung_2026_two-trap-trees.pdf) | 126,881 | `3f0212e377b2e3903c5be88a09944ce59c52dcc8d1c386f1c700bdfba3e0e709` | [Zenodo](https://zenodo.org/records/25628286/files/Jung_2026_two-trap-trees.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BoobyTrapTwoTraps.lean`: `'BoobyTrapTwoTraps.T18_complete_open_question2_bracket' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_rostami_2612_38048.c` (-O0, -O3): `STATUS=PASS_ALL PASSED=60/60 NEG=0 MUT=0 FNV1A_64=f439e7beabef45f7`
- `check_two_trap_independent.py` (-ISB, -ISBO): `29/29 checks passed`
- `verify_rostami_2612_38048.py` (-ISB, -ISBO): `STATUS=PASS_ALL PASSED=60/60 NEG=0 MUT=0 FNV1A_64=f439e7beabef45f7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25628286](https://doi.org/10.5281/zenodo.25628286) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618939](https://doi.org/10.5281/zenodo.25618939) |

## Cite

```bibtex
@misc{jung25618938,
  author = {Jung, Henry Chan},
  title = {Two Traps on Trees: Exact Values for S3 and S6, Bounds for S4, S5, and T3,2(ε), and Universal Multi-Trap Partition Guarantees},
  year = {2026},
  version = {1.1.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628286}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
