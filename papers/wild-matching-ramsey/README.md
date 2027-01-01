# Wild-Matching Ramsey Numbers: Conjecture 2.2 for K3, Exact C4 Values, and Long Cycles

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25665722](https://doi.org/10.5281/zenodo.25665722) · [All versions: 10.5281/zenodo.25630506](https://doi.org/10.5281/zenodo.25630506) · [Zenodo record](https://zenodo.org/records/25665722)

**Keywords:** wild-matching Ramsey numbers, graph Ramsey theory, cycles, C4-free graphs, strongly regular graphs, Chvatal-Erdos theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt, and Coy Schwieder (arXiv:2612.40025v1, 23 Dec 2026) introduced the wild-matching Ramsey number r_(M)(G₁, …, G_(k)), in which a fixed maximum matching M of K_(n) may be used freely by every colour class. We resolve three questions left open by their paper and sharpen their cycle bounds. First, a multicolour blow-up extending their Lemma 6.4 proves Conjecture 2.2 for K₃: r_(M)(K₃; k) = r(K₃; k)^(1 − O(log k/k)) = r(K₃; k)^(1 + o(1)), even though r(K₃; k) grows superpolynomially. Second, we show that for every k ≥ 3 no C₄-free graph on k² − k + 2 vertices has minimum degree at least k (the sole spectral survivor k = 6 is ruled out by an 𝔽₂ obstruction on the two srg (16, 6, 2, 2) quotients). Combining this with Füredi’s extremal bound ex(q^2+q+1,C_4)≤ 12 q(q+1)^2 for every integer q ∉ {1, 7, 9, 11, 13} yields r_(M)(C₄; k) ≤ k² − k + 2 for all k ≥ 3 with k ∉ {8, 10, 12, 14}, and exact equality r_(M)(C₄; k) = k² − k + 2 whenever k − 1 is a prime power and k ∉ {8, 10, 12, 14}, including r_(M)(C₄; 6) = 32 and r_(M)(C₄; 9) = 74. Third, using the Chvátal–Erdős theorem we prove r_(M)(C_(s), C_(t)) = t + ⌊(s − 1)/3⌋ for all s ≥ 5 and t ≥ 4s + ⌊(s − 1)/3⌋ − 10. Combined with finite exhaustive searches, this completes r_(M)(C₅, C_(t)) = t + 1 for all t ≥ 5 and r_(M)(C₆, C_(t)) = t + 1 for all t ≥ 7, while on the diagonal r_(M)(C_(3j), C_(3j)) ≥ 4j for all j ≥ 2, with r_(M)(C₆, C₆) = 8 (matching the classical value r(C₆, C₆) = 8) while r_(M)(C₇, C₇) = 9 and r_(M)(C₈, C₈) = 10 are verified by bundled exact search, and r_(M)(C₉, C₉) = 12 is stated conditionally (lower bound proved; upper bound from an unbundled SAT search not replayed in this archive).

Open question. Does Conjecture 2.2 hold for K_(t) with t ≥ 4? Theorem (in the paper) reduces this to showing log r(K_(t); k − 1)/log r(K_(t); k) → 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| wild-matching-ramsey-reproduction-1.0.1.zip |  | `db8832c75e2188be88485632072a01d14650fcd29dd4de7bbe488d48b0142c58` | [Zenodo](https://zenodo.org/records/25665722/files/wild-matching-ramsey-reproduction-1.0.1.zip?download=1) |
| Jung_2026_wild-matching-ramsey.pdf |  | `6e5d5be150d816c71d560965c1c3175ef337554c1251d006e2c66de0465259e4` | [Zenodo](https://zenodo.org/records/25665722/files/Jung_2026_wild-matching-ramsey.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `search_cycles_exact.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_wild_matching_cycles_v1_1.c` (-O0, -O3): `FNV1A_64=b4ab23c167795858`
- `verify_wild_matching_ramsey.c` (-O0, -O3): `SUMMARY|PASS_ALL|FNV1A_64=ed6c8e62bf602180`
- `WildMatchingCyclesV11.lean`: `'WildMatchingCyclesV11.T14_c4_remaining_prime_powers' does not depend on any axioms`
- `WildMatchingRamseyExact.lean`: `'WildMatchingRamseyExact.T14_rm_c5_c6_lower_witness_n6' does not depend on any axioms`
- `independent_check_cycles_v1_1.py` (-ISB, -ISBO): `RESULT ALL_OK`
- `independent_check_wild_matching.py` (-ISB, -ISBO): `RESULT ALL_OK`
- `verify_wild_matching_cycles_v1_1.py` (-ISB, -ISBO): `FNV1A_64=b4ab23c167795858`
- `verify_wild_matching_ramsey.py` (-ISB, -ISBO): `SUMMARY|PASS_ALL|FNV1A_64=ed6c8e62bf602180`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665722](https://doi.org/10.5281/zenodo.25665722) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25630507](https://doi.org/10.5281/zenodo.25630507) |

## Cite

```bibtex
@misc{jung25630506,
  author = {Jung, Henry Chan},
  title = {Wild-Matching Ramsey Numbers: Conjecture 2.2 for K3, Exact C4 Values, and Long Cycles},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25665722}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
