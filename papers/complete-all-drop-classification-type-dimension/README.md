# Exact Maximum of Type Minus Embedding Dimension for Minimal-Generator Apéry Sets

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25818140](https://doi.org/10.5281/zenodo.25818140) · [All versions: 10.5281/zenodo.25473470](https://doi.org/10.5281/zenodo.25473470) · [Zenodo record](https://zenodo.org/records/25818140)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, Kunz height, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let S ≠ ℕ be a numerical semigroup with embedding dimension e(S), Cohen–Macaulay type t(S), and multiplicity μ(S), and for any m ∈ S {0} let d_(m)(S) denote the Apéry drop of Ap (S, m). Recent work established the unconditional all-height ceiling t(S) − e(S) ≤ d − 2 for 1 ≤ d ≤ 5 and t(S) − e(S) ≤ ⌊(d² − 4d + 2)/2⌋ for d ≥ 5 whenever m ∈ MinGen (S), with exact equality for all d ≥ 5, leaving T_(max)^(mult)(3) ∈ {0, 1}, T_(max)^(mingen)(4) ∈ {1, 2}, and the non-minimal +1 bonus (δ_(m) = 0) as open problems. We resolve the remaining low-drop values completely and eliminate the non-minimal bonus at d = 1, 2: 1. Exact multiplicity height-2 families at d = 3, 4 (): For every integer K ≥ 0, the explicit height-2 multiplicity families ℒ₃(K) (m = μ(S) = 2K + 9) and ℒ₄(K) (m = μ(S) = 2K + 14) achieve t(S) − e(S) = 1 at d = 3 and t(S) − e(S) = 2 at d = 4, each with unique maximum symmetry center C^(*) = 4m and runner-up gap Δ = 2. 2. Unified non-multiplicity minimal-generator height-3 families for 2 ≤ d ≤ 5 (): For every d ∈ {2, 3, 4, 5} and every K ≥ 0, the unified height-3 family ℒ_(d)^(nm)(K) satisfies μ(S) = m − 1 < m ∈ MinGen (S), d_(m)(S) = d, t(S) − e(S) = d − 2, unique maximum symmetry center C^(*) = 4m, and exact runner-up gap Δ ≥ 2, proved for all K ≥ 0 via a complete quotient-by-quotient center analysis. 3. Complete all-d classification (Corollary): Combining Theorems and with the unconditional upper bound and d ≥ 5 constructions of, for every integer d ≥ 1, T_max^mult(d) = T_max^mingen(d) = cases d - 2 & if 1 ≤ d ≤ 5,[2pt] ⌊(d^2 - 4d + 2)/2⌋ & if d ≥ 5, cases and T_(max)^(non-mult, mingen)(d) = d − 2 for all 1 ≤ d ≤ 5 (zero non-multiplicity penalty across the entire linear regime). 4. Elimination of the δ_(m) = 0 bonus at d = 1, 2 (and): Whenever 0 ∈ U and m ∤ C^(*), the residue-involution image w_(ρ(0)) ∈ U {0} admits no decomposition x + y with x, y ∈ M. Combining this with the 0 ∈ M bound of, even when m ∉ MinGen (S) (δ_(m) = 0), t(S) − e(S) ≤ −1 at d = 1 (attained with equality by S = ⟨3, 5, 7⟩, m = 6) and t(S) − e(S) ≤ 0 at d = 2. While all universal all-K and all-d statements rest on the algebraic proofs in Sections 2–4, a standalone zero-dependency exact integer/rational Python verifier performs a finite-sample audit across 500 rational ceiling checks (100 in default mode), 88 concrete semigroup instances (40 in default mode, including four non-minimal lower-bound witnesses at d = 3, 4, 5, 6), and 8 adversarial negative traps.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_complete-all-drop-classification-type-dimension.pdf |  | `97d05eb9fabaf8974fde22372a7c415fa20370c3519e14060fff0ef81b9d9b8e` | [Zenodo](https://zenodo.org/records/25818140/files/Jung_2026_complete-all-drop-classification-type-dimension.pdf?download=1) |
| complete-all-drop-classification-type-dimension-reproduction-1.0.2.zip |  | `72ec6dfe282979cef52afc9a34cecc4854605bfaa94e3dc504467ff3d7444cc4` | [Zenodo](https://zenodo.org/records/25818140/files/complete-all-drop-classification-type-dimension-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_lowdropexact.py`, `verify_lowdropexact.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lowdropexact.py` (-ISB, -ISBO): `SUMMARY: FRAC_CHECKS=100 INST_CHECKS=40 TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25818140](https://doi.org/10.5281/zenodo.25818140) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25805534](https://doi.org/10.5281/zenodo.25805534) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25473471](https://doi.org/10.5281/zenodo.25473471) |

## Cite

```bibtex
@misc{jung25473470,
  author = {Jung, Henry Chan},
  title = {Exact Maximum of Type Minus Embedding Dimension for Minimal-Generator Apéry Sets},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818140}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
