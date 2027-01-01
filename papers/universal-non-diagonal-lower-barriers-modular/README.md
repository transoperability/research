# Non-Diagonal Lower Barriers on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25727963](https://doi.org/10.5281/zenodo.25727963) · [All versions: 10.5281/zenodo.25467348](https://doi.org/10.5281/zenodo.25467348) · [Zenodo record](https://zenodo.org/records/25727963)

**Keywords:** cut cone, Lorentz metric, weight height, non-diagonal partitions, modular-collision jump, parity collapse, unbalanced block sizes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Addressing Open Questions 1 and 2 of, we open the quantitative non-diagonal theory of weight-height complexity c^(*)(p):= sup_(s ≥ 2, q)H^(*)(p; q)/max (∑_(i)p_(i), Q) on the Lorentz cut-cone boundary with exact heights and lower bounds: every coprime pair p₁ < p₂ has lower barrier 1/2, every strongly unbalanced family (2^(r − 1), M) has liminf_(M → ∞, M odd)c^(*)(2^(r − 1), M) ≥ 1/2 (double the diagonal limit 1/4; for each finite M the ratio attained at q = (2, 2) is still below 1/2), two infinite families at p₁ ∈ {2, 3} have modular-collision jumps strictly above 1/2, and for every d ≥ 4 the exact height H^(*)(d, kd − 1; d, d) stays strictly below (d + p₂)/2 (the p₂ ≡ −1 (mod d) residue class of the complete q = (p₁, p₁) classification). First, for every non-diagonal two-positive partition p = (p₁, p₂) with 2 ≤ p₁ < p₂ and g = gcd (p₁, p₂), we prove the exact closed-form height H^(*)(p₁, p₂; p₂, p₂) = p₂/g via an explicit four-orbit determinant of magnitude 2(p₁/g)(p₁ − 1)(p₂ − 1)² > 0, establishing the universal lower barrier c^(*)(p₁, p₂) ≥ 1/(2gcd (p₁, p₂)) ()—in particular, c^(*)(p₁, p₂) ≥ 1/2 for every coprime pair. Second, we determine the exact heights H^(*)(2, p₂; 2, 2) for all odd p₂ ≥ 3 and H^(*)(3, p₂; 3, 3) for all p₂ ≥ 4 with 3 ∤ p₂ (), uncovering two distinct rank-3 obstructions—a zero-column parity collapse at p₂ ≡ 3 (mod 4) and a mod-3 column collision a₁(3 − a₁) = b₁(3 − b₁) at p₂ ≡ 4 (mod 6)—that force c^(*)(2, 4m − 1) ≥ 1/2 + 1/(2(4m + 1)) > 1/2 and c^(*)(3, 6m − 2) ≥ 1/2 + 1/(2(6m + 1)) > 1/2 for every m ≥ 1. Conversely, for every d ≥ 4 and every p₂ = kd − 1 (k ≥ 2), we prove the exact formula H^(*)(d, kd − 1; d, d) = md + 1 for k = 2m even and ⌈kd/2⌉ for k odd (Proposition), recovering the p₂ ≡ −1 (mod d) slice of with strict ratio H^(*)(d, p₂; d, d)/(d + p₂) < 1/2. Third, for general r-block partitions (r ≥ 3), we prove the exact height H^(*)(2^(r − 1), M; 2, 2) = ⌈(M + r − 1)/2⌉ for every odd M ≥ r via an explicit (r + 2) × (r + 2) determinant of magnitude 2v₁(M − v₁) > 0 (), showing that the r = 2 parity-collapse jump vanishes for all r ≥ 3 while strongly unbalanced positive blocks still force liminf_(M → ∞, M odd)c^(*)(2^(r − 1), M) ≥ 1/2, double the diagonal limit 1/4. The upper-bound determinant certificates on finite grids and the rank-3 obstructions at the named weight vectors are certified in exact rational arithmetic (3,251 checks, zero floats, zero failures), while minimality and the general lower bound of(a) are established analytically.

Open question. Matching upper bounds for coprime two-positive partitions. Theorem (in the paper) gives c^(*)(2, 4m − 1) ≥ 1/2 + 1/(2(4m + 1)) and c^(*)(3, 6m − 2) ≥ 1/2 + 1/(2(6m + 1)). Do these lower bounds equal c^(*)(2, p₂) and c^(*)(3, p₂) for all sufficiently large p₂, or can a negative partition q ∉ {(p₁, p₁), (p₂, p₂)} force an even larger ratio?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-non-diagonal-lower-barriers-modular.pdf |  | `662906794c2a7196ccd4b8c2c67b28adb0e3499d4b3908a82eae3ff4214a68dd` | [Zenodo](https://zenodo.org/records/25727963/files/Jung_2026_universal-non-diagonal-lower-barriers-modular.pdf?download=1) |
| universal-non-diagonal-lower-barriers-modular-reproduction-1.0.4.zip |  | `94378523d5ae18a6f1ae9051778d8a3f90d4a474bdcca76b3b3398aa8de52f08` | [Zenodo](https://zenodo.org/records/25727963/files/universal-non-diagonal-lower-barriers-modular-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_nondiagbarrier.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nondiagbarrier.py` (-ISB, -ISBO): `ALL_AUDITS_PASS: checked=3251, failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25727963](https://doi.org/10.5281/zenodo.25727963) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25721834](https://doi.org/10.5281/zenodo.25721834) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677911](https://doi.org/10.5281/zenodo.25677911) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25485057](https://doi.org/10.5281/zenodo.25485057) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467349](https://doi.org/10.5281/zenodo.25467349) |

## Cite

```bibtex
@misc{jung25467348,
  author = {Jung, Henry Chan},
  title = {Non-Diagonal Lower Barriers on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25727963}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
