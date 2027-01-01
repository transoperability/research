# Undecic truncation and Gauss-factorial balance modulo 3^(34)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25858943](https://doi.org/10.5281/zenodo.25858943) · [All versions: 10.5281/zenodo.25431438](https://doi.org/10.5281/zenodo.25431438) · [Zenodo record](https://zenodo.org/records/25858943)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $3$-adic Hensel series, Catalan numbers, Gauss factorials, Morita $p$-adic gamma function

## Abstract

We lift exact certification of the generating function y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) from modulus 3³³ to 3³⁴ = 16,677,181,699,666,569 (determining D(σ) = (y(σ) − γ(σ))/27 modulo 3³¹ = 3³⁴/27 = 617,673,396,283,947). With γ(σ) = (1 + σ/2)^(1/2) and q_(k) = ((T_(k)/27) ⋅ 2⁻¹) mod 3³¹, the undecic truncation through m = 11 (c₁₁ ≡ 411,782,264,189,298 = 2 ⋅ 3³⁰ (mod 3³¹); exactly c₁₁ = 3³⁰ ⋅ 4199/256) reproduces the Hensel branch series on 0 ≤ k < 120 with 0/120 mismatches, while c₁₂, …, c₁₅ vanish modulo 3³¹. Omitting m = 11 yields 56/120 mismatches (earliest k = 22) with the symmetric residue-class split 16/24/16 modulo 3. In 𝔽₃[σ], Q₃(σ) = σ² + 2σ³ + 2σ⁴ (verified on 0 ≤ k < 120) satisfies the Frobenius product identity Q₃¹¹ = Q₃⁹ ⋅ Q₃² with 15 nonzero terms and max shift = 44. For the B = 3¹⁰ Gauss-factorial block shift, P_(B)(0) ≡ 12,096,461,680,406,720 (mod 3³⁴) (d₃₃ = 2), while the balance BS₁ ≡ B²e₂ ≡ 5 ⋅ 3²⁹ = 343,151,886,824,415 (mod 3³⁴) (d₃₃ = 0, diff = 0) persists; direct evaluation matches the quadratic formula modulo 3³⁶. Along the twin repunit evaluation grid m = 18–22, the fast evaluator outputs identical values y₁ = y₂ = 5,559,060,566,555,523 = 1 ⋅ 3³³ at m = 21, while m = 22 vanishes trivially modulo 3³⁴.

Open question. For B = 3^(n) (n ≥ 2), independent review notes indicate v₃(BS₁ − B²e₂) = 5n − 1 (breaking at 3⁴⁹ for B = 3¹⁰, not 3⁵⁰). Can the leading coefficient at 3^(5n − 1) be derived in closed form from the Gauss-factorial expansion?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| first-undecic-activation-at-modulus-334-reproduction-1.0.1.zip | 158,698 | `ea7f800f3ee2567cf550c0905442181b7f555119a8c4ac9e82e4c69ffc0deaea` | [Zenodo](https://zenodo.org/records/25858943/files/first-undecic-activation-at-modulus-334-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_first-undecic-activation-at-modulus-334.pdf](Jung_2026_first-undecic-activation-at-modulus-334.pdf) | 129,246 | `1922921dcd65e5c01bebb031a26333a0a6a1492ab09eb6258b30f9ee94fc9fd4` | [Zenodo](https://zenodo.org/records/25858943/files/Jung_2026_first-undecic-activation-at-modulus-334.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod16677181699666569_undecic.py` (-ISB, -ISBO): `SUMMARY: 68/68 PASS, 0 FAIL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858943](https://doi.org/10.5281/zenodo.25858943) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25431439](https://doi.org/10.5281/zenodo.25431439) |

## Cite

```bibtex
@misc{jung25431438,
  author = {Jung, Henry Chan},
  title = {Undecic truncation and Gauss-factorial balance modulo 3^(34)},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858943}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
