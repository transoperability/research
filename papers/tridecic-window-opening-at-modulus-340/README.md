# Tridecic Window Opening at Modulus 3^(40): Full-Density Q3^(13), Complete k ≡ 1 (mod 3) Cancellation (22/0/13), and Twin Repunit Observation at h = 40

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25858047](https://doi.org/10.5281/zenodo.25858047) · [All versions: 10.5281/zenodo.25436474](https://doi.org/10.5281/zenodo.25436474) · [Zenodo record](https://zenodo.org/records/25858047)

**Keywords:** 3-adic power series, tridecic window, Catalan weights, Frobenius factorization, Wolstenholme shift, twin repunit tower, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the opening of the pure-tridecic 3-adic window (3⁴⁰–3⁴²) for the Hensel-lifted branch series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) at modulus 3⁴⁰ = 12,157,665,459,056,928,801, where the normalized series D(σ) = (y(σ) − γ(σ))/27 is determined modulo 3³⁷ = 450,283,905,890,997,363 (the D-modulus lift increment). With γ(σ) = (1 + σ/2)^(1/2) and q_(k) = ((T_(k)//27) ⋅ 2⁻¹) mod 3³⁷ (with 27 ∣ T_(k) verified for 0 ≤ k ≤ 900), the tridecic expansion through m = 13 (c₁₃ = 3³⁶ ⋅ 52003/1024 ≡ 150,094,635,296,999,121 = 3³⁶ (mod 3³⁷), v₃(C₁₂) = 0) reproduces the Hensel branch series on 0 ≤ k < 120 with 0/120 mismatches (and 0/900 on 0 ≤ k < 900), while c₁₄, c₁₅, c₁₆ carry valuations 39, 44, 47 and vanish modulo 3³⁷. Omitting m = 13 produces exactly 35/120 mismatches beginning at k = 26, distributed as 22/0/13 across k ≡ 0, 1, 2 (mod 3)—complete 0/40 cancellation on the residue class k ≡ 1 (mod 3). Extended checks confirm that this annihilation persists on 0 ≤ k < 900 (168/900 mismatches, split 108/0/60) but breaks when lifted to modulus 3⁴¹ (66/120, split 31/14/21) and 3⁴² (85/120, split 31/25/29), showing that the cancellation is strictly a mod-3 phenomenon. Paradoxically, Q₃(σ)¹³ ≡ Q₃(σ)⁹Q₃(σ)³Q₃(σ) (mod 3) achieves full contiguous density: 27/27 nonzero terms on shifts 26–52 (max shift = 52), equipartitioned 9/9/9 modulo 3. For the B = 3¹⁰ Wolstenholme quadratic shift, P_(B)(0) ≡ 4,698,384,519,286,712,609 (mod 3⁴⁰) (d₃₉ = 1), and BS₁ ≡ B²e₂ ≡ 10,123,392,443,584,431,798 (mod 3⁴⁰) (d₃₉ = 2, diff = 0); direct evaluation of P_(B)(B) matches the quadratic formula modulo 3⁴². Finally, using the truncated evaluator (checked against the direct series at k = 58, 80,119), we report the base block m = 122 and twin repunit observations for m = 24–28: the branches agree modulo 3⁴⁰ at m = 27 with y_(k₁(27)) = y_(k₂(27)) ≡ 4,052,555,153,018,976,267 = 1 ⋅ 3³⁹ (mod 3⁴⁰) and vanish at m = 28.

Open question. Mod-9 tridecic lift (computed answer on k < 120): At 3⁴¹, the m = 13 omission split changes from 22/0/13 to 31/14/21 (and to 31/25/29 at 3⁴²), so the newly activated mod-9 layer re-populates k ≡ 1 (mod 3). Whether the 14/40 density persists for larger k remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tridecic-window-opening-at-modulus-340-reproduction-1.0.1.zip | 186,195 | `750f55a34789245a043623adcf22c8b68cdc9bd0f4564dc941960b6de7db8bf3` | [Zenodo](https://zenodo.org/records/25858047/files/tridecic-window-opening-at-modulus-340-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_tridecic-window-opening-at-modulus-340.pdf](Jung_2026_tridecic-window-opening-at-modulus-340.pdf) | 142,095 | `e200d29f694b6fff7f917b5c0d65cd1f8f5e357ae85272c3446c32713450c3b4` | [Zenodo](https://zenodo.org/records/25858047/files/Jung_2026_tridecic-window-opening-at-modulus-340.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod12157665459056928801_tridecic.py` (-ISB, -ISBO): `passed=77 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858047](https://doi.org/10.5281/zenodo.25858047) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25436475](https://doi.org/10.5281/zenodo.25436475) |

## Cite

```bibtex
@misc{jung25436474,
  author = {Jung, Henry Chan},
  title = {Tridecic Window Opening at Modulus 3^(40): Full-Density Q3^(13), Complete k ≡ 1 (mod 3) Cancellation (22/0/13), and Twin Repunit Observation at h = 40},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858047}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
