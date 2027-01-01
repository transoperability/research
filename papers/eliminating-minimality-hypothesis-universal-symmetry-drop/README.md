# Eliminating the Minimality Hypothesis in the Universal Symmetry-Drop Ceiling for Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25648299](https://doi.org/10.5281/zenodo.25648299) · [All versions: 10.5281/zenodo.25474179](https://doi.org/10.5281/zenodo.25474179) · [Zenodo record](https://zenodo.org/records/25648299)

**Keywords:** numerical semigroups, Apery sets, Cohen-Macaulay type, embedding dimension, symmetry drop, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S ≠ ℕ and a nonzero reference element m ∈ S {0}, the symmetry drop d_(m)(S):= m − max_(C)N_(m)(C) measures the deviation of the Apéry set Ap (S, m) from additive symmetry. Prior work established the universal quadratic bound t(S) − e(S) ≤ T^(*)(d) + (1 − δ_(m)), where T^(*)(0) = −1, T^(*)(d) = d − 2 for 1 ≤ d ≤ 4, T^(*)(d) = ⌊(d² − 4d + 2)/2⌋ for d ≥ 5, and δ_(m) = 1_(m ∈ MinGen (S)) records whether m is a minimal generator. Whether dropping m ∈ MinGen (S) could ever realize the extra +1 slack T^(*)(d) + 1 remained open. We prove that the δ_(m)-dependent slack vanishes identically for every d ≥ 0: the unconditional inequality t(S) − e(S) ≤ T^(*)(d_(m)(S)) holds for every numerical semigroup S ≠ ℕ and every m ∈ S {0}. The proof rests on three structural obstructions triggered by any decomposition m = a + b in Ap (S, m) {0}: height-0 non-maximality, boundary-shift divisor exclusion for C^(*) − m, and doubling/midpoint-descent obstructions when both a, b lie in the defect set. Moreover, in the linear regime d ∈ {2, 3, 4}, non-minimal reference elements suffer a sharp −1 penalty: T_(max)^(non-mingen)(d) = −1, −1, −1, 0, 1 for d = 0, 1, 2, 3, 4, respectively, each attained by an explicit witness with m = 2μ(S). Finally, we establish an exact triangular convolution identity for the k-fold Apéry pair-sum distribution N_(km)(C), yielding d_(km)(S) ≤ k d_(m)(S) and an explicit infinite family of non-minimal reference pairs (S, 2m) achieving t(S) − e(S) = T^(*)(d/2) = d²/8 − d + O(1) for all even d ≥ 10, with μ(S)/(2m) < 1/2.

Open question. Exact quadratic non-minimal ceiling for d ≥ 5: For even d ≥ 10, Theorems (in the paper) and (in the paper) bracket the non-minimal maximum between T^(*)(d/2) = d²/8 − d + O(1) and T^(*)(d) = d²/2 − 2d + O(1); for odd d ≥ 5 only the upper bound T^(*)(d) is proved here. Does T_(max)^(non-mingen)(d)/d² converge as d → ∞, and to which constant in [1/8, 1/2] along even d? At d = 5 the pair S = ⟨14, 25, 29, 36, 38⟩, m = 28 has d_(m)(S) = 5 and t(S) − e(S) = 2, so T_(max)^(non-mingen)(5) ∈ {2, 3}; which value is it?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| eliminating-minimality-hypothesis-universal-symmetry-drop-reproduction-1.0.4.zip | 238,154 | `51eda403c5c5bccbec2643bc8a024399eac580a717b514ff23c842dad7a59e7b` | [Zenodo](https://zenodo.org/records/25648299/files/eliminating-minimality-hypothesis-universal-symmetry-drop-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_eliminating-minimality-hypothesis-universal-symmetry-drop.pdf](Jung_2026_eliminating-minimality-hypothesis-universal-symmetry-drop.pdf) | 189,334 | `44ac5391665c1b43633725c9be697d4c213965f1fdcd8a51dc6aec15d677b44c` | [Zenodo](https://zenodo.org/records/25648299/files/Jung_2026_eliminating-minimality-hypothesis-universal-symmetry-drop.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `make_fig_nonmingen.py`, `verify_nonmingen.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonmingen.py` (-ISB, -ISBO): `ALL CHECKS PASSED (PURE INTEGER / FRACTION ARITHMETIC).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648299](https://doi.org/10.5281/zenodo.25648299) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554357](https://doi.org/10.5281/zenodo.25554357) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25516977](https://doi.org/10.5281/zenodo.25516977) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25487659](https://doi.org/10.5281/zenodo.25487659) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25474180](https://doi.org/10.5281/zenodo.25474180) |

## Cite

```bibtex
@misc{jung25474179,
  author = {Jung, Henry Chan},
  title = {Eliminating the Minimality Hypothesis in the Universal Symmetry-Drop Ceiling for Numerical Semigroups},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648299}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
