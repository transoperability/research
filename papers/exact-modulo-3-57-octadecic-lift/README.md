# Exact Modulo 3^(57) Octadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Second Level of the Three-Level Pure-Octadecic Window 3^(56)–3^(58)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25620865](https://doi.org/10.5281/zenodo.25620865) · [All versions: 10.5281/zenodo.25540397](https://doi.org/10.5281/zenodo.25540397) · [Zenodo record](https://zenodo.org/records/25620865)

**Keywords:** 3-adic, Catalan, Hensel, octadecic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We document the exact modulo 3⁵⁷ coefficient certificate for the algebraic generating series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2), defined via a monic quartic Hensel system over ℤ/3⁵⁷ℤ. This places the computation at the second level of the three-level pure-octadecic window 3⁵⁶–3⁵⁸ (the three consecutive moduli 3^(h) for which binomial order m = 18 is the last nonvanishing term modulo 3^(h − 3)). Working at shifted precision h − 3 = 54, the binomial expansion around γ(σ) = (1 + σ/2)^(1/2) matches the Hensel-computed series through order m = 18 with zero mismatches across 0 ≤ k < 120, while truncating at m = 17 leaves 66 mismatches starting at k = 36 with symmetric modulo-3 split (22, 22, 22). Because v₃(c₁₈) = 52 yields residual precision 54 − 52 = 2, the leading octadecic perturbation is governed by Q₉(σ)¹⁸ mod 9, which exhibits an exact 11-term support confined to k ≡ 0 (mod 3): five unit terms at k ∈ {36, 45, 54, 63, 72} inherited from 3⁵⁶ plus six secondary terms divisible by 3 at k ∈ {39, 48, 51, 57, 60, 69}. Using block size B = 3¹² certified against direct products modulo 3⁵⁹, we evaluate the base block k ∈ {366,367,368} and the twin repunit tower 31 ≤ m ≤ 45 via the fast evaluator, observing exact coincidence y_(k₁) = y_(k₂) = 2 ⋅ 3⁵⁶ at m = 44 and vanishing at m = 45. All claims are verified by a standalone read-only pure-Python verifier passing 89/89 exact checks in both normal and optimized modes, with three reproducible mutation tests returning exit code 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-modulo-3-57-octadecic-lift-reproduction-1.0.1.zip | 142,483 | `a16b2fee25a00a58fdb71913c1c2f0e9a89c9047905d811bb24e8ed70448eed7` | [Zenodo](https://zenodo.org/records/25620865/files/exact-modulo-3-57-octadecic-lift-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-modulo-3-57-octadecic-lift.pdf](Jung_2026_exact-modulo-3-57-octadecic-lift.pdf) | 110,323 | `9fb395e18338d4af8b45b438c9ee7e3e0798770709dd92dc8efa688b001d34b7` | [Zenodo](https://zenodo.org/records/25620865/files/Jung_2026_exact-modulo-3-57-octadecic-lift.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod1570042899082081611640534563_octadecic.py` (-ISB, -ISBO): `passed=89 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25620865](https://doi.org/10.5281/zenodo.25620865) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25540398](https://doi.org/10.5281/zenodo.25540398) |

## Cite

```bibtex
@misc{jung25540397,
  author = {Jung, Henry Chan},
  title = {Exact Modulo 3^(57) Octadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Second Level of the Three-Level Pure-Octadecic Window 3^(56)–3^(58)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620865}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
