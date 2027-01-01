# Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25856524](https://doi.org/10.5281/zenodo.25856524) · [All versions: 10.5281/zenodo.25428340](https://doi.org/10.5281/zenodo.25428340) · [Zenodo record](https://zenodo.org/records/25856524)

**Keywords:** numerical semigroup, Apery set, Frobenius number, non-redundant extension, two-barrier clipping, envelope non-monotonicity, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier working notes on redundant augmentation (h ∈ S₀) of a numerical semigroup presentation S₀ = ⟨x, g₀, …, g_(m − 1)⟩ studied pure-ray rigidity and clipping of base lower bounds at the smallest pure multiple ratio q_(j)({h}) − 1 (defined here as the least k ≥ 1 for which kg_(j) admits a pivot-free representation using h). Here we treat non-redundant extensions S = ⟨x, G₀, h⟩ with h ∈ ℤ_(≥ 1) S₀, where Apéry elements w₁(r) genuinely drop below w₀(r) in the evicted residue classes. We give a self-contained proof of pure-ray rigidity () and prove that (i) Apéry survival monotonicity holds (Ap(S; x) ∩ S₀ ⊆ Ap(S₀; x), forcing M_(S)(x) ≤ M_(S₀)(x) and F(S) ≤ F(S₀)), (ii) every base lower bound is universally non-increasing (lb_(S)(g_(j)) ≤ L_(j)), (iii) lb_(S)(g_(j)) = min (L_(j), K_(j)(h) − 1, U_(j)(h) − 1) (eviction K_(j)(h) versus bifurcation U_(j)(h)), and (iv) the new generator always carries lb_(S)(h) ≥ 1. The same formula extends verbatim to multi-generator non-redundant batches. By contrast, optimal coordinate-envelope weight M_(env)^(*) is not monotone: we give explicit counterexamples at x = 11, G₀ = (3, 7), h = 8 (M_(env)^(*): 22 → 27, F: 8 → 5) and the smaller example x = 5, G₀ = (2, 4), h = 3 (M_(env)^(*): 8 → 9, F: 3 → 1, zero base clipping). Nine suites are checked by a pure-integer dual-mode script; the universal statements rest on the written proofs.

Open question. Batch envelope jump bounds: For a multi-generator non-redundant batch H = (h₁, …, h_(t)) extending S₀, how does the maximum positive envelope increment M_(env)^(*)(S; x) − M_(env)^(*)(S₀; x) compare with the single-generator bound? (The single-generator case was investigated in follow-up work in this series; the multi-generator batch case remains open.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf](Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf) | 143,066 | `50a9e740f0518f681e7e6388af2c16ad5f6617f666a450ec8c8bd40c85a15dd9` | [Zenodo](https://zenodo.org/records/25856524/files/Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf?download=1) |
| two-barrier-clipping-universal-base-monotonicity-reproduction-1.0.1.zip | 154,592 | `62cc0be9b1b8969746c7344ac6ffdf279dd3127c1d1b656499122c5a6211a1cb` | [Zenodo](https://zenodo.org/records/25856524/files/two-barrier-clipping-universal-base-monotonicity-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq49.py` (-ISB, -ISBO): `SUMMARY passed=9 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25856524](https://doi.org/10.5281/zenodo.25856524) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25428341](https://doi.org/10.5281/zenodo.25428341) |

## Cite

```bibtex
@misc{jung25428340,
  author = {Jung, Henry Chan},
  title = {Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856524}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
