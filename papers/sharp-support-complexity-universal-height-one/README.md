# Sharp Support Complexity, Universal Height-One Classification, and Extremal Weight-Height Bounds on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25677747](https://doi.org/10.5281/zenodo.25677747) · [All versions: 10.5281/zenodo.25467146](https://doi.org/10.5281/zenodo.25467146) · [Zenodo record](https://zenodo.org/records/25677747)

**Keywords:** Lorentz cut cone, open realizability, block-symmetric matrices, support complexity, weight height, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

With block-symmetric open realizability on the Lorentz cut-cone boundary completely classified across all signatures (r, s) (r, s ≥ 1, r + s ≥ 3) and all block sizes ≥ 2, the central quantitative question becomes the arithmetic complexity of open witnesses: how many balanced cut-orbits and how large an integer weight height H^(*)(p; q):= min max (max_(i)u_(i), max_(j)v_(j)) are required? We resolve the support question exactly and establish sharp height classifications and upper bounds. First, we prove that every openly realizable (r, s)-block partition admits an open realization at the exact linear-algebraic lower bound of m^(*)(p; q) = r + s balanced cut-orbits (). Second, we establish the Universal Height-One Classification (): across all signatures (r, s) with r, s ≥ 1 and r + s ≥ 3, H^(*)(p; q) = 1 holds if and only if ∑_i=1^r p_i = ∑_j=1^s q_j, realized simultaneously at minimal support r + s with explicit determinant 2_i=2^r (p_i - 1)_j=1^s (q_j - 1) ≠ 0 (for s ≥ 2, and symmetrically for s = 1). Third, although every balanced weight vector obeys the balance-ratio bound H^(*)(p; q) ≥ H_(bal)(p; q) ≥ ⌈max (P, Q)/min (P, Q)⌉, we prove that H^(*)/R is unbounded via two exact infinite extremal families (): H^(*)(d, d; d + 1, d) = d for all d ≥ 4 (and d + 1 for d ∈ {2, 3}) and H^(*)(d, d; d + 1, d + 1) = ⌈(d + 1)/2⌉ for all d ≥ 2, despite constant balance ratio R = 2. Fourth, for r, s ≥ 2 oriented with P < Q and P₁:= P − p_(r), we sharpen the Two-Star construction via minimal step sizes b₁ = ⌊q_(s)/P₁⌋ + 1 (), proving a strictly linear universal upper bound H^(*)(p; q) ≤ Q − 4 whenever P₁ > q_(s) and H^(*)(p; q) ≤ Q²/8 + Q in the heavy-tail regime P₁ ≤ q_(s), P₁ ≥ 4. Finally, we isolate the arithmetic mechanisms forcing H^(*) > H_(bal)—forced zero columns and forced column equalities—including a gap-2 witness (7, 2; 8, 2) with H_(bal) = 2 and H^(*) = 4 (Proposition). All closed-form determinant formulas and exhaustive low-height exclusions are independently audited across 1,211 exact rational certificates by a pure-rational standard-library verifier.

Open question. Universal linear height bound in the heavy-tail regime. Does every multi-positive (r, s)-block partition with r, s ≥ 2 satisfy a strictly linear bound H^(*)(p; q) ≤ cmax (P, Q) for a universal constant c (eliminating the Q²/8 factor in Theorem (in the paper)(b) when P₁ ≤ q_(s))?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-support-complexity-universal-height-one-reproduction-1.0.2.zip |  | `e69e6c2eab1100fbae3906496c89e4fc0802dd1e9680d81581b54a591f15238f` | [Zenodo](https://zenodo.org/records/25677747/files/sharp-support-complexity-universal-height-one-reproduction-1.0.2.zip?download=1) |
| Jung_2026_sharp-support-complexity-universal-height-one.pdf |  | `310a08c94a26294751662ba2866d97c4e0fe519bfe051d8dcd7c72a556350d31` | [Zenodo](https://zenodo.org/records/25677747/files/Jung_2026_sharp-support-complexity-universal-height-one.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_height_complexity.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_height_complexity.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: height1=281 fam1=24 fam2=24 unit_star=678 heavy_star=203 gap2=1 total=1211`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677747](https://doi.org/10.5281/zenodo.25677747) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25483615](https://doi.org/10.5281/zenodo.25483615) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467147](https://doi.org/10.5281/zenodo.25467147) |

## Cite

```bibtex
@misc{jung25467146,
  author = {Jung, Henry Chan},
  title = {Sharp Support Complexity, Universal Height-One Classification, and Extremal Weight-Height Bounds on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677747}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
