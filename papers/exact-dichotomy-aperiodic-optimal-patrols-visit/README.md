# Aperiodic Optimal Patrols: Two Sufficient Conditions and Visit-Time Rigidity for One Robot

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25833919](https://doi.org/10.5281/zenodo.25833919) · [All versions: 10.5281/zenodo.25827038](https://doi.org/10.5281/zenodo.25827038) · [Zenodo record](https://zenodo.org/records/25833919)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, aperiodic optimal patrols, two sufficient conditions, visit-time rigidity

## Abstract

We give a partial answer to the open question of Chen, Hung, and Rossmanith (arXiv:2612.46326v1, Section 8) asking which finite instances admit an optimal patrol whose visit times at some site are not eventually periodic. In the complete-graph metric space X of a finite metric (P, d) with k unit-speed agents and optimal latency L > 0 (1 ≤ k < n), we prove that an optimal patrol with a non-eventually-periodic visit set exists if either (C1) some optimal assignment (S_(j), m_(j)) has strict slack tsp (S_(j))/m_(j) < L, or (C2) some shortest tour of an optimal team contains a directed edge uw with a collinear site v ∈ P {u, w} satisfying d(u, v) + d(v, w) = d(u, w). For k = 1 the condition is also necessary: without (C2), every optimal patrol repeats one shortest tour at unit speed from horizon H = 3L/2 onward. Necessity for k ≥ 2 is left open. We further report integer-time audits of branching routes on C₄(3, 4) and an asymmetric 4-point metric, separate the ambient spaces X and ℝ on P = {0, 1, 2} (k = 1), and give an O^(*)(2^(n)) subset-convolution criterion deciding (C1) (C2).

Open question. Let 2 ≤ k < n and suppose that neither (C1) nor (C2) holds. Is every visit set of every optimal patrol eventually periodic?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-dichotomy-aperiodic-optimal-patrols-visit-reproduction-1.0.1.zip |  | `0ac3f223a6eec7825755e0a96b4e25ce781507c7dd0438272d74247ddeb7afe1` | [Zenodo](https://zenodo.org/records/25833919/files/exact-dichotomy-aperiodic-optimal-patrols-visit-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-dichotomy-aperiodic-optimal-patrols-visit.pdf |  | `76db296f053ffe12ea27f308970eb4b1c30fd83dc37907ad36c6f8df419f038b` | [Zenodo](https://zenodo.org/records/25833919/files/Jung_2026_exact-dichotomy-aperiodic-optimal-patrols-visit.pdf?download=1) |

## Machine check before release

- `verify_patrol_aperiodicity.py` (-ISB, -ISBO): `PATROL_APERIODICITY_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25833919](https://doi.org/10.5281/zenodo.25833919) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25827039](https://doi.org/10.5281/zenodo.25827039) |

## Cite

```bibtex
@misc{jung25827038,
  author = {Jung, Henry Chan},
  title = {Aperiodic Optimal Patrols: Two Sufficient Conditions and Visit-Time Rigidity for One Robot},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833919}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
