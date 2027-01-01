# Quintuple Period-121 Lock-In Through Order 1125

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25757724](https://doi.org/10.5281/zenodo.25757724) · [All versions: 10.5281/zenodo.25475292](https://doi.org/10.5281/zenodo.25475292) · [Zenodo record](https://zenodo.org/records/25757724)

**Keywords:** quintuple period-121 lock-in, exact triangular decay, sign-biconditional feedback, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We certify the 50 exact jump-transition pairs (m_(o) − 1, m_(o)) and the starting boundary (6, 2) of the rational blow-up defect ratio sequence up to m₅₀ = 1125 (crossing m = 1100 and c = 2500) across every integer point of all 101 listed windows (2,787 transition interior points plus 9 points at (6, 2), totaling 2,796 window points) with strict positivity at all 202 outer brackets, using pure-integer floor-scaled interval arithmetic (with zero floating-point operations and exact binary-splitting fallback). Writing W(d, a) = C(d + a − 1, a) − d, at each transition pair the certified index for (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) ≤ 0 follows k = 2m − 10 + o with o incrementing by 1 across 50 jump orders from m₁ = 10 to m₅₀ = 1125. Two newly certified transitions beyond m = 1076 resolve the triangular threshold at m₄₉ = 1100: at o = 49 (m = 1100, D₄₈ = 24), L_(res) drops by −4 from 8 to 4—completing the exact triangular descent 14 → 13 → 11 → 8 → 4 (steps −1, −2, −3, −4) and locking quintuple period-121 (73 → 97³ → 121⁵); at o = 50 (m = 1125, D₄₉ = 25), L_(res) rebounds to 14 via a +10 whiplash jump (4 → 14), tying the maximum reset width 14 through o = 50 (exceeded later, at o = 55) and registering a slight pullback (+11 → +10) in the cycle-head whiplash sequence, the second pullback (after +3 → +2 at o = 12). Across the 41-plateau tail 9 ≤ o ≤ 49 of J₅₀ (994 = 1125 − 131 orders), there are thirty-one 24s and ten 25s, yielding exact mean duration 994/41 ≈ 24.243902, jump density 41/994 ≈ 0.041247, and effective tail slope 2029/994 ≈ 2.041247. The observed sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 41/41 without exception across the certified tail (failing at o = 8), and L_(pre)(1..50) climbs monotonically from 11 to 78. Maximality of k^(*)(m) (beyond the full-window next-gap checks at jump orders and the finite exact sign scan for 6 ≤ m ≤ 131) is stated as Conjecture [conj:allm].

Open question. Does the sign biconditional persist for every o ≥ 60?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quintuple-period-121-lock-exact-triangular-reproduction-1.0.6.zip |  | `d01eccd0002b2b6fb2cbb293c95d7fc080b94f1ee6a542e39c851630f747563c` | [Zenodo](https://zenodo.org/records/25757724/files/quintuple-period-121-lock-exact-triangular-reproduction-1.0.6.zip?download=1) |
| Jung_2026_quintuple-period-121-lock-exact-triangular.pdf |  | `df78527f33d211ce439787b3d625d4cf53b2cde766929e7b093abd989b4bc3c3` | [Zenodo](https://zenodo.org/records/25757724/files/Jung_2026_quintuple-period-121-lock-exact-triangular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h149.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `scan_conj1_h149.py` (-ISB, -ISBO): `SUMMARY: 1/1 checks PASSED`
- `verify_h149.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25757724](https://doi.org/10.5281/zenodo.25757724) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25743113](https://doi.org/10.5281/zenodo.25743113) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25736740](https://doi.org/10.5281/zenodo.25736740) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25730975](https://doi.org/10.5281/zenodo.25730975) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25726513](https://doi.org/10.5281/zenodo.25726513) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25500018](https://doi.org/10.5281/zenodo.25500018) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25475293](https://doi.org/10.5281/zenodo.25475293) |

## Cite

```bibtex
@misc{jung25475292,
  author = {Jung, Henry Chan},
  title = {Quintuple Period-121 Lock-In Through Order 1125},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25757724}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
