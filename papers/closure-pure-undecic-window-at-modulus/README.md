# Closure of the Pure-Undecic Window at Modulus 3^(36): Mod-27 Structure of Q27^(11), 95/120 Decic-Only Decomposition, and (2,1,2,1,2,1) Twin Repunit Re-Convergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25857692](https://doi.org/10.5281/zenodo.25857692) · [All versions: 10.5281/zenodo.25433042](https://doi.org/10.5281/zenodo.25433042) · [Zenodo record](https://zenodo.org/records/25857692)

**Keywords:** 3-adic valuation, Hensel lift, undecic expansion, modular arithmetic, Wolstenholme shift, B2AGI, Transoperability, Theory of Transoperability, ToT, $3$-adic valuation

## Abstract

We close the three-level pure-undecic 3-adic window 3³⁴–3³⁶ for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) by lifting exact certification from modulus 3³⁵ to 3³⁶ = 150,094,635,296,999,121 (delta 3³³ = 5,559,060,566,555,523). With γ(σ) = (1 + σ/2)^(1/2) and q_(k) = ((T_(k)//27) ⋅ 2⁻¹) mod 3³³, the undecic expansion through m = 11 (c₁₁ ≡ 5,353,169,434,460,874 (mod 3³³), v₃(c₁₁) = 30, unit residue u₂₇ = 26 ≡ −1 (mod 27)) reproduces the Hensel branch series on 0 ≤ k < 120 with 0/120 mismatches, while c₁₂, …, c₁₅ carry valuations 33, 36, 39, 44 and vanish modulo 3³³. Omitting m = 11 produces 95/120 mismatches beginning with the contiguous block [22, 23, …, 36], decomposing into the mod-3 layer of 56 (16/24/16), the mod-9 layer of 31 (8/9/14), and a new mod-27 layer of 8 (5/0/3), giving residue-class totals 29/33/33 modulo 3. Because Q₂₇(σ) = Q(σ) mod 27 is supported on four points (10σ² + 20σ³ + 20σ⁴ + 24σ⁵), the sparse polynomial Q₂₇(σ)¹¹ mod 27 contains exactly 24 nonzero terms across shifts 22–46 (max shift = 46): shift 30 fills in as 18σ³⁰, a ceiling term 18σ⁴⁶ appears, and shift 27 vanishes modulo 27 before activating modulo 81 as 27σ²⁷ (v₃ = 3). For the B = 3¹⁰ Wolstenholme quadratic shift, P_(B)(0) ≡ 45,450,825,079,739,858 (mod 3³⁶) (d₃₅ = 0), and the balance BS₁ ≡ B²e₂ ≡ 67,051,878,685,490,691 (mod 3³⁶) (d₃₅ = 1, diff = 0) persists; direct evaluation of P_(B)(B) matches the quadratic formula modulo 3³⁸. Using the bundled Wolstenholme-shifted evaluator, the twin repunit branches at m = 20–24 re-converge identically at m = 23 with y₁ = y₂ = 50,031,545,098,999,707 = 1 ⋅ 3³⁵ (d₃₅ = 1), before vanishing at m = 24.

Open question. Dodecic onset at 3³⁷: At 3³⁷ = 450,283,905,890,997,363, the weight c₁₂ (v₃ = 33, v₃(C₁₁) = 0) activates modulo 3 for the first time, opening the pure-dodecic window 3³⁷–3³⁹. Does Q₃(σ)¹² mod 3 admit a compact Frobenius factorization via (Q₃⁹)(Q₃³), and does its onset reset the twin repunit parity?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_closure-pure-undecic-window-at-modulus.pdf](Jung_2026_closure-pure-undecic-window-at-modulus.pdf) | 136,429 | `efbc5864b145d314ffdc48dec64fab40dcf6b4b361bb16aa3decf318a4fc504a` | [Zenodo](https://zenodo.org/records/25857692/files/Jung_2026_closure-pure-undecic-window-at-modulus.pdf?download=1) |
| closure-pure-undecic-window-at-modulus-reproduction-1.0.1.zip | 169,585 | `615f4216ab21d5cc295d7489c8bc3711d1ed8ee78b7f4b18160004bc1f560b98` | [Zenodo](https://zenodo.org/records/25857692/files/closure-pure-undecic-window-at-modulus-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod150094635296999121_undecic.py` (-ISB, -ISBO): `SUMMARY: passed=61 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25857692](https://doi.org/10.5281/zenodo.25857692) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25433043](https://doi.org/10.5281/zenodo.25433043) |

## Cite

```bibtex
@misc{jung25433042,
  author = {Jung, Henry Chan},
  title = {Closure of the Pure-Undecic Window at Modulus 3^(36): Mod-27 Structure of Q27^(11), 95/120 Decic-Only Decomposition, and (2,1,2,1,2,1) Twin Repunit Re-Convergence},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25857692}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
