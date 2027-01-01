# Deterministic Theta(√n) Stretch for Consistent Path Systems and Connected Topological-Minor Closure

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25746579](https://doi.org/10.5281/zenodo.25746579) · [All versions: 10.5281/zenodo.25595229](https://doi.org/10.5281/zenodo.25595229) · [Zenodo record](https://zenodo.org/records/25746579)

**Keywords:** consistent path systems, metric approximation, stretch, Cayley graphs, topological minors, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish three results on two open problems of Cizma and Linial (arXiv:2601.21982v2, 2026) concerning metric approximations of consistent path systems. First, Zixuan He (Zenodo 25123387, 12 December 2026) first closed the polylogarithmic gap in order in Open Problem 6.1 (bullet 1) via a deterministic two-direction cyclic construction on ℤ_(q² + 1) achieving exact stretch (q − 1)/2 and all-n lower bound (⌊√(n-1)⌋ - 1)/2. We prove a general group-theoretic sharpening of Lemma 4.2 of Cizma and Linial () that removes the |X| denominator for every finite group Γ and symmetric generating set X, yielding Δ(𝒫) ≥ m/d and providing a self-contained re-derivation of He’s exact stretch Δ(𝒫_(q)) = (q − 1)/2 and all-n sandwich for n ≥ 10 (). Second, we prove a sharp pigeonhole ceiling m ≤ ⌊√(n)⌋ - 1 on the disjoint axis length of any two-generator cyclic construction on ℤ_(n) for n ≥ 5, attained at n = q² + 1 (Proposition; bounding axis length only, not Δ). Third, using Cizma and Linial’s infimum definition Δ(𝒫) ≤ t for 𝒢_(n, t), we prove that the union class 𝒢_(t):= ⋃_(n ≥ 1)𝒢_(n, t) is closed under taking connected topological minors for every real t ≥ 1 (), showing Δ(𝒫^(F)) ≤ Δ(𝒫^(F^(′))) across edge additions, leaf attachments, and edge subdivisions. This resolves the topological-minor half of Open Problem 6.4; minor-closure remains open for every t ≥ 1, including t = 1. Exact verification scripts in Python and C, an independent exact checker, and a Lean 4 file covering supporting integer lemmas accompany this note.

Open question. Leading constant in Open Problem 6.1 (bullet 1). Does _n→∞ max Δ(P_n)/√(n) exceed 1/2, and what is its exact value in [1/2, 2]? In particular, can higher-degree Cayley constructions (|X| > 4 or non-Abelian groups) surpass 1/2 via Lemma (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| deterministic-theta-n-stretch-consistent-path-reproduction-1.0.1.zip |  | `139b11f6274e31c72a2c79f364c4ee09dc57e47a9478aa576bd6a9c8fed0f07a` | [Zenodo](https://zenodo.org/records/25746579/files/deterministic-theta-n-stretch-consistent-path-reproduction-1.0.1.zip?download=1) |
| Jung_2026_deterministic-theta-n-stretch-consistent-path.pdf |  | `28d198066dbca14bb26784c432e8e7b35bb9deb748caa4a9ffb93d74466e5428` | [Zenodo](https://zenodo.org/records/25746579/files/Jung_2026_deterministic-theta-n-stretch-consistent-path.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_path_systems.py`, `cizma_linial_2601_21982_metric_path_systems.lean`, `main.tex`, `verify_cizma_linial_2601_21982.c`, `verify_cizma_linial_2601_21982.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `cizma_linial_2601_21982_metric_path_systems.lean`: `'CizmaLinial260121982.thm16_abelian_2gen_pigeonhole_count' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_cizma_linial_2601_21982.c` (-O0, -O3): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=e2fc973dd8ac5ef1`
- `check_independent_path_systems.py` (-ISB, -ISBO): `SUMMARY total=78 fail=0`
- `verify_cizma_linial_2601_21982.py` (-ISB, -ISBO): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=e2fc973dd8ac5ef1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25746579](https://doi.org/10.5281/zenodo.25746579) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25595230](https://doi.org/10.5281/zenodo.25595230) |

## Cite

```bibtex
@misc{jung25595229,
  author = {Jung, Henry Chan},
  title = {Deterministic Theta(√n) Stretch for Consistent Path Systems and Connected Topological-Minor Closure},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25746579}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
