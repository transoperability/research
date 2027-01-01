# Fourth-Cycle Confirmation of Super-Period 97 at Order 592, 19-for-19 Observed Sign-Biconditional, and the Reset Lengths (4,1,2,4,6) at the Block Boundaries

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25758022](https://doi.org/10.5281/zenodo.25758022) · [All versions: 10.5281/zenodo.25535896](https://doi.org/10.5281/zenodo.25535896) · [Zenodo record](https://zenodo.org/records/25758022)

**Keywords:** finite differences, blow-up defect ratio, super-period 97, plateau staircase, rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Using pure-integer binary-splitting rational arithmetic with zero floating-point operations, verify_h141.py checks the m = 6 boundary window (full interior [8, 16]) and the 28 pre-jump and reset windows (57 orders in total, spanning m₁ = 10 to m₂₈ = 592, crossing k = 1200 with k_(res) = 1202 at m = 592): outer positivity, endpoints and midpoint nonpositive, and next-gap clearance 𝒜(m, k + 1, c) > 0 at sampled c. The orders between jumps, full window interiors, and maximality of k^(*)(m) are not certified by this script. Three newly added transitions beyond m = 520—at m = 544 (D₂₅ = 24), m = 568 (D₂₆ = 24), and m = 592 (D₂₇ = 24)—complete the fourth block, ending at the order predicted in the unpublished predecessor m₂₈ = 495 + 97 = 592 (the sampled continuation in Remark gives D₂₈ = 24, so the pattern does not start again there). Four consecutive identical blocks (25, 24, 24, 24) link m₁₂ = 204, m₁₆ = 301, m₂₀ = 398, m₂₄ = 495, and m₂₈ = 592 at exact spacing 97 (block slope 198/97 ≈ 2.041237). Across the 19-plateau tail 9 ≤ o ≤ 27 (461 orders), the observed sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 19/19 without exception (tail slope 941/461 ≈ 2.041215). Meanwhile, L_(pre) is non-decreasing up to 56, and the reset lengths at the five block boundaries m₁₂, m₁₆, m₂₀, m₂₄, m₂₈ are (4, 1, 2, 4, 6). The last value is not a local minimum: the sampled continuation in Remark gives L_(res)(29) = 3 at m₂₉ = 616.

Open question. Does a further run of four consecutive blocks (25, 24, 24, 24) occur at larger m?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fourth-cycle-confirmation-super-period-97-reproduction-1.0.5.zip |  | `b7658bf4391597e0d6bc4bae1cda66dada1cb41de62bae53c4fbce85cb04c598` | [Zenodo](https://zenodo.org/records/25758022/files/fourth-cycle-confirmation-super-period-97-reproduction-1.0.5.zip?download=1) |
| Jung_2026_fourth-cycle-confirmation-super-period-97.pdf |  | `9bbc15a0b237a495734e389f252059e612c532270eca4146c736fa59848a2e2d` | [Zenodo](https://zenodo.org/records/25758022/files/Jung_2026_fourth-cycle-confirmation-super-period-97.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h141.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h141.py` (-ISB, -ISBO): `SUMMARY: 6/6 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25758022](https://doi.org/10.5281/zenodo.25758022) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25748376](https://doi.org/10.5281/zenodo.25748376) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25740623](https://doi.org/10.5281/zenodo.25740623) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25616762](https://doi.org/10.5281/zenodo.25616762) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25535897](https://doi.org/10.5281/zenodo.25535897) |

## Cite

```bibtex
@misc{jung25535896,
  author = {Jung, Henry Chan},
  title = {Fourth-Cycle Confirmation of Super-Period 97 at Order 592, 19-for-19 Observed Sign-Biconditional, and the Reset Lengths (4,1,2,4,6) at the Block Boundaries},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25758022}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
