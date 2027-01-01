# Two Hundred Twenty-One Transitions: First Reset Width 32, Tied Record 33, Pre-Jump Width 169, and Double Period-121 Return

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25606614](https://doi.org/10.5281/zenodo.25606614) · [All versions: 10.5281/zenodo.25520237](https://doi.org/10.5281/zenodo.25520237) · [Zenodo record](https://zenodo.org/records/25606614)

**Keywords:** forward differences, exact rational verification, reset width 32, reset width 33, pre-jump width 169, period-121 macro-block, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 5020 to m = 5262, certifying 221 exact jump transition pairs across 6 ≤ m ≤ 5262 (with exhaustive interior nonpositive signs across all 442 jump-pair windows, 28,577 signs including outer brackets, and sampled next-gap clearance at three points per window; maximality outside those points and 222-plateau behaviour at intermediate non-jump orders are separated as Conjecture [conj:inter]). Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, implemented in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Five milestones emerge in the new segment (o = 212, …, 221). First, at o = 216 (m = 5141, D₂₁₅ = 25), the reset window visits L_(res)(216) = 32 for the first time ([11509, 11540], filling the gap left between 31 and 33) via a +24 whiplash from 8, the third-largest single-jump rebound observed behind o = 185 (+28) and o = 211 (+26). Second, at o = 221 (m = 5262, D₂₂₀ = 25), the reset window ties the maximum L_(res)(221) = 33 (through o = 221) ([11780, 11812], +22 whiplash from 11, tying o = 164 for fifth-largest rebound). Third, the pre-jump window advances from 165 to a record L_(pre)(221) = 169 (through o = 221) ([11710, 11878]), while recording two more strict −1 drops at o = 213 (165 → 164) and o = 219 (167 → 166), bringing the cumulative total to 24. Fourth, Blocks 41 and 42 (4995 → 5116 and 5116 → 5237) both close as period-121 macro-blocks, forming a double period-121 return after the sixth period-145 block and extending the 42-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴ → 145 → 121³ → 145 → 121⁴ → 145 → 121². Across the 212-plateau tail 131 ≤ m ≤ 5261 (5131 orders: 169 × 24 + 43 × 25, gcd (5131,212) = 1), the exact mean plateau duration is 5131/212 ≈ 24.202830, jump density is 212/5131 ≈ 0.041317, slope is 10474/5131 ≈ 2.041317 (differing from 247/121 by −3/620851), and the sign-biconditional feedback law holds 212/212 without exception. Intermediate non-jump orders remain unverified and are separated as Conjecture [conj:inter]. The verifier uses zero floating-point operations and zero assert statements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_two-hundred-twenty-one-transitions-first.pdf |  | `d40ffde042a965328d4d681e6d8cbf1209f7cca8d1be561437f0087f2dfb0835` | [Zenodo](https://zenodo.org/records/25606614/files/Jung_2026_two-hundred-twenty-one-transitions-first.pdf?download=1) |
| two-hundred-twenty-one-transitions-first-reproduction-1.0.3.zip |  | `69faabc379ffef2db98bf0019e8e60ea2d78a7a681aa88c56997b1b676d96f02` | [Zenodo](https://zenodo.org/records/25606614/files/two-hundred-twenty-one-transitions-first-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h169.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h169.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25606614](https://doi.org/10.5281/zenodo.25606614) |
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25589061](https://doi.org/10.5281/zenodo.25589061) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25584496](https://doi.org/10.5281/zenodo.25584496) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25520238](https://doi.org/10.5281/zenodo.25520238) |

## Cite

```bibtex
@misc{jung25520237,
  author = {Jung, Henry Chan},
  title = {Two Hundred Twenty-One Transitions: First Reset Width 32, Tied Record 33, Pre-Jump Width 169, and Double Period-121 Return},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25606614}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
