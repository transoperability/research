# The Universal Unmatched-Factor Theorem: Unconditional All-Height Quadratic Type Ceiling, Exact Drop-3 Rigidity, and the Two-Sided [1/3, 1/2] Asymptotic Bracket

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25470020](https://doi.org/10.5281/zenodo.25470020) · [All versions: 10.5281/zenodo.25470019](https://doi.org/10.5281/zenodo.25470019) · [Zenodo record](https://zenodo.org/records/25470020)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, pseudo-Frobenius numbers, quadratic type ceiling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How large can the type-dimension excess t(S) − e(S) of a numerical semigroup S be at a fixed Apéry drop d = d_(m)(S) once all height, symmetry, and multiplicity restrictions are removed? Earlier work established the universal drop-2 ceiling t(S) ≤ e(S), quadratic lower bounds reaching liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3, and an unconditional 1/3 upper bound strictly inside the height-2 multiplicity regime, leaving open whether arbitrary-height Apéry sets could produce cubic or even unbounded excess at fixed d. We settle this question completely via a three-line structural principle, the Unmatched-Factor Lemma: for every numerical semigroup S ≠ ℕ, every nonzero m ∈ S, and every maximizing pair-sum center C^(*) with matched set M and unmatched set U (|U| = d), if w ∈ M is maximal in Ap (S, m) and its partner v = C^(*) − w ∈ M is decomposable, then every nontrivial summand of v lies in U {0}. From this single lemma we prove an unconditional all-height ceiling holding for every S ≠ ℕ and every m ∈ S {0} with δ_(m) = 1_(m ∈ MinGen (S)): t(S) − e(S) ≤ d − 1 − δ_(m) (1 ≤ d ≤ 4), t(S) − e(S) ≤ C(d − 1, 2) − δ_(m) (d ≥ 4). Four immediate consequences follow. First, T_(max)(d) ≤ C(d − 1, 2) holds unconditionally across all Apéry heights and all m ∈ S {0}, yielding the first two-sided universal asymptotic bracket 1/3 ≤ liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≤ limsup_(d → ∞)T_(max)(d)/d² ≤ 1/2. Second, at every minimal generator m ∈ MinGen (S) (δ_(m) = 1), d = 3 satisfies t(S) − e(S) ≤ 1, locking the exact value T_(max)^(mingen)(3) = T_(max)^(non-mult, mingen)(3) = 1 together with the comb-generator witness ⟨9, 10, 12, 13⟩. Third, at d = 4 and δ_(m) = 1, t(S) − e(S) ≤ 2 = d − 2, proving that super-linear excess (t − e > d − 2) is impossible at d = 4 for every minimal generator and leaving d = 5 as the sole remaining open case for the universal super-linear threshold. Fourth, whenever 0 ∈ M (C^(*) ∈ Ap (S, m)), every matched element except C^(*) is non-maximal, forcing t(S) ≤ d + 1 and t(S) − e(S) ≤ d − 2; hence every super-linear witness must have a strictly non-Apéry maximizing center (0 ∈ U). All inequalities, algebraic maximizations, canonical witnesses, 1,700 multi-height semigroups up to height 36, and four negative trap tests are verified with a standalone exact integer and rational Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_universal-unmatched-factor-theorem-unconditional-all.pdf](Jung_2026_universal-unmatched-factor-theorem-unconditional-all.pdf) | 171,923 | `695aabe7230a7f9bb1ea4dff4c5c0734ac1755eb3b2aad61422409dc5b32446c` | [Zenodo](https://zenodo.org/records/25470020/files/Jung_2026_universal-unmatched-factor-theorem-unconditional-all.pdf?download=1) |
| universal-unmatched-factor-theorem-unconditional-all-reproduction-1.0.0.zip | 212,094 | `14b5bc4be0c46292447ee72c3da45abcc4182f35ff824f17009c6f2b427d204d` | [Zenodo](https://zenodo.org/records/25470020/files/universal-unmatched-factor-theorem-unconditional-all-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_univquadbound.py`, `verify_univquadbound.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_univquadbound.py` (-ISB, -ISBO): `TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25470020](https://doi.org/10.5281/zenodo.25470020) |

## Cite

```bibtex
@misc{jung25470019,
  author = {Jung, Henry Chan},
  title = {The Universal Unmatched-Factor Theorem: Unconditional All-Height Quadratic Type Ceiling, Exact Drop-3 Rigidity, and the Two-Sided [1/3, 1/2] Asymptotic Bracket},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25470020}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
