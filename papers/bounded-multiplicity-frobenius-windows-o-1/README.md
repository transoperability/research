# Bounded-Multiplicity Frobenius Windows and O(1) Zero-Gap Attainment in Multi-Slot Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25668575](https://doi.org/10.5281/zenodo.25668575) · [All versions: 10.5281/zenodo.25624615](https://doi.org/10.5281/zenodo.25624615) · [Zenodo record](https://zenodo.org/records/25668575)

**Keywords:** Full-Suffix Jump-Peel, Frobenius Number, Subset-Sum, Coprime Blocks, Multi-Slot Attainment, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In, deciding zero-gap attainment gap(k − 1) = A − a_(k − 1)^(*, ℱ(k)) = 0 in multi-slot Full-Suffix Jump-Peel was proved NP-complete for unbounded heterogeneous block sizes, while admitting an exact O(1) gap formula for uniform suffix blocks plus unit sites. Here we resolve Open Question 1 of for coprime bounded block sizes. First, we prove the Bounded-Multiplicity Coprime Frobenius Window (Theorem 1): if D₀ = [a]^(n_(a)) ⊔ [b]^(n_(b)) with gcd (a, b) = 1, n_(a) ≥ b − 1, n_(b) ≥ a − 1, G = (a − 1)(b − 1), and C₀ = n_(a)a + n_(b)b, then {G, G + 1, …, C₀ − G} ⊆ 𝒮₀. Second, we deduce an O(1) zero-gap certificate (Corollary 1): once a suffix realization of A is given, the outer-ring draw needs no subset-sum enumeration or pseudo-polynomial DP, regardless of the ring count L or heterogeneous block sizes in D₁, …, D_(L − 1) (deciding the suffix realization itself is not claimed to be O(1)). Third, we prove exact sharpness (Theorem 2) and window maximality (Corollary 2): G − 1 = ab − a − b is never in 𝒮₀, C₀ − G + 1 is excluded by complement symmetry, and lowering n_(a) to b − 2 (with n_(b) ≥ a) or n_(b) to a − 2 (with n_(a) ≥ b) forces the unique-representation hole x^(*) = (b − 1)a or y^(*) = (a − 1)b inside [G, C₀ − G], strictly above G (it may equal the right endpoint C₀ − G). A pure-integer dual-mode verifier (AST_BAD_COUNT=0, DUAL_MODE_DIFF=0, NEG_RC=1) verifies 18/18 checks across 8 coprime pairs (60 interior integers), 6 heterogeneous jump-peel instances, and 4 exact sharpness witnesses.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-multiplicity-frobenius-windows-o-1-reproduction-1.0.1.zip |  | `a3d551d118b4aff439281da5fb3db35f89f7ec086fe1dc3d8f8e3a1677d68c64` | [Zenodo](https://zenodo.org/records/25668575/files/bounded-multiplicity-frobenius-windows-o-1-reproduction-1.0.1.zip?download=1) |
| Jung_2026_bounded-multiplicity-frobenius-windows-o-1.pdf |  | `ddce72d1737dae1667ba13e6bc2c43f1f5b79cbd86efbc546263468c7846e683` | [Zenodo](https://zenodo.org/records/25668575/files/Jung_2026_bounded-multiplicity-frobenius-windows-o-1.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq29.py` (-ISB, -ISBO): `SUMMARY PASSED=18 FAILED=0 FROB_PAIRS=8 WIN_INTS=60 JP_ZERO_GAP=6 SHARP_HOLES=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668575](https://doi.org/10.5281/zenodo.25668575) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624616](https://doi.org/10.5281/zenodo.25624616) |

## Cite

```bibtex
@misc{jung25624615,
  author = {Jung, Henry Chan},
  title = {Bounded-Multiplicity Frobenius Windows and O(1) Zero-Gap Attainment in Multi-Slot Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668575}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
