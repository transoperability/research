# Exact 3-adic Henicosic Closure and Block-Size Scaling of the Quartic Hensel Series Modulo 3^(65)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820701](https://doi.org/10.5281/zenodo.25820701) · [All versions: 10.5281/zenodo.25538876](https://doi.org/10.5281/zenodo.25538876) · [Zenodo record](https://zenodo.org/records/25820701)

**Keywords:** 3-adic analysis, Hensel lifting, Catalan valuations, henicosic closure, block lifting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact 3-adic closure of the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) modulo M_(Y) = 3⁶⁵, opening the henicosic window (m = 21, with c₂₁ resolved modulo 3). Setting γ(σ) = (1 + σ/2)^(1/2) and D(σ) = (y(σ) − γ(σ))/27, proves that the henicosic truncation ∑_m=1^21 c_m Q(σ)^m γ(σ)^1-2m agrees with D(σ) modulo M_(D) = 3⁶² on the certified window 0 ≤ k < 120 (the all-k formal-power-series identity would follow from 27 ∣ T_(k) for every k ≥ 2, verified on the tested range 2 ≤ k ≤ 120 in the archive verifier and independently on 2 ≤ k ≤ 200). Omitting m = 21 produces 54/120 mismatches with a symmetric mod-3 split (18, 18, 18), while c₂₂, c₂₃, c₂₄ vanish modulo 3⁶² because v₃(c₂₂) = 64. Because 3 ∣ 21, the Freshman’s Dream collapses Q₃(σ)²¹ mod 3 into 𝔽₃[σ³] as 15 consecutive multiples of 3 (split (15, 0, 0)). Upgrading the shifted-factorial block size from B = 3¹³ to B = 3¹⁴ reaches exactness modulo 3⁷⁰ with discrepancy valuation v₃ = 5r at r ∈ {13, 14} and live unit residue 11 (mod 27) on the tested range r ∈ {4, …, 8} (Proposition; the general all-r question is Open Question 1). We also lift base block m = 122 and track the twin repunit tower across 50 ≤ m ≤ 53. The pure-stdlib verifier supports a 59/59 full suite (run when built) and a fast 39/39 --core suite re-run deterministically on every revision.

Open question. All-r unit-11 block law (main question). For every integer r ≥ 4 with B = 3^(r), do the congruences BS₁ − B²e₂ ≡ 11 ⋅ 3^(5r − 1) (mod 3^(5r + 2)) and P_(B)^(direct) − P_(B)^(quad) ≡ 11 ⋅ 3^(5r) (mod 3^(5r + 3)) hold unconditionally? (Verified live for r ∈ {4, …, 8}; first unchecked case in this archive is r = 15.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-3-adic-henicosic-closure-block.pdf |  | `68a7ddb9a62e0a43528fa40e2d74338f98df7c15e0c5da2c7a576007f1eec355` | [Zenodo](https://zenodo.org/records/25820701/files/Jung_2026_exact-3-adic-henicosic-closure-block.pdf?download=1) |
| exact-3-adic-henicosic-closure-block-reproduction-1.0.2.zip |  | `31a2ebc2ddeeb0fe9455b4ae2c067796c9047892e6b1b9fd0564d19c4a3dcaf2` | [Zenodo](https://zenodo.org/records/25820701/files/exact-3-adic-henicosic-closure-block-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod10301051460877537453973547267843_henicosic.py` (-ISB, -ISBO): `passed=59 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25820701](https://doi.org/10.5281/zenodo.25820701) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655466](https://doi.org/10.5281/zenodo.25655466) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25538877](https://doi.org/10.5281/zenodo.25538877) |

## Cite

```bibtex
@misc{jung25538876,
  author = {Jung, Henry Chan},
  title = {Exact 3-adic Henicosic Closure and Block-Size Scaling of the Quartic Hensel Series Modulo 3^(65)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820701}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
