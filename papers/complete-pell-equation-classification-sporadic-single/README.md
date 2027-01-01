# Complete Pell-Equation Classification of Sporadic Single-Orbit Rescues and Total Characterization of One-Vertex A-Splitting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25404712](https://doi.org/10.5281/zenodo.25404712) · [All versions: 10.5281/zenodo.25404711](https://doi.org/10.5281/zenodo.25404711) · [Zenodo record](https://zenodo.org/records/25404712)

**Keywords:** cut cone, Lorentzian matrix, diagonal congruence, symmetry breaking, Pell equation, Pell numbers, balanced cuts, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let M_(p, q)(a, b) (p > q ≥ 2, gcd (p, q) = 1, a, b > 0) be the S_(p) × S_(q)-invariant zero-diagonal symmetric matrix with intra-block entries a (on A, |A| = p) and b (on B, |B| = q) and unit cross-block entries, lying on the Lorentzian boundary ab = (pq)/((p-1)(q-1)). Breaking the symmetry of a single vertex in the larger block A yields a two-orbit (J_(A) ≥ 2) realization inside the diagonally scaled cut cone DCUT_(p + q) = {DCD: D ≻ 0, C ∈ CUT_(p + q)} if and only if p mod q ∉ F(q), where F(q) = {1, 2, q − 1} ∩ (ℤ/qℤ)^(×) for odd q, {1, q − 1} for q ≡ 2 (mod 4), and 1,(q)/(2)+1,q-1 for q ≡ 0 (mod 4). Inside F(q), however, single-orbit (J_(A) = 1) realizations can still occur sporadically, as at (p, q) = (50, 17), leaving open whether infinitely many q admit such exceptions and whether (50, 17) is minimal. We prove a complete, bijective classification of all sporadic single-orbit A-split realizations inside F(q) in terms of Pell’s equation x² − 2y² = ±1. Let (H_(n), P_(n)) be the Pell–Lucas and Pell sequences defined by H_n + P_n√(2) = (1+√(2))^n. A coprime pair p > q ≥ 2 with p mod q ∈ F(q) admits a one-vertex A-split realization in DCUT_(p + q) if and only if p ≡ q − 1 (mod q) and (p, q) belongs to the exact Pell–divisor family ℰ_(Pell) = ℰ_(even) ⊔ ℰ_(odd): either (p, q) = (2P_(2j − 1)², gH_(2j)) with j ≥ 2 and g a proper divisor of H_(2j − 2), or (p, q) = (H_(2j)², 2gP_(2j + 1)) with j ≥ 2 and g a proper divisor of P_(2j − 1). Every member is realized on a single balanced cut orbit whose denominator k = P_(n − 1)H_(n − 1) is independent of the divisor g. In particular, (50, 17) (n = 4, g = 1) is the strictly minimal sporadic exception, infinitely many q admit such exceptions, and the first multi-branch level n = 8 (p = 57122) generates five distinct values of q sharing k = 40391. Combining ℰ_(Pell) with p mod q ∉ F(q) completes the exact classification of one-vertex A-splitting for all coprime p > q ≥ 2. All identities, exhaustions, and matrix realizations are independently certified in pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-pell-equation-classification-sporadic-single-reproduction-1.0.0.zip |  | `98af840ac5271deeeb8a40bf815ea52f65a42cc0add304e3ba4705040396f300` | [Zenodo](https://zenodo.org/records/25404712/files/complete-pell-equation-classification-sporadic-single-reproduction-1.0.0.zip?download=1) |
| Jung_2026_complete-pell-equation-classification-sporadic-single.pdf |  | `99c75b0c68e28b06fb9df38bd81e1989b15b3132544d5ad6ad9cf81df2645a77` | [Zenodo](https://zenodo.org/records/25404712/files/Jung_2026_complete-pell-equation-classification-sporadic-single.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `pell-classification-one-vertex-asplit.tex`, `verify_pell_classification.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pell_classification.py` (-ISB, -ISBO): `first_multibranch_count=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404712](https://doi.org/10.5281/zenodo.25404712) |

## Cite

```bibtex
@misc{jung25404711,
  author = {Jung, Henry Chan},
  title = {Complete Pell-Equation Classification of Sporadic Single-Orbit Rescues and Total Characterization of One-Vertex A-Splitting},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404712}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
