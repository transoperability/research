# Strategic Randomized Voting with Three Candidates: Exact Equilibrium Ratios for Small n and Where Equilibria Fail

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25626316](https://doi.org/10.5281/zenodo.25626316) · [All versions: 10.5281/zenodo.25618164](https://doi.org/10.5281/zenodo.25618164) · [Zenodo record](https://zenodo.org/records/25626316)

**Keywords:** metric voting, price of anarchy, randomized mechanisms, pure Nash equilibrium, random dictatorship, linear programming certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In strategic metric voting with public candidate locations and private voter locations, Chen, Gong, Fang, and Nong (arXiv:2612.38211v1) proved that every randomized voting mechanism with pure Nash equilibria (PNE) has Price of Anarchy (PoA) at least 2, while random dictatorship (RD) achieves PoA exactly 3 − 2/n. We study a simple hybrid rule M_(α) = α RD + (1 − α) Plurality with α = (4n − 1)/(4n), strictly for m = 3 candidates and small voter counts n. For n = 4 and n = 5, exhaustive enumeration confirms that a PNE always exists, and exact rational linear-programming (LP) dual certificates show that M_(α) beats random dictatorship: PoA(M_(α)) = 77/32 < 5/2 for n = 4 (and 19/8 at α = 11/12), and 63/25 < 13/5 for n = 5. Among instances possessing a PNE, the worst-case equilibrium ratio equals 3 − 5/(2n) + 1/(2n²) for n = 4, 5, 6 (LP dual certificates above, tight witnesses below), and the same value is a certified lower bound for every n = 4, …, 16; whether it remains the exact conditional worst case for n ≥ 7 is open (). However, this hybrid does not guarantee equilibrium existence in general: we exhibit explicit equilateral-triangle metric instances with no PNE at n = 7 and n = 9, and show that with m = 4 or m = 5 candidates the rule performs worse than random dictatorship.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| strategic-randomized-voting-three-candidates-exact-reproduction-1.0.1.zip |  | `a919523cda975dfc792f94605107aa9d0d27f370518cd4c4934c90a3fecf4166` | [Zenodo](https://zenodo.org/records/25626316/files/strategic-randomized-voting-three-candidates-exact-reproduction-1.0.1.zip?download=1) |
| Jung_2026_strategic-randomized-voting-three-candidates-exact.pdf |  | `d98d16b6946e96ece06daea7bbeac11ef5be8de61ce0a57eac540ffae772d356` | [Zenodo](https://zenodo.org/records/25626316/files/Jung_2026_strategic-randomized-voting-three-candidates-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `chen_2612_38211_metric_voting_poa.lean`: `'MetricVotingPoA.thm3_w1_poa5_decidable_witness' does not depend on any axioms`
- `verify_chen_2612_38211.c` (-O0, -O3): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=705c206683a61e91`
- `check_independent_metricpoa.py` (-ISB, -ISBO): `SUMMARY 47/47 ALL_PASS`
- `verify_chen_2612_38211.py` (-ISB, -ISBO): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=705c206683a61e91`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626316](https://doi.org/10.5281/zenodo.25626316) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618165](https://doi.org/10.5281/zenodo.25618165) |

## Cite

```bibtex
@misc{jung25618164,
  author = {Jung, Henry Chan},
  title = {Strategic Randomized Voting with Three Candidates: Exact Equilibrium Ratios for Small n and Where Equilibria Fail},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626316}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
