# Certifying the Robinson Gap Requires All binomn2 Entries Even Under Known Latent Order

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25682774](https://doi.org/10.5281/zenodo.25682774) · [All versions: 10.5281/zenodo.25064343](https://doi.org/10.5281/zenodo.25064343) · [Zenodo record](https://zenodo.org/records/25682774)

**Keywords:** active seriation, Robinson matrix, query complexity, gap certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Knowing the true permutation of n items in active seriation does not certify the Robinson gap g(R): because any single unqueried off-diagonal entry of the common base matrix T_(ij)^((n)) = 2(n − |i − j|) can be perturbed to T^((n, e)) with g(T^((n, e))) = ε ∈ (0, 2) while preserving strict Robinson monotonicity, distinguishing g(R) ≥ 2 from g(R) ≤ ε on {T^((n))} ∪ {T^((n, e))} under an adaptive entry-query oracle requires querying all C(n, 2) off-diagonal entries deterministically, and at least (1 − 2δ)C(n, 2) entries in expectation on T^((n)) for randomized algorithms with worst-case error at most δ ∈ [0, 1/2). We isolate the exact query-complexity and extremal-separation boundaries in the active seriation model of Cheshire and Issartel (NeurIPS 2025): (i) we prove an adjacent-off-diagonal identity reducing g(R) from C(n, 3) triples to O(n²) adjacent differences and construct the complete C(n, 2)-entry single-perturbation atlas T^((n, e)) covering every off-diagonal pair, including all superdiagonal pairs and the corner (0, n − 1) (and showing that the interior gap g_(print) of Cheshire and Issartel requires querying all C(n − 2, 2) interior pairs, Corollary); (ii) we record the elementary (n − 1)/2 upper bound on the maximal-to-maximum Δ̃-separated subset ratio |S^(*)|/|S| together with an explicit tight family A^((n, ε)) for all n ≥ 3 (with the corresponding (n − 1)/3 bound under printed-gap Δ-maximality for n ≥ 4, Remark); (iii) we exhibit a closed-form family R^((n, ε)) ∈ ℝ^(n × n) for all n ≥ 5 with g(R^((n, ε))) = g_(print)(R^((n, ε))) = ε whose bracket triple margins along the explicitly supplied insertion trace (0, 1) → 2 → 4 → 3 → 5 → … → (n − 1) are all at least 5 > 1/2, showing that margin checks along a supplied trace do not certify the gap (the trace is not the ASII insertion order of Cheshire and Issartel; in the noiseless run of ASII in label order, each item k ≥ 2 is appended after the single endpoint test on {0, k − 1, k}, and these margins are all at least 5 as well); and (iv) we consolidate the standard telescoping anytime budget δ_e,t = (δ)/(2C(n,2)t(t+1)) (δ > 0) and sharp 2u-margin soundness gate used to avoid π²/6 slack and pairwise reversals.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-historia-seriation-exact-query-reproduction-1.0.6.zip |  | `3177487a48ab495336680498be1bbf83f1f4cae49d75a38133ea9efae09dd52f` | [Zenodo](https://zenodo.org/records/25682774/files/mathematica-historia-seriation-exact-query-reproduction-1.0.6.zip?download=1) |
| Jung_2026_mathematica-historia-seriation-exact-query.pdf |  | `53d1034f6b57269568c15aec4ba28870817ea66df83129f42d9392a869d143cb` | [Zenodo](https://zenodo.org/records/25682774/files/Jung_2026_mathematica-historia-seriation-exact-query.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `differences.py`, `differences.txt`, `paper`, `replay.txt`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `differences.py` (-ISB, -ISBO): `4560 columns checked, n=6..100`
- `verify.py` (-ISB, -ISBO): `POSITIVE_CONTROL 7/7 PASS | NEGATIVE_CONTROL 3/3 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25682774](https://doi.org/10.5281/zenodo.25682774) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25666161](https://doi.org/10.5281/zenodo.25666161) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25638530](https://doi.org/10.5281/zenodo.25638530) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25626296](https://doi.org/10.5281/zenodo.25626296) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25621070](https://doi.org/10.5281/zenodo.25621070) |

## Cite

```bibtex
@misc{jung25064343,
  author = {Jung, Henry Chan},
  title = {Certifying the Robinson Gap Requires All binomn2 Entries Even Under Known Latent Order},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25682774}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
