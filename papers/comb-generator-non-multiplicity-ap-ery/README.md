# Comb-Generator Non-Multiplicity Ap'ery Sets: Exact d ≥ 3 Positive Excess Threshold, Super-Linear Excess for All d ≥ 6, and All-K Drop-3 Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25469991](https://doi.org/10.5281/zenodo.25469991) · [All versions: 10.5281/zenodo.25469990](https://doi.org/10.5281/zenodo.25469990) · [Zenodo record](https://zenodo.org/records/25469991)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, comb-generator non-multiplicity ap'ery sets, exact d ≥ 3 positive excess threshold, super-linear excess

## Abstract

We resolve both open threshold frontiers of the non-multiplicity Apéry drop program by moving from single-adjoined frames (H⁻¹(0) = {0, m − 1}) to multi-generator height-0 Apéry sets evaluated at the largest minimal generator m > μ(S). First, for every integer K ≥ 0, we construct the infinite fixed-drop-3 family 𝒟₃(K) given by S_(1, K) = ⟨9 + 2K, 10 + 2K, 12 + 2K, …, 13 + 3K⟩ at m = 13 + 3K > μ = 9 + 2K. Each S_(1, K) has exact invariants e(S_(1, K)) = 4 + K, t(S_(1, K)) = 5 + K, t − e = 1 > 0, Apéry drop d_(m)(S_(1, K)) = 3, unique maximizing center C^(*) = 3m = 39 + 9K, and exact runner-up gap Δ = 1 (K = 0) and Δ = 3 (K ≥ 1). Combined with the universal drop-2 ceiling t(S) ≤ e(S) and positive excess for d ≥ 4, this completely settles the positive non-multiplicity excess threshold: T_(max)^(non-mult)(d) > 0 if and only if d ≥ 3. Second, for every integer b ≥ 1, we introduce the (b + 3)-generated comb-generator family 𝒢_(b): S_(b) = ⟨μ, μ + 1, μ + 3, μ + 5, …, μ + 2b + 1, μ + 2b + 2⟩ with μ = 4b + 5 and m = 6b + 7 > μ. Every S_(b) has e(S_(b)) = b + 3, t(S_(b)) = 3b + 2, and t(S_(b)) − e(S_(b)) = 2b − 1, and undergoes a sharp center-switching phase transition at b = 2 → 3: while C^(*) = 3m dominates at b = 1 (d = 3) and ties 3m + μ at b = 2 (d = 5, t − e = 3), for every b ≥ 3 the upper center C^(*) = 3m + μ = 22b + 26 pairs every element of H⁻¹(1) ∪ H⁻¹(2) identically, leaving only H⁻¹(0) unmatched. Thus d_(m)(S_(b)) = b + 3 = d, runner-up gap Δ = min (d − 5, 5), and t(S_(b)) − e(S_(b)) = 2d − 7 > d − 2 for every integer d ≥ 6, lowering the universal super-linear non-multiplicity excess threshold from d ≥ 8 to d ≥ 6. All theorems, lifting identities, phase transitions, and four negative trap tests are verified with a standalone exact integer and rational Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| comb-generator-non-multiplicity-ap-ery-reproduction-1.0.0.zip | 232,244 | `e5521e7ebabcfdd0b06bcc1bb12ec8ef916736a5bcd7d87bad585bea16ae2805` | [Zenodo](https://zenodo.org/records/25469991/files/comb-generator-non-multiplicity-ap-ery-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_comb-generator-non-multiplicity-ap-ery.pdf](Jung_2026_comb-generator-non-multiplicity-ap-ery.pdf) | 195,790 | `49c2bf8b9f87562dad94510639f7f556a92eb9c0b0df23ec1c4e3d2e24ed45df` | [Zenodo](https://zenodo.org/records/25469991/files/Jung_2026_comb-generator-non-multiplicity-ap-ery.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_exactdrop3.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exactdrop3.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469991](https://doi.org/10.5281/zenodo.25469991) |

## Cite

```bibtex
@misc{jung25469990,
  author = {Jung, Henry Chan},
  title = {Comb-Generator Non-Multiplicity Ap'ery Sets: Exact d ≥ 3 Positive Excess Threshold, Super-Linear Excess for All d ≥ 6, and All-K Drop-3 Lifting},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469991}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
