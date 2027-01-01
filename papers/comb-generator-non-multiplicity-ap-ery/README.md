# Comb-Generator Non-Multiplicity Apéry Sets: Exact d ≥ 3 Positive Excess Threshold, Super-Linear Excess for All d ≥ 6, and All-K Drop-3 Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25839818](https://doi.org/10.5281/zenodo.25839818) · [All versions: 10.5281/zenodo.25469990](https://doi.org/10.5281/zenodo.25469990) · [Zenodo record](https://zenodo.org/records/25839818)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, pseudo-Frobenius numbers, comb-generator family, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the positive-excess threshold frontier and lower the super-linear construction threshold of the non-multiplicity Apéry drop program by moving from single-adjoined frames (H⁻¹(0) = {0, m − 1}) to multi-generator height-0 Apéry sets evaluated at the largest minimal generator m > μ(S). First, for every integer K ≥ 0, we construct the infinite fixed-drop-3 family 𝒟₃(K) given by S_(1, K) = ⟨{9 + 2K, 10 + 2K} ∪ [12 + 2K, 13 + 3K]⟩ at m = 13 + 3K > μ = 9 + 2K. Each S_(1, K) has exact invariants e(S_(1, K)) = 4 + K, t(S_(1, K)) = 5 + K, t − e = 1 > 0, Apéry drop d_(m)(S_(1, K)) = 3, unique maximizing center C^(*) = 3m = 39 + 9K, and exact runner-up gap Δ = 1 (K = 0) and Δ = 3 (K ≥ 1). We also give a self-contained proof that d_(m)(S) ∈ {1, 2} ⟹ t(S) ≤ e(S) holds for every S ≠ ℕ and every m ∈ S {0} under unrestricted maximizing centers; combined with the explicit d = 4 witness S₁ at m = 10 and 𝒢_(d − 3) for d ≥ 5, this completely and self-containedly settles the positive non-multiplicity excess threshold: T_(max)^(non-mult)(d) > 0 if and only if d ≥ 3. Second, for every integer b ≥ 1, we introduce the (b + 3)-generated comb-generator family 𝒢_(b): S_(b) = ⟨{μ, μ + 1} ∪ {μ + 2j + 1: 1 ≤ j ≤ b} ∪ {μ + 2b + 2}⟩ with μ = 4b + 5 and m = 6b + 7 > μ. Every S_(b) has e(S_(b)) = b + 3, t(S_(b)) = 3b + 2, and t(S_(b)) − e(S_(b)) = 2b − 1, and undergoes a sharp center-switching transition (a tie-reversal analogy to a phase transition) at b = 2 → 3: while C^(*) = 3m dominates at b = 1 (d = 3) and ties 3m + μ at b = 2 (d = 5, t − e = 3), for every b ≥ 3 the upper center C^(*) = 3m + μ = 22b + 26 pairs every element of H⁻¹(1) ∪ H⁻¹(2) identically, leaving only H⁻¹(0) unmatched. Thus d_(m)(S_(b)) = b + 3 = d, runner-up gap Δ = min (d − 5, 5), and t(S_(b)) − e(S_(b)) = 2d − 7 > d − 2 for every integer d ≥ 6, giving super-linear non-multiplicity excess for every d ≥ 6 (the threshold d ≥ 6 is sharp: t − e ≤ d − 2 whenever 1 ≤ d_(m)(S) ≤ 5, for every m ∈ S {0};). All theorems, the unrestricted drop-1, 2 injection, lifting identities, runner-up bounds, and four negative trap tests are verified with a standalone exact integer and rational Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| comb-generator-non-multiplicity-ap-ery-reproduction-1.0.3.zip |  | `aaab483ae54e51de7a3614d702ae24873f1153d0aaa225e97a732bca97101e71` | [Zenodo](https://zenodo.org/records/25839818/files/comb-generator-non-multiplicity-ap-ery-reproduction-1.0.3.zip?download=1) |
| Jung_2026_comb-generator-non-multiplicity-ap-ery.pdf |  | `525e30f2d89e5d997d646bc0c635b483ba9d76d8d128748f149c5a30856aa98d` | [Zenodo](https://zenodo.org/records/25839818/files/Jung_2026_comb-generator-non-multiplicity-ap-ery.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_exactdrop3.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exactdrop3.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25839818](https://doi.org/10.5281/zenodo.25839818) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25836492](https://doi.org/10.5281/zenodo.25836492) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25817411](https://doi.org/10.5281/zenodo.25817411) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469991](https://doi.org/10.5281/zenodo.25469991) |

## Cite

```bibtex
@misc{jung25469990,
  author = {Jung, Henry Chan},
  title = {Comb-Generator Non-Multiplicity Apéry Sets: Exact d ≥ 3 Positive Excess Threshold, Super-Linear Excess for All d ≥ 6, and All-K Drop-3 Lifting},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25839818}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
