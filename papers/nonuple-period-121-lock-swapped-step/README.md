# Nonuple Period-121 Lock-In Through Order 1657

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25732552](https://doi.org/10.5281/zenodo.25732552) · [All versions: 10.5281/zenodo.25496656](https://doi.org/10.5281/zenodo.25496656) · [Zenodo record](https://zenodo.org/records/25732552)

**Keywords:** forward differences, exact rational verification, period-121 lock-in, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown staircase certification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 1512 to m = 1657, adding six jump transitions (o = 67, …, 72) to reach 72 recorded transition pairs and a starting boundary (6, 2) spanning 6 ≤ m ≤ 1657. Every recorded transition obeys k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets and interior nonpositive endpoints verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. For the six newly added transitions (o = 67, …, 72), the full window interiors, full k + 1 next-gap clearances, and ten points on each side of every window are verified exhaustively (1,514 sign evaluations, 0 failures); the optional --full-prev mode extends exhaustive checks to o = 65 (256 evals, 0 bad), o = 66 (254 evals, 0 bad), and exterior offsets 11–20 for o = 67, …, 72 (240 evaluations, 0 failures). The newly certified segment completes the ninth consecutive period-121 block (121⁹, locking m₆₉ − m₆₄ = 1584 − 1463 = 121) via a swapped-step descent 18 → 16 → 13 → 11 → 7 (ΔL_(res) = −2, −3, −2, −4, vs. Block 8’s −2, −2, −3, −4), preserving the block drop of −11 while lifting the cycle-head trough to 7. At m = 1609 (o = 70), a third consecutive tied +12 whiplash launches Block 10 to a maximum reset window width L_(res) = 19; Block 10 then opens with 19 → 17 → 14 (−2, −3), crossing m = 1650 at m = 1657 (o = 72). Across the 63 recorded tail plateaus spanning 131 ≤ m ≤ 1656 (1526 orders: 49 × 24 + 14 × 25, gcd (1526, 63) = 7), the exact reduced mean plateau duration is 218/9 ≈ 24.222222, the jump density is 9/218 ≈ 0.041284, and the staircase slope is 445/218 ≈ 2.041284 (within −1/26378 ≈ −3.79 × 10⁻⁵ of 247/121). The sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 63/63 across the recorded tail. All recorded-transition checks pass 5/5 in dual-mode pure-rational execution (no floats or assert statements), with o = 67, …, 72 verified exhaustively (--full-new) and o = 65, 66 plus ±20 exterior offsets (--full-prev).

Open question. Intermediate orders and full-range certification. What finite c-range suffices to certify that no additional jump occurs at intermediate orders m_(o) < m < m_(o + 1) and that no nonpositive island exists far outside [c_(min), c_(max)]?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| nonuple-period-121-lock-swapped-step-reproduction-1.0.3.zip |  | `034d9cc89a51e94f7b2164a9ee50e260276ea6939fb62abb37562795f5199af1` | [Zenodo](https://zenodo.org/records/25732552/files/nonuple-period-121-lock-swapped-step-reproduction-1.0.3.zip?download=1) |
| Jung_2026_nonuple-period-121-lock-swapped-step.pdf |  | `184e969d7f79ce199f317a651653ed80e3bdd01df2500682fb8e3f31a98cd2b5` | [Zenodo](https://zenodo.org/records/25732552/files/Jung_2026_nonuple-period-121-lock-swapped-step.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h154.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h154.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25732552](https://doi.org/10.5281/zenodo.25732552) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25729169](https://doi.org/10.5281/zenodo.25729169) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25724432](https://doi.org/10.5281/zenodo.25724432) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25496657](https://doi.org/10.5281/zenodo.25496657) |

## Cite

```bibtex
@misc{jung25496656,
  author = {Jung, Henry Chan},
  title = {Nonuple Period-121 Lock-In Through Order 1657},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25732552}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
