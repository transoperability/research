# Complete All-Drop Classification of Type-Dimension Excess for Minimal-Generator Apéry Sets, Unified Low-Drop Non-Multiplicity Optimality, and Elimination of the Non-Minimal Bonus at Drops 1 and 2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25473471](https://doi.org/10.5281/zenodo.25473471) · [All versions: 10.5281/zenodo.25473470](https://doi.org/10.5281/zenodo.25473470) · [Zenodo record](https://zenodo.org/records/25473471)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, complete all-drop classification, type-dimension excess, minimal-generator apéry sets

## Abstract

Let S ≠ ℕ be a numerical semigroup with embedding dimension e(S), Cohen–Macaulay type t(S), and multiplicity μ(S), and for any m ∈ S {0} let d_(m)(S) denote the Apéry drop of Ap (S, m). Recent work established the unconditional all-height ceiling t(S) − e(S) ≤ d − 2 for 1 ≤ d ≤ 5 and t(S) − e(S) ≤ ⌊(d² − 4d + 2)/2⌋ for d ≥ 5 whenever m ∈ MinGen (S), with exact equality for all d ≥ 5, leaving T_(max)^(mult)(3) ∈ {0, 1}, T_(max)^(mingen)(4) ∈ {1, 2}, and the non-minimal +1 bonus (δ_(m) = 0) as open problems. We resolve the remaining low-drop values completely and eliminate the non-minimal bonus at d = 1, 2: 1. Exact multiplicity height-2 families at d = 3, 4 (): For every integer K ≥ 0, the explicit height-2 multiplicity families ℒ₃(K) (m = μ(S) = 2K + 9) and ℒ₄(K) (m = μ(S) = 2K + 14) achieve t(S) − e(S) = 1 at d = 3 and t(S) − e(S) = 2 at d = 4, each with unique maximum symmetry center C^(*) = 4m and runner-up gap Δ = 2. 2. Unified non-multiplicity minimal-generator height-3 families for 2 ≤ d ≤ 5 (): For every d ∈ {2, 3, 4, 5} and every K ≥ 0, the unified height-3 family ℒ_(d)^(nm)(K) satisfies μ(S) = m − 1 < m ∈ MinGen (S), d_(m)(S) = d, t(S) − e(S) = d − 2, C^(*) = 4m, and Δ ≥ 2. 3. Complete all-d classification (Corollary): For every integer d ≥ 1, T_max^mult(d) = T_max^mingen(d) = cases d - 2 & if 1 ≤ d ≤ 5,[2pt] (d^2 - 4d + 2)/2 & if d ≥ 5, cases and T_(max)^(non-mult, mingen)(d) = d − 2 for all 1 ≤ d ≤ 5 (zero non-multiplicity penalty across the entire linear regime). 4. Elimination of the δ_(m) = 0 bonus at d = 1, 2 (and): Whenever 0 ∈ U and m ∤ C^(*), the residue-involution image w_(ρ(0)) ∈ U {0} admits no decomposition x + y with x, y ∈ M. Consequently, even when m ∉ MinGen (S) (δ_(m) = 0), t(S) − e(S) ≤ −1 at d = 1 (attained with equality by S = ⟨3, 5, 7⟩, m = 6) and t(S) − e(S) ≤ 0 at d = 2. All results are independently certified by a zero-dependency exact integer/rational Python verifier across 500 rational ceiling checks, 84 concrete semigroup instances, and 4 adversarial negative traps.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_complete-all-drop-classification-type-dimension.pdf](Jung_2026_complete-all-drop-classification-type-dimension.pdf) | 199,254 | `ae2b4520ca41cf50d5abd8c652526a5206970e6825448111026f32f13a7848dd` | [Zenodo](https://zenodo.org/records/25473471/files/Jung_2026_complete-all-drop-classification-type-dimension.pdf?download=1) |
| complete-all-drop-classification-type-dimension-reproduction-1.0.0.zip | 238,720 | `92bea62362276cf7a26e59f2b3231230623c6a3bf166d257123cca5882b43f7f` | [Zenodo](https://zenodo.org/records/25473471/files/complete-all-drop-classification-type-dimension-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_lowdropexact.py`, `verify_lowdropexact.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lowdropexact.py` (-ISB, -ISBO): `SUMMARY: FRAC_CHECKS=100 INST_CHECKS=36 TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25473471](https://doi.org/10.5281/zenodo.25473471) |

## Cite

```bibtex
@misc{jung25473470,
  author = {Jung, Henry Chan},
  title = {Complete All-Drop Classification of Type-Dimension Excess for Minimal-Generator Apéry Sets, Unified Low-Drop Non-Multiplicity Optimality, and Elimination of the Non-Minimal Bonus at Drops 1 and 2},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25473471}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
