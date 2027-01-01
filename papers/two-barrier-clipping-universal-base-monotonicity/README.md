# Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25428341](https://doi.org/10.5281/zenodo.25428341) · [All versions: 10.5281/zenodo.25428340](https://doi.org/10.5281/zenodo.25428340) · [Zenodo record](https://zenodo.org/records/25428341)

**Keywords:** numerical semigroup, Apery set, non-redundant extension, two-barrier clipping, envelope non-monotonicity, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, Frobenius number

## Abstract

Recent work on redundant augmentation (h ∈ S₀) of a numerical semigroup presentation S₀ = ⟨x, g₀, …, g_(m − 1)⟩ established pure-ray rigidity, exact clipping of base lower bounds at the smallest pure multiple ratio q_(j)(H) − 1, and universal invariance of the optimal coordinate-envelope weight M_(env)^(*)(S; x). Here we resolve the open question of non-redundant extensions S = ⟨x, G₀, h⟩ with h ∈ ℤ_(≥ 1) S₀, where the Apéry set Ap(S; x) genuinely shrinks. We prove that (i) Apéry survival monotonicity holds (Ap(S; x) ∩ S₀ ⊆ Ap(S₀; x), forcing F(S) ≤ F(S₀)), (ii) every base lower bound is universally non-increasing (lb_(S)(g_(j)) ≤ L_(j)), and (iii) lb_(S)(g_(j)) obeys an exact two-barrier clipping law: lb_(S)(g_(j)) = min (L_(j), K_(j)(h) − 1, U_(j)(h) − 1), where K_(j)(h) is the smallest k ≤ L_(j) for which kg_(j) is evicted from Ap(S; x) and U_(j)(h) is the smallest k ≤ L_(j) for which kg_(j) survives in Ap(S; x) but gains a pivot-free representation using at least one copy of h. Unlike redundant additions, the new generator h can carry strictly positive lower bound lb_(S)(h), and universal envelope invariance breaks down completely: we exhibit a minimal counterexample (x = 11, G₀ = (3, 7), h = 8) in which only one residue is evicted, F drops from 8 to 5, yet M_(env)^(*) strictly increases from 22 to 27. All claims are verified by a pure-integer dual-mode script across eight suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf](Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf) | 126,030 | `dc12aedc853300e4a7b2ceea4652155ce3c75f51c7130ef4662e83096c466b29` | [Zenodo](https://zenodo.org/records/25428341/files/Jung_2026_two-barrier-clipping-universal-base-monotonicity.pdf?download=1) |
| two-barrier-clipping-universal-base-monotonicity-reproduction-1.0.0.zip | 130,821 | `cc78006901b50d755fd4158ee73a18d8ea0c4f2821ead98511c3077821d213a4` | [Zenodo](https://zenodo.org/records/25428341/files/two-barrier-clipping-universal-base-monotonicity-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq49.py` (-ISB, -ISBO): `SUMMARY passed=8 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25428341](https://doi.org/10.5281/zenodo.25428341) |

## Cite

```bibtex
@misc{jung25428340,
  author = {Jung, Henry Chan},
  title = {Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25428341}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
