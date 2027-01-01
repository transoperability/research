# Exact docosic closure and residue class annihilation of a 3-adic series

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25732459](https://doi.org/10.5281/zenodo.25732459) · [All versions: 10.5281/zenodo.25541484](https://doi.org/10.5281/zenodo.25541484) · [Zenodo record](https://zenodo.org/records/25732459)

**Keywords:** 3-adic power series, Hensel lifting, Catalan numbers, generalized binomial theorem, docosic truncation, residue class annihilation, shifted factorial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact 3-adic closure of the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) modulo M_(Y) = 3⁶⁸ = 278128389443693511257285776231761, opening the docosic window (m = 22, residual precision 3⁶⁸ ⁻ ⁶⁵ = 3). Setting γ(σ) = (1 + σ/2)^(1/2) and D(σ) = (y(σ) − γ(σ))/27, we prove that the docosic truncation ∑_m=1^22 c_m Q(σ)^m γ(σ)^1-2m agrees identically with D(σ) modulo M_(D) = 3⁶⁵ = 10301051460877537453973547267843 across all 0 ≤ k < 120 (0/120 mismatches). Because v₃(C₂₁) = 1, the docosic coefficient enters immediately with v₃(c₂₂) = 64 and unit residues (u₃, u₉, u₂₇) = (1, 7, 16), giving c₂₂ ≡ 3⁶⁴ (mod 3⁶⁵), whereas c_(m) ≡ 0 (mod 3⁶⁵) for all m ≥ 23. Modulo 3, Q₃(σ)²² achieves full 45/45 nonzero support on 44 ≤ k ≤ 88 with uniform residue split (15, 15, 15). Yet upon convolution with γ(σ)⁻⁴³ = (1 + σ/2)^(−43/2) mod 3, omitting m = 22 produces 31/120 mismatches on 44 ≤ k ≤ 107 with split (18, 0, 13) on 0 ≤ k < 120. We prove algebraically that the leading mod-3 residual vanishes identically at every k ≡ 1 (mod 3) for all k ≥ 0 via the factorization γ(σ)⁻⁴³ ≡ (1 + 2σ)(1 + 2σ⁹)^(−5/2) (mod 3). Using an exact sub-block evaluator (b = 3⁷, degree 10) for the shifted factorial block B = 3¹⁴ = 4782969, we certify P_(B)^(direct) − P_(B)^(quad) ≡ 2 ⋅ 3⁷⁰ (mod 3⁷²) and BS₁ − B²e₂ ≡ 11 ⋅ 3⁶⁹ (mod 3⁷²), lift the base block m = 122 to digits (1, 1, 1) (certified independently by direct Hensel expansion through degree 368), and evaluate the twin repunit tower through 53 ≤ m ≤ 56 with the accompanying shifted-factorial algorithm (cross-checked against the direct series at k ∈ {70, 85,119}; an end-to-end proof of its truncation exactness at astronomical k is not included here). Direct expansion yields 248 nonzero support points of R with k < 2000, split (144, 0,104), and an exact infinite-product formula implies the support has density zero. All finite-window and block claims are verified by a standalone pure-Python exact integer script (78/78 checks, dual-mode deterministic).

Open question. Structure of the v₃ = 65 layer at 3⁶⁹. The (1 + 2σ) cancellation is a purely mod-3 phenomenon. Since q_(k) = 3^(k − 4)s_(k)/4 ≡ 0 (mod 9) for k ≥ 6, one has Q(σ) ≡ Q₉(σ) = σ² + 2σ³ + 2σ⁴ + 6σ⁵ (mod 9), and therefore, in closed form, c_22 Q(σ)^22 γ(σ)^-433^64 7 Q_9(σ)^22 (1 + σ/2)^-43/2 9. The layer consists of the degrees whose coefficient on the right is 3 or 6 (mod 9); for k ≤ 160 there are 38 of them, split (6, 20, 12), the first in the class k ≡ 1 (mod 3) being k = 49 (checks …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-3-adic-docosic-closure-complete.pdf |  | `7dd390ec6c60742fac98c59f626fdef13840f65e979fb4361cb0e2d1f3fb3f0d` | [Zenodo](https://zenodo.org/records/25732459/files/Jung_2026_exact-3-adic-docosic-closure-complete.pdf?download=1) |
| exact-3-adic-docosic-closure-complete-reproduction-1.0.6.zip |  | `68728320eddc5d9fa35c492251a567797be1365919346f5521f3fa9d21159538` | [Zenodo](https://zenodo.org/records/25732459/files/exact-3-adic-docosic-closure-complete-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod278128389443693511257285776231761_docosic.py` (-ISB, -ISBO): `passed=78 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25732459](https://doi.org/10.5281/zenodo.25732459) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25721124](https://doi.org/10.5281/zenodo.25721124) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25701728](https://doi.org/10.5281/zenodo.25701728) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25681184](https://doi.org/10.5281/zenodo.25681184) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669721](https://doi.org/10.5281/zenodo.25669721) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615758](https://doi.org/10.5281/zenodo.25615758) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541485](https://doi.org/10.5281/zenodo.25541485) |

## Cite

```bibtex
@misc{jung25541484,
  author = {Jung, Henry Chan},
  title = {Exact docosic closure and residue class annihilation of a 3-adic series},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25732459}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
