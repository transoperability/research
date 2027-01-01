# Exact 3-adic Henicosic Closure and Bipartite Mod-9 Structure Modulo 3^(66)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25614195](https://doi.org/10.5281/zenodo.25614195) · [All versions: 10.5281/zenodo.25541140](https://doi.org/10.5281/zenodo.25541140) · [Zenodo record](https://zenodo.org/records/25614195)

**Keywords:** 3-adic analysis, Catalan numbers, Hensel lifting, multiple harmonic sums, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact 3-adic closure of the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) modulo M_(Y) = 3⁶⁶ = 30903154382632612361920641803529, completing the second level of the henicosic window (m = 21, precision 3⁶⁶ ⁻ ⁶⁴ = 9). Setting γ(σ) = (1 + σ/2)^(1/2) and D(σ) = (y(σ) − γ(σ))/27, we prove that the henicosic truncation ∑_m=1^21 c_m Q(σ)^m γ(σ)^1-2m agrees identically with D(σ) modulo M_(D) = 3⁶³ = 1144561273430837494885949696427, with 0/120 mismatches over 0 ≤ k < 120. The coefficient c₂₁ ≡ 7 ⋅ 3⁶¹ (mod 3⁶³) satisfies v₃(c₂₁) = 61, unit residues u₃ = 1 and u₉ = 7, while c₂₂ ≡ c₂₃ ≡ c₂₄ ≡ 0 (mod 3⁶³) since v₃(C₂₁) = 1 gives v₃(c₂₂) = 64. Omitting m = 21 produces 66/120 mismatches on 42 ≤ k ≤ 119 with exact three-way symmetry (22, 22, 22) across valuation tiers v₃ = 61 (54 terms, split (18, 18, 18)) and v₃ = 62 (12 terms, split (4, 4, 4)). Modulo 9, the polynomial Q₉(σ)²¹ splits bipartitely: its 15 unit terms (v₃ = 0) remain strictly on k ∈ 3ℤ (split (15, 0, 0)), while all 10 multiples of 3 (v₃ = 1) lie strictly off 3ℤ (split (0, 5, 5)). Using the B = 3¹⁴ = 4782969 shifted-factorial evaluator (parameters verified modulo 3⁶⁶, BS₁ ≡ B²e₂ (mod 3⁶⁹), sanity-checked against the direct series at k ∈ {70, 85,119}), we tabulate conditional values for the base block m = 122 (y₃₆₆, y₃₆₇, y₃₆₈) and the twin repunit tower 51 ≤ m ≤ 54. All 67 checks (including quartic factorization, exact-divisibility gates, and --core / --mutate CLI controls) pass deterministically in pure-stdlib Python.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-3-adic-henicosic-closure-bipartite.pdf |  | `3c59f578e5afd08a9cda6b0e77a0d4a52c8333c5f981d42419b2473cd116662b` | [Zenodo](https://zenodo.org/records/25614195/files/Jung_2026_exact-3-adic-henicosic-closure-bipartite.pdf?download=1) |
| exact-3-adic-henicosic-closure-bipartite-reproduction-1.0.1.zip |  | `3ae37ee9cd52f3ff85e1baae20afe5beb079b5b091c6d4fc99f1b3f8b845b2c1` | [Zenodo](https://zenodo.org/records/25614195/files/exact-3-adic-henicosic-closure-bipartite-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod30903154382632612361920641803529_henicosic.py` (-ISB, -ISBO): `passed=67 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25614195](https://doi.org/10.5281/zenodo.25614195) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541141](https://doi.org/10.5281/zenodo.25541141) |

## Cite

```bibtex
@misc{jung25541140,
  author = {Jung, Henry Chan},
  title = {Exact 3-adic Henicosic Closure and Bipartite Mod-9 Structure Modulo 3^(66)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25614195}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
