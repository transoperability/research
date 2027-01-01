# Exact Mod-19683 Quadratic Perturbation Law and Third-Digit Symmetry Breaking on the Excess-5 Branch of the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25408738](https://doi.org/10.5281/zenodo.25408738) · [All versions: 10.5281/zenodo.25408737](https://doi.org/10.5281/zenodo.25408737) · [Zenodo record](https://zenodo.org/records/25408738)

**Keywords:** Luce mixtures, Laurent tower, 3-adic valuation, Hensel lifting, Granville-Lucas theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic analysis of the odd-cycle Luce-mixture Laurent tower series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulus 3⁸ = 6561 to modulus 3⁹ = 19683. First, exact rational Hensel extraction through k = 11 proves that the quartic perturbation polynomial truncates at the exact same degree 8 modulo 19683 (S₉ = 194244099/256, S₁₀ = −1314268071/256, and S₁₁ = 18071666091/512 all contribute 0 (mod 19683)). Because (27 d)³ = 3⁹d³ ≡ 0 (mod 19683), the purely quadratic perturbation law y(σ) ≡ γ(σ) + 27 d(σ) (mod 19683) remains exact with zero cubic correction. Second, using a fast Granville–Lucas unit-factorial evaluator, we certify the first 18 doubly-vanishing excess-5 blocks q^(′) = 9r + 1 (0 ≤ r < 18, m = 729q^(′) + 122, k = 3m + 1) and uncover a crisp third-digit symmetry breaking: rather than alternating on d₂ = r mod 3, both d₂ = 0 and d₂ = 1 lock at v₃(y_(3m + 1)) = 8 with y_(3m + 1) ≡ 2 ⋅ 6561 b_(⌊r/3⌋) (mod 19683), while d₂ = 2 vanishes to v₃(y_(3m + 1)) ≥ 9. In particular, at the smallest doubly-vanishing excess-5 block (q^(′) = 1, m = 851, k = 2554), we establish the exact valuation v₃(y₂₅₅₄) = 8 with y₂₅₅₄ ≡ 13122 (mod 19683), and identify the first triply-vanishing (v₃ ≥ 9) block at q^(′) = 19, m = 13973, k = 41920.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-mod-19683-quadratic-perturbation-law-reproduction-1.0.0.zip |  | `7703db0cbed2c70b4509f264f251884cac780596b3fc5bb06070eeaef537d4e1` | [Zenodo](https://zenodo.org/records/25408738/files/exact-mod-19683-quadratic-perturbation-law-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-mod-19683-quadratic-perturbation-law.pdf |  | `2df52ade63ce655e479b079f8b085d476eea1db1f49553d6a3a66ed95c58ad09` | [Zenodo](https://zenodo.org/records/25408738/files/Jung_2026_exact-mod-19683-quadratic-perturbation-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod19683_exc5.py` (-ISB, -ISBO): `SAMPLES_18: [(1, 0, 13122), (10, 1, 13122), (19, 2, 0), (28, 0, 6561), (37, 1, 6561), (46, 2, 0), (55, 0, 0), (64, 1, 0)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25408738](https://doi.org/10.5281/zenodo.25408738) |

## Cite

```bibtex
@misc{jung25408737,
  author = {Jung, Henry Chan},
  title = {Exact Mod-19683 Quadratic Perturbation Law and Third-Digit Symmetry Breaking on the Excess-5 Branch of the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25408738}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
