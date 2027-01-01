# Forward-Difference Breakdown and Half-Slope Law for Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25859815](https://doi.org/10.5281/zenodo.25859815) · [All versions: 10.5281/zenodo.25464255](https://doi.org/10.5281/zenodo.25464255) · [Zenodo record](https://zenodo.org/records/25859815)

**Keywords:** blow-up defect ratios, forward differences, complete monotonicity, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(d + a − 1, a) − d, f_(d, c)(a) = W(d, a)/W(c, a), g_(c)(a) = W(c + 1, a)/W(c, a), and h_(c)(a) = (a − 1)/W(c, a). Earlier exact-rational work refuted the naive linear frontier k_(max)(m) = 2(m − 5) for non-positivity of (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) at m = 10, where k_(max)(m) jumped from 2m − 10 (6 ≤ m ≤ 9) to 2m − 9 (10 ≤ m ≤ 15). Extending the exact rational computation to 6 ≤ m ≤ 26, we uncover a repeating multi-jump staircase: k_(max)(m) jumps by +1 relative to 2m − 10 at m = 10, m = 17, and m = 25, giving four exact plateaus 2m − 10 (6 ≤ m ≤ 9), 2m − 9 (10 ≤ m ≤ 16), 2m − 8 (17 ≤ m ≤ 24), and 2m − 7 (25 ≤ m ≤ 26). On this finite range, all three transitions share the same sawtooth profile: the top negative c-window reaches exact length 11 immediately before each jump (m ∈ {9, 16, 24}), resets to exact length 3 on the jump order (m ∈ {10, 17, 25}), and stays strictly below 11 everywhere else on 6 ≤ m ≤ 26. This profile does not persist as a law: at m = 33 the window again reaches length 11 with no jump at m = 34 (L(34) = 12), and the next jump at m = 35 resets to length 2; see the eight-plateau audit (doi:10.5281/zenodo.25564896). We also prove that for the fixed window c ∈ [k + 2, k + 39] the staircase terminates: k_(max)(m) = 2m + 11 with S(m, 2m + 11) = {2m + 50} for all sufficiently large m, and m^(*)(c) = ⌊c/2⌋ + 5 for all sufficiently large c; more generally, any fixed window c ∈ [k + 2, k + D] yields k_(max)(m) = 2m + ⌊max_(2 ≤ d ≤ D)κ(d)⌋ eventually. Finally, we give a full all-order exact-rational verification (checking every 0 ≤ m < m^(*)(c)) that the first nonpositive signed difference order m^(*)(c) = min {m ≥ 0: (−1)^(m)Δ^(m)h_(c)(2) ≤ 0} of h_(c) at a = 2 equals ⌊c/2⌋ + 5 without exception across all 141 consecutive integers 20 ≤ c ≤ 160.

Open question. Effective form of Theorem (in the paper): Find an explicit m₀ such that k_(max)(m) = 2m + 11 for all m ≥ m₀, and list all jumps of k_(max)(m) − 2m below m₀. The bottleneck entry (n, d) = (11, 39) satisfies c^2V→(32)/(81)(11-(39))≈-0.148 with next-order coefficient ≈ 2170.6 in 1/c, direct evaluation at m = 6400 gives V > 0 for n = 11 and every 2 ≤ d ≤ 39 (at (11, 39), c²V ≈ 0.0195), while V ≤ 0 for some d at n = 10; numerically m₀ > 6400. Pure-integer outward-rounded interval arithmetic in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multi-jump-breakdown-staircase-length-11-reproduction-1.0.7.zip | 383,647 | `c2447206450b2fbf965a014c5c55cd626ad1a89b784d1c5d20a87548f53de0ed` | [Zenodo](https://zenodo.org/records/25859815/files/multi-jump-breakdown-staircase-length-11-reproduction-1.0.7.zip?download=1) |
| [Jung_2026_multi-jump-breakdown-staircase-length-11.pdf](Jung_2026_multi-jump-breakdown-staircase-length-11.pdf) | 246,116 | `6b7ac6cdafa622bdc44ac27fe324449b83e0d6e72c352117bd2319fd62c0c815` | [Zenodo](https://zenodo.org/records/25859815/files/Jung_2026_multi-jump-breakdown-staircase-length-11.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_h134.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h134.py` (-ISB, -ISBO): `SUMMARY: 9/9 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2027-01-01 | [10.5281/zenodo.25859815](https://doi.org/10.5281/zenodo.25859815) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25818171](https://doi.org/10.5281/zenodo.25818171) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25808490](https://doi.org/10.5281/zenodo.25808490) |
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25803071](https://doi.org/10.5281/zenodo.25803071) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25792969](https://doi.org/10.5281/zenodo.25792969) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25787036](https://doi.org/10.5281/zenodo.25787036) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25484432](https://doi.org/10.5281/zenodo.25484432) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25464256](https://doi.org/10.5281/zenodo.25464256) |

## Cite

```bibtex
@misc{jung25464255,
  author = {Jung, Henry Chan},
  title = {Forward-Difference Breakdown and Half-Slope Law for Blow-Up Defect Ratios},
  year = {2027},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25859815}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
