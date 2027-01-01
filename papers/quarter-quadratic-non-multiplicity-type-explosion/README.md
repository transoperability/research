# bfseries Quarter-Quadratic Non-Multiplicity Type Explosion (liminfd→∞ Tmax(non-mult)(d)/d2 ≥ 1/4), Super-Linear Excess for All d ≥ 11, and Exact Runner-Up Gap Rigidity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25467256](https://doi.org/10.5281/zenodo.25467256) · [All versions: 10.5281/zenodo.25467255](https://doi.org/10.5281/zenodo.25467255) · [Zenodo record](https://zenodo.org/records/25467256)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, Ap\'ery set, Ap\'ery drop, Cohen--Macaulay type, non-multiplicity generators, quarter-quadratic growth, shift gap

## Abstract

For a numerical semigroup S and a minimal generator m ∈ G(S), the Apéry drop d_(m)(S) counts the minimum number of residues in Ap (S, m) left unmatched under a single additive shift C ∈ ℤ, and the maximal non-multiplicity type excess at drop d is T_(max)^(non-mult)(d) = max {t(S) − e(S): d_(m)(S) = d, m ∈ G(S) {mult (S)}}. Prior symmetric non-multiplicity constructions achieved liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/8 with super-linear excess for all d ≥ 18 and later d ≥ 15, leaving an apparent factor-of-2 penalty relative to the multiplicity constant 1/4. We eliminate this penalty completely by introducing the asymmetric shifted-center height-(0, 1, 2) non-multiplicity family Q_(h, b)^(*, nm) (h ≥ 4, b ≥ 3), obtained by discarding the redundant upper generator block while keeping m − 1 ∈ G(S) as the multiplicity and centering the height-2 layer R₂ at (m + h − 2)/2. We prove exact closed-form invariants e = h + b + 2, t = h(b + 1), d_(m) = h + b + 3 = e + 1, g_(F) = 2m − 3, and t − e = (h − 1)b − 2. Balancing (h, b) yields t − e = ⌊(d² − 8d + 8)/4⌋ > d − 2 for every d ≥ 11, proving liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/4 and lowering the universal super-linear non-multiplicity threshold from d ≥ 15 to d ≥ 11 (with dual smallest witnesses Q_(5, 3)^(*, nm) and Q_(4, 4)^(*, nm) at m = 31, multiplicity 30, e = 10, t = 20). Finally, we derive the exact closed-form height-(2, 2) shift spectrum N₂₂(C^(*) ± k) and prove exact runner-up gap rigidity Δ_(m)(Q_(h, b)^(*, nm)) = min (h, b + 1) for all (h ≥ 4, b ≥ 4) and (h ≥ 5, b ≥ 3), yielding a linearly growing uniqueness margin Δ_(m) = ⌊(d − 2)/2⌋ for all d ≥ 11. All theorems are verified by a zero-dependency pure-integer and Fraction script across 110 grid instances, 9 boundary cases, 31 universal witnesses, and 4 negative-control traps.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quarter-quadratic-non-multiplicity-type-explosion-reproduction-1.0.0.zip |  | `280d04ba38bdb9cdcb19762f0ca139888413c16d54137c055918cd2520da4695` | [Zenodo](https://zenodo.org/records/25467256/files/quarter-quadratic-non-multiplicity-type-explosion-reproduction-1.0.0.zip?download=1) |
| Jung_2026_quarter-quadratic-non-multiplicity-type-explosion.pdf |  | `488c856fe4dce7b8440570234ab653bf27915896e4f92088db673d5e0bc715c3` | [Zenodo](https://zenodo.org/records/25467256/files/Jung_2026_quarter-quadratic-non-multiplicity-type-explosion.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_nmquarterquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nmquarterquad.py` (-ISB, -ISBO): `  TOTAL DEFECTS: 0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467256](https://doi.org/10.5281/zenodo.25467256) |

## Cite

```bibtex
@misc{jung25467255,
  author = {Jung, Henry Chan},
  title = {bfseries Quarter-Quadratic Non-Multiplicity Type Explosion (liminfd→∞ Tmax(non-mult)(d)/d2 ≥ 1/4), Super-Linear Excess for All d ≥ 11, and Exact Runner-Up Gap Rigidity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467256}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
