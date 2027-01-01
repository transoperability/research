# Threshold Laws and Axiomatic Boundaries for a Proportional Committee-Monotone Rule

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25772159](https://doi.org/10.5281/zenodo.25772159) · [All versions: 10.5281/zenodo.25732723](https://doi.org/10.5281/zenodo.25732723) · [Zenodo record](https://zenodo.org/records/25772159)

**Keywords:** participatory budgeting, proportional representation, committee monotonicity, Rank-PJR+, PACT rule, Condorcet criteria, denominator complexity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the participatory-budgeting (PB), axiomatic, and algorithmic boundaries of PACT, the polynomial-time proportional and committee-monotone rule introduced by Kaźmierowski, Kwacz, Papasotiropoulos, and Skowron (arXiv:2612.41297v1). First, we separate IPSC up to one (which PACT satisfies) from Budgeting IPSC (Aziz and Lee, 2021): every IPSC up to one outcome obeys cost (R) + q cost (c) > (2q − 1)B, whereas PACT attains Budgeting IPSC ratio tending to 0 for all coalition shares q ≤ 1/2 and to (2q − 1)/q² for all rational q = a/n ∈ (1/2, 1). Second, we show that the incompatibility between Budgeting IPSC and IPSC up to one (and the failure of IPSC up to any) observed in Propositions 5 and 7 persists on an infinite family for all k ≥ 2 down to cost ratio c_(a)/c_(c) = 1 + 5/(4k) → 1. Third, we establish external social-choice boundaries on complete strict rankings (with item (4) following directly from committee monotonicity and Aziz et al., arXiv:2406.19689, Theorem 7.2): PACT satisfies the Condorcet Loser criterion on complete strict rankings at k = 1 (all m ≥ 2, n ≥ 1), fails the Condorcet Winner criterion (n = 5, m = 3), exhibits exact d = 1 versus d = 2 dichotomies for candidate monotonicity (minimum N = 15, distinct from committee monotonicity) and participation (minimum N = 17), and violates Hare and Droop Rank-PJR+ on strict rankings at k = 2 (n = 4, m = 5), as committee monotonicity forces the size-2 committee inside the size-4 set of first choices. Fourth, we show that Section 5.5’s n^(r) denominator bound is tight up to the base via exact reduced denominator s^(r) = ((n + 1)/2)^(r), fully consistent with polynomial bit-length O(rlog s). Finally, we introduce a monotone tier-pointer equivalence covering arbitrary weak orders with ties and unapproved candidates, refining the total arithmetic bound from O(nm⁴r²) to O(nm³r²min (m, n) + m⁴r) (an improvement when n < m; for n ≥ m the order is unchanged). The algebraic cores of the displayed inequalities, recurrences, and witness arithmetic (all claims except Proposition, whose proof is analytic) are accompanied by machine-checked Lean 4.35.0 certificates, an exact rational Python verifier, and an ISO C99 verifier; the reduction of each theorem to its algebraic core is proved in the text.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_threshold-laws-axiomatic-boundaries-proportional-committee.pdf |  | `27d69a4927d0103337229a8c4000adaf56ab133533e3993b3282bdb38bddf47d` | [Zenodo](https://zenodo.org/records/25772159/files/Jung_2026_threshold-laws-axiomatic-boundaries-proportional-committee.pdf?download=1) |
| threshold-laws-axiomatic-boundaries-proportional-committee-reproduction-1.0.8.zip |  | `3c59626ab54e4af6383f3c92041f4221167a3c666ba223961ada7923ef77ddd3` | [Zenodo](https://zenodo.org/records/25772159/files/threshold-laws-axiomatic-boundaries-proportional-committee-reproduction-1.0.8.zip?download=1) |

## Machine check before release

- `kazmierowski_skowron_2612_41297_certificates.lean`: `'KazmierowskiSkowron261241297.t16_near_miss_boundary_contrasts' does not depend on any axioms`
- `verify_kazmierowski_skowron_2612_41297_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_kazmierowski_skowron_2612_41297_6zero.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_minimality.py` (-ISB, -ISBO): `ALL_MINIMALITY_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25772159](https://doi.org/10.5281/zenodo.25772159) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25764030](https://doi.org/10.5281/zenodo.25764030) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25752887](https://doi.org/10.5281/zenodo.25752887) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25745339](https://doi.org/10.5281/zenodo.25745339) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25739546](https://doi.org/10.5281/zenodo.25739546) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25735210](https://doi.org/10.5281/zenodo.25735210) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732724](https://doi.org/10.5281/zenodo.25732724) |

## Cite

```bibtex
@misc{jung25732723,
  author = {Jung, Henry Chan},
  title = {Threshold Laws and Axiomatic Boundaries for a Proportional Committee-Monotone Rule},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25772159}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
