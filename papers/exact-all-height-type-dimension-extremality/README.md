# Exact All-Height Type-Dimension Extremality for Every Apery Drop d >= 5

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25472286](https://doi.org/10.5281/zenodo.25472286) · [All versions: 10.5281/zenodo.25472285](https://doi.org/10.5281/zenodo.25472285) · [Zenodo record](https://zenodo.org/records/25472286)

**Keywords:** numerical semigroups, Apery set, Cohen-Macaulay type, embedding dimension, Sidon set, residue involution, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S ≠ ℕ with Apéry drop d = d_(m)(S) relative to m ∈ S {0}, prior work established the unconditional all-height ceiling t(S) − e(S) ≤ C(d − 1, 2) − δ_(m) (where δ_(m) = 1_(m ∈ MinGen (S))), the sharp height-3 asymptotic limit lim_(d → ∞)T_(max)⁽³⁾(d)/d² = 1/2 via the lower bound ⌊(d² − 6d + 8)/2⌋, and super-linear excess (t(S) − e(S) > d − 2) for all d ≥ 6 while excluding d ≤ 4. Two fundamental questions remained open: the exact value of the all-height extremal function T_(max)^(mingen)(d) down to the linear term and exact integer, and whether super-linear excess is possible at d = 5. We settle both completely. First, we prove the Residue-Involution All-Height Ceiling: because the unmatched Apéry set U is closed under the residue involution ρ(r) = (C^(*) − r) mod m and no ρ-conjugate pair in A ⊆ U {0} can land in C^(*) − B, the universal ceiling tightens unconditionally across all Apéry heights and all m ∈ S {0} to t(S) - e(S) ≤ cases d - 1 - δ_m & if 1 ≤ d ≤ 5, (d^2 - 4d + 2)/2 + (1 - δ_m) & if d ≥ 5. casesIn particular, T_(max)^(mingen)(5) ≤ 3 = d − 2, proving that universal super-linear excess at minimal generators holds if and only if d ≥ 6. Second, we construct two explicit height-3 multiplicity Sidon-reflection families—the zero-shift family 𝒵₃^(odd)(B_(q), K) at C^(*) = 6m (odd d = 2q + 1 ≥ 5) and the scale-3 unit-shift family 𝒵₃^(even)(B_(q), K) at C^(*) = 6m + 1 with H(1) = 1 (even d = 2q + 2 ≥ 6)—that attain ⌊(d² − 4d + 2)/2⌋ with exact equality for every integer d ≥ 5 and support all-K fixed-drop lifting. Consequently,T_max^mult(d) = T_max^mingen(d) = T_max^(3),mult(d) = (d^2 - 4d + 2)/(2) (d ≥ 5), establishing height-3 exact universality (no height h ≥ 4 can beat height 3 at any d ≥ 5) and beating the unconditional height-2 ceiling at every d ≥ 4. All bounds, 1,993 exact rational checks, 24 concrete height-3 instances, and four negative traps are verified with a standalone zero-floating-point Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-all-height-type-dimension-extremality.pdf |  | `6b7367aa0649821989a27ec56e3e1d6824c9f2e5c5437ba76669e0b5499c9b5d` | [Zenodo](https://zenodo.org/records/25472286/files/Jung_2026_exact-all-height-type-dimension-extremality.pdf?download=1) |
| exact-all-height-type-dimension-extremality-reproduction-1.0.0.zip |  | `6b3dbe9d527c6e0fa642ef058942a43df521f2aa3aa3163ce1d31e54e3e34319` | [Zenodo](https://zenodo.org/records/25472286/files/exact-all-height-type-dimension-extremality-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_exactalld.py`, `verify_exactalld.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exactalld.py` (-ISB, -ISBO): `SUMMARY: FRAC_CHECKS=393 INST_CHECKS=19 TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472286](https://doi.org/10.5281/zenodo.25472286) |

## Cite

```bibtex
@misc{jung25472285,
  author = {Jung, Henry Chan},
  title = {Exact All-Height Type-Dimension Extremality for Every Apery Drop d >= 5},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25472286}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
