# Correction: Refutation of the +9 Even-Redundancy Coding Bound and Exact CRT-48 Diophantine Repulsion in the Linear-Weight Cauchy–Schwarz Sieve

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25677637](https://doi.org/10.5281/zenodo.25677637) · [All versions: 10.5281/zenodo.25397159](https://doi.org/10.5281/zenodo.25397159) · [Zenodo record](https://zenodo.org/records/25677637)

**Keywords:** correction, binary linear codes, minimum distance 6, Sidon sets, Diophantine repulsion, Chinese Remainder Theorem, polynomial certificates, B2AGI, Transoperability, Theory of Transoperability, ToT, minimum distance $6$

## Abstract

Earlier versions of this work (doi:10.5281/zenodo.25397160, doi:10.5281/zenodo.25489198) claimed an upper bound n₀(2m) ≤ k_(m) + 9 for binary linear codes of minimum distance at least six, where k_m:= ⌊ 2^m/√(3)⌋ lies in the residue classes 1 or 2 (mod 4). That coding-theory bound is false as a universal statement—it is refuted at m = 7 below—and is formally retracted here. The cases k_(m) ≡ 2 (mod 4) (m ≥ 7) and m ∈ {1, 2} are not separately refuted; they are retracted as unproved, because their only proof route was the false +10 prerequisite refuted. At redundancy 14, published Sidon-set and affine-fiber constructions refute the claimed upper bound by five coordinates; at redundancy 16, the explicit 192-element Sidon set of Czerwinski and Pott yields a [192,176, ≥ 6] code (n₀(16) ≥ 193 > 157), directly refuting the universal +10 prerequisite and the external moment-sieve reduction. Two internal results remain valid: the elementary CRT-48 Diophantine Repulsion Lemma (N_(m):= 3(k_(m) + 1)² − 4^(m) ≥ 44 for every m ≥ 2 with k_(m) ≡ 1 (mod 4), attained at m = 4, 7), and the exact algebraic boundary sign flip and shifted-polynomial positivity certificates strictly inside the abstract moment-sieve system 𝒮. A standalone pure-integer Python script certifies both the counterexample and all retained arithmetic and algebraic identities.

Open question. (1) What is the exact value of n₀(14) between the current lower bound 87 [cited in the paper] (83 via [cited in the paper]) and the known redundancy-14 linear-programming upper bounds tabulated in Grassl’s code tables (codetables.de)? (2) Does the residue class k_(m) ≡ 1 (mod 4) (two adjacent binary digits of 1/√(3)) have natural density 1/4 as m → ∞ (across m ∈ {2, …, 500}, the residue classes k_(m) mod 4 = 0, 1, 2, 3 occur 129,121,122,127 times, respectively)? Start here. Reproduce the certified 192-point Sidon counterexample (m = 8, n = 192, r = 16) and the CRT-48 repulsion table by running python3 -I -S -B verification/verify_diophantine_crt48_even_wall.py (and --negative for the refuted bound check), …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_diophantine-crt-48-repulsion-unconditional-9.pdf |  | `3bdd64e3315bec4ae45788cd98b56533ee13a8bfc0187514df2628bb1e27e85c` | [Zenodo](https://zenodo.org/records/25677637/files/Jung_2026_diophantine-crt-48-repulsion-unconditional-9.pdf?download=1) |
| diophantine-crt-48-repulsion-unconditional-9-reproduction-1.0.6.zip |  | `04f36b8979ea0c4f378b39cb2eb9b2e81bc8e18e685d5c62cb41aad53358ab65` | [Zenodo](https://zenodo.org/records/25677637/files/diophantine-crt-48-repulsion-unconditional-9-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_diophantine_crt48_even_wall.py` (-ISB, -ISBO): `  total_checks         : 93`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25677637](https://doi.org/10.5281/zenodo.25677637) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25646583](https://doi.org/10.5281/zenodo.25646583) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25644364](https://doi.org/10.5281/zenodo.25644364) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643114](https://doi.org/10.5281/zenodo.25643114) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25642356](https://doi.org/10.5281/zenodo.25642356) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489198](https://doi.org/10.5281/zenodo.25489198) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397160](https://doi.org/10.5281/zenodo.25397160) |

## Cite

```bibtex
@misc{jung25397159,
  author = {Jung, Henry Chan},
  title = {Correction: Refutation of the +9 Even-Redundancy Coding Bound and Exact CRT-48 Diophantine Repulsion in the Linear-Weight Cauchy–Schwarz Sieve},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677637}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
