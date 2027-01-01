# Shifted Triangular Decay and +12 Reset Whiplash to Width 17: Tabulated Septuple 121-Gap Pattern Through Order 1367

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25580906](https://doi.org/10.5281/zenodo.25580906) · [All versions: 10.5281/zenodo.25487244](https://doi.org/10.5281/zenodo.25487244) · [Zenodo record](https://zenodo.org/records/25580906)

**Keywords:** complete monotonicity, alternating finite differences, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We report exact rational certification of the blow-up defect ratio staircase at the 60 unit-step jump transition pairs (m_(j) − 1, m_(j)) (1 ≤ j ≤ 60) and the starting boundary m = 6 (121 distinct orders evaluated within 6 ≤ m ≤ 1367), using pure-integer dyadic floor/ceil enclosure arithmetic with exact binary-splitting fallback and zero floating-point operations. Writing W(d, a) = C(d + a − 1, a) − d, at the 60 transition pairs and m = 6 the sampled index k(m) = 2m − 10 + o(m) with o(m) ∈ {0, …, 60} steps up by +1 across 60 tabulated jump orders from m₁ = 10 to m₆₀ = 1367. Five transitions beyond m = 1246 (o = 56, …, 60) extend the tabulated sequence through block 7: starting from the previous tabulated maximum reset bracket width L_(res)(55) = 15, it descends through L_(res)(55..59) = (15, 14, 12, 9, 5) with exact triangular steps (−1, −2, −3, −4)—a pointwise +1 upward shift of block 5’s triangular decay (14, 13, 11, 8, 4). At o = 59 (m = 1342), L_(res)(59) = 5 ties the elevated cycle-head trough of o = 54, matching a septuple 121-gap pattern (73 → 97³ → 121⁷, with m₅₉ − m₅₄ = 121). Then at o = 60 (m = 1367, D₅₉ = 25), the tabulated reset bracket width leaps by +12 (surpassing ΔL_(res)(44) = +11, attained on arrival at o = 45) to the largest value in the tabulated series through o = 60, L_(res)(60) = 17, with both the pre-jump window [3017, 3102] and the reset window [3054, 3070] lying entirely above c = 3000. Across the 51 tabulated tail spacings 9 ≤ o ≤ 59 (1236 orders 131 ≤ m ≤ 1366), there are thirty-nine 24s and twelve 25s, giving exact reduced mean spacing 412/17 ≈ 24.235294, ratio 17/412 ≈ 0.041262, and effective tail ratio 841/412 = 29²/412 ≈ 2.041262; the sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 51/51 on the tabulated pairs, and L_(pre)(1..60) rises monotonically from 11 to 86. All spacing, record, and biconditional statements beyond the 121 evaluated orders are conditional on the tabulated jump set J₆₀ being complete and on full-c contiguity with no stray islands; intermediate orders, c values outside the sampled probes, and k ≥ k^(*) + 2 are not certified by verify_h152.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| shifted-triangular-decay-record-12-reset-reproduction-1.0.2.zip |  | `e1906e961d3185db556f6239ef1cc0b548da16898e14c1c941b18aecdda16a2c` | [Zenodo](https://zenodo.org/records/25580906/files/shifted-triangular-decay-record-12-reset-reproduction-1.0.2.zip?download=1) |
| Jung_2026_shifted-triangular-decay-record-12-reset.pdf |  | `708dd5521388b4c8b7f3474ada3cd692ea5f0beafe8ab33929625e39993e0648` | [Zenodo](https://zenodo.org/records/25580906/files/Jung_2026_shifted-triangular-decay-record-12-reset.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h152.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h152.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25580906](https://doi.org/10.5281/zenodo.25580906) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548945](https://doi.org/10.5281/zenodo.25548945) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25487245](https://doi.org/10.5281/zenodo.25487245) |

## Cite

```bibtex
@misc{jung25487244,
  author = {Jung, Henry Chan},
  title = {Shifted Triangular Decay and +12 Reset Whiplash to Width 17: Tabulated Septuple 121-Gap Pattern Through Order 1367},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25580906}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
